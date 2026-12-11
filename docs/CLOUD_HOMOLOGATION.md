# Synthetic Cloudflare homologation

DEV-2026-012 extends the existing Worker/D1/private R2 contract. The local Studio,
school SQLite database, real credentials and private publication packages are not
deployment inputs. See [request](HISTORICO_PROMPTS.md#dev-2026-012) and
[observed validation](VALIDACAO.md#dev-2026-012).

## Deployment boundary

The separate homologation Pages project runs the existing `worker.js` through
`pages-entry.js` in Pages advanced mode. `/api/*` uses server authorization;
only explicitly allowed public paths reach `ASSETS`. This keeps session cookies
on the frontend origin without an additional Worker hostname, CORS or public R2.
The homologation project's production branch is named `staging`; the provider's
"Production" environment label does not mean real portfolio publication.

`staging.py prepare` copies only Git-tracked `web/` assets, generates two new
geometric portfolios and 256-bit random credentials, and stores verifiers in a
separate synthetic SQL seed. It never opens school data. Raw test credentials,
resource IDs, configurations and test evidence remain in ignored run storage.
An existing run is refused rather than overwritten. R2 completion markers are
uploaded after their objects. Uploads reuse generated keys and never delete
existing resources. The D1 schema remains the existing additive `schema.sql`.

The public build selects the existing strong-key login using
`data-access-mode="key"`. Local numerical pilots are unchanged and are not
enabled in the Worker. CSP allows bundled fonts from the same origin and keeps
`unsafe-eval` disabled. Private responses retain `no-store`, Secure/HttpOnly/
SameSite=Strict cookies and per-resource D1 authorization.

## Operator workflow

Run from the repository with the existing Python environment and authenticated
Wrangler 4.173.1. Replace the example D1 identifier with the already provisioned
database, never with the school SQLite database. These commands prepare files
and perform a dry-run; they do not grant permission for real-data publication.

```powershell
python cloudflare/staging.py prepare --directory outputs/cloud-run --database-id EXISTING_D1_ID
python cloudflare/staging.py dry-run --directory outputs/cloud-run
```

Review the generated public inventory before any upload. Apply the existing
schema and the generated seed through `wrangler d1 execute --remote --file`.
`staging.py upload --directory outputs/cloud-run` uploads only the synthetic
objects created by this tool, using the private bucket. Run Pages commands from
the run directory containing `wrangler.toml`: Pages rejects a custom `--config`
path. Create a separate homologation Pages project before its first deployment.
In Wrangler 4.173.1 the initial project creation required `--force` to select
Pages directly after default delegation failed; this does not delete a project
and is unnecessary for subsequent deployment to that existing Pages project.

```powershell
npx wrangler@4.173.1 pages deploy --project-name dipe-2026-homolog --branch staging --commit-dirty=true
```

The actual run uses the existing `ACCESS_DB` and `PRIVATE_PORTFOLIOS` bindings.
Check effective settings with `pages download config` in a separate ignored
directory. No token files are read directly and no additional OAuth scopes or
paid services are enabled by this workflow.

## Verification and limitations

`staging.py verify --directory outputs/cloud-run --origin https://DEPLOYMENT --lifecycle`
checks resource hashes, isolation, invalid/expired/revoked credentials, expiration
of a just-created session, token revocation of another active session, logout,
private cache headers, origin checking and atomic per-client rate limits.
Lifecycle mode changes only generated synthetic verifiers; it leaves the second
test credential revoked. For continued demonstrations, issue a new synthetic
credential while retaining the revoked verifier, rather than reactivating it.
Repeat tests with fresh synthetic credentials and allow the minute budget to
expire naturally. HTTP header lookups are case-insensitive. A browser-compatible
User-Agent is necessary because the Pages edge rejected the default Python
client before it reached this Worker; that denial is separate from API results.

Automated Chromium checks validate actual frontend login, image decode,
lightbox, PDF download/hash, cross-portfolio denial and logout at mobile and
desktop viewport sizes. They are not independent security certification,
institutional authorization, human pedagogical approval or physical-device tests.
Expiry and revocation are verified through the remote database and API, not
inferred from a client timer.

Keep the public-domain association separate. DNS NXDOMAIN establishes only an
absent public record, not ownership availability or Pages association status.
Pages custom-domain association and an authorized CNAME change are required;
the existing OAuth grant has `pages:write` and `zone:read`, but no DNS edit grant.
If additional credentials are needed, restrict Zone/DNS/Edit to the intended
zone and retain the existing Pages permission; do not grant unrestricted access.

Real-data publication stays blocked until explicit release approval, independent
security review, institutional processing/transfer confirmation, retention and
withdrawal procedures, and human portfolio acceptance. No Git push is part of
this run. Preserve historical feedback separately and generate the current three
requested reports with hashes and dated evidence.
