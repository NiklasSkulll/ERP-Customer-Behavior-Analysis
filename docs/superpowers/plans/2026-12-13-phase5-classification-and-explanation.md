# Phase 5 classification and explanation implementation plan

> **For agentic workers:** Use superpowers:executing-plans inline. No commits, staging, analytical notebook execution, generators or archive updates.

**Goal:** Implement full-register, codebook-conformant assignment and deterministic evidence-based descriptions, ready for manual researcher review.

**Architecture:** Pure functions in definition-only cells of the Phase 5 source notebook consume verified Phase 3 evidence and the released Phase 4 artifacts. Per-condition traces drive structured description components and English text. Presentation, publication and review gates are separate.

**Tech stack:** Existing Python, pandas, Decimal, PyArrow, nbformat and unittest environment; no dependencies added.

**Spec:** FUUCCE sections 5.1–5.5, BACKLOG P5.01–P5.18, notebook template, released Phase 4 handoff; the researcher approved the recommendations in this conversation on 2026-12-13.

## Approved design and global constraints

- Primary logical label space contains all five types. Evaluate ACT_DOWN directly even when ACT_ZERO matches; retain implication and suppress duplicate parent display only.
- Compact English descriptions plus linked mandatory evidence tables; state the other dimension's assessability/nonqualification for single-dimension assignments.
- Describe measurements and executed criteria only. Do not infer customer motives, causes, churn, revenue, business attributes or future behaviour. Literature motivates the method, not unsupported customer interpretations.
- Preserve phase1–4 sources/results, the existing reservation, actual feature windows, four criteria outcomes and exact arithmetic. No new calibration or thresholds.
- Reuse definition-only Phase 4 helpers through a fingerprint-bound loader, never execute upstream orchestration. Preserve the legacy codebook hash's CALIBRATION_TASK None representation explicitly.
- Only development inputs for analysis; only invented fixtures for agent execution. Protected roots are forbidden.
- Implementation in src/notebooks/005_C_phase_notebook.ipynb, tests in setup/tests/test_phase5_contracts.py. Raw mirrors and generated documentation remain user-managed.
- Existing feature branch and empty untracked notebook are the intended workspace. Work in place without modifying Git configuration or unrelated files. No session closure maintenance.

## Review focus

1. A direct reference-event interface must not require rerunning the detector or treat reference labels as algorithmic outputs.
2. Missing required rows/keys are technical errors; analytically unavailable values are indeterminate.
3. Different metric windows cannot be combined into one count-total-average identity.
4. Review or source changes must invalidate release without rewriting older artifacts.
5. Every rendered claim must have a source; data interpretations must not silently become customer-level assertions.

## Task 1: Evidence and classification contracts — P5.01–P5.08

Produces load_phase5_inputs(data_dir, output_dir, expected), classify_events(evidence, book, specification, helpers), reconcile_labels(outcomes, relationships).

- [x] Write failing invented-fixture tests for library availability, five outcomes per event, boundaries, null vs zero, membership, unsupported currencies, hierarchy and exact legacy fingerprint compatibility.
- [x] Run .venv/bin/python -B -m unittest discover -s setup/tests -p test_phase5_contracts.py -v; confirm missing-function failures.
- [x] Implement definition-only loading, provenance checks, condition traces and all-event accounting. Validate gates with exact Phase 3 cross multiplication, preserving selected comparisons.
- [x] Re-run tests; verify deterministic output and failure isolation without swallowing integrity errors.

## Task 2: Description records and realisation — P5.09–P5.12

Consumes Task 1 outcomes/traces; produces describe_events(results, evidence, versions, policy), validate_descriptions(bundle).

- [x] Add failing tests for actual windows, count/month vs totals, zero averages, missing money, no labels, parent suppression, claim links and prohibited unsupported claims.
- [x] Implement content selection, components, evidence tables and English rendering from the same structured records. Keep all core measures in evidence, average descriptive and anchor-scoped.
- [x] Verify numeric rounding and deterministic rendering, including empty inputs and difficult Decimal ranges.

## Task 3: Publication, review and method freeze — P5.13–P5.18

Consumes Tasks 1/2; produces review bindings, completion checks, staged reports and CSV/Parquet artifacts, versioned pending/frozen method handoff.

- [x] Add failing tests for schema-preserving exports, empty tables, stale review/source bindings, false release, manifest integrity and rollback using temporary invented trees.
- [x] Implement eight notebook sections, development probe reconciliation, review templates, scientific summaries, compact displays, report and manual execution instructions.
- [x] Freeze code/configuration/content policy and upstream references separately from research confirmation. No held-out processing; Phase 6 reuses pure functions through the same evidence contract.
- [x] Run notebook schema/syntax checks and the permitted utility suite, excluding documentation-generator tests and the notebook-export test. Do not execute analysis orchestration.
- [x] Obtain one read-only fresh-context code review; fix material issues with regression tests and rerun affected checks. Report actual verification and remaining manual review.

## Execution record

- Planning complete. Researcher explicitly authorized implementation without another plan approval.
- Commits/staging, worktree setup and automatic skill bookkeeping that would alter Git configuration are omitted under the repository/user instructions. Progress is recorded here; no handover or backlog maintenance.

+- Task 1 complete: full-register classifier, four outcomes, exact gate reconstruction, hierarchy and error/contract checks verified with invented fixtures.
+- Task 2 complete: structured descriptions, per-component sources, actual windows, descriptor roles and consequential restrictions verified with invented fixtures.
+- Task 3 complete: eight notebook sections, versioned staged exports, review/freeze gates and manual instructions implemented. No analytical run performed.
+- Fresh read-only reviewer identified anchor/average, feature-value, AAD, review/operational binding, upstream-case and follow-up gaps. Material findings were fixed with failing regression tests followed by passing checks; no re-review was dispatched.
+- Final corrections also retain explicit skipped-condition states and derive the prose evidence minimum from executed traces instead of a separate hard-coded threshold.
+- The notebook's own definition-only invented-test runner passed all 41 Phase 5 tests. Notebook schema, every code-cell syntax, eight sections, local links, unexecuted state and new-file whitespace checks passed.
+- Ruling: technical input failures abort the new publication and preserve preceding current outputs rather than being converted to ordinary nonmatches. This avoids scientifically misleading results; malformed inputs must be corrected before a new run can publish.
+- Ruling: final review binds actual notes, reviewer identities and scientific summaries; operational code is bound separately from four editable review inputs. Updated final prose therefore needs its current final binding, without circular invalidation of the underlying method.
+- No deferred review findings. Empirical execution, full-register result verification and researcher sign-off remain outstanding and are deliberately not marked complete here.
- Final permitted utility/dependency/contract suite: 189 tests passed; six documentation-generator tests and one notebook-export test explicitly excluded. Final Bash syntax and Git whitespace checks passed. No staging, commit, push or session handover.
