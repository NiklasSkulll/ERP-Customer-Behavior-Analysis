# Phase 2 preparation implementation plan

**Goal:** Prepare the documented order table and monthly customer-currency profiles without executing the analytical notebook during development.

**Architecture:** One self-contained source notebook with eight template sections. Definition-only helpers support invented-fixture verification independently of analytical cells. Existing Phase 1 sources, coverage and evidence assignments are validated and reused.

**Specification:** Project plan sections 8–9, FUUCCE Phase 2, data description and notebook template, with the researcher's December 9 decisions: include OR/A and OR/B using recorded header amounts; exclude C; preserve unknown rejection eligibility; use observed in-window customer-currency pairs over all 24 months; extraction timestamp unknown.

**Constraints:** Do not execute analytical notebook cells, inspect protected roots, modify Phase 1 or mirrors, regenerate documentation, commit, push or maintain session records/backlog routinely. Work in the existing user-selected feature branch and preserve its uncommitted handover and empty Phase 2 notebook. Technical verification uses only standalone definitions and invented inputs in temporary directories.

## Tasks and checks

1. **Align methodological specifications (P2.01/P2.03/P2.09).** Update only the consequential B-order policy in the plan, framework and data description. Record that delivery/non-rejected amounts are not established. Predeclare B-exclusion sensitivity before final evaluation; keep its execution in Phase 6. Do not rewrite historical Phase 1 findings.
2. **Implement pure preparation helpers (P2.04–P2.15).** Preserve strings/Decimal, unique headers and validated left joins. Produce exact canonical schemas, linked order eligibility and monthly quality, all 24 months per recorded in-window pair, strict null propagation and currency aggregates. Unknown eligibility withholds complete counts/totals; missing eligible amounts withhold only money. Write invented expectations first and verify against extracted definition-only code.
3. **Implement provenance and publication (P2.02/P2.16/P2.17).** Load existing reservation without resampling or rewriting; validate input hashes, manifest consistency and membership. Use schema-bound CSV-to-Parquet conversion in the notebook rather than unsafe prepared-stage inference. Stage verified outputs and canonical datasets, then replace with rollback. No automatic archive or unsupported snapshot command.
4. **Compose the eight sections (P2.01–P2.19).** Include preparation/feature specification, dynamic findings, development-only summaries and selected profile/order review, manual review flag initially False, phase report/run record/manifest, and evidence-linked completion checklist. Fixed preparation may cover all customers; exploratory displays and selections use development only. No detector, taxonomy, recency feature or evaluation execution.
5. **Verify and review.** Validate notebook JSON/schema and every code cell's syntax without execution. Independently exercise definition-only helpers with invented boundary cases: B/A/C/unknown, missing amounts, zero months, EUR/GBP, absent master/industry, conflicting headers/keys, leading zeros, all-null/empty exports, precision, reservation reuse/refusal and publication rollback. Run existing data-free setup tests. Check specification links and whitespace. Report technical verification separately from user-managed empirical execution and scientific confirmation.

## Review focus

- Unknown or unassignable orders must never silently become zero activity.
- B contributions remain identifiable through aggregates and sensitivity handoff.
- Reserved customer histories must not appear in development displays or influence selection.
- CSV/Parquet nulls, literal codes, leading zeros and exact money survive conversion.
- Failed publication must preserve the prior canonical files and complete current run.

## Implementation verification checkpoint

- Planning completed before implementation; no additional plan approval required by the researcher.
- Existing feature checkout retained because the user explicitly designated its untracked notebook for implementation; no extra checkout or Git changes are needed.
- No commits, phase-completion claims or routine backlog/handover/memory updates are part of this implementation.
- Implemented all five technical tasks in the source notebook and the three methodological specifications. At the implementation checkpoint the notebook contained 24 cells, all eight required sections and no saved execution/output.
- Verified 22 standalone invented-fixture contracts extracted from definition-only helpers, plus 68 existing setup tests. Excluded documentation-generator tests to respect the researcher's explicit execution prohibition. Notebook schema, every code cell's syntax, local authored link targets and `git diff --check` passed.
- Independent read-only code review found and prompted an additional approved-reservation equality check; its regression test passes. Final review reported no outstanding findings.
- At that checkpoint, manual execution and researcher review were still pending; the initial confirmation flag was False and review summaries were empty.

## Verified researcher-run outcome

- The user subsequently executed and reviewed run `20261209T183226Z-2f9a33d4`: 13 code cells completed without error, all eight completion criteria are supported, and researcher confirmation is True. The six summaries record the accepted restrictions.
- The post-run string-key join correction is covered by 23 invented-fixture contracts. Read-only artifact review verified all 38 CSV/Parquet/schema triplets, canonical reconciliation and the unchanged evidence reservation.
- Phase 2 output/quality archive targets were added afterward; all 69 allowed setup tests passed. Documentation-generator tests remained excluded. Snapshots and generated documentation were created by the user.
- Documentation consistency corrections do not revise the historical run artifacts or the accepted analytical policy. Future runs record their current source/specification fingerprints.
