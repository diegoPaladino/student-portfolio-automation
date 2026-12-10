"""Local-only DOB code pilot. No dates are inferred or written to school records."""
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from src.experience_auth import AccessStore, digest
import secrets
import time


def code_for_birthdate(value):
    if not isinstance(value, str):
        raise ValueError('Data ausente ou inválida.')
    for fmt in ('%d/%m/%Y', '%Y-%m-%d'):
        try:
            parsed = datetime.strptime(value, fmt).date()
            if parsed > date.today():
                raise ValueError('Data futura.')
            return parsed.strftime('%d%m%y')
        except ValueError:
            continue
    raise ValueError('Data ausente ou inválida.')


def audit(values):
    """Aggregate-only result safe for feedback. Input remains private in memory."""
    codes = []
    invalid = 0
    for value in values:
        try: codes.append(code_for_birthdate(value))
        except ValueError: invalid += 1
    counts = Counter(codes)
    return dict(total=len(values), valid=len(codes), missing_or_invalid=invalid,
                collision_groups=sum(n > 1 for n in counts.values()),
                colliding_records=sum(n for n in counts.values() if n > 1))


def issue_local(root, subject, birthdate, *, school_access_root, now=None):
    """Explicit isolated pilot; cannot replace credentials in the operational access database."""
    root = Path(root).resolve()
    protected = Path(school_access_root).resolve()
    if root == protected or root.is_relative_to(protected) or protected.is_relative_to(root):
        raise ValueError('Use armazenamento isolado para homologação.')
    if not (root/'LOCAL_DOB_HOMOLOGATION').is_file():
        raise ValueError('Ambiente local de homologação não identificado.')
    code = code_for_birthdate(birthdate)
    store = AccessStore(root)
    verifier = store._code_digest(code)
    now = int(time.time() if now is None else now)
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if not db.execute('SELECT 1 FROM subjects WHERE subject=?', (subject,)).fetchone():
            raise ValueError('Publicação de homologação ausente.')
        if db.execute('SELECT 1 FROM access_codes WHERE verifier=?', (verifier,)).fetchone():
            raise ValueError('Colisão de código; revisão local necessária.')
        internal = digest(secrets.token_urlsafe(32))
        db.execute('INSERT INTO tokens VALUES (?,?,?,0)', (internal, subject, now + 184*86400))
        db.execute('INSERT INTO access_codes VALUES (?,?,?,0)', (verifier, internal, now + 184*86400))
    return code
