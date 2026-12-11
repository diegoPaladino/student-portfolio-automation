# Private publication security

The local implementation is a development and homologation environment. It binds only to `127.0.0.1`, requires the expected Host and same-origin JSON POST requests, and does not expose the source data directory. No claim of comprehensive legal compliance is made.

## Access controls

- Individual credentials contain 32 cryptographically random bytes, encoded for delivery. SHA-256 verifiers are stored in the access database; raw credentials appear only in explicitly generated private delivery files.
- Default credential lifetime is 184 days from issuance; `--days` configures it. Session lifetime is one hour and is checked separately.
- Revocation and renewal invalidate existing sessions because every request joins the session to a currently valid credential. Renewal revokes the subject's previous credentials.
- Login is limited to ten attempts per client per minute through atomic SQLite counters. The production adapter uses D1 counters. This is a basic application limit, not comprehensive distributed abuse protection.
- The server derives the publication subject and release from the session. The browser supplies only a permitted resource name, checked against that release's completion inventory. A resource belonging only to another subject is unavailable.
- Private responses use `Cache-Control: no-store`, `no-referrer`, `nosniff`, frame denial and CSP. Cookies are HttpOnly and SameSite=Strict. The local HTTP cookie deliberately lacks Secure; the HTTPS Worker adapter sets Secure.
- No access token is placed in a URL or localStorage. The public portal contains no student list. Raw request logging is disabled.

## Storage and data handling

Original photos, the school SQLite database, templates, logs, feedback, credentials, publication maps and exports remain ignored by Git. Output photos are re-encoded from pixel data to remove EXIF/GPS and source filenames. Originals remain unchanged. The application does not upload school data to AI APIs or analytics services.

Backups must preserve SQLite, images, templates, artwork and local pedagogical source snapshots together. SQLite backup API is used for the pre-intervention database snapshot. A backup is not encryption: protect the Windows account and disk. File access is governed by operating-system permissions; publication storage is not application-encrypted.

An authenticated family can save photographs and PDFs. Session expiration cannot erase already downloaded files or content that was displayed. Logs and private credential delivery files need operational retention policies.

## Withdrawal and retention

For immediate withdrawal, revoke the subject through `python -m src.portfolio_cli revoke --subject SUBJECT`. The subject is opaque; find its correspondence in the private mapping. Confirm old sessions receive HTTP 401. Do not delete originals as a withdrawal mechanism.

Choose the credential lifetime explicitly before issuance. Cleanup of expired sessions and old rate counters occurs during login. Automated deletion of private releases, delivery files, D1 records or R2 objects is **not implemented**. A school-approved retention period, verified backups and explicit deletion authorization are required before removal. Never treat revocation as physical deletion.

## Cloud gate

The Worker source is a proposed adapter, not an audited deployed service. D1 and private R2 bindings, same-origin Pages routing, TLS, edge controls, cookie behavior, revocation consistency and direct-object denial must be tested in an isolated synthetic cloud environment before any real publication. Do not enable public R2 access or upload the school database. See the [handoff](CLOUD_INFRASTRUCTURE_HANDOFF.md).

## Evidence

Synthetic tests in `tests/test_experience.py` exercise credential expiry, renewal, revocation, rate limits, missing/unapproved evidence, HTTP access denial, cross-student photo denial and browser interaction. These tests do not establish a penetration-test certification. Static Git inspection and preservation checks are recorded in [VALIDACAO.md](VALIDACAO.md#dev-2026-007).


## V5.2 numerical migration boundary

The loopback server adds six-digit string codes after synthetic validation. A separate local pepper HMACs code verifiers; each maps to a separate internal high-entropy credential verifier. Existing long credentials are preserved. Code-only renewal/revocation invalidate corresponding sessions without revoking legacy access. Never reuse a historical code. Back up the private pepper with the access database. Code issuance records are private and excluded from Git.

Shared atomic limits (60 submissions/day, 10/minute across clients), per-client progressive delay and one-use expiring proof-of-work challenges reduce local guessing. These restrictive local limits and proof of work are not adequate public bot protection. The Worker retains high-entropy access; numerical cloud enablement is blocked pending validated edge budgets and bot protection. See [precise implementation and limitations](V5_2_ENGINEERING.md#numerical-access-migration).
# Paired cloud access addendum — DEV-2026-013

Historical boundary: DEV-2026-015 below supersedes the mandatory paired link.

The short code is not a standalone credential. Cloud paired mode requires the
256-bit fragment link and four-character code together, a temporary HttpOnly
context, native HMAC verification with an external pepper, transactional D1
client/link/global budgets, progressive temporary backoff and server checks on
every resource. Production/homologation use separate realms, host-only cookies,
peppers and R2 prefixes. The upload capability is expiring, job/object/checksum
restricted and closed when a job activates. See [mechanisms, limits and operator
recovery](PAIRED_PRODUCTION_ACCESS.md). Prior local numerical pilot descriptions
are historical and do not authorize standalone public numerical access.

Real publication requires express and institutional authorization, independent
security review and human portfolio acceptance. Generated approval flags remain
false. No real data or credentials belong in public assets, logs or feedback.


## Universal cloud access addendum — DEV-2026-015

The requested cloud portal now authenticates with the unchanged four-character
code alone. The earlier mandatory fragment/context statements are historical.
An additive unique realm-scoped server HMAC lookup maps to the existing
revocable/expiring invite and active release. Existing private session checks,
R2 authorization, no-store responses and persistent client/code/global attempt
limits remain. The frontend never receives the lookup registry or a code list.

This short sole credential has fewer than 20 bits and permits access by anyone
who guesses a valid code. HMAC storage and attempt budgets reduce specific risks
but do not make it equivalent to the former high-entropy link. This explicitly
requested simplification requires security/institutional acceptance before real
publication; synthetic tests do not certify suitability for real child data.
Real approval flags remain false. See the [current access specification](PAIRED_PRODUCTION_ACCESS.md#universal-access--dev-2026-015)
and [dated observations](VALIDACAO.md#dev-2026-015).


## Publication authorization update — DEV-2026-017

Following explicit operator instruction, the technical publication gate accepts
the responsible declaration of publication authorization, institutional content
processing permission and North America storage/transfer permission for the
current exact plan. That confirmation was requested and affirmatively received
in the current conversation. Scanned paperwork is not required; reported paper
records were not inspected. Independent audit and full human review of the 26
contents are not claimed and remain false as historical metadata, but are no
longer mandatory technical conditions introduced by development prompts.

This update neither certifies legal compliance nor invents a performed security
audit. Existing four-character authentication, private object authorization,
realm isolation, session controls and rate limits remain unchanged and were
checked with directed synthetic runtime/remote tests before publication.
See [authorization and execution evidence](VALIDACAO.md#dev-2026-017).
