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

## 2026-12-09 - Codex (GPT-6): Complete and review Phase 2 preparation

### Session Summary
- Implemented and researcher-reviewed FUUCCE Phase 2 for the public example-data workflow; P2.01–P2.19 and all eight framework completion criteria are supported.
- Established the primary A/B recorded-value policy, retained the existing customer-level evidence reservation, and published canonical orders, monthly profiles and linked quality records.
- Added Phase 2 snapshot targets and reconciled current project guidance while preserving historical Phase 1 findings and run artifacts. Phase 3 is the next research task.

### Changes & Findings
- Commit `1b22825`: Phase 2 notebook, schema-bound exports, synthetic verification, reviewed outputs, snapshots and aligned methodological specifications.
- Commit `9e46856`: reconciled completion/eligibility/conversion guidance, notebook metadata, AI disclosure and user-refreshed reports, archives and generated documentation.
- Final reviewed run: `20261209T185626Z-c75173e1`; researcher confirmation, phase completion and round-trip verification are True. This supersedes the earlier confirmed run references in the implementation history.
- Fixed a real-run join mismatch: Arrow Parquet text reloaded as object and changed a quality-table customer key from explicit string. Validate persisted assignments first, then normalise text dtypes before joins; the regression fixture exercises this boundary without running analytical cells.

### End-Session Status
- Branch: `feat/phase-2-data-preparation`
- Previous Handover HEAD: `70ad256bc007e2ef33184d7518f72b6e556f4a19`
- Handover HEAD: `9e46856777a9f32ae519ea838ac14b5a56ead88e`
- Push Status: User reports both commits pushed; HEAD matches the locally recorded upstream ref, with 0 ahead / 0 behind. No network refresh was performed.
- Working Tree Status: Clean before closure. This consolidated handover, backlog/reference updates and the new Serena memory are closure changes, not committed or pushed by the agent.
- Verification Status: During implementation, 23 standalone invented-fixture contracts and 69 allowed setup tests passed; documentation-generator tests were excluded under the user's execution prohibition. Final read-only inspection confirmed 13 ordered notebook code-cell executions without errors, 23 saved synthetic checks, ten run validations, 35 logged round trips and eight supported/reviewed criteria.
- Final artifact inspection independently verified all 38 CSV/Parquet/schema triplets, canonical monthly reconciliation, development-only report membership, unchanged evidence roles and current source/specification/input fingerprints. Current and archive output manifests each validate 102 payload entries; all twelve reusable artifact fingerprints match. Phase 2 quality and Phase 1 evidence current/archive snapshots match exactly.
- The agent did not execute analysis notebooks, access protected production roots, regenerate documentation or mirrors, or create commits.

### Next Step
- Start with P3.01–P3.04 in `BACKLOG.md`: load profiles together with linked quality and the unchanged evidence reservation, then specify development-only comparison windows, evidence support and detection inputs. Phase 1's 1/3/6-month diagnostics are not adopted detection parameters.

### Important Decisions with Justification
- Include otherwise eligible OR/A and OR/B orders with unchanged stored header amounts; exclude C. B membership is decided, but rejected-portion semantics are unknown. This supports a recorded-value analysis without claiming delivery or realised revenue; carry B limitations into later evidence and the separately reported Phase 6 B-exclusion sensitivity.
- Unknown rejection/processing eligibility withholds complete affected monthly measures and propagates into required aggregates. An eligible missing amount preserves count but withholds complete money. These cases must not become zero activity.
- Reuse the confirmed 2024-10-01 inclusive to 2026-10-01 exclusive coverage and original customer reservation. Relevant recorded in-window customer-currency pairs span all 24 months; no unobserved currency pair or customer tenure is inferred. Extraction timestamp remains explicitly unknown.

### Gotchas and Pitfalls
- Read canonical profiles with `processed/phase2_quality/current/` companions and the original Phase 1 reservation. Preparation covers fixed-policy assigned customers; tuning and exploratory outputs use development customers only.
- Phase 2 already performs schema-bound CSV-to-Parquet conversion. Do not overwrite its outputs using general interim/processed type inference. Private copies must explicitly change both the configuration import/check and `SOURCE_NOTEBOOK`.
- Snapshot targets are `phase2-outputs` and `phase2-quality`; canonical order/profile files are not included. Archive report links/manifests intentionally differ from current, while payload data remain unchanged. The preserved run record fingerprints canonical files at their original paths.
- Phase 1 retains its provisional B-as-unresolved assessment. Its different counts are historical evidence, not the current Phase 2 rule. Notebook Pylance forward-reference warnings for the test helper were reviewed; the full run defines its dependencies before calling it.

### Modified and new Memories
- New Serena memory `phase2_preparation_contracts`: durable population, quality/evidence, schema-preservation, private-copy and snapshot contracts for later phases; no customer findings or session history.

### Open or Unresolved
- No mandatory Phase 2 blocker remains for the accepted example-data scope. B amount semantics and extraction timing remain accepted limitations; one development month with unknown eligibility remains restricted. Optional P2.O1/P2.O2 are not required for completion.
- Detection, taxonomy, assignment, descriptions and final evaluation remain unimplemented. Preserve the final-evaluation boundary and predeclared B sensitivity; example-data results do not establish production findings.

---

## 2026-12-09 - GPT-6 / GPT-6.2: Finalize Phase 1 links and optimize AI session lifecycle

### Session Summary
- Corrected notebook and report links to follow the repository-root-based Markdown convention, including generated HTML and archived reports.
- Established a user-controlled session lifecycle with consolidated handovers, incremental Git-based session closure and selective context retrieval to reduce redundant work and token consumption.
- Introduced batch archiving for historical handover entries and reorganized the agent documentation.
- Phase 1's scientific decisions and researcher confirmation remain unchanged. The repository has transitioned to the Phase 2 feature branch.

### Changes & Findings
- Notebook report links now use `outputs/exports/phase1/current/phase1_report.md`; report table and image targets use complete repository-relative paths.
- Documentation conversion maps root-based image paths to their correct locations from generated HTML pages, preserving encoded names, queries, fragments and external URLs.
- The output snapshot command verifies its copied source, rebases archived report links, reconciles manifest byte counts and hashes, and rejects inconsistent manifests without replacing existing archives. Evidence snapshots retain exact-copy semantics.
- Updated the shared notebook template and README to establish consistent link conventions for later phases.
- Updated `AGENTS.md` with explicit session boundaries, one-time session initialization, session execution rules, incremental Git-based closure and a standardized handover template.
- Updated `HANDOVER.md` and `HANDOVER_ARCHIVE.md` with a batch archiving policy: at 30 or more entries, archive the oldest entries and retain the 10 most recent. Historical entries are preserved without rewriting or deletion.
- Moved 20 historical entries to `HANDOVER_ARCHIVE.md`, retaining the two most recent entries in `HANDOVER.md`.
- Improved Markdown heading hierarchy and direct section links across all three agent documentation files.
- Commit `b77f89c`: completed the Phase 1 data suitability assessment and reproducible analysis workflow on `main`.
- Commit `70ad256`: streamlined the session lifecycle and handover workflow, including the corresponding generated HTML documentation pages.

### End-Session Status
- Branch: `feat/phase-2-data-preparation`
- Handover HEAD: `70ad256bc007e2ef33184d7518f72b6e556f4a19`
- Push Status: Successfully pushed. Local and remote feature branches were synchronized at the recorded HEAD.
- Working Tree Status: Clean at the recorded HEAD. This updated handover entry remains uncommitted.
- Verification Status:
    - All 74 setup tests passed during the preceding link-correction work.
    - 17 targeted tests passed during development, including report links, generated HTML images, archive self-links and manifest reconciliation.
    - Notebook/code syntax, static link checks, data-free archive help and whitespace checks passed during the preceding implementation.
    - Reviewed the updated agent documentation, heading hierarchy, GitHub-style section anchors and archiving policy.
    - No additional automated tests or analytical executions were performed during the agent workflow revision.
- Phase 1 remains researcher-confirmed. Phase 2 implementation is the next development focus.

### Next Step
- Initialize the next session according to the Session Lifecycle in `AGENTS.md`.
- Confirm the status of the previously requested Phase 1 notebook rerun, output archive refresh and HTML documentation rebuild; do not repeat completed work unnecessarily.
- Continue Phase 2 using P2.01/P2.03/P2.05 in `BACKLOG.md` and the shared notebook template.
- Clarify partially rejected B-order amount semantics and missing rejection-status treatment before generating primary monthly profiles.
- Reuse the existing customer-level evidence reservation rather than creating a new split.

### Important Decisions with Justification
- All authored local Markdown destinations use repository-root-relative paths. Renderer-specific path adjustment belongs to the HTML converter.
- Archived report links must reference their own archived assets to prevent historical reports from silently displaying newer results. Manifest metadata must reflect the archived representation.
- Session boundaries are explicitly controlled by the user. Individual prompts, tasks, commits, reviews and context compaction do not end a session.
- Use the latest recorded `Handover HEAD` as the baseline for incremental Git comparisons. Review commit summaries and changed-file lists before inspecting individual diffs to avoid unnecessary context retrieval.
- Create exactly one consolidated handover per completed session. Update backlog status and durable Serena knowledge during session closure rather than after every individual task.
- Archive historical handovers in batches using deterministic file operations to minimize recurring maintenance and unnecessary model-context consumption.
- Keep Git responsible for technical change history, HANDOVER.md for session outcomes and rationale, BACKLOG.md for task status, and Serena memories for durable project knowledge.

### Gotchas and Pitfalls
- Previous notebook-relative link guidance is superseded by the repository-root-relative convention.
- Current and archived output reports are not necessarily byte-identical after link rebasing. Validate their respective manifests; evidence snapshots remain exact copies.
- Git history does not necessarily capture decision rationale, manual verification results or unresolved research questions. Supplement Git comparisons selectively with available session context.
- Read only the introductory instructions and latest handover entry during routine initialization. Consult historical entries only when specifically relevant.
- The recorded Handover HEAD identifies the committed reference state before subsequent handover documentation changes.

### Modified and new Memories
- Previous session: updated conventions, suggested commands and completion guidance concerning repository-root-relative links, HTML image handling and archive report/manifest rebasing.
- No Serena memory modifications were performed during the agent workflow revision. Session lifecycle and archiving rules are maintained in the authoritative agent documentation.

### Open or Unresolved
- Confirm whether the previously requested Phase 1 notebook rerun and output archive refresh have been completed.
- Phase 2 semantic prerequisites and preparation tasks remain as documented in `BACKLOG.md`.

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
