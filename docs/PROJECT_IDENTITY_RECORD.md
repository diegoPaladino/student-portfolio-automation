# Project Identity Record — DEV-2026-007

- Product: Dynamic Interactive Portfolio Engine / Portfolio 2026.
- Confirmed root: current workspace, verified through Git and the presence of `app.py`, `src/`, `tests/`, artwork and the operational SQLite database. Personal absolute paths are deliberately omitted from this public record.
- The alternate historical root was absent during the audit; no directories or databases were merged.
- Branch: `main`; initial HEAD: `8284f5d685e9d259372d739917051a4a970b8e85`.
- Origin: the expected project GitHub remote was configured. Remote connectivity and final synchronization require separately recorded evidence; a cached tracking reference is not proof of the server state.
- Git author name/email were already configured; their personal values are not repeated here. Existing authorship is preserved.
- Initial tree: six modified tracked files — editor CSS, JavaScript and UI, plus core, observability and UI tests. Their bytes were copied to a private recovery backup before changes.
- The local bridge package 006B.2g payload hashes matched all six existing modified files. Its expected-base hashes did not match the current files. It was already applied and was not reapplied.
- Operational state at audit: 26 students; 28 photographic requirements; 3 evidence associations; 4 imported photos; 5 persisted templates; 13 source modules. These are counts, not a claim of completed portfolios.
- Python 3.11.3; Streamlit 1.53.0; Pillow 12.1.0; pandas 2.2.3; openpyxl 3.1.5; Playwright 1.50.0. Installed pytest 7.3.1 is below the declared development requirement. No global package upgrade was performed.
- SQLite was backed up consistently with its backup API and checked with `PRAGMA integrity_check`. Original images and source documents were preserved. Backup and diagnostic artifacts remain private.
- Public tracked-file audit found no current full student-name matches, forbidden data extensions or historical file paths with the audited sensitive extensions. This targeted audit is not an exhaustive secret scanner certification.

Read the final [validation record](VALIDACAO.md#dev-2026-007) for the actual Git, preservation and test results.


Remote identity verification: a direct authorized `git ls-remote origin refs/heads/main` returned the same initial HEAD as the local base. The first sandboxed network attempt failed; the permitted network execution succeeded. Final push/synchronization evidence is recorded after the actual operation, not inferred from this initial check.
