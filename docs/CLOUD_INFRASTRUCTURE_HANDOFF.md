# Portfolio 2026 — Cloud Infrastructure handoff

Status: **local implementation, cloud integration pending**. Take this document to the separate **Portfolio 2026 — Cloud Infrastructure** chat after reviewing the local homologation reports and **before provisioning Pages, Workers, D1, R2, DNS, domains, credentials or billing**. Public deployment remains unauthorized.

## Implemented architecture

- Existing local Streamlit Studio and SQLite remain the authoring system.
- `web/` is a shared, non-sensitive static frontend intended for Pages.
- `cloudflare/worker.js` proposes same-origin `/api/*` routing with HTTPS session cookies, per-resource authorization, revocation and hashed rate counters.
- D1 binding `ACCESS_DB` stores only subjects, token/session verifiers, expiration, revocation and rate counters. It must **not** contain the school database. D1 is proposed because shared revocation and atomic counters require persistent server-side state across Worker instances.
- Private R2 binding `PRIVATE_PORTFOLIOS` stores only reviewed publication releases. Public bucket access must remain disabled.

## Configuration and objects

The example `cloudflare/wrangler.toml.example` intentionally contains unresolved database/bucket identifiers. No account IDs, keys or secrets are included. Session/credential lifetime is encoded in access records; local defaults are 184 days and one hour respectively.

Use the same HTTPS origin for Pages and Worker `/api/*` routes. The Worker rejects cross-origin login and does not implement cross-origin credentials. Pages `_headers` supplies CSP and other response policies. `workers_dev` and preview URLs are disabled in the example; confirm route isolation before use.

R2 object layout:

```text
releases/OPAQUE_SUBJECT/OPAQUE_RELEASE/
  manifest.json
  CONTENT_HASH.webp
  portfolio.pdf
  complete.json
```

Do not upload raw photos, original school records, credential-delivery files, `coverage.json`, batch logs or SQLite files to the public Pages bundle. The completion inventory must match the reviewed release. A final upload procedure should restrict the private R2 allowlist and validate checksums before changing `active_release` in D1. Automated cloud import/upload is not implemented.

## Future deployment sequence

1. Obtain explicit authorization and confirm the canonical domain, account, plan and data-processing responsibilities.
2. Create an isolated synthetic staging environment. Configure private R2, D1 schema and same-origin Pages/Worker routing.
3. Validate Worker syntax/runtime and D1/R2 integration. Import only synthetic verifiers and releases; never expose the local auth database.
4. Test invalid/expired/revoked tokens, session expiry, rate limits, missing origin, direct photo/PDF requests, identifier manipulation and two-subject isolation. Verify Secure/HttpOnly/SameSite cookies and private cache behavior.
5. Measure browser performance, object counts/storage and D1 operations. Validate mobile devices and the final QR origin.
6. Only after human release approval and a separate publication decision, prepare the minimal reviewed real-data import. Keep rollback releases private and define withdrawal/retention procedures.

## Consumption model

For 26 students, 13 scenes each, up to 28 photo slots each and one PDF/manifest/completion inventory per student, an upper object estimate without cross-release deduplication is `26 × (13 + 28 + 3) = 1,144` objects per release generation. Actual local sizes/counts must come from the private run report; missing photos reduce the count. Multiple retained release generations increase storage.

A session needs login, manifest and lazy scene/photo requests, plus an optional PDF. Each private resource checks D1 authorization and retrieves its private R2 object plus inventory; this favors correctness over aggressive public caching. Model D1 reads and R2 Class B operations with that extra inventory lookup. No paid service has been activated. Do not promise zero cost without confirmed plan limits and measured storage.

Official references consulted for this intervention: [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/), [R2 pricing](https://developers.cloudflare.com/r2/pricing/), [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/), [R2 Worker API](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/), [D1 prepared statements](https://developers.cloudflare.com/d1/worker-api/prepared-statements/). Verify account-specific limits again during provisioning. A locally measured usage appendix is provided in the private feedback; no forecast is represented as a benchmark.

Verified on 2026-12-09: Workers Free lists 100,000 requests/day and 10 ms CPU/invocation; its static-asset requests are free/unlimited in the referenced model. [Official Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/). D1 Free lists 5 million rows read/day, 100,000 rows written/day and 5 GB total storage. [Official D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/). R2 Standard includes 10 GB-month, 1 million Class A operations/month and 10 million Class B operations/month; Infrequent Access does not receive that free tier. [Official R2 pricing](https://developers.cloudflare.com/r2/pricing/). These published allowances do not confirm this account's eligibility, billing configuration or available quota across other applications.

## Information required back from infrastructure

Return the approved HTTPS origin, Pages/Worker routing strategy, D1 and R2 binding names, staging test evidence, effective plan quotas, maximum storage budget, retention/deletion decision, rollback procedure and explicit publication authorization. Return **no secret values** in the development prompt.

Unresolved risks: cloud adapter untested in its runtime; real visual/pedagogical acceptance pending; private output size and mobile decoding; raster PDF accessibility; full depth layering and advanced seams; cleanup and retention automation; operational restore and withdrawal drills.


## DEV-2026-008 measured handoff - 2026-12-09T22:14:03-03:00

26 private human-review candidates, each 13 modules/PDF pages, 492 approved photo hotspots, 908 publication-allowlist objects, 304162796 bytes total. PDF bytes: 75827737; non-PDF: 228335059. A conservative scenario of ten complete non-PDF downloads plus one PDF download per family represents 2359178327 bytes across the class before static/protocol overhead. This is a sizing model, not observed traffic, a price quote or account-quota verification.

26 existing credential subjects remain valid; no credentials were reissued. All new releases are active only on loopback for local review. Formal evidence approval is explicit, while human portfolio acceptance/publication readiness remains false. 155 unclassified source images and documentary gaps stay local; do not upload their review plans or the school database. Use only a specifically human-approved release and its completion allowlist. Local PNG/JPEG derivatives feed existing rasterization; published resource contracts remain hashed WebP/PDF/JSON with explicit MIME, same-origin Worker authorization and private R2. No Cloudflare resource, external message, billing change or deployment was performed.


## V5.2 gate and handoff

No deployment or student upload occurred. Keep R2 private, bind ACCESS_DB and PRIVATE_PORTFOLIOS, serve public reviewed fonts/art from Pages under a self-only CSP, enforce same-origin HTTPS Worker routes, private no-store responses, Secure/HttpOnly/SameSite cookies and per-resource release inventories. The local six-digit implementation must NOT be enabled on the public Worker without shared/global budgets, verified provider bot challenges, privacy-safe aggregate abuse monitoring, protected pepper/session secrets, tested expiry/revocation and cross-student isolation. Existing high-entropy Worker login is retained. A browser proof-of-work challenge is not a production bot defense.

Coordinate hostname/TLS/Pages-to-Worker routing, secret rotation, D1 migrations/backup, private R2 denial, cache bypass and synthetic runtime tests with the infrastructure owner. Confirm current provider quotas and billing before provisioning; no free-tier entitlement or cost is asserted. Local payload measurements in the private V5.2 execution report inform storage/egress planning; downloads can dominate egress. Domain/edge configuration, physical mobile testing and all public deployment remain pending explicit homologation.
