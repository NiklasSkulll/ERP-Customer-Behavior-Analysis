<div align="center">

# HANDOVER.md

**Convention for every agent working with this `HANDOVER.md`:**

Instructions for the **start of a session** can be found under _`## Shift Handoff` in [AGENTS.md](AGENTS.md)_.

**At the end of a session**, carefully read the instructions under _`## Shift Handoff` in [AGENTS.md](AGENTS.md)_ and use the template under _`## Template for a HANDOVER.md-Entry` in [AGENTS.md](AGENTS.md)_ to create a new entry in this file.

**Important:** Do not delete old entries, because they represent the history, like a git log, but in narrative form. If the file becomes too long, move the oldest entries to [HANDOVER_ARCHIVE.md](HANDOVER_ARCHIVE.md) (once there are more than 50 entries).

</div>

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

---

## 2026-12-08 - GPT-6: Finish Phase 1 presentation corrections

### Session Summary
- Implemented all P1.T2 corrections in the source notebook: explicit time bounds, visible single points, meaningful zero-eligible annotations and unavailable gap lengths when no months are assessable.
- Preserved researcher confirmation True and existing evidence assignments; saved notebook outputs were cleared for the user's manual rerun.

### Changes & Findings
- history_assessment now uses nullable Int64 for covered-zero gap length. All-unassessable histories receive missing values; genuine assessed histories without a zero run retain zero. Unknown/unresolved months still break runs.
- export_table explicitly retains the gap column's integer type for empty/all-null CSV and Parquet round trips.
- Overall and selected-customer time-series panels use the declared inclusive-start/exclusive-end bounds. Observed lines have point markers; unavailable complete series have explicit annotations.
- Zero-eligible selected cases show recorded, excluded and unresolved counts and explain that no eligible orders is not absence of recorded orders. Shortened panel titles avoid unnecessary crowding.
- Confirmed source notebook uses no em-dashes. New code, annotations and documentation use ordinary hyphens; retain en-dashes for numerical ranges.

### End-Session Status
- No commit/push or repository analysis execution. Mirrors, current/archive artifacts, evidence and original inputs remain unchanged until the user reruns.
- Three new invented-fixture presentation tests failed against the old behavior and pass with the correction. They cover missing gap values/types, CSV/Parquet preservation, interrupted gaps, genuine zero gaps, exact plot bounds, isolated points, unavailable-series annotations and dash style.
- Notebook schema/code syntax, cleared outputs, researcher confirmation and whitespace checks passed. Inspected both changed figure types rendered from invented records in temporary files.
- All 72 setup tests passed, with unreviewed-state contracts using only an isolated fixture copy; source review confirmation remains True.

### Next Step
- User: reload notebook, restart kernel and Run All, inspect the corrected figures/completion table, then refresh both manual archives with --overwrite.
- Close P1.18 after the refreshed run/snapshots are verified. Researcher sign-off need not be reset for these corrections; Phase 2 status/amount restrictions remain documented.

### Important Decisions with Justification
- Distinguish an unavailable gap from a measured absence of zero-eligible runs; enforce integer missingness through export rather than relying on inference.
- Show counts and explicit annotations so excluded-only records cannot be mistaken for an absence of recorded orders.

### Gotchas and Pitfalls
- New notebook source does not update existing exported figures automatically. Retain the current snapshot until a successful user-run publication replaces it.
- Existing review-gating tests use an isolated False fixture; the actual source keeps the user's True setting.

### Modified and new Memories
- Conventions: nullable gap/export type, exact plot bounds and annotations, plus the user's no-em-dash preference.

### Open or Unresolved
- Manual refresh and P1.18 final verification; B amount semantics and missing-status treatment before primary Phase 2 profiles.

---

## 2026-12-08 - GPT-6: Review the confirmed Phase 1 run and snapshots

### Session Summary
- Reviewed the user's executed notebook and current report/tables, all four figures, run record and example evidence/output snapshots without executing analysis.
- Run `20261208T211554Z-e8b6da54` records researcher sign-off and all seven completion criteria True; remaining implementation polish is P1.T2.

### Changes & Findings
- All 13 code cells have sequential execution counts and no saved error outputs. Both reconciliation checks pass, including 30 embedded invented-fixture contracts; no technical blockers are recorded.
- Output current/archive are byte-identical across 93 files; evidence current/archive are byte-identical across four files. All artifact payload sizes/hashes validate. Notebook and current/archive text contain no checked workstation-path patterns.
- Confirmed 10,000 represented orders, consistent headers, no parse issues and complete customer-master matches. There are 128,139 identical surplus item rows handled by the documented deduplication rule; original inputs remain preserved.
- Development interval contains 7,021 orders: 6,936 eligible, 75 excluded and 10 unresolved (nine B, one missing rejection status). These affect ten monthly rows across eight development customers. No eligible missing amounts are reported.
- All 24 months are covered by the user's declaration. Of 7,488 monthly profile rows, 7,478 have complete count/total. The 5,510 undefined averages consist of 5,500 zero-eligible rows and ten unresolved rows; they are not evidence of failed parsing.
- Reviewed all four figures. The isolated GBP average point has autoscaled dates extending beyond the study interval; the selected zero-eligible history requires an explicit excluded-only annotation. history_assessment still defaults gap length to zero for wholly unassessable inputs, although that edge case is not present in this covered run. Keep P1.T2 open for these fixes and invented-fixture verification.

### End-Session Status
- Read-only notebook/artifact assessment; no notebook, source-data, artifact, mirror or evidence edits, and no commit/push.
- Updated backlog status from the reviewed run. No software tests rerun for this assessment; prior 69-test result belongs to the preceding implementation session.

### Next Step
- Implement P1.T2: explicit study bounds/visible isolated points, unavailable gap length when no months are assessable, and clear zero-eligible/recorded-order captions. Verify with invented fixtures, then user rerun and refresh snapshots once.
- Complete P1.13/P1.18 after final presentation verification. No repeated researcher confirmation or additional extraction metadata is required now.

### Important Decisions with Justification
- Distinguish accepted suitability assessment from unfinished implementation polish and Phase 2 readiness. The framework permits unresolved semantic issues with explicit actions; these do not erase the recorded Phase 1 review.
- Before primary Phase 2 profiles, clarify what TOTALNETAMOUNT represents for partially rejected B orders and define treatment of missing rejection status. Keep affected histories unassessable until the adopted treatment is documented.

### Gotchas and Pitfalls
- Computational comparison counts include zero-reference/sparse histories; they do not establish sufficient evidence for later change detection. One zero-valued GBP order does not support substantive GBP change analysis.
- Preserve the existing customer-level evidence reservation. Review used development histories; no held-out behavioural cases were inspected.

### Modified and new Memories
- Reviewed existing conventions; no new durable rule is required beyond the current P1.T2 and completion/restriction guidance.

### Open or Unresolved
- P1.T2/P1.13/P1.18 final presentation/closure; B amount semantics and missing-status treatment before primary Phase 2 profiles.

---

## 2026-12-08 - GPT-6: Use repository-relative notebook and artifact paths

### Session Summary
- Replaced workstation-specific paths in the Phase 1 display, report and run record with repository-relative paths.
- Cleaned existing example current/archive report metadata and reconciled artifact manifests without changing analysis tables, figures or evidence assignments.

### Changes & Findings
- Added data-free path/error formatting helpers; paths outside the declared root are rejected. Report links are formed from repository-relative paths and remain usable from the source notebook.
- Evidence messages and run_record.evidence_manifest_directory now use `data/data-example/interim/phase1_evidence/current`; output confirmation uses `outputs/exports/phase1/current`.
- Caught input-load errors remove the checkout prefix; utility path-validation messages identify filenames rather than printing full workstation locations. Saved notebook outputs were cleared.
- Replaced current/archive report/run-record path metadata through staged whole-folder publication, updating manifest CSV/Parquet byte counts and hashes. Verified every payload hash before and after the edit; only report/run-record payload bytes changed.

### End-Session Status
- No commit/push or analysis execution against repository inputs; researcher confirmation remains True.
- New path-formatting and complete invented-run tests passed, including display/report/record checks, working report link and artifact checksums. Notebook schema, all code syntax and cleared outputs verified.
- All 69 setup tests passed; the existing unreviewed-state contracts used only an isolated fixture copy with False. The actual source keeps the user's True setting.

### Next Step
- User: reload notebook, restart kernel and Run All to refresh execution results using portable paths. No evidence reassignment or repeated sign-off change is needed.

### Important Decisions with Justification
- Normalize presentation/serialization only; retain absolute Path objects internally for reliable file access. Derive the declared repository root from the explicit configured data location.
- Preserve run identities, source hashes and analytical content when sanitizing historical artifact metadata; update their integrity manifests to reflect the edited representation.

### Gotchas and Pitfalls
- Existing review-gating tests require False; run them against an isolated notebook copy with that fixture setting, keeping the user's source True.
- Automatic exception tracebacks are distinct from the notebook's normal display and caught-error reporting; do not retain failing-run outputs in shared notebooks.

### Modified and new Memories
- Conventions: repository-relative display/record/report paths, portable report links, and manifest reconciliation after metadata-only cleanup.

### Open or Unresolved
- User rerun, P1.T2 and documented Phase 2 restrictions remain applicable. Existing Git commits are unchanged.

---

## 2026-12-08 - GPT-6: Reduce inline notebook output

### Session Summary
- Implemented the agreed compact notebook display while retaining complete exports and evidence persistence.
- Preserved the user's researcher confirmation as True; existing outputs were cleared for a fresh manual run.

### Changes & Findings
- Detail tables now show up to eight rows with total counts; source hashes/field inventories and detailed synthetic validation remain in exports. Nonempty parse/header issues and all blockers remain visible, with full details retained.
- Kept numerical findings, preparation decisions, open issues, selected-case context, all four figures and the complete completion checklist visible. Removed repeated inline researcher-review table and full Markdown report rendering.
- Export confirmation now links the report relative to the source notebook; the last cell links it again beside completion. Closing explicitly displayed figures prevents automatic duplicate cell-end rendering without discarding figure objects needed for export.

### End-Session Status
- No commit/push or repository dataset execution. Existing user edits and review settings preserved.
- Eight existing snapshot/workflow tests passed against an isolated notebook copy with invented data and the unreviewed fixture setting required by those contracts. The actual source keeps the user's True setting.
- A separate display smoke check verified eight of 30 invented rows shown, original table unchanged, report rendering removed, relative link, retained completion/open issues, valid notebook schema/syntax and empty outputs. Initial smoke capture was corrected to patch the helper's actual globals.

### Next Step
- User: reload notebook from disk, restart kernel and Run All to see compact outputs and refresh complete exports; no repeated sign-off change required.

### Important Decisions with Justification
- Limit only display calls, preserving underlying tables, analytical calculations, report content, export schemas and persisted evidence.
- Keep warnings and completion visible so a compact presentation cannot imply successful assessment when prerequisites fail.

### Gotchas and Pitfalls
- Preview tables are incomplete evidence; inspect the full exported tables where needed for review. P1.T2 remains a separate presentation task.
- Existing gating tests assume False; override only their isolated copy when source has user sign-off True.

### Modified and new Memories
- Conventions: compact Phase 1 previews, complete exports, report links and visible completion/warnings.

### Open or Unresolved
- User manual rerun, P1.T2 and documented Phase 2 restrictions remain applicable.

---

## 2026-12-08 - GPT-6: Place example-data notice in the first notebook cell

### Session Summary
- Moved the approved example-data/ERP-schema explanation into Section 1 immediately after the opening purpose paragraph.
- Found the source notebook back at an earlier version; restored the previously agreed coverage configuration, Section 6 coverage decisions and review instructions.

### Changes & Findings
- Verified restored code sources exactly match the previously verified 13 code cells; no new computational behavior introduced.
- Reapplied consistent example-data wording and cleared saved outputs. Notebook schema, code syntax, notice location and terminology checks passed.

### End-Session Status
- No commit/push or dataset execution; unrelated changes preserved. Source notebook remains authoritative.

### Next Step
- Reload the notebook from disk in the editor before saving/running; inspect the bold notice in the first Markdown cell. Then perform the pending manual rerun/review.

### Important Decisions with Justification
- Put the explanation in Section 1 so readers see the dataset scope before research questions and methods.

### Gotchas and Pitfalls
- An editor with an older notebook buffer can overwrite newer disk content; reload and reconcile before saving.
- Git status encountered a read-only Git LFS temporary-directory error; whitespace verification used data-free disabled LFS filters without changing Git configuration.

### Modified and new Memories
- Conventions: keep the notice in the first Markdown cell and check disk/editor consistency when changes appear missing.

### Open or Unresolved
- Manual review/sign-off, P1.T2 and documented Phase 2 restrictions remain pending.

---

## 2026-12-08 - GPT-6: Clarify notebook purpose and researcher sign-off

### Session Summary
- Added the approved introduction: Phase 1 applies the thesis's ERP-schema checks and calculations to example data; results describe the currently loaded dataset.
- Preserved all section 6 decisions and code. Explained how to review, confirm and regenerate the completion assessment.

### Changes & Findings
- Corrected a remaining introductory sentence that contradicted confirmed interval coverage and the reported absence of customer/type/status filters.
- Section 6 now explicitly instructs the researcher to review sections 5–8 and the six section 3 summaries, then set the confirmation flag and rerun. The flag cannot bypass failed prerequisites or resolve Phase 2 restrictions.

### End-Session Status
- Branch `feat/phase-1-data-understanding`; no commit or push, existing user edits preserved.
- Notebook schema and every code cell's syntax checked; comparison confirms all code cells unchanged and saved outputs empty. Whitespace check passed. No analysis executed or datasets changed.

### Next Step
- User: rerun and review sections 5–8; confirm only when the summaries accurately reflect the assessment. Rerun after confirmation and check every completion criterion.
- Address the still-open P1.T2 presentation correction before declaring all Phase 1 implementation tasks finished.

### Important Decisions with Justification
- Explain the common ERP-schema procedure at the notebook introduction while keeping all findings scoped to the loaded dataset.
- Keep final researcher confirmation False until actual review; assessment completion and resolution of downstream restrictions remain distinct.

### Gotchas and Pitfalls
- Merely changing the flag does not regenerate reports or satisfy failed prerequisites.
- Read-only mirrors remain user-managed; documentation builds require an isolated allowed-source copy.

### Modified and new Memories
- Conventions: retain the distinction between example-data demonstration, common ERP-schema logic and run-specific findings.

### Open or Unresolved
- Manual execution/review/sign-off, P1.T2 and recorded Phase 2 restrictions remain pending.

---

## 2026-12-08 - GPT-6: Standardize example-data terminology

### Session Summary
- Standardized repository dataset naming as example data across documentation, notebook text, utility help and Serena guidance.
- Centralized the example preparation description in the data description; retained explicit distinctions for invented automated-test fixtures.

### Changes & Findings
- Aligned README, AGENTS, backlog, historical handover wording, setup guidance and the source notebook. Preserved scientific references, private-path restrictions, computation and existing user edits.
- Audited allowed authored text and notebook content; independently reviewed the edited source wording. Generated documentation is rebuilt only from an isolated copy of allowed Markdown sources.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `32ce7c9`; no commit or push.
- All 41 focused example-preparation/documentation tests passed. Notebook schema, code syntax, cleared saved outputs and whitespace checks passed.
- No analysis execution or dataset changes. Existing Git commits are outside this working-tree update.

### Next Step
- User: rerun the source notebook manually and review section 6 before final researcher sign-off.

### Important Decisions with Justification
- Keep preparation details in `docs/project/data_description.md` so other documents use consistent, concise example-data naming.
- Keep invented verification fixtures explicitly identified to distinguish software checks from empirical findings.

### Gotchas and Pitfalls
- Build generated documentation in an isolated source copy; the generator traverses before applying exclusions.
- Source notebook remains authoritative; mirror generation remains user-managed.

### Modified and new Memories
- Align core, conventions, suggested commands and completion guidance with the example-data convention through Serena memory operations.

### Open or Unresolved
- Phase 1 manual rerun/sign-off and P1.T2 remain pending; this wording update does not establish empirical completion.

---

## 2026-12-08 - GPT-6: Record explicit confirmation of complete month coverage

### Session Summary
- User explicitly confirmed that all orders in the 24-month analysis interval are included and a customer-month without orders reflects no recorded orders.
- Updated notebook coverage configuration and section 6 to reflect this confirmation. Final researcher sign-off and unresolved eligibility remain separate.
- Verified with invented inputs only; no repository datasets or saved exports were executed or changed.

### Changes & Findings
- Set all 24 month starts from 2024-10-01 through 2026-09-01 to `covered`, with the exclusive interval end 2026-10-01. The interval/coverage evidence is attributed to the user's explicit confirmation.
- Removed superseded claims that this interval's completeness is unknown from settings, the review summary and section 6 decision prose. No omitted metadata or guessed values were reintroduced.
- Preserved conditional safeguards for future unknown/incomplete coverage, unresolved rejection status and missing amounts. Covered zero-eligible months have zero count/total and undefined average only where other requirements hold.
- Kept customer selection, evidence assignments and `RESEARCHER_REVIEW_CONFIRMED = False` unchanged. The decision table now passes confirmed coverage into Phase 2 and requests reassessment if input scope/bounds change.
- Synthetic unknown-coverage workflow now explicitly supplies unknown fixture coverage; added a separate invented covered run and a configuration regression check.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `32ce7c9`; no commit or push, unrelated user changes and staged state preserved.
- Eight focused notebook/snapshot tests passed, including repeated synthetic runs, explicit review gating, unknown versus covered measures and zero-period semantics. Embedded synthetic checks pass within these workflows.
- Notebook schema/code syntax, cleared saved outputs and whitespace checks passed. The full utility suite was not repeated for this metadata change; the preceding 66-test result remains recorded below.
- Current/archive exports still describe their preceding execution until the user reruns. No evidence reassignment or input conversion is necessary.

### Next Step
- User: restart kernel and Run All to regenerate profiles, comparisons, figures and report with confirmed coverage. Review section 6, then record final sign-off if accurate.
- Continue unresolved rejection/amount treatment and P1.T2; coverage confirmation does not resolve these independently.

### Important Decisions with Justification
- Explicit source-completeness confirmation is sufficient to record the supplied coverage declaration. It was not inferred from purchase extrema or from the absence of export filters alone.
- Scope the declaration to the exact confirmed interval; do not automatically extend covered status to other dates or changed source scope.

### Gotchas and Pitfalls
- Some complete values/comparisons may remain unavailable because unresolved eligibility and missing amounts are assessed independently from extraction coverage.
- Tests must override source coverage when using a different invented interval; otherwise fixture month keys would conflict with settings.

### Modified and new Memories
- Updated `conventions` with the distinction between explicit coverage confirmation, filter statements and final assessment review.

### Open or Unresolved
- Manual regenerated outputs, final researcher sign-off, unresolved rejection semantics and presentation corrections remain pending. The prior unknown-coverage blocker is superseded for the confirmed interval.

## 2026-12-08 - GPT-6: Consolidate Phase 1 findings and agreed decisions

### Session Summary
- Replaced the section 6 placeholder with the agreed preparation recommendations, scientific interpretation and Phase 2 handoff.
- Recorded the user's report of no customer/type/status filters, without promoting it to confirmed date coverage. Removed user-omitted metadata from notebook configuration and issue generation; no guessed values were recorded.
- Prepared the six review summaries and separated them from explicit final researcher confirmation. Existing current/archive artifacts were left untouched.

### Changes & Findings
- Section 6 now explains consistent once-per-order representation, full-row deduplication, validated left joins, working OR/A/C rules, unresolved B/unknown rejection statuses, missing/unusual amounts, sparse-customer retention, currency separation and persistent evaluation boundaries.
- Retained the provisional 24-calendar-month observation interval and unknown coverage. Sparse customers, including those with at most two eligible orders, remain in the assessment; evidence thresholds/windows are deferred to Phase 3 development work.
- Added numerical findings generated from the current in-memory tables: structural inventory, eligibility, customer activity, concentration, coverage-qualified measure availability and comparison support. The report includes these findings alongside decision evidence and concrete next actions.
- Six substantive interpretation summaries are now prepared. `RESEARCHER_REVIEW_CONFIRMED = False` keeps review/completion pending until the researcher checks the revised sections. Confirmation can complete a restricted assessment but never changes unknown coverage or unresolved ERP semantics.
- Updated section 8 instructions and regression assertions for draft versus confirmed review, omitted metadata, reported filters and preserved unknown coverage. Cleared all saved notebook outputs/counts after editing.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `32ce7c9`; no commit or push, staged state unchanged. Preserved the user's notebook introduction/headings and unrelated BACKLOG, project-plan, literature and bootstrap edits.
- Seven focused synthetic notebook/snapshot tests and all 66 setup tests passed. Full suite used `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/fuucce-mpl MPLBACKEND=Agg`; runtime about 54 seconds.
- Notebook schema/syntax, cleared-output check, absence of the omitted field and whitespace validation passed. Independent read-only review found no actionable issues.
- No repository-data execution, conversion, evidence migration or export/archive replacement by the agent. Source changes await the user's manual run.

### Next Step
- User: restart kernel and Run All, then read the updated section 6 and report. If the assessment is accurate, set `RESEARCHER_REVIEW_CONFIRMED = True` in section 3 and rerun to record final sign-off.
- Complete source-coverage confirmation and partially rejected amount treatment before primary Phase 2 profiles; P1.T2 presentation corrections remain open.

### Important Decisions with Justification
- Attribute supplied extraction information separately from observed properties and verified coverage. An absent filter does not establish that every relevant record/month is present.
- Keep prepared interpretation distinct from researcher sign-off so prefilled nonempty strings cannot silently mark the phase complete.
- Generate numerical findings from the active run rather than embedding fixed prepared-example counts in narrative or review configuration.
- Continue in the existing feature workspace because it contains unrelated user edits and the authoritative current notebook; no checkout/reset or commit was requested.

### Gotchas and Pitfalls
- Confirmation closes the suitability assessment only. Open coverage/eligibility restrictions continue to apply to later profiles and comparisons.
- Existing exports still describe the preceding saved execution until the user reruns. The evidence manifest content is unchanged and does not need regeneration or reassignment.

### Modified and new Memories
- Updated `conventions` with the explicit review flag, generated findings/report contract and optional supplied-metadata handling. Confirmed both repository path spellings identify the same filesystem directory before memory writes.

### Open or Unresolved
- Manual execution and final researcher sign-off, coverage confirmation, unresolved rejection semantics and P1.T2 remain pending. No empirical completion or complete activity is asserted by this edit.

## 2026-12-08 - GPT-6: Add customer activity and monthly eligibility figures

### Session Summary
- Added the two user-approved Phase 1 figures to the authoritative notebook: customer activity distribution/concentration and monthly eligibility with a detail panel.
- Verified rendering and counts using invented fixtures; existing synthetic notebook/export checks passed. Saved notebook outputs were cleared for the user's manual rerun.
- The user reports successfully running the current/archive workflow and deleting the old timestamp folders. This session did not execute against repository data or alter existing current/archive artifacts.

### Changes & Findings
- `development_customer_activity.png` shows distinct eligible orders per development customer in descriptive bins and cumulative order concentration. Customers with recorded in-window orders but no eligible orders remain in the zero bin. Counts combine currencies with one contribution per order; no money is combined.
- `monthly_development_eligibility.png` shows stacked observed eligible/excluded/unresolved order counts and a separate-scale detail panel for excluded/unresolved counts. Monthly category totals must reconcile with recorded orders.
- Both figures state the development population, declared observation interval and coverage limitation. Bins are descriptive, not selection rules; zero observed eligible orders do not establish inactivity.
- Added plotting helpers and section 4.4 explanation in the source notebook. The existing FIGURES registry automatically publishes both PNGs, links them in the report and includes their hashes in the artifact manifest. No schema or preparation policy changed.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push, existing unrelated edits/deletions preserved.
- Synthetic checks verified hand-specified bin counts, cross-currency customer counts, concentration shares, monthly category totals and zero/empty cases. Inspected both rendered figures for layout/readability.
- All seven existing Phase 1 snapshot tests passed, including repeated complete synthetic notebook runs and 30 embedded synthetic checks. Notebook schema/syntax and whitespace validation passed. The full utility suite was not repeated for this presentation-only change; preceding full-suite result is recorded below.
- Source notebook outputs/counts are cleared. Actual four-figure exports await the user's manual run; existing current/archive files remain untouched.

### Next Step
- User: restart kernel and Run All in `src/notebooks/001_F_phase_notebook.ipynb`. Inspect the four PNGs under `outputs/exports/phase1/current/figures/`.
- Optionally update the output archive with `uv run --locked python setup/archive_snapshot.py --target phase1-outputs --overwrite`. The unchanged evidence reservation does not require another archive.
- Continue substantive findings/review and P1.T2; these two additions do not resolve extraction coverage or complete Phase 1.

### Important Decisions with Justification
- Use one customer across currencies for these count-only summaries, explicitly stating the population and counting each order once. This avoids counting multi-currency customers twice in the distribution while keeping monetary histories separate.
- Include a concentration panel and eligibility detail panel because a few large customers and small excluded/unresolved groups can be hidden by simple overall plots.

### Gotchas and Pitfalls
- Distribution population includes only development customers with recorded orders in the observation window. Customers with exclusively outside-window records are not represented; absence is not an acquisition/inactivity claim.
- No eligible orders means concentration is unavailable, rather than zero concentration. Unknown coverage is not shown as verified zero activity.

### Modified and new Memories
- Updated `conventions` with the figure population, distinct count/currency contract and interpretation limits.

### Open or Unresolved
- Manual four-figure run, notebook interpretation/review, P1.T2, extraction coverage and partially rejected amounts remain open.

## 2026-12-08 - GPT-6: Stable Phase 1 outputs and manual archive snapshots

### Session Summary
- Implemented the user-approved current/archive layout in the source notebook and a standalone archive utility.
- Routine assessment exports replace one current directory; evaluation evidence remains persistent and validated. Existing example inputs, evidence folders and saved runs were not changed or executed.
- Added synthetic regression coverage, updated README commands and completed independent review without actionable findings.

### Changes & Findings
- Notebook exports stage a complete `outputs/exports/phase1/current/` containing tables, figures, artifacts, report and run record. Whole-folder publication removes stale output files and restores the preceding current if publication fails.
- Moved the manifest into `artifacts/` and expanded it to relative file paths, byte counts and SHA-256 hashes for tables, sidecars, figures, report and run record. Its own three files are explicitly excluded from self-hashing.
- Evidence now uses `interim/phase1_evidence/current/`. Existing current files are checked without rewriting; conflicting inputs, settings, assignments, schema or CSV/Parquet content stop execution. Compatible legacy reservations are copied on first use and retained; conflicting legacy folders block migration.
- Added `setup/archive_snapshot.py --target phase1-outputs|phase1-evidence`, example paths by default and optional `--prd`. Copying current into sibling archive is manual; an existing archive requires `--overwrite`. Missing/empty sources, symlinks, changed/corrupt copies and special files are rejected. Publication rollback retains the previous archive.
- Cleared saved notebook outputs/counts after source edits. README and notebook explain the layout, commands, persistent evidence and working-tree versus Git/LFS history.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push, no staged changes. Preserved unrelated edits and user deletions, including legacy notebook/mirror and output placeholder deletions.
- Eight archive utility tests and seven notebook snapshot tests passed, including two synthetic complete notebook executions, publication rollback and compatible/conflicting legacy reservations. Independent reviewer reran all 15 focused tests successfully.
- Full suite: 66 tests passed with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLCONFIGDIR=/tmp/fuucce-mpl MPLBACKEND=Agg`. Initial unrestricted suite had memory-allocation errors importing plotly/JupyterLab; isolated dependency checks passed with limited threads. The passing full rerun emitted a non-fatal Matplotlib font callback memory warning. No dependency changes were made.
- Notebook schema/syntax, data-free archive CLI help and whitespace checks passed. New layout awaits the user's manual prepared example run; existing runs remain in their original directories.

### Next Step
- User: restart kernel and Run All in `src/notebooks/001_F_phase_notebook.ipynb` to create current output/evidence directories. No CSV conversion is needed for this output-layout change.
- Save optional snapshots with `uv run --locked python setup/archive_snapshot.py --target phase1-outputs` and the corresponding `--target phase1-evidence`; add `--overwrite` for subsequent replacements.
- Continue Phase 1 interpretation, P1.T2 presentation corrections and coverage/eligibility restrictions from the preceding review.

### Important Decisions with Justification
- Implemented in the existing feature workspace because the current source notebook is uncommitted; an isolated checkout would omit the authoritative work. No unrelated state was moved or reset.
- Evidence current is validated rather than routinely overwritten to preserve the reserved evaluation boundary. Archive is never an automatic evidence fallback.
- Kept old output/evidence directories intact because the requested behavior governs future runs; historical cleanup was not requested. No automatic archive is created.

### Gotchas and Pitfalls
- Archive commands fail until the selected current directory exists. Production routing is only for user-run commands; tests used invented temporary trees for both profiles.
- A completed assessment with analytical blockers can replace current and records its blocked status. An export/publication failure retains the preceding current.
- Manifest schema changed from a table-only inventory to a file inventory; consumers must use FILE/KIND/BYTES/SHA256 and the new artifacts path.
- Replacing one archive bounds local files, not Git/LFS historical storage. Do not remove evidence current to obtain a new split.

### Modified and new Memories
- Updated `conventions` with current/archive paths, expanded manifest contract, legacy evidence migration and archive CLI behavior. Run history remains here.

### Open or Unresolved
- New layout manual execution, Phase 1 substantive review, P1.T2, extraction coverage and partially rejected amounts remain open. No empirical phase completion is claimed by this software change.

## 2026-12-08 - GPT-6: Review successful Phase 1 rerun and suitability restrictions

### Session Summary
- Reviewed the user's saved notebook execution, latest example exports, monthly/industry summaries and five selected development histories against the framework.
- Run `20261208T133327Z-47905818` succeeded with no execution blockers; phase completion remains false because substantive researcher reviews are empty.
- No notebook, input or generated artifact was changed or re-executed by the agent. Updated session/task records only.

### Changes & Findings
- Confirmed 10,000 consistent order headers, 410 ordering customers, complete customer matches, no parsing failures and no conflicting reference assignments. Exact source duplicates are reported and collapsed in memory; missing reason/industry context does not remove usable orders.
- Verified all 28 export tables: hashes, schemas, CSV/Parquet values and missingness, unchanged input hashes, evidence manifest identity, unique profile keys, currency-specific exact totals and order-count reconciliation. All 28 tables equal the preceding successful run.
- Evidence split reserves 83 customers and uses 327 for development; 312 development histories have records inside the provisional October 2024–September 2026 interval. Fifteen development customers have only outside-window records; no join loss is implied.
- In-window development inventory: 7,021 recorded orders, 6,936 eligible, 75 excluded and 10 unresolved. Of 312 histories, 104 have at most two eligible orders; nine have eligible records in all 24 observed months. The largest customer contributes 31.96% of eligible orders and the largest five 50.26%, so aggregate movements cannot represent every customer.
- All month coverage remains unknown. Complete core measures are missing for all 7,488 monthly profile rows; no complete 1/3/6-month comparison windows are available. Observed summaries remain useful for suitability assessment, not verified complete activity.
- EUR dominates; the sole GBP order is zero-valued and cannot support meaningful GBP comparisons. Five selected histories include frequent, sparse and excluded-only examples. A flat eligible curve in the excluded-only example does not mean no recorded orders.
- Logged P1.T2: unknown-coverage gap counters currently display zero rather than unavailable; isolated GBP points/empty complete series need clearer plotting. These reporting limitations do not invalidate exported count/amount reconciliation.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push, existing staged state and legacy deletions preserved.
- Review verification passed; prior software checks remain 30 embedded synthetic checks, 13 isolated workflows and 51 utility tests. No new implementation requires repeating those suites.
- Notebook execution succeeds; methodological completion and full Phase 2 comparison readiness remain restricted.

### Next Step
- Correct P1.T2 using invented fixtures, consolidate the reviewed findings and specific preparation decisions in the source notebook, then complete the six substantive researcher reviews and evaluate framework completion honestly.
- Keep extraction date/filters/coverage explicitly unknown until supported by extraction evidence. Clarify partially rejected amounts before adopting final eligibility. An unchanged rerun is unnecessary.

### Important Decisions with Justification
- Assess a successful execution separately from phase completion: generated artifacts and passing validations cannot replace interpretation or establish complete extraction coverage.
- Phase 1 can conclude with a reviewed restricted suitability assessment; full primary Phase 2 profiles require supported coverage and resolved preparation rules. Do not invent coverage from source date extrema.

### Gotchas and Pitfalls
- Unknown coverage means unavailable primary activity measures, not zero activity or proof of inadequate purchase frequency. The current zero-gap diagnostic must not be interpreted as verified absence of gaps.
- Existing observed summaries exclude reserved evaluation customers; preserve these boundaries during subsequent exploration.

### Modified and new Memories
- Updated `conventions` with interpretation requirements for unknown-coverage gap diagnostics and isolated-observation plots; numerical run findings remain in this handover.

### Open or Unresolved
- Notebook interpretation/review, P1.T2, extraction evidence, partially rejected amount semantics and final Phase 1 handoff remain open.

## 2026-12-08 - GPT-6: Fix raw input compatibility and enable restricted assessment

### Session Summary
- Confirmed the second saved run remained blocked on numeric item identifiers; implemented the software corrections rather than asking for another unchanged rerun.
- Corrected raw conversion, explicit duplicate handling, source-date parsing, evidence diagnostics and observed-inventory displays while retaining coverage restrictions.
- User confirmed structural-only prior exposure and the documented provisional eligibility rules. Unknown extraction facts remain unknown; no records or original data files were changed.

### Changes & Findings
- `setup/csv_to_parquet.py --folder raw` now stores every raw field as text, preserving exact monetary/date representations, literal codes and leading zeros. Interim/processed inference, skip/update routing and temporary-file replacement remain intact.
- Added converter-to-notebook integration tests using invented CSVs, including high-precision money and DD.MM.YYYY dates. The approved example CSV date format was verified across every row, with no format errors.
- Notebook preparation reports/removes only exact full normalized source-row copies in memory, including extra source columns in equality checks. Differing reference rows with the same key still fail. Original extracts remain unchanged.
- Recorded duplicate-removal effects separately from order-header consistency and once-per-order amounts. An independent source review found an extra-column equality edge case; fixed it with a failing-then-passing regression.
- Configured DATE_FORMAT as DD.MM.YYYY and the user's exposure/eligibility confirmations. Chose 2024-10-01 inclusive to 2026-10-01 exclusive as a provisional window: the latest 24 whole calendar months before the last recorded month. Its rationale is explicit; it does not assert complete coverage.
- Added observed eligible totals/averages and labelled plot lines so an assessment can inspect the supplied inventory while complete measures remain unavailable under unknown coverage. Fully reviewed Phase 1 restrictions need not invent unavailable metadata; primary Phase 2 profiles remain restricted.
- Cleared stale notebook outputs/counts after editing source. Both historical saved run directories were preserved, along with all CSV/Parquet inputs. No analysis notebook was executed against repository data.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push, staged state preserved. User legacy deletions remain untouched.
- Verification: 30 embedded invented-fixture checks, 13 isolated workflows including corrected conversion/current settings/unknown coverage/reviewed restrictions, all 51 setup tests, notebook schema/syntax and whitespace checks passed.
- Notebook source is ready for the user's next execution. Existing raw Parquet still contains the old inferred types and requires the user-run refresh below.

### Next Step
- User: run `uv run --locked python setup/csv_to_parquet.py --folder raw --update` from the repository root, then restart the kernel and run all notebook cells.
- Review newly generated observed-data summaries, measure support and preparation recommendations. Extraction timestamp, filters and full month coverage remain unavailable from the input columns; retain explicit restrictions and resolve them before complete primary comparisons/profiles.

### Important Decisions with Justification
- Preserve source values as raw text instead of attempting to restore exact values from existing floats. Explicit notebook parsing handles the verified source format.
- Collapse only complete duplicate source rows under a documented policy; never choose between differing reference assignments. Extra columns participate in duplicate equality even when outside analytical features.
- Use a provisional calendar window with an explicit basis because the user cannot supply an intended interval. Do not equate observed date extrema with extraction completeness.
- Treat unavailable metadata as a documented suitability restriction, not a reason to fabricate facts or falsely report complete activity. Researcher review and later preparation requirements remain distinct.

### Gotchas and Pitfalls
- `--update` is essential: the converter otherwise skips old Parquet and the same type error will persist. Raw dates now retain DD.MM.YYYY text, so the configured parser must match.
- Solid plot lines show complete measures; dashed/dotted inventory lines describe observed records only. Unknown coverage never creates complete zero months or assessable complete comparisons.
- A successful execution does not automatically complete Phase 1: the researcher interpretation fields and handoff still require review.

### Modified and new Memories
- Updated `conventions` with the corrected raw-text conversion, full-row duplicate policy and observed-versus-complete assessment contract. Task/run status remains in BACKLOG/HANDOVER.

### Open or Unresolved
- User refresh/run, extraction/coverage facts, partially rejected amount clarification, interpretation and empirical phase completion remain pending. P1.T1 software compatibility is fixed and tested.

## 2026-12-08 - GPT-6: Example data review and remaining Phase 1 work

### Session Summary
- Reviewed the example data, saved run metadata and assessment tables.
- Confirmed the saved run was blocked before behavioural analysis: both readiness/completion flags are false and all completion criteria remain unsupported.
- Identified concrete conversion, duplicate-handling, observation-window and ERP clarification tasks. No notebook execution or data-file changes were performed.

### Changes & Findings
- The four sources loaded; the immediate preparation error is numeric `SALESORDERITEM` where string representation is required. `TOTALNETAMOUNT` is also stored as binary floating point; original CSV monetary text consistently has two decimal places.
- Structural inventory: 146,447 raw rows, 10,000 distinct orders and 410 ordering customers. Repeated headers have no conflicts, and all ordering customers match the master.
- There are 18,308 distinct complete source rows and 128,139 exact duplicate surplus rows. Order/item pairs appear 7–9 times; 16 rows lack item IDs and belong to two orders. Resolve/report these explicitly without changing original extracts.
- Customer master has 441 rows but 410 keys: 31 exact duplicate surplus rows and no conflicting customer/industry assignments. Lookup keys are unique and populated mappings match. One customer lacks industry.
- Recorded dates range from 2024-05-23 to 2026-10-12, exceeding the planned 24 months; extraction evidence must establish the intended bounds and month coverage.
- Distinct-order rejection inventory: A=9,866, B=17, C=115, missing=2. Currency inventory: EUR=9,999, GBP=1. These are structural extract counts, not behavioural findings or final eligible counts.
- Replaced the access-related wording added in the preceding handover entry with neutral wording; saved analysis outputs were preserved.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push, staged state preserved.
- Read-only inspection of example files and saved artifacts only. Protected production roots and raw notebook mirrors remain untouched. No analysis notebook execution or dataset conversion.
- No code changed; verification consists of source/run inspection, structural consistency/duplicate/mapping counts and whitespace validation.

### Next Step
- Implement P1.T1 plus explicit exact-duplicate policies and consolidated structural reporting, verified using invented fixtures. Regenerate affected raw Parquet through the corrected user-run conversion workflow.
- Obtain exact 24-month bounds, extraction date/filters/coverage, prior-exposure declaration and ERP policy confirmation. Reserve customer-level evidence before behavioural exploration; rerun manually and review all six Phase 1 output groups.

### Important Decisions with Justification
- Inspected general structure only across the full extract. Customer-level behavioural exploration remains deferred until the evidence manifest is persisted, protecting later evaluation boundaries.
- Exact duplicate master rows can be collapsed under an explicit documented rule; conflicting assignments must still fail. Item duplicates and missing items need a recorded treatment but do not imply conflicting order headers.
- Preserve the original CSVs and regenerate typed Parquet rather than silently reconstructing precision from floats. Missing reasons/industry alone must not remove otherwise usable orders.

### Gotchas and Pitfalls
- The current run contains inventory, checks and generic recommendations only; it has no provisional profiles, customer-history figures or completed findings.
- Configuration defaults are still unset. Source date extrema do not establish complete extraction coverage or select the intended observation interval.

### Modified and new Memories
- Updated `conventions` with the distinction between exact duplicate lookup rows and conflicting assignments, and the need to preserve raw sources during typed conversion.

### Open or Unresolved
- P1.T1, duplicate treatment, extraction metadata/window, ERP interpretation, evidence reservation, substantive exploration and researcher review remain open.

## 2026-12-08 - GPT-6: Review run prerequisites and converter compatibility

### Session Summary
- Reviewed notebook source/configuration after the user's manual run. Example-data and saved-result review remained a follow-up.
- Found unset observation/extraction/coverage/exposure settings and unconfirmed provisional ERP policy, which deliberately prevent behavioural exploration.
- Reproduced an external-converter/notebook type incompatibility using wholly invented records; empirical assessment remains pending.

### Changes & Findings
- The documented CSV converter successfully converted invented sources but inferred `TOTALNETAMOUNT` as float64; the notebook then rejected the resulting Parquet because binary floating money cannot establish original decimal precision.
- Earlier isolated tests exercised converter and notebook separately; their combined input contract needs a regression test and correction. Logged as P1.T1.
- Preserved notebook source, saved outputs, run directories, raw inputs, user deletions and staged state. Only handover/backlog/memory guidance was updated.

### End-Session Status
- Branch `feat/phase-1-data-understanding`, HEAD `51d6596`; no commit or push.
- Data-free source syntax inspection and an isolated invented-CSV conversion/loading reproduction completed. No repository datasets or data-derived outputs were analysed.

### Next Step
- Fix P1.T1 with explicit raw identifier/code and monetary schema preservation, tested through the documented converter into notebook preparation using invented fixtures. Do not repair lost precision with silent casts or overwrite user data.
- User: provide extraction evidence, exact boundaries, coverage, exposure declaration and ERP confirmation before substantive execution. Review the example data and saved results after source preparation is corrected.

### Important Decisions with Justification
- Kept the initial review limited to software and configuration before the subsequent example-data assessment.
- Kept a software/configuration diagnosis separate from claims about the underlying orders, customers or patterns; no empirical findings were established.

### Gotchas and Pitfalls
- Successful conversion and passing embedded synthetic tests do not establish that actual input types are acceptable or that behavioural analysis ran.

### Modified and new Memories
- Updated `conventions` with the converter-to-notebook compatibility requirement and removed transient unexecuted-source wording from `core`.

### Open or Unresolved
- P1.T1, run prerequisites and empirical P1.03–P1.18 remain open. No assessment of data quality, distributions or behavioural patterns was made during that initial review.

## 2026-12-08 - GPT-6: Require externally prepared raw Parquet inputs

### Session Summary
- Removed optional raw CSV conversion from the Phase 1 notebook following the user's completed external conversion and clarification of the framework workflow.
- Analysis inputs are exclusively the four documented raw Parquet files. Assessment exports retain CSV-to-Parquet round-trip verification.

### Changes & Findings
- Removed raw-conversion flags, helper, synthetic conversion case and run-record settings; documented the external `--folder raw` prerequisite and improved missing-input guidance.
- The analysis loader already used `pd.read_parquet`; the removed raw conversion path was disabled by default. No repository datasets were inspected or executed in either implementation session.

### End-Session Status
- Existing feature branch and staged state preserved; no commit/push. User-created raw Parquet files and earlier notebook/mirror deletions remain untouched.
- Notebook schema/syntax, 25 embedded synthetic checks, all 10 isolated Parquet-input workflows and all 49 utility tests passed. Whitespace validation passed. Source notebook remains unexecuted for the user.

### Next Step
- User: complete the remaining extraction/coverage/exposure/ERP settings, restart the kernel and run the notebook against the prepared Parquet sources.

### Important Decisions with Justification
- Raw conversion belongs to the documented external utility, keeping notebook inputs unambiguously Parquet. CSV read-back in assessment export verification serves the framework's export/conversion checks.
- Retained identifier and monetary-type validation: external conversion success alone does not prove preservation of leading zeros or source monetary precision.

### Gotchas and Pitfalls
- The general converter infers types; numeric identifiers or binary floating amounts may be flagged by existing structural checks. Do not recover lost representation by silently casting to strings.

### Modified and new Memories
- Updated `conventions` to replace the obsolete raw-conversion instructions with the Parquet-only input contract.

### Open or Unresolved
- Empirical Phase 1 findings, remaining configuration and researcher review remain pending the user's manual run.

## 2026-12-08 - GPT-6: Current-scope Phase 1 notebook for manual execution

### Session Summary
- Planned and implemented `src/notebooks/001_F_phase_notebook.ipynb` against the current framework, plan, data description, template and P1.01–P1.18.
- Delivered an unexecuted 25-cell notebook with all eight sections, the six assessment output groups, evidence reservation, provisional development views, report and conservative completion checklist.
- Verified only with wholly invented temporary fixtures. Actual extraction facts, ERP confirmation, manual execution and researcher interpretation remain user-managed; empirical Phase 1 is not marked complete.

### Changes & Findings
- Added design and implementation plan under `docs/superpowers/`. Updated stale notebook references in README.md and AGENTS.md; preserved the user's legacy notebook/mirror deletions.
- Implemented source/type/null/key/item/header audits, validated left joins, conservative parsing, provisional eligibility, distinct recorded/eligible/excluded/unresolved inventories, currency-specific monthly views, comparison support and selected development histories/plots.
- Customer-level SHA-256 assignments keep currencies together and force declared previously explored customers into development. A verified evidence manifest is persisted before behavioural output, including when general exports are disabled.
- Found only the four CSV filenames in the example raw directory; no dataset records were inspected or executed. Added opt-in schema-controlled raw CSV-to-Parquet preparation for the user's run. It preserves CSV originals and string IDs/amount text; format confirmation is required.
- CSV/Parquet assessment exports retain Decimal precision and nullable logical types, with schema/hash references. All run artifacts, including completion, are staged before publication.
- An independent source review found three issues, all fixed with failing-then-passing regression checks: unknown coverage extending apparent zero-activity gaps, all-null money losing Decimal types, and absent recorded monthly monetary inventory. Integration additionally caught timestamp-unit conversion and incomplete artifact-manifest coverage; both were corrected.

### End-Session Status
- Branch: `feat/phase-1-data-understanding`; HEAD: `51d6596`. No commit or push requested or performed.
- Working tree includes the requested new notebook, planning documents, documentation/session/memory updates and the two pre-existing legacy deletions. Staged state preserved; raw mirrors were not written or regenerated.
- Verification: notebook schema and all code-cell syntax; 26 embedded synthetic checks; 11 isolated workflows (empty, populated, CSV-only preparation, withheld settings, exports off, unknown/incomplete coverage, conflicting headers, duplicate lookups, invalid dates and numeric IDs); all 49 existing utility tests; whitespace validation.
- No real-checkout analysis execution, dataset conversion, docsite build, dependency changes or Jupyter launch. Source notebook has no execution counts or saved outputs.

### Next Step
- User: open the new notebook, complete Section 3, enable raw preparation only after confirming the actual CSV format, and run manually. Review the six outputs and fill the researcher interpretations; resolve/restrict blockers before primary Phase 2 preparation.
- Keep P1.03–P1.18 pending until corresponding run evidence and review exist. Phase 2 should reuse the evidence manifest and verified preparation rules, not treat provisional assessment exports as definitive profiles.

### Important Decisions with Justification
- Implemented in the requested checkout on the existing Phase 1 feature branch, preserving user deletions and avoiding incidental commits/configuration changes.
- Missing extraction boundaries, coverage, prior exposure or ERP confirmation remain explicit inputs because neither source documentation nor order occurrence can establish those facts.
- Conflicting or unassignable records block behavioural summaries instead of disappearing into apparent zero activity. Missing industry/text alone retains orders; missing eligible amounts retain counts and withhold affected complete money measures.
- Used an explicit-schema CSV conversion inside the notebook because the general converter infers types and can lose leading zeros. Decimal256 CSV fields are parsed as strings and cast with their declared Decimal type because Arrow CSV does not directly parse Decimal256.

### Gotchas and Pitfalls
- Defaults intentionally produce a structural assessment with blockers; substantive execution needs declared 24-month bounds, prior exposure, verified ERP policy and usable development/evaluation customers. Coverage map omissions mean unknown, never covered zeros.
- `PREPARE_RAW_PARQUET` and `RAW_CSV_FORMAT_CONFIRMED` must both be enabled for CSV-only sources. Existing Parquet is skipped unless `UPDATE_RAW_PARQUET` is explicitly enabled. Select the actual raw delimiter, encoding, null tokens, date format and decimal mark.
- General exports use `CONFIG.output_dir / phase1 / RUN_ID`; evidence reservations use `CONFIG.data_dir / interim / phase1_evidence / reservation_id`. They are mandatory before behavioural exploration even with general exports off.
- Phase 1 completion means a reviewed suitability assessment, not resolved preparation blockers or completed later research phases. Do not copy private run outputs/findings into public files.

### Modified and new Memories
- Updated `core`, `conventions` and `task_completion` through Serena memory operations to replace obsolete notebook references and document the new helper/test tags, evidence gating and typed preparation/export contracts.

### Open or Unresolved
- Empirical P1.03–P1.18, extraction/coverage facts, observed ERP code validation, partially rejected amount semantics and researcher interpretation await the user's manual run. No empirical findings were invented.

## 2026-11-30 - GPT-6: Serena onboarding refresh

### Session Summary
- Ran the requested deliberate Serena onboarding refresh for this repository and reviewed all six existing memories against public guidance and configuration.
- Retained current technical guidance; refreshed the five onboarding memories with focused corrections where needed. Production data, datasets and notebook mirrors were not accessed.

### Changes & Findings
- Serena initially selected another project; activated this checkout before accessing project memories.
- Current plan, data description and README specify header-based analysis with `ORDERCOUNT`, `TOTALORDERNETVALUE`, `AVGORDERNETVALUE` and monthly customer/currency profiles. The older AGENTS.md overview and Phase 1 backlog still describe the earlier assortment scope and measure names.
- `.github/workflows/ci.yml` and `setup/tests/` now provide automated syntax and invented-fixture utility checks, despite older AGENTS.md text saying no suite exists.
- Existing memories already describe these newer contracts. Added source-discrepancy guidance and corrected notebook syntax-check advice to handle IPython magics.

### End-Session Status
- Branch: `feat/phase-1-data-understanding`; HEAD: `6a55cea`. No commit or push requested.
- Preserved pre-existing modifications to the literature overview, bibliography and generated literature page.
- Documentation/memory maintenance only; no application build, analytical execution, dataset conversion or dependency installation required. Closeout checks: memory-reference report and whitespace validation.

### Next Step
- Reconcile BACKLOG.md and descriptive AGENTS.md sections with the authoritative plan/schema, then align `src/notebooks/001_f_phase_1.ipynb` with the current scope and notebook template before relying on its outputs.

### Important Decisions with Justification
- Preserved historical task checkboxes and source notebooks because onboarding does not establish empirical completion or authorize an analytical redesign.
- Kept durable guidance in Serena memories and recorded the documentation discrepancy here and in BACKLOG.md rather than silently rewriting research task requirements.

### Gotchas and Pitfalls
- Confirm the active project on the exact Serena MCP connection before memory writes.
- No real-checkout docsite build or broad project indexing: existing traversal restrictions remain applicable.

### Modified and new Memories
- Refreshed `core`, `tech_stack`, `suggested_commands`, `conventions` and `task_completion` through Serena memory operations; retained the existing compact graph and `memory_maintenance` policy.

### Open or Unresolved
- Backlog/source-guidance reconciliation and notebook alignment remain open; no research-phase completion status changed.

## 2026-11-04 - GPT-6: Implement Phase 1 assessment notebook

### Session Summary
- Implemented `src/notebooks/001_f_phase_1.ipynb` as a self-contained 25-cell Phase 1 workflow with explicit example configuration, instructions, five required output sections and backlog mapping.
- Implemented all currently feasible code; empirical Phase 1 findings, domain confirmations and P1.18 remain pending populated inputs and researcher review.
- All 16 embedded synthetic checks passed. Isolated code-cell workflows passed for empty sources, populated synthetic sources with exports, populated sources without general exports, and conflicting headers that must block analysis.

### Changes & Findings
- Added field/type/null/key/relationship audits, order-header consistency checks, structural date/code/value reports and an optional price-feasibility screen.
- Added customer-level evidence assignment/exposure tracking, durable pre-exploration role freeze, explicit 24-month/eligibility gates, coverage-aware monthly/quarterly profiles, history/population assessments, focused plots and partial-rejection sensitivity.
- Added decision/open-issue registers, completion review, reproducibility metadata and verified CSV-to-Parquet exports preserving identifiers and missing values.
- Added implementation plan at `docs/superpowers/plans/2026-11-04-phase-1-notebook.md`; no dependency/configuration changes.
- Independent read-only review identified false inactivity after quarantining uncertain orders and role persistence after exploration; both were corrected with regressions.

### End-Session Status
- Branch: `feat/phase-1-data-understanding`; HEAD: `87d2b5d`. No commit or push performed.
- Source notebook remains untracked and has no saved outputs/execution counts. Pre-existing `.gitkeep` deletion and eight untracked Parquet inputs were preserved.
- Notebook schema/code syntax checks and `git diff --check` passed. No project-wide test suite exists. No real extract notebook execution, bootstrap, production access or mirror regeneration occurred.
- Verification used the existing project interpreter and invented fixtures under `/tmp/erp-phase1-work/`; fixture raw-file hashes remained unchanged.

### Next Step
- User reviews notebook settings, supplies populated extracts in their own environment, confirms extraction metadata/coverage, parsing/identifier semantics, eligible reason codes/currency and evidence-use plan, then restarts the kernel and runs the notebook.
- Review generated evidence, enter evidence-linked preparation recommendations and assess all Phase 1 completion criteria before marking P1.18 complete.

### Important Decisions with Justification
- Unknown coverage leaves primary measures undefined; recorded counts/values remain separate. Excluding uncertain headers must not imply zero purchasing, so unresolved development order attribution/eligibility blocks analysis.
- Confirmed analysis persists CSV/Parquet evidence roles before behavioural calculations even when general exports are disabled: later splits cannot silently reserve previously explored customers.
- Scoped export reads CSV fields as strings through DuckDB, restores the explicit Arrow schema and verifies the round trip. The general converter's inferred types could lose leading zeros or reinterpret null-like strings. Seconds-resolution dates are stored losslessly as nanoseconds because Parquet lacks timestamp[s].
- Only P1.01 and P1.02 are checked complete; implementation/synthetic verification of remaining tasks is distinguished from empirical results and private-environment reproduction.

### Gotchas and Pitfalls
- Default settings intentionally block behavioural analysis until dates, currency, reason eligibility, identifier semantics and evidence/exposure confirmations are supplied. General exports default off; a confirmed analysis still writes the mandatory evidence manifest under the configured interim directory.
- Filenames in `SOURCES` and explicit parsing formats must match the user's extracts; changing the config import changes roots, not filenames or ERP semantics.
- Product keys must be unique/non-null before joins. Missing amounts/items/classifications leave affected measures undefined; no annual order-count minimum or automatic currency/unit conversion is imposed.
- Notebook Python mirrors remain user-managed and were not inspected or modified.

### Modified and new Memories
- Updated `core` with the Phase 1 source location and current implementation boundary.
- Updated `conventions` with pre-exploration evidence persistence, unresolved-order gating and schema-preserving export guidance.

### Open or Unresolved
- Data-dependent P1.03–P1.18 outputs, actual extraction coverage, final temporal/suitability rules and Phase 2 recommendations remain pending.
- Discount assignment/overlap/unit feasibility and optional subgroup/quantity exploration remain deferred unless justified by an explicit analytical question.

## 2026-11-04 - GPT-6: Phase 1 feasibility review

### Session Summary
- Reviewed AGENTS.md, the plan, FUUCCE framework, Phase 1 backlog, data documentation, configuration and relevant Serena memories.
- Confirmed that all eight example CSV/Parquet pairs contain zero records and documented columns; the requested notebook is a zero-byte file.
- Implementation is feasible from the schema, but empirical Phase 1 completion requires populated data and user review. User requested assessment first and a pause before implementation.

### Changes & Findings
- No notebook, data, configuration or mirror changes. Added this handover and a Phase 1 backlog status note.
- Empty Parquet fields are strings: future parsing must validate dates/numbers explicitly and preserve identifier semantics.
- Exact observation dates, extraction coverage/filters, prior evidence exposure and unresolved eligibility treatments require explicit inputs or pending decisions.

### End-Session Status
- Branch: `feat/phase-1-data-understanding`; HEAD: `87d2b5d`. No commit or push performed.
- Pre-existing work: deleted notebook `.gitkeep`, untracked empty target notebook and eight untracked Parquet files; preserved.
- Read-only schema/row-count inspection used the project interpreter. No notebook execution or build performed.

### Next Step
- Await the user's response before implementing `src/notebooks/001_f_phase_1.ipynb` against P1.01–P1.18.

### Important Decisions with Justification
- Distinguish complete notebook implementation from empirical phase completion: header-only files cannot establish behavioural findings or preparation recommendations.
- Use `from config.example import CONFIG` with an explanatory comment and configured paths; private production execution remains user-managed.
- Preserve evaluation boundaries before behavioural exploration; do not invent extraction coverage or eligibility semantics.

### Gotchas and Pitfalls
- Missing coverage must not become zero activity; repeated header amounts must be counted once per consistent order, and currencies kept compatible.
- Monthly aggregation and two-to-four annual orders are exploratory orientations, not fixed inclusion requirements.

### Modified and new Memories
- Updated `core` to remove the stale claim that public notebook directories contain only `.gitkeep` placeholders.

### Open or Unresolved
- No Phase 1 checklist task marked complete. Empirical assessment, metadata clarification and final Phase 2 recommendations remain pending.

