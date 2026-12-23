# Phase 3 detection and evidence contracts

Use the project plan/framework as methodological authority and `mem:phase2_preparation_contracts` for the upstream population, quality and evidence contracts. Current run IDs and completion status belong in BACKLOG/HANDOVER, not this memory.

## Data and scope
- Analyse the documented ERP-faithful example data further transformed with setup/create_example_dataset.py. Identifiers and monetary amounts are randomized; monetary ranks/trends of the input examples are not preserved. Keep these data distinct from independently invented automated-test fixtures and pilot scenarios.
- Reuse canonical profiles with monthly quality, eligible order evidence and the original Phase 1 customer-level reservation. All currencies of one customer retain one role; exploration/calibration/case review filter the development subset first. Reserved evaluation evidence stays untouched until the full later-phase method freeze.
- A candidate is an event within a customer-currency history. Keep money within currency; cross-currency counts are descriptive context only. No cause, churn, acquisition, realised revenue or statistical-significance claim follows.

## Adopted comparison contract
- ORDERCOUNT OR TOTALORDERNETVALUE may qualify; AVGORDERNETVALUE is mandatory descriptive evidence. These dependent measures provide no independent confirmation.
- Compare adjacent complete six-month windows monthly. Calculate rates from sums and averages from total/count; do not omit unknown months or average monthly averages. Reference AAD includes zeros and describes local observed variability.
- Accepted operational values: AAD multiplier 2 (strict exceedance), absolute count difference >=0.50/month; absolute money difference >=100 per currency/month; additional relative change >=50% for a positive reference at or above its floor (0.50 count/month; 100 per currency/month). Below floor/nonpositive, suppress ratios and use absolute-only magnitude. Average ratio floor is 1 currency unit/order.
- Require complete coverage/required measures, at least three active reference months, at least three reference orders for count and six for money. No subsequent order minimum: supported decline to zero is assessable. Sparse/zero reference is insufficient evidence, not stability. Values are study-specific choices, not p-value thresholds, empirical optima or validated financial materiality.
- Consolidate within five months of a count-first strongest contrast (money if count absent), compatible directions, earliest tie; retain all original detection links and avoid unlimited chaining. Separate three-month disjoint follow-up tests another contrast, not continuous persistence.

## Evidence and reviews
- Primary feature rows use their own strongest qualifying linked comparison; their dates can differ. Average, plots and order-review summaries use the event anchor. Never combine differently dated rows as one count-total-average identity.
- ANCHOR_STATUS is a retained field name for the selected feature comparison. detected requires membership in this event; detected_other_event is context only and cannot qualify its follow-up. limited_followup applies to qualifying member metrics only.
- Selection concentration/B markers can cover the full history, whereas order-review diagnostics cover anchor windows. State the scope when interpreting them.
- reconcile_case_reviews applies exact CASE_ID matches, preserves retired reviews in case_review_reconciliation and leaves new cases unreviewed. Evidence may export while phase_complete is False; all selected cases need substantive notes before completion. Never transfer an old review to a different case merely to pass.
- Selected-case review is not exhaustive candidate adjudication or detection-accuracy evaluation. Preserve ambiguous/insufficient evidence, manual provenance and unreviewed register entries.

## Precision, publication and snapshots
- Convert nullable integer columns before CSV serialization; otherwise int/None values may become invalid CSV integers such as 6.0.
- If a Decimal column exceeds decimal256 fixed-scale capacity, store exact strings with logical_type=decimal-text metadata and schema sidecar. read_typed restores Decimal values; plain Parquet reads return text. Honour this contract downstream.
- Stage/reload/verify CSV-Parquet-schema evidence and publish with rollback. Authored source fingerprints include ordered Markdown/code, excluding outputs/counters; revised analytical source needs a new user-run publication, never an edited manifest. The existing authorized wording edition has exact historical-identity adapters, not general source-change permission; see `mem:publication_integrity_contracts`.
- Snapshot targets are phase3-outputs and phase3-evidence. Reports/archive assets and manifests are rebased; reusable evidence is an exact copy. Preserve both targets for the same run.

## Agent execution boundary
Edit only source notebooks; mirrors are user-generated/read-only. Do not execute analytical cells or generators. Automated checks may extract phase3-library definitions and call them on entirely invented fixtures; saved example outputs may be inspected. Never access protected production roots. Preserve the later B-exclusion sensitivity and method freeze.
