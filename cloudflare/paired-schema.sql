-- Additive paired access, isolated by realm. No school database is imported.
CREATE TABLE IF NOT EXISTS paired_releases(realm TEXT NOT NULL,subject TEXT NOT NULL,active_release TEXT,PRIMARY KEY(realm,subject));
CREATE TABLE IF NOT EXISTS paired_invites(verifier TEXT PRIMARY KEY,realm TEXT NOT NULL,subject TEXT NOT NULL,code_verifier TEXT NOT NULL,expires INTEGER NOT NULL,revoked INTEGER NOT NULL DEFAULT 0,FOREIGN KEY(realm,subject) REFERENCES paired_releases(realm,subject));
CREATE INDEX IF NOT EXISTS paired_invites_subject ON paired_invites(realm,subject);
-- Four-character credentials are looked up only by a realm-scoped server HMAC.
-- Existing invite records retain expiry/revocation and remain the session authority.
CREATE TABLE IF NOT EXISTS universal_codes(realm TEXT NOT NULL,code_lookup TEXT NOT NULL,invite TEXT NOT NULL UNIQUE REFERENCES paired_invites(verifier),subject TEXT NOT NULL,PRIMARY KEY(realm,code_lookup),UNIQUE(realm,subject),FOREIGN KEY(realm,subject) REFERENCES paired_releases(realm,subject));
CREATE TABLE IF NOT EXISTS paired_contexts(verifier TEXT PRIMARY KEY,invite TEXT NOT NULL REFERENCES paired_invites(verifier),expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS paired_sessions(verifier TEXT PRIMARY KEY,invite TEXT NOT NULL REFERENCES paired_invites(verifier),expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS paired_limits(bucket TEXT PRIMARY KEY,window INTEGER NOT NULL,count INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS paired_backoff(invite TEXT PRIMARY KEY,failures INTEGER NOT NULL,until INTEGER NOT NULL,updated INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS publication_jobs(id TEXT PRIMARY KEY,realm TEXT NOT NULL,kind TEXT NOT NULL,expires INTEGER NOT NULL,approved INTEGER NOT NULL DEFAULT 0,state TEXT NOT NULL DEFAULT 'prepared');
CREATE TABLE IF NOT EXISTS publication_objects(job TEXT NOT NULL REFERENCES publication_jobs(id),key TEXT NOT NULL,sha256 TEXT NOT NULL,bytes INTEGER NOT NULL,marker INTEGER NOT NULL,verified INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(job,key));
CREATE TABLE IF NOT EXISTS publication_activations(job TEXT NOT NULL REFERENCES publication_jobs(id),subject TEXT NOT NULL,release TEXT NOT NULL,previous_release TEXT,PRIMARY KEY(job,subject));
