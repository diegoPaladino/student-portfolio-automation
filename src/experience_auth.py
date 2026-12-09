"""Private publication access; no school database migrations or plaintext verifiers."""
import hashlib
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
