# Proposal: adopt TKCP in AIAD

Status: **proposal only**. Central Playbook and Protocol Registry files were inspected read-only. No external project or central methodology file was edited. The inspected central registry identifies its Playbook as authoritative; more than one central Playbook copy exists, so its canonical physical target must be confirmed before incorporation.

## Proposed rule

At the end of a significant implementation cycle, identify mechanisms that solve a recurring engineering problem. Record them only when their actual files, behavior and evidence can be named. Prefer established terminology; introduce a project acronym only when it improves navigation.

For each mechanism, document: full name, acronym, problem, context, foundations, architecture, implementation/files, inputs, outputs, constraints, validation strategy and observed results, limits, maturity, reuse and research questions. Link the development request, Git base and subsequent consolidation commit without inserting a self-referential hash.

Use these nature classifications: Established Technique, Engineering Adaptation, Composite Mechanism, Experimental Approach and Original Contribution. The last requires a relevant literature review, explicit differentiating claims and reproducible evidence; a coined name is insufficient. Classify implementation maturity separately: proposed, prototype, synthetically tested, locally operational, human accepted and deployed.

## Proposed cycle

1. Identify candidate mechanisms while implementing, without interrupting ordinary development for a separate naming exercise.
2. Document the smallest useful record beside the project's code and validation ledger.
3. Verify claims through tests, source inspection and, where necessary, literature research.
4. Record untested conditions and operational limits. Separate screenshots, automation, physical-device review and human approval.
5. Publish only reviewed non-sensitive code and evidence. Use synthetic screenshots for a professional GitHub portfolio; preserve legitimate authorship.
6. Extract reusable patterns for later projects only after assessing compatibility and actual results.
7. Prepare technical articles from the verified records, keeping research hypotheses separate from demonstrated contributions.

Proposed registry addition: **TKCP — Technical Knowledge Codification Protocol**, status documented/proposed centrally; locally instantiated in DIPE V5. Evidence: [TECHNICAL_MECHANISMS.md](TECHNICAL_MECHANISMS.md), [RESEARCH_NOTES.md](RESEARCH_NOTES.md), [VALIDATION.md](VALIDATION.md).

Next action: confirm the authoritative central file and obtain specific authorization before changing it. This proposal does not imply that central incorporation has occurred.

## DEV-2026-008 proposed directory-command rule

Every proposed directory structure must include safe, idempotent PowerShell commands, the expected workspace root and an explicit statement of whether execution is needed now or is a future operator step. Check existing paths without deleting or moving data. A proposal alone never authorizes changes to another project or the central Playbook.

For example, the following creates only the project's two feedback directories. **Do not run it again for this intervention: these directories already exist.** For a future first initialization, run it only after confirming the current directory is the intended project root:

```powershell
@('FEEDBACK_ATUAL', 'FEEDBACK_EVIDENCIAS') | ForEach-Object {
    $feedbackTarget = Join-Path (Get-Location) $_
    if (-not (Test-Path -LiteralPath $feedbackTarget)) {
        New-Item -ItemType Directory -Path $feedbackTarget | Out-Null
    } elseif (-not (Test-Path -LiteralPath $feedbackTarget -PathType Container)) {
        throw 'An existing file occupies a required directory path; preserve it and resolve explicitly.'
    }
}
```

Actual evidence and reports remain private. The central Playbook has only been consulted; this is a proposed permanent rule, not an external modification.


## DEV-2026-009 adoption

The new explicit operator authorization supersedes the earlier proposal-only status. The authoritative portable central Playbook was identified through its adjacent Registry, toolkit readme and matching SHA-256 manifest. TKCP was appended to that Playbook and Registry after verified private backups; only their affected manifest entries were updated. Original prefixes remain intact. The older parent Playbook and other copies were preserved. This is documented central adoption, not a universal implementation or scientific novelty claim. Local records are [V5.2 engineering](V5_2_ENGINEERING.md), [existing mechanisms](TECHNICAL_MECHANISMS.md) and [ERE/AMO](EVIDENCE_RECONCILIATION.md). Actual verification and dates are recorded in [DEV-2026-009](VALIDACAO.md#dev-2026-009).
