-- Publication access only. Never import the school database into D1.
CREATE TABLE IF NOT EXISTS subjects(subject TEXT PRIMARY KEY, active_release TEXT);
CREATE TABLE IF NOT EXISTS tokens(verifier TEXT PRIMARY KEY, subject TEXT NOT NULL REFERENCES subjects(subject), expires INTEGER NOT NULL, revoked INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS sessions(verifier TEXT PRIMARY KEY, token_verifier TEXT NOT NULL REFERENCES tokens(verifier), expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS attempts(client TEXT PRIMARY KEY, window INTEGER NOT NULL, count INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS tokens_subject ON tokens(subject);
