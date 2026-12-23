<div align="center">

# Backlog

This backlog turns the six-phase FUUCCE workflow into ordered, trackable tasks for completing the bachelor's thesis investigation. The project plan defines the scope and evaluation commitments; the framework defines the procedures, required outputs and phase-completion criteria.

</div>

---

Use the [project plan](docs/project/bachelor_thesis_project_plan.md) as the source of truth for scope, objectives and evaluation, the [FUUCCE framework](docs/framework/fuucce_framework.md) for phase procedures, outputs and completion criteria, the [data description](docs/project/data_description.md) for raw and target schemas, and the [notebook template](docs/project/notebook_template.md) for the shared notebook structure.

Work through the core tasks in order. Task IDs support progress references; check an item only when its output and verification are available. Development may return to earlier phases, but affected decisions and outputs must then be revised and regenerated. Optional refinements are not phase-completion requirements and must not delay the complete core workflow and its evaluation.

Agents implement and verify with fully synthetic fixtures and public source notebooks. Production-dependent inspection, execution and real-case review are user-managed work in the private environment. Do not record production data, derived findings or private case identifiers in this public backlog. Use `CONFIG.data_dir` and `CONFIG.output_dir`, preserve original extracts, and follow the framework's CSV-to-Parquet workflow for reusable tables.

### Shared requirements for every phase

The [shared notebook template](docs/project/notebook_template.md#shared-implementation-conventions) also defines implementation conventions for Parquet prerequisites, evidence reuse, compact inline output, relative paths, staged current/archive publication, schema/null preservation, researcher review and manual completion. Apply its [execution checklist](docs/project/notebook_template.md#completion-and-manual-execution-checklist) when implementing later phases; do not copy Phase 1-specific policies or assume unsupported archive targets exist.

The investigation covers 24 months of sales-order header information. The core measures are `ORDERCOUNT`, `TOTALORDERNETVALUE` and `AVGORDERNETVALUE`; industry provides context. Product, assortment, quantity, price-condition and discount analyses are outside scope, including the optional tasks below. The raw item identifier supports structural checks only. Monetary comparisons keep EUR and GBP separate, and recorded net order values are not automatically realised revenue.

Maintain one reproducible source notebook per phase in `src/notebooks/`, using the example configuration and the template's configuration-import setup. Keep these eight main sections in order, adding phase-specific subsections and explaining any non-applicable items:

1. **Purpose and context:** Phase purpose, relevant research questions, expected results and framework reference.
2. **Inputs and prerequisites:** Required data, preceding outputs, versions, observation period, preparation status and development/evaluation evidence role.
3. **Configuration:** Explicit `from config.example import CONFIG`, configured paths, relevant parameters and random seeds where applicable.
4. **Execution:** Reproducible phase procedures with brief methodological justifications in Markdown cells.
5. **Validation of results:** Data, plausibility, computational and methodological checks, including failed checks and their resolution or consequences.
6. **Findings and decisions:** Results, interpretation, adopted rules and rationale, limitations and unresolved questions.
7. **Exports and report:** Saved artifacts, the phase report and information about the execution run, including versions.
8. **Completion and handoff:** Evidence for the phase's completion criteria, open issues and specific inputs required for the next phase; Phase 6 records the final research-question assessment and remaining limitations.

Apply these requirements within each phase's deliverable and completion tasks. Code cells contain execution and checks; Markdown cells explain methods and interpretation. Source-notebook implementation checks alone do not establish empirical completion. Public source notebooks use example data; automated checks use invented fixtures.

Load reusable tables from Parquet. Export new or updated datasets as UTF-8, semicolon-separated CSV with string identifiers, `YYYY-MM-DD` dates, decimal-point monetary values and empty missing fields, then convert to Parquet with an explicit schema where required. Phase 2 performs schema-bound CSV conversion and reload verification inside its notebook; do not overwrite these outputs with inferred conversion. The general converter requires `--folder {raw,interim,processed}` and `--update` when refreshing; user-run production conversion additionally uses `--prd`. Retain both formats, verify schema/values/missingness after reloading, and save through the configured paths.

---

## Phase 1 - Familiarise yourself with the data and assess its suitability

**Status: completed and reviewed (2026-12-08).** Current reviewed run `20261208T224414Z-318f2659` supersedes the earlier presentation run `20261208T213309Z-5ad1c04b`. The researcher confirmation is True; all seven criteria and both validation summaries pass, and all 13 code cells ran without error. The interval is 2024-10-01 inclusive to 2026-10-01 exclusive with all 24 months covered by explicit user confirmation. Current/archive payload integrity was verified across 90 entries each; archived report links and reconciled report/manifest bytes intentionally differ. The persistent customer-level evidence reservation is unchanged.

**Historical Phase 2 handoff:** Phase 1 treated nine B orders and one unknown-status order in the development interval as unresolved, restricting ten monthly rows. Phase 2 subsequently adopted B inclusion using recorded amounts, retained the B semantic limitation and kept the unknown-status month unassessable. The old Phase 1 counts describe its provisional population; they are not the current Phase 2 eligibility rule. Reuse its original evidence reservation rather than resampling.

### Completed implementation and verification

- [x] **P1.T1 - Converter/notebook input compatibility:** Raw conversion preserves identifiers/codes and exact monetary/date text. Invented-fixture checks cover conversion through notebook preparation, leading zeros, literal codes, missingness and high-precision amounts. Exact-row duplicates are reported explicitly and conflicting reference keys fail. The user refreshed raw Parquet and completed the notebook successfully; original CSVs remain preserved.
- [x] **P1.T2 - Assessment presentation:** Verified the final executed figures and tables: exact observation bounds, point markers, unavailable-series labels, recorded/excluded/unresolved annotations and nullable integer gap lengths. Three regression tests cover invented edge cases and CSV/Parquet null/schema preservation. No em-dashes in notebook source; final current/archive figures are refreshed.
- [x] **P1.T3 - Current outputs and manual snapshots:** Implemented `phase1/current/{tables,figures,artifacts}`, report/run record, whole-folder replacement with rollback, manifest inventory and persistent `phase1_evidence/current/`. The manual archive script requires a target and explicit overwrite for an existing archive. Payload integrity checks passed. Output report links and corresponding manifest hashes are rebased for archive; evidence snapshots retain exact-copy semantics.
- [x] **P1.T4 - Focused assessment figures:** Four figures are implemented and exported, including customer activity/concentration and monthly eligibility detail. Counts combine currencies only with each order counted once; money remains separate. All four figures were reviewed, including the final corrected time-series panels.
- [x] **P1.T5 - Findings and agreed decisions:** Section 6 contains explained recommendations and dynamically generated findings. All six review summaries are populated and the researcher sign-off is True. Sparse customers remain included; supplied extraction information, measure restrictions and Phase 2 actions are recorded without guessed metadata.

- [x] **P1.T6 - Confirmed analysis-interval coverage:** All 24 months from October 2024 through September 2026 are covered based on explicit user confirmation. The final run carries that declaration into its assessment and handoff, keeping unresolved eligibility and missing-value restrictions separate. Covered/unknown fixture workflows pass.
- [x] **P1.T7 - Consistent example-data terminology:** Aligned documentation, source notebook, utility help and Serena guidance; canonical preparation details are in the data description. Authored/generated text audits and relevant isolated checks passed.
- [x] **P1.T8 - Notebook purpose and review instructions:** The first Markdown cell explains example data, the ERP schema and run-specific findings. Section 6 documents review, confirmation, full rerun and completion-checklist inspection. The final run records the user's review and completed criteria.
- [x] **P1.T9 - Compact notebook output:** Reports appear as links; detail previews show up to eight rows with total counts. Full exports retain technical inventories/validation detail. Figures, findings, decisions, open issues and completion remain visible. Explicitly displayed figures are closed to avoid duplicate rendering.
- [x] **P1.T10 - Portable path output:** Notebook messages, reports and run records use repository-relative paths with functional report links. The final user-run exports and snapshots retain this format. Path/workflow tests validate metadata, display, links and artifact checksums.
- [x] **P1.T11 - Independent review-state test fixtures:** Snapshot workflow tests explicitly configure the unreviewed fixture state and subsequently test confirmation. The coverage test no longer assumes a particular source review flag. All 72 tests pass through ordinary unittest discovery without an external notebook-copy workaround.
- [x] **P1.T12 - Repository-root Markdown links:** Corrected notebook/report destinations, HTML image resolution and archive report rebasing with reconciled integrity manifests. Template/README describe the consistent convention and intentional metadata differences between current/archive. The user refreshed the output snapshots and generated documentation; Phase 1 current/archive integrity is verified. Later Markdown source corrections require a user-managed documentation rebuild; evidence content is unchanged.


**Final Phase 1 findings under its provisional policy:** 10,000 consistently represented orders and 410 ordering customers; no conflicting headers, parse issues or unmatched customer-master assignments. The evidence manifest reserves 83 customers for evaluation and 327 for development. Within the declared interval, 312 development customers have 7,021 recorded orders: 6,936 eligible, 75 excluded and ten unresolved. Of 7,488 monthly profile rows, 7,478 have complete order counts and net totals. Undefined averages mainly reflect zero eligible orders, with unresolved rows kept distinct. Sparse customers, missing optional context and the isolated GBP history remain explicitly represented with their limitations. These are preparation/suitability findings, not detected changes or established taxonomy types.

### Inspect the datasets and verify their meaning

- [x] **P1.01** Review the current plan, framework, data description and notebook template; confirm the main question, SQ1–SQ4, three core measures, header-based 24-month scope and required extraction information.
- [x] **P1.02** Establish the Phase 1 source notebook with the template's eight sections, explicit example configuration, fully synthetic fixtures, reproducible Parquet loading and configured artifact paths without changing original extracts.
- [x] **P1.03** Inventory the order header/item extract, customer master, order-reason mapping and industry mapping. Record available extraction information, source formats, filters, coverage, row/column counts and row meaning; distinguish documented facts, observed properties, assumptions and unresolved questions.
- [x] **P1.04** Check required fields, observed types, string identifiers and leading zeros, missing-value representations, distinct orders/items/customers and duplicate `SALESORDER`/`SALESORDERITEM` combinations.
- [x] **P1.05** Check repeated header consistency within each `SALESORDER`, once-per-order retention of `TOTALNETAMOUNT`, customer/lookup key uniqueness, expected join cardinalities and unmatched or conflicting assignments. Do not conceal conflicts by selecting an arbitrary item row or treat missing descriptions/industries as invalid orders.
- [x] **P1.06** Assess order dates, extraction gaps, incomplete calendar months, document types, processing/rejection statuses, order reasons, currency distributions and net-amount availability. Record unusual codes and large, zero or negative amounts as investigation flags, not automatic exclusions.

### Reserve evaluation evidence before behavioural exploration

- [x] **P1.07** Reserve final-evaluation evidence before behavioural exploration or selection of windows, thresholds or types. Start with customer-level separation, keeping all currencies of one customer together; justify any temporal alternative and address shared observations and overlapping windows.
- [x] **P1.08** Record evidence roles, prior exposure, independence limitations and how boundaries will be enforced. General structural checks may cover the extracts; behavioural exploration and empirical rule/parameter choices use development evidence only.

### Assess coverage, core measures and comparison support

- [x] **P1.09** Establish exact 24-month boundaries and coverage from extraction information and `SALESORDERDATE`. Explore development evidence from monthly overall summaries to industry summaries, customer histories and selected orders, separating the recorded-order inventory from provisionally eligible summaries and showing excluded/unresolved orders and missing amounts. Keep EUR/GBP monetary summaries separate and include unknown-industry customers.
- [x] **P1.10** Assess frequent and sparse customer histories, active periods, first/last observed orders, gaps and support for reference/subsequent comparisons. Do not infer acquisition or coverage from first/last purchases or require activity every month/year, recent/later purchases, complete industry information or an aggregate industry change.
- [x] **P1.11** Assess calculability and interpretation of `ORDERCOUNT`, `TOTALORDERNETVALUE` and `AVGORDERNETVALUE`. Check distinct-order counting, repeated header amounts, currencies and missing amounts; establish where counts remain available but monetary totals/averages do not. Record their mathematical dependence.
- [x] **P1.12** Build provisional monthly customer-currency views where useful, keyed by `CUSTOMER_ID`, `PERIODSTART` and `TRANSACTIONCURRENCY`, with month-start dates. Monthly storage is fixed; assess support for comparison windows spanning one or more months. Keep provisional eligibility, zero eligible activity, uncertain coverage and unresolved statuses distinct.
- [x] **P1.13** Use focused tables/graphics to examine support, measure validity, selection effects, incomplete periods, missing monetary information and large-order dominance. Include ordinary and difficult development histories; aggregate movements are context, not a prerequisite for customer inspection or proof of individual change.

### Consolidate outputs and complete the phase

- [x] **P1.14** Recommend Phase 2 treatments for observation boundaries, incomplete/uncovered months, duplicate/conflicting headers, codes/statuses, partially rejected orders and their amounts, missing fields/mappings, unusual values and relevant customer-currency histories. Record evidence, rationale, decision status and expected effects, separating provisional exploration from adopted preparation rules.
- [x] **P1.15** Identify blockers to trustworthy core measures/comparisons and give each a concrete next action, especially ERP clarification of partially rejected amounts. Keep exploratory patterns distinct from automatic events and established types; the definitive interim table and profiles belong to Phase 2.
- [x] **P1.16** Consolidate the six required outputs within the template: structural inventory, coverage/eligibility assessment, focused exploratory findings, measure/suitability assessment, preparation decisions/open issues and evidence-use record. Include the phase report, run references and configured exports.
- [x] **P1.17** Verify reproducibility from declared inputs, header/join checks, provisional rules, conversions and traceable figures/tables; record failed checks and restrictions and provide reusable preparation procedures for Phase 2.
- [x] **P1.18 - Completion check:** Verify the shared notebook requirements and framework criteria: understood source granularity/relationships, documented quality/codes/coverage, three assessed core measures, distinguishable recorded/provisional/excluded/unresolved orders, comparison-support assessment, reserved evidence and actionable Phase 2 recommendations.

### Optional refinements after the core assessment

- [ ] **P1.O1 - Optional:** Examine ordering intervals or recency at a stated reference date where adequate observation supports a specific unresolved question; keep these descriptions separate from required profile columns.
- [ ] **P1.O2 - Optional:** Add more detailed industry or activity-group summaries where they address an identified limitation without expanding the selected data scope.

---

## Phase 2 - Use ERP data to prepare customer profiles

**Status: completed and researcher-reviewed for example data (2026-12-09).** Verified final run `20261209T185626Z-c75173e1` has confirmation True, all eight completion criteria supported, 23 invented-fixture checks and ten current-data validation checks passing, and all 13 code cells executed without errors. All 38 CSV/Parquet/schema triplets agree; current/archive integrity was verified across 102 payload entries each. Canonical interim orders, monthly profiles and linked quality evidence are available for Phase 3. Session-closure review reconfirmed all six required outputs and eight completion criteria against the framework, including canonical reconciliation, source/evidence fingerprints and matching current/archive run references. Phases 3–6 have since been completed; all mandatory phases are now confirmed within their recorded limits. Optional P2.O1/P2.O2 are not completion prerequisites. Snapshot targets are `phase2-outputs` and `phase2-quality`; canonical order/profile files are not included in those snapshots.

**Adopted preparation and restrictions:** Reuse Phase 1 run `20261208T224414Z-318f2659`, its unchanged customer reservation and the confirmed October 2024–September 2026 coverage. Include otherwise eligible OR/A and OR/B orders with unchanged stored amounts; exclude C. B amount semantics and extraction timestamp remain explicitly unknown. The development interval contains 6,945 eligible orders, 75 excluded and one unresolved; nine included B orders affect nine monthly rows. Of 7,488 profile rows, 7,487 have complete counts/totals. One February 2025 customer-month and affected broader aggregates remain unavailable because eligibility is unresolved. These restrictions were accepted by the researcher; none establishes delivery or realised revenue. Phase 6 has separately compared the fixed primary policy with B exclusion on the reserved selected example customers; the unknown B semantics remain unresolved.

### Finalise and apply preparation rules

- [x] **P2.01** Confirm Phase 1 recommendations, ERP clarifications, source/target schemas and evidence boundaries; use the shared notebook structure and resolve blockers affecting the primary analytical population or core measures before generating profiles.
- [x] **P2.02** Carry forward and verify the confirmed 24-month boundaries and coverage declaration from Phase 1; record relevant source-scope changes, incomplete months and coverage restrictions without inferring observation solely from order occurrence.
- [x] **P2.03** Implement the adopted eligibility configuration: `OR` unless another type is verified; otherwise eligible rejection `A` and `B` included using stored amounts, `C` excluded from primary measures. B amount semantics remain an explicit limitation. Missing/unknown rejection or processing eligibility remains unresolved and withholds complete affected monthly measures. Do not exclude processing `A`/`B`/`C` solely for incompleteness; review unrecognised codes and apply reason-based exclusions only with verified business meaning.
- [x] **P2.04** Implement reproducible parsing and treatments for string identifiers/codes, leading zeros, dates, currencies, duplicates/conflicting headers and missing placeholders. Keep technical representation, analytical eligibility and measure assessability separate; do not invent customer/month/currency assignments or replace missing amounts with zero.
- [x] **P2.05** Record adopted rules, evidence/rationale, unresolved restrictions and effects on source rows, distinct orders and customers. Report overlapping issue/exclusion counts without treating them as disjoint. Investigate large, zero or negative values without blanket magnitude filters or unsupported project/routine classification.

### Construct the enriched interim table and core measures

- [x] **P2.06** Construct `interim/001_order_header_data.csv` using the documented schema, exactly one row per reliably represented `SALESORDER`, consistent headers and `TOTALNETAMOUNT` retained once. Retain technically validated orders and original codes/statuses even when later analytically excluded; record unrepresentable source records separately.
- [x] **P2.07** Verify unique customer/reason/industry keys and left-join `SOLDTOPARTY` to `CUSTOMER`, reason descriptions and customer-industry descriptions. Never match missing keys. Add documented document-type, processing and rejection descriptions, retain unknown codes, and verify unchanged order counts and per-currency amounts after enrichment. Report unmatched keys and affected orders; do not assume industry/status snapshots are historically verified assignments.
- [x] **P2.08** Apply one adopted eligible order population to all three measures. An eligible order with an unavailable amount still contributes to `ORDERCOUNT`, but its affected complete `TOTALORDERNETVALUE` and `AVGORDERNETVALUE` remain missing. Preserve inclusion, exclusion and unresolved-status reasons.
- [x] **P2.09** Maintain the specification for `ORDERCOUNT`, `TOTALORDERNETVALUE` and `AVGORDERNETVALUE`: meanings, source fields, formulas, units/currency, eligible population, missing-value rules and interpretation limits. Document later detection/classification/description roles without treating the three measures as independent evidence.
- [x] **P2.10** Calculate distinct eligible orders, once-per-order net totals and total/count averages per customer/calendar month/currency. Preserve monetary precision and keep EUR/GBP amounts separate. Counts may be combined across currencies only in a specified analysis where each order contributes once; net amounts do not establish realised revenue.

### Construct profiles and confirm suitability

- [x] **P2.11** Construct `processed/001_customer_monthly_profiles.csv` to the documented schema with the unique composite key `CUSTOMER_ID`, `PERIODSTART`, `TRANSACTIONCURRENCY`. Derive the customer from `SOLDTOPARTY`, represent months by their first day, and retain `INDUSTRY`/`INDUSTRY_TEXT` as context.
- [x] **P2.12** Define relevant customer-currency combinations and justified observation intervals, continuing after a last purchase where coverage continues. Set count/total to zero only for covered zero-eligible-order periods; leave the zero-count average missing. Preserve incomplete/uncovered or unresolved periods distinctly and do not infer overall inactivity from one currency's zero.
- [x] **P2.13** Construct monthly overall/industry summaries and longer windows by summing counts and complete totals within currency and coverage scope, then recomputing total/count averages. Propagate any required missing monetary total into the complete aggregate and its average; label partial sums separately as incomplete with coverage. Retain unknown-industry contributions and linked quality/coverage restrictions without adding undocumented required profile columns.
- [x] **P2.14** Reassess customer and comparison suitability after preparation and record restricted periods/measures and reasons. Do not require activity every month/year, recent/later orders, known industry or conspicuous aggregate movements. Retain usable frequency comparisons when money measures are unavailable; fit any necessary data-derived transformations on development evidence only.

### Verify outputs and complete the phase

- [x] **P2.15** Verify unique order/monthly keys, monthly/currency reconciliation with eligible interim records, once-per-order amounts, missing-amount propagation, average formulas and selection effects. Confirm that adding justified zero months changes neither observed counts nor amounts; inspect selected development profiles against their orders and resolve discrepancies.
- [x] **P2.16** Export enriched interim orders, monthly profiles and linked eligibility/coverage tables as CSV, perform schema-bound CSV-to-Parquet conversion for both stages inside the notebook, and retain/reload both formats. Do not overwrite these verified files using the general converter's interim/processed inference. Verify schemas, leading-zero IDs, dates, precision, missingness and round-trip consistency.
- [x] **P2.17** Document input/output versions, schema and file representations, rules and configuration; verify reproducible regeneration while preserving original extracts. Record failed checks, resolutions and effects on assessable customers/months/comparisons.
- [x] **P2.18** Consolidate the six required outputs within the template: enriched interim table, monthly profiles, eligibility/coverage record, preparation/feature specification, verification results and reproducible preparation code. Include the phase report, run references and Phase 3 handoff; resolve discrepancies or record explicit blockers.
- [x] **P2.19 - Completion check:** Verify the shared notebook requirements and framework criteria: explicit observation/eligibility rules, distinct technical/analytical decisions, unique enriched orders and monthly customer-currency profiles, reconciled core measures, correct zero/missing/coverage distinctions, recorded suitability and reloadable outputs ready for comparisons.

### Optional refinements after the core dataset

- [ ] **P2.O1 - Optional:** Derive intervals between eligible orders with sufficient prior observation and an explicit choice of currency-specific or combined activity; retain unknown preceding history and keep the result separate from the required monthly schema.
- [ ] **P2.O2 - Optional:** Derive days since the last eligible order at a defined reference date using only orders on/before that date; preserve unknown recency where history is unavailable and introduce the description only for an identified core-analysis limitation.

---

## Phase 3 - Uncover and characterise changes

**Status: completed and accepted for the analysis of example data (2026-12-10).** Final verified run `20261210T135943Z-19a2b465` completed all 17 code cells without errors; parameters are calibrated, researcher confirmation and `phase_complete` are True, and all six framework criteria are supported and confirmed. The source fingerprint, 22 input fingerprints, 73 payload entries and 17 reusable-artifact references match. Independent inspection confirmed values, schemas and missingness for all 19 CSV/Parquet/schema table triplets; all 15 reusable table files match the report bundle. All 71 original detection links reconcile with the 30 events and 90 feature records. Eight run-validation checks and ten invented-fixture notebook checks pass; all 44 standalone Phase 3 contracts previously passed after the code corrections.

**Review and provenance:** all 12 currently selected cases have substantive observations (10 reviewed, one ambiguous, one insufficient-evidence case), and one retired review is preserved separately in case_review_reconciliation. The additional selected case was inspected against its full history and ten eligible orders; its count-only decline, single-order monetary support and unavailable follow-up are documented. Exact-ID reconciliation retains prior reviews without approving new cases automatically. Phase 2 remains unchanged; its older approval-run identifier is explicitly historical, and its verified run record defines the upstream publication. Example data follow the documented ERP structures; identifiers and monetary amounts were randomized, and original monetary rankings/trends are not preserved. Development/evaluation labels identify evidence subsets within this analysis.

**Findings and retained limits:** 30 candidate events in 27 of 312 customers in the method-development subset: 8 count-only, 8 money-only and 14 combined. The reviewed 12-case/12-customer collection spans all five available groups; 20 unselected register candidates retain unreviewed status. Of 4,056 full window pairs, 3,064 are wholly unassessable; 178/312 histories are wholly unassessable. Sparse support, EUR-only selected cases, unestablished GBP threshold adequacy, omitted standalone average shifts, limited follow-up, randomized monetary trends and unknown B amount semantics remain interpretation limits carried into subsequent phases. All five required outputs and the Phase 4 handoff are available. Final current/archive manifests each validate 73 entries and identify the same completed run; reusable evidence snapshots match exactly. **No mandatory Phase 3 task remains open; Phases 4–6 have since been completed within their recorded evidence limits.**

### Specify the comparison design

- [x] **P3.01** Use the shared notebook structure and confirm monthly customer-currency profiles, eligible order populations, coverage restrictions and core-measure definitions. Select development histories and keep reserved customers, including all their currencies, out of calibration and detailed inspection.
- [x] **P3.02** Specify target changes in ordering activity and recorded net order values, selected core detection inputs and supporting descriptions. Retain time-window comparison as the main approach; justify any replacement and align SQ1 wording if needed. No stored measure automatically requires an independent detection input or taxonomy type.
- [x] **P3.03** Define reference/subsequent window lengths, movement, boundaries and incomplete-window treatment. Start with adjacent non-overlapping reference/subsequent windows, and account for dependence between successive rolling comparisons.
- [x] **P3.04** Define minimum observation, order-activity and coverage support per measure; document restrictions arising from recurring patterns, isolated large orders and changing coverage.

### Implement and calibrate detection

- [x] **P3.05** Construct reference/subsequent summaries from monthly profiles, summing counts and complete net totals within currency, propagating missing required monetary totals and recomputing averages as total/count. Use justified rates for unequal exposure; do not silently omit unavailable months or average monthly averages.
- [x] **P3.06** Specify each measure's comparison statistic, representation of usual variability, minimum change magnitude, evidence requirements and unavailable-comparison treatment. Define whether one dimension or a stated combination triggers a candidate.
- [x] **P3.07** Handle dependence between `ORDERCOUNT`, `TOTALORDERNETVALUE` and `AVGORDERNETVALUE` and incompatible units explicitly; justify scaling, weighting or combined scores. Keep monetary comparisons within currency; any cross-currency count comparison must count orders once and avoid duplicate event reports. A single-currency change does not establish a change in overall customer activity.
- [x] **P3.08** Calibrate windows and criteria using development cases and, where helpful, separate pilot scenarios. Record parameters and rationale; do not target a desired number of events/types or imply hypothesis-test significance.

### Detect, consolidate and characterise candidates

- [x] **P3.09** Apply the detector reproducibly and account for qualifying, assessable non-qualifying and unassessable comparisons, retaining reasons and processing counts.
- [x] **P3.10** Define and implement consolidation of repeated nearby detections, event timing and the comparison windows supplying evidence; preserve original detections and their event links without merging distinct changes merely because they affect the same measure.
- [x] **P3.11** Create the candidate-event register with stable event/customer identifiers, currency or documented activity scope, data/configuration versions, reference/subsequent periods, boundary/transition interval, detection criteria, support information and review status. Keep event identity distinct from permanent customer labels.
- [x] **P3.12** Retain linked before/after values, units, absolute differences and meaningful relative differences; distinguish percentage points from relative percentages and flag zero/small-reference ratios as undefined or unstable.
- [x] **P3.13** Specify persistence and follow-up assessment, recording observed duration only where supported. Preserve observation boundaries and avoid presenting period-level timing as an exact transaction-level change date.

### Review development evidence and complete the phase

- [x] **P3.14** Review selected candidates against their underlying orders and available development histories for large-order dominance, recurring patterns, incomplete coverage, missing amounts, excluded/unresolved orders, changes in currency use, weak support and unclear/repeated event boundaries.
- [x] **P3.15** Run limited development sensitivity checks where they resolve consequential design questions; record decisions separately from the final sensitivity analysis.
- [x] **P3.16** Assemble a manageable taxonomy-development collection spanning dimensions, directions, magnitudes, combinations, ambiguous cases and selected histories without detections; record selection rationale and event/customer counts.
- [x] **P3.17** Keep manual observations separate from automatic detections, avoid domination by repeated events from one customer, and retain candidates that do not fit anticipated types. A non-detection is not verified stability.
- [x] **P3.18** Consolidate the detection specification, candidate register, feature-change evidence, processing summary and taxonomy-development collection within the shared notebook structure. Include phase findings/report, configured displays and a Phase 4 handoff; export/reload reusable CSV/Parquet tables with enough provenance to reproduce each event.
- [x] **P3.19 - Completion check:** Verify shared notebook requirements, explicit comparison/significance rules, reproducible development execution, consistent unavailable/repeated-comparison handling, traceable candidate evidence and documented development checks. Confirm usable or explicitly restricted taxonomy evidence; revisit earlier decisions if defensible comparisons are impossible, without requiring a target event count or favourable performance.

### Optional refinements after the main detector

- [ ] **P3.O1 - Optional:** Add order-date-based temporal descriptions, an alternative window design or a second detector only for an identified limitation within the selected scope and with time for evaluation; preserve method disagreements and applicability differences. **Deferred; not required for Phase 3 completion.**

---

## Phase 4 - Construct the change taxonomy

**Status: completed, researcher-confirmed and released for Phase 5 (2026-12-13).** Final run `20261213T143844Z-5a568dd5` consumes Phase 3 `20261210T135943Z-19a2b465` and releases `phase4-taxonomy-v0.1.0`. All fourteen case assessments, six scientific summaries and six completion criteria are confirmed/supported; all thirteen code cells executed without errors. Technical verification, round-trip verification, phase completion and Phase 5 release are True; final-evaluation release remains False.

**Deliverables and decisions:** The [Phase 4 notebook](src/notebooks/004_C_phase_notebook.ipynb), [report](outputs/exports/phase4/current/phase4_report.md), [codebook](outputs/exports/phase4/current/type_codebook.md) and [versioned handoff](outputs/exports/phase4/current/phase5_handoff.md) retain ACT_UP, ACT_DOWN, VAL_UP, VAL_DOWN and ACT_ZERO (subtype of ACT_DOWN). ACT denotes ordering activity; VAL denotes recorded net order value per month. ACT_ZERO requires a qualifying count decrease to exactly zero in its complete six-month comparison window, without an additional monetary or follow-up prerequisite. Compatible event-level labels retain actual metric windows; the subtype suppresses duplicate parent wording. Average order value, magnitude and follow-up remain descriptors. Four outcomes distinguish met, not-met, indeterminate and not-applicable criteria. No semantic revision or new numerical calibration task is required; the revision ledger remains empty with a documented retention decision.

**Development review and retained limits:** Fourteen cases from fourteen development customers comprise the original twelve cases and two targeted increase additions; twelve cases have automatic events and two remain history-level cases. The 70 probes contain 20 met, 38 not-met, two indeterminate and ten not-applicable outcomes; overlapping positive counts are ACT_DOWN=8, VAL_DOWN=6, ACT_ZERO=2, ACT_UP=2 and VAL_UP=2. No conflicting combination was found. All five types have supporting examples, but development probes are not independent reference labels or representative prevalence estimates. Preserve differing feature windows, sparse/unknown evidence, ambiguous rebound, undefined zero-order averages and limited follow-up. Empirical support remains EUR example data; GBP applicability does not establish empirical support. Randomized monetary trends and B semantics remain explicit limitations; Phase 6 subsequently assessed held-out evidence and B-exclusion sensitivity with explicit limits on independent positive validation.

**Verification and archives:** 35 Phase 4 invented-fixture contracts passed after final confirmation; 148 permitted tests passed during implementation, excluding seven generator/export tests under the session's execution restriction. Read-only inspection verified current source/library fingerprints, 115 input hashes, 43 reusable-artifact references and all 44 CSV/Parquet pairs. Current/archive output manifests each validate 110 entries across 113 files; archived report links/manifests intentionally differ. All 43 reusable taxonomy files match their archive exactly. Snapshot targets are `phase4-outputs` and `phase4-taxonomy`. **No mandatory Phase 4 task remains open; Phases 5 and 6 have since been completed within their recorded evidence limits.** Optional P4.O1 is not needed for this released core.

### Establish the perspective and review development evidence

- [x] **P4.01** Use the shared notebook structure and confirm the development-event register, core-measure/currency evidence, manual provenance, quality restrictions, literature and reserved-evidence boundaries. Reuse the Phase 3 case collection; held-out cases must not inform definitions or parameters.
- [x] **P4.02** Document the taxonomy's purpose, intended readers and organising perspective: observable event-level purchasing changes at the focal wholesaler, rather than permanent customer labels or behavioural causes.
- [x] **P4.03** Check case coverage across dimensions, directions, combined changes, magnitudes, temporal evidence, activity levels, borderline cases and detector omissions; document selection reasons and event/customer counts without fixing a target type/case count.

### Develop and revise the type structure

- [x] **P4.04** Propose distinctions in supported ordering-activity and net-value dimensions using development evidence and conceptual/domain-informed literature. Keep dimensions, types, magnitude/timing/duration descriptors and evidence statuses separate; do not predefine final types from the three stored measures or treat their dependence as independent support.
- [x] **P4.05** Review manageable case batches against histories and before/after evidence; record provisional matches, non-matches, uncertainty and coverage gaps without treating manually observed patterns as automatic detections.
- [x] **P4.06** Revise redundant, missing or unclear distinctions with documented reasons and reassess affected earlier cases. Keep magnitude, timing and duration as descriptors unless categorical distinctions are justified.
- [x] **P4.07** Define compatible labels and logical exclusions; add a composite type only for a distinct interpretation with explicit criteria, not for every possible label combination. Keep currency/activity scope explicit and avoid unsupported causal interpretations or distinctions requiring out-of-scope item data.

### Specify the codebook and operational criteria

- [x] **P4.08** Create each retained type's stable identifier, neutral name, conceptual definition, relevant measures/units/windows, minimum evidence and applicability restrictions.
- [x] **P4.09** Specify executable assignment conditions, comparison operators, threshold-boundary behaviour, parameters and rationale; keep detection criteria distinct from assignment criteria.
- [x] **P4.10** Record examples, counterexamples, conceptual sources, compatible/conflicting relationships and limitations. Define met, not-met, insufficient-evidence and not-applicable outcomes without turning evidence statuses into behavioural types.
- [x] **P4.11** Reuse Phase 3 measurements unless a justified revision is needed; update earlier specifications and regenerate affected evidence when definitions or measurements change. Keep event-level quality concerns separate from numerical type matches.
- [x] **P4.12** Resolve parameters using development evidence or document narrowly defined Phase 5 calibration tasks and their development-only selection procedure; do not adopt illustrative percentages or durations as established thresholds.

### Check coherence and prepare implementation

- [x] **P4.13** Review scope, interpretability, measurable distinctions, evidence requirements, rule consistency, compatible combinations and terminology; investigate conceptual gaps separately from missing evidence and out-of-scope patterns.
- [x] **P4.14** Perform a final development review and resolve conceptual contradictions; retain documented unrepresented cases rather than forcing labels or creating an undefined "other" type. Identify unsupported conceptual extensions separately.
- [x] **P4.15** Consolidate the taxonomy overview, codebook, development-case record and decision/revision history within the template, including the phase report, configured displays and CSV/Parquet tables with stable links between types, events and revisions.
- [x] **P4.16** Freeze and version the Phase 5 handover, including codebook/data versions, parameters and bounded calibration tasks; document any remaining provisional scope or evidence restrictions.
- [x] **P4.17 - Completion check:** Verify shared notebook requirements, coherent purpose, clear assessable definitions, explicit combinations/conflicts, documented insufficient/unrepresented cases and an implementation-ready handoff. No unresolved conceptual contradiction remains in retained definitions; full coverage or a fixed type count is not required, and evidence-limited scope remains provisional or restricted.

### Optional refinements after the core taxonomy

- [ ] **P4.O1 - Optional:** Obtain targeted domain feedback, inspect additional development cases or use exploratory clustering for a specific unresolved question; interpret any groups against the taxonomy purpose before adopting them as types.

---

## Phase 5 - Classify and explain changes

**Status: completed, researcher-confirmed and released for Phase 6 (2026-12-14).** Final user-executed run `20261213T232713Z-34aa53f6` consumes Phase 4 `20261213T143844Z-5a568dd5` and `phase4-taxonomy-v0.1.0`. All 30 events / 27 customers are processed with 150 criteria outcomes, 30 descriptions and 90 linked core-measure rows. All 30 current event reviews, six scientific assessments and seven completion criteria are confirmed/supported; all thirteen code cells executed without errors. Technical verification, typed round-trip verification, phase completion and Phase 6 release are True; method status is frozen. Phase 6 has since performed the reserved evaluation; its limited positive reference basis is recorded separately below.

**Deliverables and decisions:** The [Phase 5 notebook](src/notebooks/005_C_phase_notebook.ipynb), [report](outputs/exports/phase5/current/phase5_report.md) and [typed handoff](data/data-example/processed/phase5_classification/current/phase6_handoff.json) retain the five-type logical space, direct and implied ACT_DOWN for ACT_ZERO, compact subtype display, actual metric-specific windows and linked evidence-based descriptions. Four events remain partly assessable; no numerical calibration is deferred. The researcher accepted the documented full-register review and six scientific assessments on 2026-12-14; final execution verified the bound confirmation. Classification/templates and the operational method hash are unchanged. See the [run review and final verification](src/notebooks/006_E_phase_notebook.ipynb#retained-phase-5-review).

**Verification and retained limits:** The saved run passes 41 invented contracts, deterministic checks and all 60 automatic Phase 4 development-probe comparisons. Read-only verification confirms source/method/review bindings, 271 input hashes, 79 reusable-artifact references, all 85 output-manifest payload entries, matching handoffs and 27 CSV/Parquet pairs. Separate arithmetic/text review found no material codebook or description discrepancy. Development consistency is not independent accuracy evidence. EUR-only empirical support, randomized money, dependent measures, unknown B semantics, sparse references and bounded follow-up remain limitations; held-out evaluation and B-exclusion sensitivity have since been assessed separately in Phase 6 with explicit reference limitations.

**No mandatory Phase 5 task remains open; Phase 6 has since been completed within its recorded evidence limits.** P5.O1 is optional. The researcher created both manual archives using `phase5-outputs` and `phase5-classification`. Closure verification confirms current/archive manifests each validate 85 payload entries across 88 files and identify the same completed run; only archived report links and reconciled report/manifest bytes differ. All 79 reusable files match their archive exactly. The target extension passed all eleven isolated snapshot tests; the broader permitted suite passed 189 tests, excluding the seven generator/export tests prohibited for this session.

### Confirm the operational specification

- [x] **P5.01** Use the shared notebook structure and load versioned codebook/event/feature tables from Parquet with definitions, currency/activity scope, coverage restrictions and development examples; confirm data versions and keep reserved evidence for Phase 6.
- [x] **P5.02** Check identifiers, applicability, evidence, conditions/operators, boundary values, thresholds and label relationships for every type. Resolve specification ambiguities explicitly rather than hiding assumptions in code.
- [x] **P5.03** Complete only the bounded development calibration tasks from Phase 4 and record settings/rationale; treat changes to type meaning as codebook revisions and reconsider affected development cases.

### Implement and apply assignment rules

- [x] **P5.04** Implement explicit assignment functions and a documented configuration. For each event/type, check applicability, usable evidence and conditions, then record the result; a general-purpose rule engine or learned classifier is not required.
- [x] **P5.05** Preserve the four outcomes: criteria met, criteria not met, indeterminate and not applicable. Keep execution failures and unresolved specifications separate from ordinary non-matches.
- [x] **P5.06** Evaluate all applicable types, retain compatible simultaneous labels and detect conflicting matches before accepting assignments. Make decisions at recorded numerical precision and round only for presentation.
- [x] **P5.07** Apply the rules to the declared development-event set and account for every event, including partial assessability and withheld assignments with explicit reasons.
- [x] **P5.08** Record decisive measurements, units, operators, thresholds, compound-condition structure and satisfied alternative branches. Preserve Phase 3 review statuses and keep manual corrections separate from automatic outputs.

### Generate evidence-based descriptions

- [x] **P5.09** Define structured description records containing event/customer references, comparison periods, currency/activity scope, before/after measurements and units, direction/magnitude, assigned types, supporting conditions, limitations and data/taxonomy/configuration references.
- [x] **P5.10** Implement short standardised templates for temporal context/types, observed differences, assignment rationale and consequential limitations; derive all factual statements and values from the evidence records.
- [x] **P5.11** Distinguish assignment-driving measures from descriptive context and preserve absolute/relative/percentage-point meanings where applicable. Explain unassigned/partly assessable cases without implying stability; avoid cross-unit rankings, realised-revenue or causal claims, and require evidence for persistence or overall-activity statements beyond one currency.
- [x] **P5.12** Reuse suitable before/after tables and history plots; preserve uncertainty and observation boundaries and add graphics only where they answer an interpretive question.

### Verify implementation and freeze the evaluation configuration

- [x] **P5.13** Derive expected outcomes independently of the implementation and verify clear matches, non-matches, threshold boundaries, unsuitable denominators, missing evidence, applicability restrictions and compatible label combinations.
- [x] **P5.14** Check codebook conformity, rule traces, conflicting combinations, technical failures, event accounting and deterministic reproduction; investigate differences from provisional Phase 4 assignments rather than assuming those assignments are correct.
- [x] **P5.15** Verify description values, units, directions, reasons and limitations against actual rule execution and evidence. Resolve implementation errors before evaluating performance.
- [x] **P5.16** Consolidate code/configuration references, assignment records, supporting rule evidence, structured/rendered descriptions and selected displays in the template. Include the phase report and execution references; export/reload reusable CSV/Parquet tables and keep private artifacts in private configured locations.
- [x] **P5.17** Document verification, corrections and restrictions, then freeze preparation/detection versions, measures, codebook, parameters, classification code and templates before reserved evidence is processed in Phase 6.
- [x] **P5.18 - Completion check:** Verify shared notebook requirements, consistent rules and resolved calibration, explicit multiple/withheld assignments, complete event accounting, evidence-based descriptions, meaningful verification and a reproducible fixed Phase 6 configuration. Record remaining restrictions without requiring a type for every event; implementation conformity is not independent evaluation.

### Optional refinements after correct core outputs

- [ ] **P5.O1 - Optional:** Add templates, focused domain feedback or improved graphics for identified limitations. Introduce a learned classifier or extra explanation technique only for a distinct purpose with its own evaluation.

---

## Phase 6 - Evaluate and discuss findings

**Status: completed and researcher-confirmed for example data (2026-12-19).** Current confirmed publication `20261219T150311260403Z-b43049f4` follows completion run `20261219T000713462439Z-b43049f4`, records the relocated source identity with unchanged scientific results, and has an exact confirmed assessment binding, all seven criteria supported/reviewed and `phase_complete=True`. It consumes the unchanged [frozen Phase 5 handoff](data/data-example/processed/phase5_classification/current/phase6_handoff.json), method `phase5-assignment-description-v0.1.0` and description policy `phase5-description-v0.1.0`. The [final report](outputs/exports/phase6/current/phase6_report.md), [manifest-bound evaluation handoff](outputs/exports/phase6/current/phase6_handoff.json) and MAIN/SQ1–SQ4 answers are complete. All six mandatory FUUCCE phases are complete within the documented scope; no further analytical phase is pending.

**Protocol and controlled evidence:** Chat-confirmed protocol before result exploration, customer-level reservation with currencies together, separate construction/pilot/final seeds, maximum-cardinality one-to-one matching with minimum timing distance and primary ±2 versus score-only ±1/±3 months. Benchmark `20261218T221414272672Z-e739d65a` contains 27 configurations × 200 realisations = 5400 histories, 4600 reference events and 3743 detections with no processing failures. At ±2 months abrupt-scenario recall ranges from 22.5% to 75.5%, weak changes from 19.5% to 29.5%, sparse changes 3%. Ordinary null controls produce 328 alarms/1600 observed history-years (0.205/year); stress groups, edge cases and interval references remain separate. Scenario-specific counts, precision/recall/F1, undefined denominators and Monte-Carlo variation are retained; aggregate scenario-mix scores are not universal performance estimates.

**Held-out assessment and limits:** Twelve reserved customers, 288 customer-months, one initial manual reference and four automatic events at two customers. All five isolated reference-type judgments are determinate-negative: exact match 1/1 for empty positive sets, one unassigned reference case, zero reference positives and undefined per-type precision/recall. The observed three-month interruption does not qualify in the frozen six-month comparison; that is a documented reach limit, not by itself a demonstrated conceptual taxonomy gap. Automatic events and development probes do not become independent positive labels. The planned breadth of independent positive taxonomy/assignment validation is not achieved; infeasibility/consequences are explicitly explained and researcher-confirmed under Framework 6.5. **Checked tasks below mean performed or closed with these explicit accepted limitations; they do not assert general validity or positive-type accuracy.** The researcher comprehensively reviewed the AI-assisted preparation; no external or developer-independent human second review is established.

**Descriptions, workflow and sensitivity:** Five descriptions, 89 assessed correct source-supported factual claims (28 numeric), 55 required items and five workflow reviews are sealed. Binary completeness is 19/35 text items (54.3%) and 14/20 evidence items (70%); 21 items are partial and one missing. Quantitative rationale and consequential limits remain incomplete; factual correctness does not demonstrate completeness, original FineSurE implementation, comprehensibility or usefulness. Four workflow cases remain uncertain because the example-history reference is not exhaustive; unmatched automatic events are not proven false positives. B exclusion removes three orders in three customer-months (155342.68 EUR recorded net order value); 30/312 metric-window comparison rows and internal criteria in four rows change, but final window statuses, four events, memberships, types, event evidence and texts remain unchanged. B-affected customers have no detected event, limiting this robustness claim. Matching tolerance alters scoring only. No post-result threshold/taxonomy/template calibration was performed.

**Verification and retention:** 168 relevant Phase 3–6 invented-fixture contracts passed after final source changes. Saved notebook schema/syntax/execution and source/review/final bindings were verified read-only. All seventeen run manifests and current verify; all sixty current CSV/Parquet/schema triplets agree. Scientific tables, accepted assessment/release payloads and receipts remained byte-identical during the user-authorized editorial cleanup. Retain all seventeen runs, original review bundles, protocol and pinned repair records; [the per-run retention analysis](outputs/exports/phase6/analysis/20261219T000713462439Z-b43049f4/retention_and_cleanup_review.md) explains the first sixteen runs; the [live evidence index](outputs/exports/phase6/README.md) also identifies the seventeenth publication. Current is a replaceable latest copy, not extra independent evidence. The redundant editorial backup folder was removed at explicit request; the identical correction record and path relocation now reside directly in the first affected run. Historic bound references resolve through that map. No Phase 6 snapshot target is required or provided.

**Remaining restrictions:** Twenty-four months, one example business setting, randomised example monetary values, EUR-only empirical evidence, unknown B amount semantics/extraction timestamp, sparse support, dependent measures/windows/events, method-developer reviewer and no user study limit conclusions. Positive independent type accuracy and broad taxonomy validity remain unestablished. No mandatory task is pending; P6.O1/P6.O2 are optional future extensions. Preserve frozen predecessor sources and the active exact source-reconstruction record; current status maintenance must not invalidate those bindings.

### Finalise the evaluation protocol before inspecting results

- [x] **P6.01** Use the shared notebook structure and confirm frozen preparation/detection rules, monthly/core-measure definitions, taxonomy, assignment code, parameters, templates and verification results. Review exposure records, keep customers' currencies together and confirm genuinely reserved evidence; reused development cases cannot become untouched evaluation cases.
- [x] **P6.02** Specify claims, case-selection rules, reference information, fixed versions, scenario/pilot separation, review instructions and evidence required for each conclusion; address customer-level and overlapping-window dependence.
- [x] **P6.03** Predefine event representation, temporal tolerance, one-to-one matching, metrics/denominators, undefined-result handling and sensitivity settings. Justify any acceptance criterion before viewing results; do not impose an arbitrary success threshold.
- [x] **P6.04** Define the description-review checklist, factual-claim boundaries, numerical tolerances and required content per case; plan blinded assignment review before automatic labels/descriptions are revealed.

### Evaluate change detection on controlled cases

- [x] **P6.05** Construct a compact benchmark with reference events independently defined by scenario construction, known changes and no-change controls containing ordinary variation. Cover ordering-activity/net-value dimensions, magnitudes, sparse activity, isolated large orders and selected simultaneous changes without merely reproducing the detector's rules.
- [x] **P6.06** Preserve mathematical consistency of counts, net totals and total/count averages, including zero-count averages and any scenario-specific missingness/currency scope. Document scenarios/repetitions/seeds, separate final realisations from pilots and report variability where repeated. A profile-level generator is sufficient; a full ERP simulator is not required.
- [x] **P6.07** Apply the fixed detector and consolidation procedure. Implement maximum-cardinality one-to-one event matching within tolerance, resolving competing matches deterministically by timing distance.
- [x] **P6.08** Report TP, FP and FN counts, precision, recall, F1 and duration-normalised false-alarm frequency on known no-change controls; retain scenario-specific results, undefined ratios, repetitions/variability and excluded, unassessable or failed histories.
- [x] **P6.09** Document reference limitations: example histories are not automatically no-change controls, and extra detections in injected example backgrounds cannot automatically count as false positives. Restrict scores where reference information is insufficient.

### Assess taxonomy applicability on held-out example cases

- [x] **P6.10** Select and document held-out cases spanning straightforward, combined, borderline, insufficient-evidence and unassigned patterns; record selection rationale and customer/event counts without using the cases to tune the taxonomy. **Qualified completion:** twelve histories were reviewed, but the single determinate-negative initial reference does not span independent positive type coverage; infeasibility/consequences are accepted explicitly above.
- [x] **P6.11** Review representational coverage, clarity of distinctions, coherent combinations and inadequately represented dimensions; distinguish conceptual gaps, missing evidence, out-of-scope patterns and assessable non-matches.
- [x] **P6.12** Record supporting cases and counterexamples. Do not equate assignment rate with taxonomy quality or interpret purposively sampled type frequencies as population prevalence.

### Evaluate automatic type assignment separately

- [x] **P6.13** Supply reference events directly to the classifier to separate assignment errors from detection errors. Establish reference labels from independent scenario expectations or blinded manual examination of evidence/codebook, not from classification code.
- [x] **P6.14** Record initial reference assessments before revealing automatic labels/descriptions; retain uncertainty and any later adjudication separately, and acknowledge reviewer dependence if only the thesis author reviews cases.
- [x] **P6.15** Compute exact-match ratio and per-type precision/recall with underlying counts and reference frequencies; report unassigned/ambiguous proportions and reasons for withheld assignments.
- [x] **P6.16** Document denominator treatment for non-matches, indeterminate/not-applicable outcomes and uncertain reference cases. Retain abstentions where a definite reference exists; separate automatic results from overrides and implementation conformity from taxonomy validity.

### Evaluate generated descriptions

- [x] **P6.17** Check descriptions against measurements and executed assignment conditions using the predefined checklist, covering temporal context, measures, direction/magnitude, rationale and applicable limitations.
- [x] **P6.18** Calculate factual correctness as correct source-supported claims divided by all assessed factual claims, and completeness as correctly communicated required items divided by all required items. Report description/claim/item counts, supporting errors, numerical tolerances, undefined denominators and missing-description failures.
- [x] **P6.19** Identify wrong values/units, unsupported duration or causal statements, omitted uncertainty and rule-inconsistent explanations. State that these project-specific checks are not the original FineSurE evaluator or proof of user comprehensibility/usefulness.

### Assess the complete workflow and planned sensitivities

- [x] **P6.20** Process selected held-out histories through detection, assignment and description generation, reusing the example-case collection where suitable and completing blinded reference review before revealing corresponding outputs.
- [x] **P6.21** Analyse propagation of errors/uncertainty into assignments and descriptions; report missed changes or false detections only where independent reference evidence supports the judgement.
- [x] **P6.22** Run the predefined limited sensitivity analysis for consequential windows, detection/assignment thresholds or a justified alternative order-eligibility treatment. Compare event timing, labels, assessability and description content; report alternative settings separately and preserve primary results rather than selecting settings retrospectively for favourable scores.
- [x] **P6.23** Hold event evidence fixed for assignment-threshold comparisons where feasible, otherwise distinguish changed-window effects from rule effects. Label post-result tuning as further development; retain original results and document revisions and evidence reuse.

### Answer the research questions and complete the phase

- [x] **P6.24** Answer SQ1 using detection performance and failure conditions, SQ2 using supported taxonomy distinctions/combinations/gaps, SQ3 using assignment agreement/errors/abstentions, and SQ4 using description correctness/completeness/traceability.
- [x] **P6.25** Answer the main research question, separating the developed taxonomy, implemented procedure and empirical findings. Discuss the 24-month scope, selection, sparse activity, data quality, scenario assumptions, reviewer availability and single example business setting, including negative/inconclusive results.
- [x] **P6.26** Consolidate the evaluation protocol, controlled benchmark results, example-case assessment, complete-workflow/sensitivity findings and research-question assessment within the template, including the phase report and final handoff. Keep controlled and real findings distinct, preserve versioned provenance, CSV/Parquet tables and configured figures, and do not publish private content.
- [x] **P6.27 - Completion check:** Verify shared notebook requirements and that core assessments are performed or infeasibility/consequences explained; counts, denominators and reference limits are interpretable; taxonomy validity and user usefulness are not overstated; complete-workflow/sensitivity findings and revisions remain distinguishable; and every research question has an evidence-based answer, including negative/inconclusive results.

### Optional refinements after the core evaluation

- [ ] **P6.O1 - Optional:** Add an independent reviewer or targeted reader-comprehension tasks only where resources permit and the additional evidence supports a clearly specified claim.
- [ ] **P6.O2 - Optional:** Extend controlled scenarios or evaluate an optional second detector only after the core assessment, documenting the separate purpose, reference evidence and proportionate conclusions.
