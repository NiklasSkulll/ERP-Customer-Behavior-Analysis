<div align="center">

# HANDOVER.md

**Convention for every agent working with this `HANDOVER.md`:** Follow the [Session Initialization](AGENTS.md#session-initialization) and [Session Closure](AGENTS.md#session-closure) instructions. Create new entries using the [Handover Entry Template](AGENTS.md#handover-entry-template).

</div>

## Archiving Policy

- Keep entries in reverse chronological order (newest first).
- Never delete, rewrite or summarize historical entries.
- After adding a new handover entry, count only session headings matching the pattern `^## \d{4}-\d{2}-\d{2} - `.
- If this file contains **30 or more** entries, move the oldest entries to [HANDOVER_ARCHIVE.md](HANDOVER_ARCHIVE.md), retaining **only the 10 most recent** entries in this file.
- Prepend the archived entries to the existing archive in their original order, below its introductory header.
- Preserve all archived entries verbatim and verify that no entries are lost or duplicated.
- Perform archival maintenance only when the threshold is reached or explicitly requested by the user.
- Do not read the entire handover or archive into context for archival maintenance. Use deterministic file operations instead.

---

## 2026-12-08 - GPT-6: Align notebook and report links with repository-root convention

### Session Summary
- Corrected generated notebook/report destinations to the user's repository-root-based Markdown convention. Existing document links were already compliant.
- Updated shared template guidance and ensured HTML images and archived reports resolve their assets consistently. Phase 1's scientific decisions and review confirmation remain unchanged.

### Changes & Findings
- Notebook report links now use `outputs/exports/phase1/current/phase1_report.md`; report table/image targets include their complete repository-relative directory. Removed notebook-relative and report-relative destinations.
- Documentation conversion now maps root-based image paths to the correct asset location from a generated HTML page, preserving encoded names, queries/fragments and external URLs.
- The output snapshot command verifies its copied source, rebases report targets to `outputs/exports/phase1/archive/`, reconciles manifest CSV/Parquet byte counts/hashes, and refuses inconsistent manifests without replacing an existing archive. Current, analysis tables/figures and evidence content remain unchanged. Output report/manifest bytes may intentionally differ from current; evidence snapshots retain exact-copy semantics.
- Updated template and README so later phases follow the same root-based convention. Saved notebook outputs were cleared; existing reports, archives and generated HTML remain untouched pending user execution.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, starting HEAD `ee360b7`; no commit or push.
- Targeted invented-fixture checks cover root report targets, generated HTML images, archive self-links and reconciled manifests. Notebook/code syntax, static link target checks, data-free archive help and whitespace checks passed.
- All 74 setup tests passed through ordinary unittest discovery; 17 targeted tests passed during development. New image/archive regression cases failed before their fixes and now pass.
- No analysis executed against repository inputs and no HTML build in the real checkout. User explicitly owns rerun, archive overwrite and HTML conversion.

### Next Step
- User: reload notebook, restart kernel and Run All; overwrite the phase1-outputs archive, then run `uv run --locked python setup/create_documentation_site.py` from the repository root.
- Evidence assignments and their snapshot did not change; no evidence archive refresh is needed solely for this link correction.

### Important Decisions with Justification
- All authored local Markdown destinations use repository-root paths, including notebook and report links/images. Renderer-specific path adjustment belongs to the HTML converter.
- Rebase archived report links so a preserved report does not silently use newer current figures/tables. Reconcile its manifest rather than preserving obsolete checksums or assuming byte-identical metadata.

### Gotchas and Pitfalls
- Prior notebook-relative link guidance is superseded by this entry and the corrected template.
- Current/archive output reports are no longer necessarily byte-identical after rebasing. Compare payloads and validate each manifest; evidence snapshots are still direct copies.
- Existing analysis/report files retain their preceding links until the user reruns and overwrites. Researcher confirmation remains True.

### Modified and new Memories
- Conventions, suggested commands and completion guidance: root-based links, HTML image handling and archive report/manifest rebasing.

### Open or Unresolved
- User rerun/archive/HTML refresh. Phase 2 semantic prerequisites remain as documented in BACKLOG.md.

---

## 2026-12-08 - GPT-6: Final Phase 1 handoff and shared notebook standards

### Session Summary
- Phase 1 is complete and researcher-reviewed. All mandatory P1.01 through P1.18 tasks and implementation corrections are checked in BACKLOG.md; optional refinements are not completion blockers.
- Final verified run: `20261208T213309Z-5ad1c04b`. The source notebook retains the user's confirmation True, sequential executed cells and saved example-data results.
- Expanded the shared notebook template with transferable implementation lessons, then audited all six Serena memories and reconciled outdated guidance.

### Changes & Findings
- The final run has all seven completion criteria True, both validation summaries passing, 30 embedded invented-fixture contracts and no technical blockers. Source granularity, joins, measures, coverage, evidence roles, findings and preparation decisions are documented.
- The user confirmed the full 24-month interval 2024-10-01 inclusive to 2026-10-01 exclusive. Keep this attributed declaration; reassess it only if source scope or bounds change. Sparse customers remain included, with comparison-specific evidence requirements deferred to Phase 3.
- Assessment basis: 10,000 represented orders and 410 ordering customers. The persistent reservation assigns 327 customers to development and 83 to evaluation. In-window development evidence contains 7,021 orders: 6,936 eligible, 75 excluded and ten unresolved.
- Current/archive output snapshots match across 93 files; evidence snapshots match across four files. Payload hashes and sizes were verified. The final time-series figures use the declared bounds and explicitly explain zero-eligible cases; missing gap lengths use nullable integers where no complete counts are assessable.
- Notebook display retains figures, findings, decisions, warnings and completion, with eight-row detail previews and full exported evidence. The report is linked rather than rendered in full. Filesystem labels and serialized paths are repository-relative; report links resolve from the notebook directory.
- docs/project/notebook_template.md now covers Parquet prerequisites, exact types/nulls, evidence reuse, compact output, purposeful figures, current/archive publication and rollback, relative paths, run records/manifests, researcher review and the manual completion sequence. Analytical policies and figure counts remain phase-specific. The existing snapshot helper still supports only Phase 1 targets.
- Snapshot tests now set their own unreviewed fixture state and subsequently test confirmation. Normal test discovery works with the actual source confirmation True; no external notebook-copy workaround is required.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `26c28df`. That existing commit records the preceding Phase 1 work. No commit or push was performed during this closeout; remote synchronization was not checked.
- Uncommitted backlog completion and shared-template changes, with generated documentation, remain for the user to review/commit. This closeout adds the final handoff and memory reconciliation. AGENTS.md is unchanged.
- Latest regular verification: 72 setup tests passed using ordinary unittest discovery. Five focused documentation tests passed for the template update. These results belong to the preceding implementation/documentation work; no analysis or application-test execution was needed for memory maintenance.
- Current closeout checks cover memory references, authored Markdown/link consistency and whitespace. Generated documentation is built only in an isolated copy of allowed Markdown sources, never by traversing the real checkout.
- The notebook remains manually runnable through the documented project Jupyter command. No live Jupyter server was started in this closeout. No dependency, data, notebook, artifact or mirror changes were made for the memory/handoff audit.

### Next Step
- Start Phase 2 at P2.01/P2.03/P2.05 in BACKLOG.md. Read the updated notebook template before implementing its notebook, and load the existing evidence reservation rather than creating another split.
- Clarify what TOTALNETAMOUNT includes for partially rejected B orders and establish the treatment of missing rejection status. Record the adopted policy, supporting evidence and effects before generating primary profiles. The current development interval has nine B orders and one missing rejection status, affecting ten monthly rows across eight customers.
- Then implement the enriched one-row-per-order interim table and monthly customer/currency profiles to the data description. Preserve original inputs and keep EUR/GBP money separate. Phase 2 and later notebooks are not yet implemented.

### Important Decisions with Justification
- Phase 1 completion means the suitability assessment is reviewed and actionable. The framework permits unresolved semantic issues with explicit actions; these remain prerequisites for primary Phase 2 profiles rather than unfinished Phase 1 tasks.
- Keep durable technical rules in Serena and the shared template, session history here, and current task status in BACKLOG.md. Do not copy run-specific findings into memories or infer completion solely from a memory.
- Refer to repository inputs as example data, with their preparation description centralized in docs/project/data_description.md. Identify invented automated-test fixtures separately. Use ordinary hyphens; en-dashes are acceptable for numeric ranges, and no em-dashes should be introduced.

### Gotchas and Pitfalls
- Later notebooks must reuse the persisted customer-level reservation with all currencies together. Do not reroll seeds or delete evidence current to obtain different assignments.
- Source/cell edits can invalidate saved results. Clear stale outputs after such changes, but preserve the user's verified example-run outputs during read-only review or documentation/memory maintenance. Reload externally changed files before saving from an older editor buffer.
- A True review flag cannot override failed prerequisites. Tests configure their own review states; never reset the actual source to satisfy tests. Figures and general exports do not determine whether required evidence protection is persisted.
- Current/archive overwrite does not prune Git/LFS history. Snapshot commands support explicit Phase 1 targets only; add later-phase mappings and invented routing tests before documenting new targets.
- The shared-template documentation update does not require rerunning completed Phase 1. Its existing run record correctly references the specification version used for that execution.

### Modified and new Memories
- Audited all six memories on the confirmed ERP project connection. Updated core, conventions, suggested_commands, task_completion and tech_stack to remove stale source/input/review-state guidance and point to the expanded shared template.
- memory_maintenance was checked and remains valid without changes. No memories were deleted or renamed; no new memory files were needed.

### Open or Unresolved
- No mandatory Phase 1 work remains. P1.O1/P1.O2 are optional and should not delay Phase 2.
- B amount semantics and missing-status treatment remain explicit Phase 2 prerequisites. Later detection windows, evidence thresholds, taxonomy rules and final evaluation are future phase work.
- Backlog/template/handoff/generated-documentation changes are not committed by the agent.
