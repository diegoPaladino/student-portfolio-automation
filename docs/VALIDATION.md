# DIPE V5 validation

The append-only Portuguese [validation ledger](VALIDACAO.md#dev-2026-007) is the historical source of observed commands, timestamps, Git base, failures and final outcomes. [The acceptance matrix](ACCEPTANCE_MATRIX.md) tracks all 51 approved requirements.

New synthetic tests in `tests/test_experience.py` initially passed: **11 passed**, including independent evidence rendering, absent/pending/missing-file states, three photos, PDF integrity, resumable batch, credential lifecycle, HTTP isolation and Chromium mobile/desktop smoke. A new Streamlit browser scenario checks Smart Layout generation, save and module switching.

The first whole-suite invocation observed **59 passed, 1 failed, 1 skipped**. The failure was a three-second AppTest timeout while generating the first Excel report. The report test now uses a 30-second default and still checks that report generation occurs only through the explicit button. No assertion was removed. A later collection attempt observed **3 errors** because private recovery copies were under the workspace. `pytest.ini` and the persistent validator now restrict discovery to `tests/`; recovery files were retained.

Final full-suite results and real batch verification are recorded after execution in the ledger; earlier runs are not retroactively replaced. Development verification uses the modified working tree, not a claim that the initial commit passed those tests.

## Validated checkpoint before the final photo-layout correction — 2026-12-09

- Persistent full suite: **74 passed, 0 failed, 1 skipped, 0 errors**, exit 0, 298.71 seconds; completed at **2026-12-09T18:04:54.813693-03:00**. Base `8284f5d685e9d259372d739917051a4a970b8e85`, modified working tree. The skipped launcher case needed a port already occupied by another local process; that process was preserved.
- Following the human-readable editor-label adjustment, the affected Studio workflow and Experience Chromium scenarios were rerun: **2 passed**, 38.42 seconds. These checks preceded the additional photo-layout coverage correction recorded in the final ledger.
- Latest real-data batch: **26/26 private releases**, **13 modules and 13 PDF pages each**. All inventories/hashes passed; all PDFs opened in a strict PDF reader. All 26 source fingerprints matched the current composition inputs. This verifies generated files, not pedagogical completeness or human acceptance.
- Derived typography: **36 region expansions and 2 bounded font fits** across the class, with **zero remaining rendered composition warnings** in that verified batch. Separate layout notices included unplaced photo regions; that readiness defect prompted the subsequent column-reservation correction. Preserved manual templates still require review of their unresolved text and caption proximity.
- Preservation: the complete school database was logically identical to its consistent initial backup; all **34 pre-existing template JSON files** were byte-identical. No school schema migration was introduced.
- Access: **26 active credential verifiers** matched the private delivery file. A local operational HTTP check verified the public portal, one authorized 13-module manifest, private PDF and logout without printing student content.
- Cloud adapter: the actual Worker module passed synthetic protocol tests with local D1/R2 emulation. Browser request/response header filtering is replaced by a Worker-shaped test boundary. This does not claim validation inside Cloudflare's runtime.
- Static checks: historical document prefixes preserved after BOM/newline normalization; unique anchors, 51 requirements and 29 relative links checked. Candidate sources and 106 historical blobs had zero matches for the audited full student names and credential patterns.

The environment still inherits unrelated package conflicts through system-site-packages, and installed pytest 7.3.1 is below the declared requirement. Tests passed in that observed environment; a clean-environment reproduction remains pending. No global dependencies were modified.

## Separate acceptance layers

| Layer | Evidence required | Current limitation |
|---|---|---|
| Computational | Unit/integration tests, hashes, schema/count preservation | Does not establish visual quality |
| Automated functionality | HTTP and Playwright interactions | Chromium emulation is not a physical phone |
| Visual | Scene, cover, typography, art and seam inspection | Real portfolio visual acceptance pending |
| Operational | Each student's authorized content and output review | File generation does not imply pedagogical completeness |
| Human homologation | Explicit acceptance tied to exact release | Not performed by automated tests |
| Public deployment | Separate authorization, configured infrastructure and cloud security tests | Not performed or authorized |

PDF output is raster; file signatures and integrity checks do not certify typography, pagination quality or accessibility. Cloudflare Worker code requires runtime validation in an approved synthetic environment. Firefox, WebKit and physical devices are not claimed as validated.


## Final photo-layout correction and verification

The final persistent suite completed at 2026-12-09T18:28:21.295121-03:00: **79 passed, 1 skipped, zero failures/errors**, exit 0, 291.86 seconds. This includes the expanded Studio navigation/export check and five new layout cases. The prior label assertion was updated to the readable pedagogical label while adding an explicit assertion that its underlying field binding remains correct; persistence assertions were retained.

The final class batch has 26 verified private releases, 13 modules and 13 strict-reader PDF pages per student, all current input fingerprints matching, and zero rendered overflow/overlap warnings. The derived templates now cover all 28 distinct photographic requirement IDs. Only preserved manual-layout notices for modules 1 and 5 remain; these require caption/text-layout review and are separate from successful file generation. Human approval/publication readiness remain false.

Typography adjustments in this final run: {'expanded': 36, 'font_fitted': 2}. Generated output size: 122771095 bytes across the class. No evidence or template originals were overwritten.

## Evidence reconciliation increment — DEV-2026-008

The preceding results describe DEV-2026-007 and remain historical. The new full persistent suite completed at 2026-12-09T21:28:25.905344-03:00: **93 passed, zero failed/skipped/errors**, exit 0, 287.62 seconds, on modified base `c1e90e0458d02a6471966ffced97e7c7e72f2ebf`. The port-sensitive launcher case executed successfully. Final focused reconciliation checks after small reporting/UI/CLI changes: **11 passed**, 12.86 seconds. Original captures and persistent summaries remain private; no suite result represents human homologation.

Coverage adds conservative identity matching and explicit identity confirmation, unknown-file exclusion, EXIF correction/metadata stripping/no upscaling, hash-change detection, storage guards, repeated import/state preservation, explicit UI batch approval, audit rollback, post-commit interruption recovery, resumable inventory after a simulated volume change and nonzero CLI failure status. Existing Chromium mobile/lightbox/reduced-motion/authentication/isolation checks remain in the full suite. Physical removable-device failure, real disk exhaustion and human review remain separate.

Real-source inventory and optimization pilot completed; formal evidence approval was explicitly authorized by the user in two replies, including the two identity exceptions. Final import, private portfolio counts/sizes and preservation results are recorded chronologically in [DEV-2026-008](VALIDACAO.md#dev-2026-008) and the private current feedback. No push or deployment is part of this increment.


### Contrast refinement checkpoint - 2026-12-09T22:09:13-03:00

Static real-layout inspection found book/leaf interference despite zero geometric warnings. Explicitly regenerated alternatives now score dark pixels under body/caption text and add a light backing where necessary, without editing stored templates. The first header-wide trial was rejected because it omitted an introduction; the final policy is limited to body/captions. Final directed Experience/renderer suite after this change: 21 passed, 35.24 s. Full persistent 93-test results above remain a separate earlier run. Human art/visual acceptance is still pending.


### Final local production - 2026-12-09T22:14:03-03:00

26 verified private releases, 13 modules/PDF pages each, 492 formally approved photo hotspots, zero geometric warnings; final refined modules 1/5 use luminance-aware placement/backing after static review caught artwork interference. 908 publication objects, 304162796 bytes. 34 original template files and original business rows preserved. Human portfolio acceptance remains false, 155 unclassified photos remain excluded and required-evidence gaps remain administrative. The local Windows missing-WebP-MIME issue was detected through operational HTTP and corrected with deterministic MIME types; final targeted results and actual Git checkpoint are recorded in [DEV-2026-008](VALIDACAO.md#dev-2026-008). No cloud publication/push.
