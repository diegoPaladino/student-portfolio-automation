# DIPE V5 architecture

DIPE extends the existing Python/Streamlit/SQLite application. Studio edits local school records; Experience serves one authorized, private publication at a time. No cloud deployment has been performed.

```mermaid
flowchart LR
  A[Local school SQLite and originals] --> B[Portfolio Studio]
  B --> C[Shared templates and canonical layout]
  C --> D[Adaptive composition]
  D --> E[Versioned private releases]
  E --> F[Module scenes and individual PDF]
  E --> G[Local Experience server]
  H[Hashed tokens and sessions] --> G
  G --> I[Shared browser frontend]
```

## Responsibilities

| Component | Responsibility |
|---|---|
| `src/core.py`, `src/pedagogy.py` | Existing transactions, evidence approval, original/global/individual text precedence |
| `src/template_editor/` | Explicit saves, immutable template revisions, manual validation by saved revision |
| `src/rendering/smart_layout.py` | One layout draft generator, preserving existing regions and manually protected boxes |
| `src/rendering/preview.py` | Canonical font measurement and transparent region rendering |
| `src/portfolio_composition.py` | Independent evidence resolution, adaptive omission, scene/PDF rendering, integrity checks, resumable batch |
| `src/portfolio_studio.py` | Whole-portfolio preview and explicit private exports |
| `src/experience_auth.py` | Separate access SQLite, random credentials, hashed verifiers, expiration, revocation and rate counters |
| `src/experience_server.py` | Loopback HTTP, same-origin login, authorization on every private resource |
| `web/` | Shared portal, long scroll, index, lightbox, reading mode, motion controls |
| `cloudflare/` | Proposed D1/private R2 Worker adapter; cloud runtime validation pending |

## Shared presentation and publication

The frontend is shared across all students. No student manifest, photo, PDF or access verifier belongs in `web/`. A private release contains a manifest, re-encoded WebP scenes and photos, PDF, coverage and an integrity marker. Filenames for images are content hashes. Publication subjects and releases use random UUIDs; these identifiers do not replace authorization.

One 1080-pixel scene per module feeds both the browser and the ordinary multipage raster PDF. This keeps saved composition geometry consistent. Accessible text and photo buttons accompany the scene. Reading mode provides reflowable text. The PDF is raster, without selectable text; scene text may be small on phones, so visual acceptance and the reading alternative matter.

## Adaptive composition

Each photographic requirement is resolved independently. Only approved, readable originals are included. Missing or unapproved slots disappear with their linked captions. With one surviving photo, a controlled recentering is attempted only when it does not collide with retained content. Decorative vectors are never inserted into the evidence database or counted as photos.

Individual fields with personalization markers, individual calls and synthesis prose are omitted when evidence is incomplete unless an explicit individual teacher edit exists. Free captions are omitted for incomplete modules because their provenance cannot reliably identify the surviving photo. This is a conservative rule, not a semantic classifier. Teacher review must still identify unsupported claims in free text and collective source material.

## Persistence and recovery

The school database schema is unchanged by the Experience subsystem. Access data uses `private_output/access.sqlite3`; the student-to-publication mapping stays in the private school data directory. Releases are immutable directories; `complete.json` is written last. A failed release stays inactive and is preserved. Batch runs checkpoint each student and verify hashes before reusing successful items. Input fingerprints include template geometry, evidence state, framing, text edits, identity and source hash; changed inputs require recomposition.

Only a local operator can activate a release or issue credentials. Activation makes a release available to the loopback server, not the internet. Human approval and publication readiness remain false in generated coverage reports. Public deployment is an independent, unauthorized stage.

## Limits

Scene rasterization combines artwork and educational content; it does not provide fully independent animated depth planes. Boundary gradients are a basic continuity treatment, not semantic edge-aware blending. Browser image decoding, lightbox quality, long text, background detail and physical mobile devices require visual review. Concurrent export processes writing the same publication map are unsupported; use one Studio/export process at a time.

The Portuguese [architecture history](ARQUITETURA.md) remains intact. [Security](SECURITY.md), [validation](VALIDATION.md) and the [acceptance matrix](ACCEPTANCE_MATRIX.md) distinguish implemented code from validated behavior.

## External evidence reconciliation — DEV-2026-008

The existing Studio now offers a read-only external inventory, measured optimization pilot, resumable private derivatives and consolidated explicit approval. An additive `evidence_sources` school-DB table records content provenance; this is separate from the Experience access store. Photos, associations, provenance and business audit share a transaction. Exact normalized identities can be proposed; approximate names need explicit confirmation. Unknown names and conflicting fields remain exceptions. Existing approvals and removed/rejected decisions are preserved.

Disk reserve checks precede media processing and export writes. Inventory disconnects preserve partial progress; import recovery reconciles the private progress file with committed database provenance. Generate alternative layouts only for explicitly selected export modules, in memory, retaining the saved templates. Use a single importing/exporting operator; do not run concurrent operations against the same private plan. See [ERE/AMO architecture and operator workflow](EVIDENCE_RECONCILIATION.md) and [observed validation](VALIDACAO.md#dev-2026-008).


## V5.2 additive presentation pipeline

New immutable releases add original artwork and transparent content assets beside the canonical scene. The browser composites these independently of environmental ornaments and controls. Raster pages retain the same visual text/photographs and static premium objects; ReportLab adds embedded Unicode fonts and a searchable invisible text layer. The PDF is not tagged for accessibility. Existing releases remain compatible through the canonical scene fallback. Engine/font/art fingerprints invalidate resumed exports after relevant rendering changes. Same-content assets can share hard links after hash verification.

See [V5.2 mechanisms and current limits](V5_2_ENGINEERING.md); earlier statements describing only two decorative vectors and an unsearchable raster PDF remain historical and are superseded for newly generated V5.2 releases.


## V5.3 artistic layer addendum

[DACE, ADC, IALE and the closing celebration](V5_3_ENGINEERING.md) extend the shared browser matrix and existing template revisions. The authorized manifest overlays current decorative settings; release/PDF/evidence bytes remain immutable. Classification, maturity and limitations are documented separately from [observed DEV-2026-010 validation](VALIDACAO.md#dev-2026-010).
