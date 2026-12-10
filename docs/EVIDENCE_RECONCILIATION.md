# External evidence reconciliation and private production

The existing SQLite/Streamlit Studio remains authoritative. The external drive is a read-only source. Folder and filename conventions establish provenance; they do not establish formal pedagogical approval or human portfolio acceptance.

## DEV-2026-011 — primary synchronization flow

Select the class folder → **Examinar alterações** → **Comparar com as evidências atuais** → validate associations → **Sincronizar evidências** → separate formal approval → **Atualizar portfólios para homologação local**.

Explicit, consistent identity confirmations are reused for the same source folder. Conflicting confirmations or duplicate folder ownership return to identity review. Comparison records the current evidence, decision history and pending-removal state. Synchronization checks that snapshot again under a database write lock; concurrent operator changes invalidate the review.

An approved photograph without source provenance, whose association decisions predate the first provenance import, is offered as `replace_legacy`. It is replaced only after explicit validation, and the new source becomes **Recebida**. Rejections, later manual decisions, removed associations, ambiguous classifications and integrity failures remain exceptions. Removed fields require a separate explicit authorization; the ordinary bulk button cannot restore them. A matching source retains its existing approval state.

Each replacement preserves the old photograph and records old/new photo identifiers and states in private `evidence_revisions`, with its audit event in the same transaction. Originals are never deleted or changed. Local optimized derivatives remain available without the removable drive. Repeated comparison/synchronization does not silently duplicate or reapprove them.

The shared cover renderer centers the full name over 90% of the entire page, uses bold Fredoka from 56 canonical pixels with measured reduction, and allows at most two lines. The source template revision remains intact. Preview, composed Experience and raster PDF use the same derived geometry. Export fingerprints include this renderer and verify local photo digests; manifests identify each photo requirement and derivative digest. Immutable older releases remain private history; updating the active release invalidates their use in the current authenticated composition without rotating credentials.

This hotfix's all-class audit, transactional backups, correction proof and exact release inventories remain in private evidence. Shared validation records contain only aggregate counts and synthetic test findings. Cloud preparation is a local allowlist artifact; human homologation, cloud authentication tests and deployment authorization remain separate gates.

## Operator workflow (Português)

1. Inicie o Studio com `INICIAR_PORTFOLIOS.bat`. Abra **Reconciliar fotografias** e informe a pasta externa. O exame lê nomes, tamanhos e hashes; não copia os originais.
2. Confira a tabela consolidada. Correspondências exatas após normalização são propostas; sugestões aproximadas exigem confirmação individual. Pastas técnicas são excluídas. Corrija as identidades excepcionais pelo seletor, somente após conferir a criança.
3. Execute **Medir piloto e estimar armazenamento**. Confira as amostras privadas. Parâmetros iniciais: JPEG, lado maior 1800 px, qualidade 85, reserva livre 2 GiB. Resolução e qualidade são ajustáveis. Não há ampliação de imagens pequenas.
4. Execute **Importar derivados como Recebida**. O lote conserva progresso; abra o mesmo identificador para retomar. Uma falha de leitura individual não bloqueia as outras crianças; falta de espaço interrompe com segurança.
5. Confira a revisão consolidada e, se necessário, as fotografias por criança. Somente marque a confirmação de aprovação formal depois de revisar. O botão em lote aprova apenas os itens selecionados ainda em **Recebida** e com proveniência íntegra. Estados anteriores de aprovação, rejeição e revisão são preservados.
6. Fotos `IMG_*`, `NAO_CLASSIFICADA_*`, códigos fora do catálogo, duplicidades de campo e conflitos ficam na fila de exceções. A classificação manual existente continua disponível. Não transforme uma sugestão de nome em confirmação de identidade.
7. Em **Compor e exportar**, gere a prévia integral e o PDF. Para um módulo com vínculos duplicados ou hierarquia incorreta, selecione uma nova diagramação somente para essa exportação. Isso não sobrescreve o template salvo. Revise textos, legendas, enquadramentos e arte antes da homologação.
8. Gere o lote privado da turma. Falta de foto não deve impedir os demais módulos. O painel informa ausências; a experiência dos responsáveis omite marcadores técnicos. Arquivo gerado, completude documental, prontidão visual e homologação são estados diferentes.

Fotografias, planos, relatórios individualizados, PDFs e credenciais permanecem privados. Não envie pastas locais de dados ao GitHub, Pages ou outro destino público.

## ERE — Evidence Reconciliation Engine

- **Problem:** connect externally classified media to the existing student and variable-cardinality requirement catalog without guessing identity or erasing review decisions.
- **Principle:** Unicode normalization and exact normalized full-name comparison; conservative full filename parsing; approximate name similarity is a suggestion only. `CAPA_F01` resolves to `00-1`; `P11_F06` is accepted when that requirement exists. No fixed two-photo assumption.
- **Architecture:** `src/evidence_reconciliation.py` builds a private JSON plan. `src/reconciliation_studio.py` offers consolidated review and explicit identity corrections. An additive `evidence_sources` table records source SHA-256, derivative SHA-256, student, requirement and transformation parameters. Existing school tables and templates retain their meaning.
- **Nature/foundations:** engineering adaptation of Unicode normalization, deterministic parsing, content addressing, transaction/outbox and resumable batch patterns. The project name is not a scientific originality claim.
- **Idempotence:** unique source/student/requirement provenance plus existing evidence constraints. Repeated plans reuse imported associations without resetting their state. Removed associations remain exceptions rather than being silently recreated. Conflicting occupied fields are never replaced.
- **Transactions:** photo registration, association, provenance and audit events share one business transaction; existing outbox export occurs only after commit. A crash after commit but before JSON progress persistence is recovered through database provenance. Temporary derivative files are atomically published; orphaned complete derivatives may be reused, never destructively cleaned.
- **Boundaries:** originals, junctions and symbolic links are not followed for ingestion. Unsupported/unknown names stay in review. Private plan files include personal paths and belong outside version control. Single local writer/operator is the supported operational model.
- **Maturity/evidence:** synthetic tests cover name ambiguity, six-photo synthesis, unknown files, state preservation, repeated import, explicit batch approval, transaction rollback and interruption recovery. Actual pilot/batch outcomes are recorded separately in [DEV-2026-008](VALIDACAO.md#dev-2026-008).
- **Limits/research:** approximate suggestions are not identity recognition; there is no facial inference or automatic classification of unknown photos. Future work may evaluate operator review accuracy and safer exception-resolution workflows using consented datasets.

## AMO — Adaptive Media Optimization

- **Problem:** ingest several GB from removable media without copying all original files to a constrained local disk.
- **Principle/architecture:** sequential source hashing and Pillow decoding, EXIF orientation, aspect-preserving Lanczos thumbnail, fresh pixel-only RGB JPEG encoding. Source hashes detect changes; derived hashes address the existing photo store. Handles and image buffers close per photograph. No generative image manipulation.
- **Nature/foundations:** established resampling, compression, metadata stripping and storage-budget techniques composed for the existing renderers. JPEG is already accepted by the PDF/preview pipeline.
- **Budget:** sample actual derivative byte counts; forecast with the larger of maximum sampled size and 150% of sample mean, multiplied by candidate count. Check forecast plus 64 MiB against the configured reserve, then recheck before each image and write. The estimate is conservative for observed samples, not a mathematical upper bound; runtime checks remain essential. PDF/release export has a separate storage guard.
- **Validation:** synthetic EXIF orientation/metadata/no-upscale tests, source-hash change detection, corruption handling and mocked storage pressure. Private pilot samples support visual inspection; automated dimensions and metadata checks do not establish human visual acceptance.
- **Limits/research:** JPEG may be larger than a tiny original; no universal reduction ratio is promised. Quality 85/1800 px is an initial operational choice. Physical unplugging, actual full-disk conditions and device-specific visual acceptance require separate validation. Evaluate quality/size tradeoffs before changing defaults.

## Recovery and local CLI

Use the project virtual environment. These commands write private local artifacts and do not approve evidence or deploy anything:

```powershell
.\.venv\Scripts\python.exe -m src.evidence_reconciliation scan --source E:/
.\.venv\Scripts\python.exe -m src.evidence_reconciliation pilot --run RUN_ID
.\.venv\Scripts\python.exe -m src.evidence_reconciliation import --run RUN_ID
.\.venv\Scripts\python.exe -m src.evidence_reconciliation summary --run RUN_ID
.\.venv\Scripts\python.exe -m src.portfolio_cli export --regenerate-project 1 --regenerate-project 5
```

Replace `RUN_ID` with the emitted private plan ID. Reuse it to resume; do not delete database records to retry. Resolve existing-field and removed-association exceptions explicitly through review. The export flags generate alternative layouts in memory and retain the original saved templates. Inspect the resulting coverage report before human homologation. Never distribute a loopback development URL as a family publication URL.

## Architectural contracts retained

### Readability in regenerated drafts

An explicitly regenerated export/editor alternative also scores dark background pixels under body text and captions. Where a sufficiently light location cannot be found, an explicit cream text panel protects readability. Existing manually placed regions remain untouched. This is a luminance heuristic, not semantic object recognition or universal contrast certification. DEV-2026-008 static review found book/leaf interference missed by geometric warnings; the two affected derived modules were corrected and rechecked separately from human acceptance.

Experience still receives one server-authorized release per opaque subject. Only formally approved evidence is rendered. Missing cover photographs use the existing neutral decorative artwork, with no invented child appearance. The shared frontend, authenticated lightbox/PDF routes, revocation and reduced-motion behavior remain in place. Cloud resources and real-data publication are not created by this workflow; use the [infrastructure handoff](CLOUD_INFRASTRUCTURE_HANDOFF.md).


### Export encoding and recovery evidence

DEV-2026-008 profiled one private module: WebP encoding accounted for 4.753 of 8.159 seconds. A two-sample relative comparison at quality parameter 88 supported changing export method 4 to method 2 (0.267/0.442 s versus 0.969/1.158 s, with approximately 3%/1% more bytes in those samples). These decoded, previously compressed references do not certify original-image fidelity or mobile performance. Ingestion remains JPEG quality 85. Existing completed releases retain valid earlier encoding; resumed items use the new recorded preset, with inventories verifying both. Human visual acceptance remains separate. Final directed export/Experience regression: 20 passed in 59.67 s.
