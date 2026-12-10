"""Private publication access; no school database migrations or plaintext verifiers."""
import hashlib
import hmac
import re
import secrets
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

SCHEMA = '''
CREATE TABLE IF NOT EXISTS subjects(subject TEXT PRIMARY KEY, active_release TEXT);
CREATE TABLE IF NOT EXISTS tokens(verifier TEXT PRIMARY KEY, subject TEXT NOT NULL REFERENCES subjects(subject), expires INTEGER NOT NULL, revoked INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS sessions(verifier TEXT PRIMARY KEY, token_verifier TEXT NOT NULL REFERENCES tokens(verifier), expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS attempts(client TEXT PRIMARY KEY, window INTEGER NOT NULL, count INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS tokens_subject ON tokens(subject);
CREATE TABLE IF NOT EXISTS access_codes(verifier TEXT PRIMARY KEY, token_verifier TEXT NOT NULL REFERENCES tokens(verifier), expires INTEGER NOT NULL, revoked INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS code_limits(bucket TEXT PRIMARY KEY, failures INTEGER NOT NULL, next_try INTEGER NOT NULL, window INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS challenges(nonce TEXT PRIMARY KEY, client TEXT NOT NULL, expires INTEGER NOT NULL);
'''


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


class AccessStore:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True,exist_ok=True)
        self.path = self.root/'access.sqlite3'
        with self.connect() as db:
            db.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        db=sqlite3.connect(self.path,timeout=15)
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        try:
            with db:
                yield db
        finally:
            db.close()

    def activate(self, subject, release):
        if not all(re.fullmatch('[a-f0-9]{32}',v) for v in (subject,release)):
            raise ValueError('Invalid publication identifier.')
        with self.connect() as db:
            db.execute('INSERT INTO subjects VALUES (?,?) ON CONFLICT(subject) DO UPDATE SET active_release=excluded.active_release',(subject,release))

    def issue(self, subject, days=184, now=None):
        if type(days) is not int or not 1<=days<=3660:
            raise ValueError('Invalid credential lifetime.')
        now=int(time.time() if now is None else now)
        token=secrets.token_urlsafe(32)
        with self.connect() as db:
            db.execute('INSERT INTO tokens VALUES (?,?,?,0)',(digest(token),subject,now+days*86400))
        return token

    def revoke(self, token):
        with self.connect() as db:
            db.execute('UPDATE tokens SET revoked=1 WHERE verifier=?',(digest(token),))

    def revoke_subject(self, subject):
        with self.connect() as db:
            db.execute('UPDATE tokens SET revoked=1 WHERE subject=?',(subject,))

    def renew(self, subject, days=184):
        # Renewing invalidates all old credentials and their sessions immediately.
        token=secrets.token_urlsafe(32)
        if type(days) is not int or not 1<=days<=3660: raise ValueError('Invalid credential lifetime.')
        with self.connect() as db:
            db.execute('UPDATE tokens SET revoked=1 WHERE subject=?',(subject,))
            db.execute('INSERT INTO tokens VALUES (?,?,?,0)',(digest(token),subject,int(time.time())+days*86400))
        return token

    def login(self, token, client, now=None):
        now=int(time.time() if now is None else now)
        if not isinstance(token,str) or len(token)>256: token=''
        with self.connect() as db:
            # Atomic counter shared by request threads; at most 10 attempts per minute.
            db.execute('DELETE FROM attempts WHERE window<?',(now//60-2,))
            row=db.execute('''INSERT INTO attempts VALUES (?,?,1)
                ON CONFLICT(client) DO UPDATE SET window=excluded.window,
                count=CASE WHEN attempts.window=excluded.window THEN attempts.count+1 ELSE 1 END RETURNING count''',
                (digest(client),now//60)).fetchone()
            if row['count']>10: return None
            valid=db.execute('SELECT verifier FROM tokens WHERE verifier=? AND revoked=0 AND expires>?',(digest(token),now)).fetchone()
            if not valid: return None
            session=secrets.token_urlsafe(32)
            db.execute('DELETE FROM sessions WHERE expires<=?',(now,))
            db.execute('INSERT INTO sessions VALUES (?,?,?)',(digest(session),valid['verifier'],now+3600))
            return session

    def authorize(self, session, now=None):
        if not isinstance(session,str) or len(session)>256: return None
        now=int(time.time() if now is None else now)
        with self.connect() as db:
            row=db.execute('''SELECT p.subject,p.active_release FROM sessions s JOIN tokens t ON t.verifier=s.token_verifier
                JOIN subjects p ON p.subject=t.subject WHERE s.verifier=? AND s.expires>? AND t.expires>? AND t.revoked=0''',
                (digest(session),now,now)).fetchone()
            return dict(row) if row and row['active_release'] else None

    def logout(self, session):
        with self.connect() as db:
            db.execute('DELETE FROM sessions WHERE verifier=?',(digest(session),))

    def _code_digest(self, code):
        # A separately stored pepper prevents offline enumeration of six digits from SQLite alone.
        path=self.root/'access-code.pepper'
        if not path.exists():
            with self.connect() as db:
                if db.execute('SELECT 1 FROM access_codes LIMIT 1').fetchone():
                    raise ValueError('Code verification key unavailable; restore the matching private backup.')
            try:
                with path.open('xb') as stream: stream.write(secrets.token_bytes(32))
            except FileExistsError: pass
        pepper=path.read_bytes()
        if len(pepper)!=32:raise ValueError('Code verification key unavailable.')
        return hmac.new(pepper,code.encode(),hashlib.sha256).hexdigest()

    def issue_code(self, subject, days=184, renew=False, now=None):
        if type(days) is not int or not 184<=days<=3660: raise ValueError('Invalid code lifetime.')
        now=int(time.time() if now is None else now)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not db.execute('SELECT 1 FROM subjects WHERE subject=?',(subject,)).fetchone():
                raise ValueError('Unknown publication.')
            previous=db.execute('SELECT c.token_verifier FROM access_codes c JOIN tokens t ON t.verifier=c.token_verifier WHERE t.subject=? AND c.revoked=0 AND c.expires>? AND t.revoked=0',(subject,now)).fetchall()
            if previous and not renew: raise ValueError('Active code already issued; explicit renewal required.')
            for row in previous:
                db.execute('UPDATE access_codes SET revoked=1 WHERE token_verifier=?',(row[0],))
                db.execute('UPDATE tokens SET revoked=1 WHERE verifier=?',(row[0],))
            for _ in range(100):
                code=f'{secrets.randbelow(1000000):06d}';verifier=self._code_digest(code)
                # Never reuse a historical code: retained distribution files cannot gain access to someone else.
                if not db.execute('SELECT 1 FROM access_codes WHERE verifier=?',(verifier,)).fetchone(): break
            else: raise ValueError('Code generation unavailable.')
            internal=digest(secrets.token_urlsafe(32));expires=now+days*86400
            db.execute('INSERT INTO tokens VALUES (?,?,?,0)',(internal,subject,expires))
            db.execute('INSERT INTO access_codes VALUES (?,?,?,0)',(verifier,internal,expires))
        return code

    def challenge(self, client, now=None):
        now=int(time.time() if now is None else now)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('DELETE FROM challenges WHERE expires<=?',(now,))
            if db.execute('SELECT COUNT(*) FROM challenges').fetchone()[0]>=128: return None
            if db.execute('SELECT COUNT(*) FROM challenges WHERE client=?',(digest(client),)).fetchone()[0]>=4: return None
            nonce=secrets.token_hex(24)
            db.execute('INSERT INTO challenges VALUES (?,?,?)',(nonce,digest(client),now+120))
        return dict(nonce=nonce,difficulty=3)

    def revoke_code(self, subject):
        with self.connect() as db:
            db.execute('UPDATE tokens SET revoked=1 WHERE subject=? AND verifier IN (SELECT token_verifier FROM access_codes)',(subject,))
            db.execute('UPDATE access_codes SET revoked=1 WHERE token_verifier IN (SELECT verifier FROM tokens WHERE subject=?)',(subject,))

    def login_code(self, code, client, challenge=None, proof=None, now=None):
        """Loopback homologation only; production requires verified edge bot protection.

        Persistent global and client budgets precede lookup, preventing IP rotation
        from bypassing limits. Proof of work is an additional hurdle, not a CAPTCHA.
        """
        now=int(time.time() if now is None else now)
        code=code if isinstance(code,str) and re.fullmatch(r'[0-9]{6}',code) else ''
        challenge=challenge if isinstance(challenge,str) and len(challenge)==48 else ''
        proof=proof if isinstance(proof,str) and re.fullmatch('[0-9]{1,9}',proof) else ''
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            buckets=[('global-day',60,now//86400),('global-minute',10,now//60),('client:'+digest(client),5,now//3600)]
            for bucket,limit,window in buckets:
                row=db.execute('SELECT * FROM code_limits WHERE bucket=?',(bucket,)).fetchone()
                if row and row['window']==window and (row['failures']>=limit or row['next_try']>now): return None
            # Every submitted request consumes the global budget, including malformed proofs.
            for bucket,limit,window in buckets:
                row=db.execute('SELECT * FROM code_limits WHERE bucket=?',(bucket,)).fetchone()
                count=row['failures']+1 if row and row['window']==window else 1
                delay=min(300,2**(count-1)) if bucket.startswith('client:') else 0
                db.execute('INSERT OR REPLACE INTO code_limits VALUES (?,?,?,?)',(bucket,count,now+delay,window))
            nonce=db.execute('SELECT * FROM challenges WHERE nonce=?',(challenge,)).fetchone()
            db.execute('DELETE FROM challenges WHERE nonce=?',(challenge,))
            if not nonce or nonce['client']!=digest(client) or nonce['expires']<=now or not proof or not digest(challenge+':'+proof).startswith('000'): return None
            try:verifier=self._code_digest(code)
            except (ValueError,OSError):return None
            valid=db.execute('SELECT c.token_verifier FROM access_codes c JOIN tokens t ON t.verifier=c.token_verifier WHERE c.verifier=? AND c.revoked=0 AND c.expires>? AND t.revoked=0 AND t.expires>?',(verifier,now,now)).fetchone()
            if not valid:return None
            session=secrets.token_urlsafe(32)
            db.execute('INSERT INTO sessions VALUES (?,?,?)',(digest(session),valid[0],now+3600))
            # Successful access resets only the per-client delay, never the global budgets.
            db.execute('DELETE FROM code_limits WHERE bucket=?',('client:'+digest(client),))
            return session
