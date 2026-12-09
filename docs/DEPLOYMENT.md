# Running and preparing DIPE V5

No public deployment is authorized by this delivery. Use synthetic data for screenshots and infrastructure tests.

## Local Studio

Use the existing Windows launcher, `INICIAR_PORTFOLIOS.bat`, or the existing environment:

```powershell
.\.venv\Scripts\python.exe -m src.launcher
```

The new **Compor e exportar** page generates a complete private preview and PDF for the selected student, or a private class batch. Existing templates and their versions are preserved. Generated layout drafts do not count as teacher-validated templates.

Smart Layout adds missing regions while preserving existing manual coordinates. For a partial manual template that cannot fit its text, select the explicit **Gerar uma alternativa de diagramação do zero** option before generating. This replaces the in-memory draft only; inspect it before saving a new revision. The original saved revision remains available. The current module 5 requires that manual layout review; module 1 requires checking caption proximity after adding missing photographic regions.

## Private batch and credentials

```powershell
.\.venv\Scripts\python.exe -m src.portfolio_cli export --activate-local
.\.venv\Scripts\python.exe -m src.portfolio_cli issue --days 184
.\.venv\Scripts\python.exe -m src.portfolio_cli qr
.\.venv\Scripts\python.exe -m src.experience_server
```

Open `http://127.0.0.1:8787/`. Obtain the appropriate key from the private `credential-delivery-*.json` files in `private_output/`. The local student correspondence remains private. Do not paste credentials into shared feedback or GitHub.

`--activate-local` changes only the local access store. Omit it to generate an inactive review release. The Studio page also offers explicit activation of its last generated release. `issue` creates keys only for active subjects without a currently valid credential; use `issue --renew` to invalidate and replace existing credentials. Keep delivery files protected; verifiers cannot recover a lost key.

Every fresh export creates a new release. To resume a run after interruption, take its identifier from `private_output/runs/`:

```powershell
.\.venv\Scripts\python.exe -m src.portfolio_cli export --resume RUN_ID --activate-local
.\.venv\Scripts\python.exe -m src.portfolio_cli revoke --subject SUBJECT
```

`PORTFOLIO_PRIVATE_OUTPUT` changes the private publication root. `PORTFOLIO_DATA_DIR` and `PORTFOLIO_CONTENT_FILE` retain their existing meanings. Keep the school app and export process on one operator session. Do not run simultaneous batch writers. A school backup must also include the private access store and publication map if restoring active access.

The development QR contains only the loopback portal URL. It is not a working family-access URL from another device. Generate a final shared QR only after an approved HTTPS portal origin exists; the CLI rejects query strings, fragments and non-root paths.

## Homologation

1. Check each private run report: successful files, module count, missing artwork, evidence coverage and text/overlap warnings.
2. Review all 13 modules for each student in Studio and Experience. Verify the full cover name, photo identity/framing, captions, text provenance, readability and omitted evidence.
3. Review the PDF separately, including long modules and names. Generated PDFs are raster pages; verify quality at the intended print size.
4. Test real Android/iOS devices and required browsers, keyboard, lightbox, reading mode and reduced motion.
5. Record explicit human acceptance against exact release hashes. Current generated reports do not claim this acceptance.
6. Take [CLOUD_INFRASTRUCTURE_HANDOFF.md](CLOUD_INFRASTRUCTURE_HANDOFF.md) to the separate infrastructure chat before provisioning anything. Cloud testing and public deployment require separate authorization.

## Validation

```powershell
.\.venv\Scripts\python.exe -m src.diagnostics
.\.venv\Scripts\python.exe -m src.validate
```

Test discovery is restricted to `tests/` so private backup copies are never imported as tests. Browser tests use synthetic data. Playwright/Chromium remain development tools; do not confuse browser emulation with physical-device acceptance.
