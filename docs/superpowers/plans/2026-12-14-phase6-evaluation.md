# Phase 6 evaluation implementation plan

> **For agentic workers:** Use `superpowers:executing-plans` for inline implementation, with definition-only invented-fixture tests. The user's original instruction authorizes implementation immediately after planning; no further technical-plan approval is required. Do not commit, stage, push, execute analytical notebooks, generate mirrors/docsite, or create archives.

**Goal:** Implement the confirmed independent evaluation protocol without changing the frozen Phase 1–5 method or consuming reserved evidence during agent verification.

**Architecture:** One source notebook with eight standard sections and import/function-only `phase6-library` cells. Explicit execution modes separate readiness, blind history review, reference-event review, disclosure, description review and final assessment. Researcher input files are immutable after sealing; amendments and adjudication remain separate.

**Tech stack:** Existing Python 3.12 environment, pandas, numpy, Decimal, pyarrow, matplotlib, unittest; no dependency changes.

**Spec:** [Confirmed evaluation protocol](docs/superpowers/plans/2026-12-14-phase6-protocol.md), the user-supplied Phase 6 specification and its subsequent chat approval, project plan/framework/notebook template.

## Global constraints

- Preserve frozen notebooks, bound documents/tests and all canonical data. Only `src/notebooks/006_E_phase_notebook.ipynb` and new Phase 6 tests/docs change.
- Public notebook imports `from config.example import CONFIG`; production execution stays user-managed.
- Never traverse `src/.notebooks/`, `data/data-prd/`, `outputs/.exports/`.
- Only definitions execute in agent tests, using invented inputs and temporary trees. Final seeds and actual reserved histories never execute here.
- Existing feature branch: `feat/phase-6-evaluation`; preserve the existing empty untracked Phase 6 notebook. Work in the user's checkout; no dataset/environment copying or incidental Git operations.
- Protocol approval is already supplied in chat on 2026-12-14; outcome reviews, disclosure permission and completion approval remain absent.
- Preserve original publications in immutable run directories; `current/` is a replaceable verified view. This is run provenance, not automatic archive/snapshot creation.

## Review focus

1. A Run All cannot advance from blind preparation to results without separately supplied, content-bound release inputs (Task 2).
2. Empty/null-only tables, no events and unsupported comparisons retain schemas and explicit NA/failure states (Tasks 3, 5, 6).
3. Independent reference events enter the frozen classifier without detecting/choosing their windows or fabricating manual labels (Task 4).
4. B exclusion preserves the history universe, unresolved eligibility and zero-vs-missing semantics (Task 6).
5. Publication/review corrections preserve prior results and invalidate dependent receipts (Tasks 2, 7).

## File ownership

- Create protocol Markdown/JSON beside this plan: confirmed scientific contract and canonical hash material.
- Implement all analytical definitions/orchestration in `src/notebooks/006_E_phase_notebook.ipynb`.
- Create `setup/tests/test_phase6_contracts.py`: only tagged definitions plus invented fixtures.
- Create `docs/superpowers/plans/2026-12-14-phase6-researcher-guide.md`: executable staged researcher instructions.
- Do not update BACKLOG/HANDOVER/memories or snapshot mapping as routine implementation maintenance.

## Task 1: Protocol and integrity contracts — P6.01–P6.04

Interfaces: `evaluation_protocol() -> dict`, `canonical_digest(value) -> str`, `verify_protocol(protocol, expected_hash) -> None`, `verify_freeze(root, protocol) -> dict`.

- [x] Write `test_protocol_changed_configuration_rejected`, `test_protected_reference_rejected`, `test_definition_loader_rejects_statements`; run and observe missing interface failures.
- [x] Add confirmed JSON contract, version/approval provenance, fixed method identity and 27 scenario definitions. Pin protocol hash independently in notebook configuration.
- [x] Validate Phase 1–5 run linkage, reservation files, all Phase 5 inputs/reusable artifacts/manifest, authored/operational/library fingerprints, codebook and assessment bindings before behavioral loads. No full upstream analytical loader.
- [x] Run `.venv/bin/python -B -m unittest discover -s setup/tests -p test_phase6_contracts.py -v`; expect passing Task 1 tests.

## Task 2: Immutable review stages and selection — P6.02, P6.10, P6.14, P6.20

Interfaces: `select_histories(profiles, quality, manifest, seed, per_stratum=3) -> (DataFrame, DataFrame)`, `seal_review(directory, binding, actor) -> dict`, `verify_receipt(directory, binding) -> dict`, `require_release(mode, receipt, approval) -> None`.

- [x] Test cross-currency selection, underfilled strata, unavailable customers, stale/empty/tampered reviews and explicit release from a previous stage.
- [x] Implement disjoint quality/activity strata, stable seeded ranks and all-currency inclusion; output twelve primary customers or the available remainder, without detector calls. Keep diagnostic selection separate and capped at four.
- [x] Store editable forms outside generated current outputs; sealing copies exact submitted bytes to an immutable hash-addressed bundle with reviewer/time/protocol/evidence binding. Preserve amendment/adjudication records separately.
- [x] Make each execution mode perform one stage only. Missing reviews remain pending; no affirmative input is generated automatically.
- [x] Run focused tests; expect all stage/selection contracts green.

## Task 3: Generator, matching and detection metrics — P6.05–P6.09

Interfaces: `generate_history(scenario, realization, role, protocol) -> (DataFrame, DataFrame)`, `match_events(references, detections, tolerance=2) -> DataFrame`, `detection_scores(matches) -> dict`, `run_benchmark(context, protocol, role) -> dict[str, DataFrame]`.

- [x] Test invented-only seed separation, compound-profile consistency/zero/missingness, independent DGP references and prohibition of final seeds in tests.
- [x] Test greedy counterexample, maximum cardinality then minimum distance, deterministic ties, interval references, empty inputs and context isolation.
- [x] Implement generator and 27 explicit scenarios; reuse frozen `detect_changes` unchanged. Benchmark retains all references, comparisons, events, links/features, statuses and per-realization failures.
- [x] Store tolerance-specific scores, duration/assessability denominators, event-level counts and realization-level Monte Carlo uncertainty. Separate stress/gradual/edge/weak groups; no overall arbitrary score.
- [x] Run invented tests only; never invoke final/pilot benchmark orchestration during agent verification.

## Task 4: Reference-event adapter and classification review — P6.10–P6.16

Interfaces: `reference_evidence(history, references, specification, helpers) -> dict`, `classification_scores(references, outcomes, assignments) -> dict[str, DataFrame]`, `validate_reference_reviews(forms, selection) -> None`.

- [x] Test ACT_ZERO parent/direct semantics, partial references, definite empty sets, positive-reference abstention, malformed windows and missing/non-applicable outcomes.
- [x] Build comparisons at researcher-specified windows using frozen comparison measurements, never selecting windows through detection/consolidation. Independent labels stay manual; adapter-generated gate measurements are explicitly operational evidence, not ground truth.
- [x] Require five outcome references per event, substantive evidence notes and separate taxonomy judgments. Fully unknown references remain valid but unscored.
- [x] Test direct classifier with invented independent evidence and compare to independently specified expectations. Keep four original outcomes and explicit reference/prediction abstention diagnostics.

## Task 5: Claims, required items and descriptions — P6.04, P6.17–P6.19

Interfaces: `description_scores(descriptions, claims, items) -> dict[str, DataFrame]`, `numeric_claim_matches(actual, expected, kind) -> bool`, `validate_description_review(...) -> None`.

- [x] Test false/unsupported/misleading/unassessable claims, missing outputs, zero denominators, partial items, exact half-up rendering, wrong units and omitted three-measure evidence.
- [x] Require independent pre-text required items and post-text atomic claim coverage attestations; record exact spans, evidence references, reviewer, status and error codes. Never generate affirmative manual judgments.
- [x] Report micro claim/item counts and per-description results separately for short text and linked evidence; generation failures and missing outputs remain in inventory.

## Task 6: Workflow and sensitivities — P6.20–P6.23

Interfaces: `evaluate_histories(history, context) -> dict`, `exclude_b(orders, eligibility, start, end, coverage, universe, helpers) -> dict`, `compare_runs(primary, alternative) -> dict`.

- [x] Test zero-event histories and propagation distinctions, B count/total/average/quality reconstruction, all-B histories, unresolved orders, and event IDs changing across variants.
- [x] Run full held-out pipeline only after bound references and explicit disclosure; reference-only classification remains a separate lane.
- [x] Rebuild alternative population using frozen Phase 2 preparation definitions with B rows marked excluded, retaining original orders/history universe. No canonical write. Keep unknown eligibility unresolved.
- [x] Compare primary and B variants by history/timing and membership overlap; report added/lost/shifted/split/merged outcomes and labels/descriptions. Matching ±1/±3 changes scoring only.

## Task 7: Publication, figures and completion — P6.24–P6.27

Interfaces: `publish_stage(context, tables, payloads, stage, protocol) -> Path`, `completion_status(evidence, assessments, final_review) -> DataFrame`.

- [x] Test typed CSV/Parquet/null/Decimal/leading-zero round trips, immutable original results, replacement rollback, stale receipt rejection and impossible premature completion.
- [x] Use existing exact export definitions, explicit schemas and decimal-text metadata; preserve verified run directories, staging rollback and manifests. Never overwrite editable/sealed references.
- [x] Add scenario metric/assessability, classification counts and description count plots with NA handling; blind plots show only histories/quality.
- [x] Add actual main/SQ1–SQ4 question text and required structured researcher interpretation. No prefilled empirical conclusion; require all seven framework criteria or explicit infeasibility/consequences and final researcher confirmation.
- [x] Write practical guide with modes, files, permitted views, required attestations, release inputs and feedback requests. Manual snapshots stay researcher-managed; no new snapshot command until explicitly supported.
- [x] Validate notebook schema, syntax, tagged definition purity, permitted Phase 6 tests and appropriate predecessor contract regression checks. Exclude all generator/notebook-export execution tests.

## Execution record

Implementation/test results and rulings are recorded here as observed; this is not session handover or backlog maintenance.


### Observed implementation outcome — 2026-12-14

- Tasks 1–7 implemented in the source notebook; the existing empty target was populated, not replaced with an unrelated architecture. No predecessor source, bound test/document, canonical dataset or reservation changed.
- Researcher explicitly approved the separate Phase-6-only role-access adapter in chat. An AST assertion and invented comparison test verify unchanged scientific comparator body/results. Evidence partitions are never rewritten.
- Additional pre-text operational-item sealing closes the gap between independent reference items and subsequently disclosed automatic events. All declared initial item links resolve before sealing and keep stable aliases afterward.
- 39 Phase 6 invented-fixture contracts passed, including staged disclosure, empty/no-event tables, all-failed fixture benchmark, original-review preservation, exact percentage scaling, B-only/unresolved histories, cumulative diagnostic cap and publication rollback. No final/pilot seed was consumed by agent tests.
- 120 unchanged Phase 3–5 contract tests passed. Notebook schema, every code-cell syntax and new-file whitespace checks passed; all ten code cells remain unexecuted with no saved outputs.
- The new metadata-only freeze verifier passed against the allowed existing publication. It validates the frozen chain/reservation/release without loading reserved behavior. The historical Phase 4 input list contains one identical repeated reference; conflicting repeats are rejected, identical frozen entries are retained.
- Whole-change reviewer findings were addressed: benchmark manifests/implementation identity and actual successful processing; full taxonomy/workflow review coverage; stable item-source links; empty assessment schemas; fraction-to-percentage scaling. Reviews used source and invented checks only.
- Run provenance is immutable under `phase6/runs/`; editable/sealed reviews are separate. No automatic archive or snapshot target is added; the guide states that the current snapshot CLI has no Phase 6 target.
- The actual controlled/held-out evaluations, researcher references, final scientific interpretation and completion confirmation remain unperformed. Default mode is readiness. No commit, staging, push, handover, backlog/memory maintenance, docsite/mirror/archive execution occurred.

### Rulings and retained limits

- Preserve the original customer's role; adapt exactly the historical development-only function guard, as separately approved, rather than relabel held-out rows as development.
- Phase 2 definition loading extracts imports/functions and only its literal profile/quality schema constants. Its tagged cells also contain other constants; they are not executed as orchestration.
- Python 3.12 CSV QUOTE_NOTNULL plus Arrow quoted-string handling preserves the distinction between an empty logical label set and a missing value while retaining semicolon/UTF-8 conventions.
- Missing-amount simulation applies only where orders exist; known zero-order months retain zero total and undefined average. This implements the confirmed consistency rule rather than manufacturing a missing order amount.
- Final assessment cannot silently certify an all-failed controlled benchmark or an absent reference assessment. No usable label reference requires explicit infeasibility/consequence assessment; missing controlled execution remains blocking.
- Manual semantic correctness, taxonomy validity and claim-inventory completeness still require actual researcher judgment. Source-level review and invented software tests cannot establish empirical effectiveness, comprehensibility or generalization.
