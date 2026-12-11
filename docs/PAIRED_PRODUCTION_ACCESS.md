# Paired access and production preparation

DEV-2026-013 preserves the existing Studio, renderer, immutable releases, PDFs
and Experience. [Request](HISTORICO_PROMPTS.md#dev-2026-013) and
[observed validation](VALIDACAO.md#dev-2026-013) distinguish implemented controls
from independent review, institutional approval and actual real-data publication.

## Authentication boundary

A family receives a private link containing a random 256-bit secret in a URL
fragment and a separate four-character code. Codes use cryptographic randomness,
include letters and digits, exclude O/0/I/L/1, ignore case and are unique in the
prepared set. The code alone has insufficient entropy and is never searchable.

`web/access.js` removes the invite fragment from the current history entry before
app startup. The app sends it once in an HTTPS POST body and clears its in-memory
reference. It never puts it in a query, path, analytics, localStorage or
sessionStorage. Referrer-Policy is no-referrer; assets are served on the same
origin. The exchange creates a random HttpOnly context lasting ten minutes.
The generic portal disables code entry without that context. Session restoration
uses a server-checked cookie, so reload does not require storing the link.

D1 stores HMAC-SHA-256 link and code verifiers. The code HMAC includes its invite
verifier; a code for another link does not work. The random server pepper is a
Pages secret, separate from D1. Code comparison uses native Web Crypto HMAC
verification. Database access alone does not expose a cheap unkeyed code hash.
This protects against one failure mode; it does not promise safety if the
database and application secrets are compromised together.

Successful code verification atomically creates a random one-hour session and
consumes the temporary context in a D1 batch. Concurrent consumers cannot both
succeed. Exchanging a new valid individual link clears any prior subject session,
so a shared device must enter the code associated with that newly opened link.
Context/session cookies use the __Host- prefix, Secure, HttpOnly,
SameSite=Strict, Path=/ and no Domain. Every private resource joins the session,
unrevoked/unexpired invite and active release in its configured realm. No client
supplied subject or release is accepted. Logout deletes the session; revocation
invalidates existing sessions through the same join. Private successes and
errors use no-store. API errors do not disclose school identities.

The single accessible code field shows four visual positions, accepts paste,
normalizes uppercase and keeps its four-character length. Existing local
numerical and legacy flows are preserved on loopback; the cloud paired flow is
selected by the public build and ACCESS_MODE. The older cloud demonstration
tokens were revoked in D1, including for older immutable deployments.

## Persistent abuse budgets

D1 batch transactions apply all counters, without instance-local state:

| Operation | Budget |
|---|---|
| Link exchange, global | 200/minute |
| Link exchange, client | 30/minute |
| Paired login, global | 60/minute and 1,000/day |
| Paired login, client | 10/minute |
| Paired login, link | 5/15 minutes and 20/day |

Login budgets require a valid context, so random codes cannot consume the family
login budget through a generic portal. Failed code attempts add progressive
temporary backoff from five seconds, capped at 15 minutes; failure history
resets after inactivity. Retry-After is bounded and no permanent lock is issued.
Rotating clients cannot bypass the shared link and global counters. Client
identifiers are keyed hashes with daily rotation; no raw IP or code is logged.
Old counters are removed opportunistically after two days, with expired sessions
and contexts cleaned on their respective operations.

These controls are implemented and tested against transactional SQLite and D1.
They are not a claim of a distributed external penetration test or unlimited
availability under attack. Provider request quotas, stolen paired credentials,
operator recovery identity checks and institutional processes remain concerns
for independent security review. No paid bot service or unrequested OAuth scope
was activated.

## Realm and publication boundary

Separate Pages projects use ACCESS_REALM=homologation or production. They share
the existing access D1 and private R2, using separate composite-key releases,
invite realm checks, peppers, host-only cookies and R2 object prefixes. No new
school database, R2 bucket or paid plan is required. The definitive portal can
be deployed empty while its real releases and credentials remain solely local.

`cloudflare/production.py prepare` checks immutable inventories, SHA-256,
26 school/manifest identities, full PDF cover names, 13 PDF pages per family and
approved photographic evidence hashes. It reuses existing bytes. Private link,
code, internal identity, separate delivery messages and delivery status are
stored only in ignored local files. Nothing sends WhatsApp messages.

Real upload requires a separate operator approval file bound to the exact plan
hash, containing express publication authorization, institutional processing
and international-transfer confirmation, independent security approval, human
portfolio acceptance and evidence references. Generated templates set all of
these flags false. The agent must not assert or manufacture these approvals.
The public inventory hash is included in the plan and checked before upload.

## Resumable upload and recovery

The `/ops/upload` handler is disabled without an explicit job binding and secret.
Its expiring HMAC capability signs one job and one object key. D1 must separately
allow that exact key, size, SHA-256, realm and job. A real job also needs its
approved flag, set only by the gated operator controller. There is no arbitrary
bucket listing, read, deletion or overwrite endpoint. Wrong existing checksums
fail closed. Native R2 SHA-256 validation checks uploaded bytes; a subsequent
head confirms stored size/checksum. Completed job states invalidate the route
even on an old immutable deployment. Production starts with no upload job.

The Python uploader uses at most two persistent TLS connections, a private
per-object journal, bounded retries and HEAD verification for resumed objects.
All non-marker files precede completion markers. Each marker is rejected until
all non-markers in that job are verified. Connections are reused without starting
Wrangler per object. Progress and ETA use bytes actually verified; reports must
distinguish the synthetic measured throughput from a real-upload projection.

`publish` stops before any remote operation without the approval file. It checks
the canonical paired HTTPS portal, source hashes and prior production pointers,
then enables only an authorized two-hour job, uploads/resumes, and applies active
pointers through one D1 import transaction after all objects are verified. The
same controller verifies every family's remote identity, all object hashes,
no-store, cross-subject denial and logout. It paces the shared client budget.
A failure on first publication clears active pointers without deleting R2 data.
An activated job resumes verification rather than silently uploading again.
This initial-delivery controller blocks an unrelated existing production
activation until its previous pointers are explicitly captured and reapproved;
it does not guess a rollback target for later releases.

Operator-only `reissue` and `revoke` atomically revoke old invite rows; a reissue
creates a new link and code. Recovery requires independently verifying the
guardian's identity outside the public portal before using these local commands.
Old plaintext delivery files remain private as history, with revoked status in
the database. Only record actual delivery after manual sending; the prepared
registry does not assert that any message was delivered.

Foundations are existing cryptographic capabilities, keyed verifiers, D1
transactions, least-privilege manifests, immutable releases and checkpointed
transfer. This is an engineering composition, not evidence of scientific novelty.
Relevant primary references: [D1 batch transactions](https://developers.cloudflare.com/d1/worker-api/d1-database/)
and [R2 checksum and binding API](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/).
