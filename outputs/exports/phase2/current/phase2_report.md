# Phase 2 preparation report
Run: `20261209T185626Z-c75173e1`
Phase 1 reference: `20261208T224414Z-318f2659`
## Findings
- Structure: 10,000 unique represented orders across the full extract; technically valid excluded/out-of-window records remain in interim.
- Reservation: 327 development and 83 evaluation customers; no reassignment.
- Development interval: 7,021 recorded orders; 6,945 eligible, 75 excluded, 1 unresolved.
- B contribution in development: 9 eligible orders in 9 monthly rows; stored amounts are included with unknown rejected-portion semantics.
- Development profiles: 7,488 rows; 7,487 complete counts, 7,487 complete totals, 1,987 defined averages.
- Observation: 2024-10-01 inclusive to 2026-10-01 exclusive, carried from the reviewed coverage declaration; extraction timestamp unknown.
- Suitability describes preparation support, not a detection threshold or proof of stability. Currency-specific zeros do not establish overall inactivity.
## Primary policy and limitations
Partially rejected B orders use recorded header amounts. Whether rejected portions are included is unknown. These values do not establish non-rejected, delivered or realised amounts.
A/B included, C excluded; unknown eligibility withholds complete monthly measures. Extraction timestamp unknown.
## Researcher review
Confirmation recorded: True
- population_and_B_limitation: Accept the primary population of otherwise eligible OR orders with rejection A or B, using recorded header amounts unchanged, and exclude fully rejected C orders. B amount semantics remain unknown; amounts do not establish non-rejected, delivered or realised values. Preserve the linked B contribution and the separately reported Phase 6 B-exclusion sensitivity.
- coverage_and_history_scope: Accept the carried-forward, user-confirmed coverage from 2024-10-01 inclusive to 2026-10-01 exclusive. Retain all 24 monthly rows for each recorded in-window customer-currency pair, including periods before first and after last observed orders. These zeros do not establish customer tenure or overall inactivity across currencies. Extraction timestamp and source snapshot timing remain explicitly unknown.
- technical_quality_and_selection_effects: Accept the reviewed unique order representation, header consistency, left joins, canonical schemas and recorded selection effects. The reviewed example run has no header conflicts or parse issues. Missing contextual assignments do not exclude otherwise usable orders. Unknown rejection/processing eligibility remains distinct from exclusions; overlapping issue counts must not be added as disjoint populations.
- measures_and_development_case_review: Accept the reconciled counts, exact recorded monetary totals, total/count averages, zero-month treatment and missing-value propagation. The five selected development cases cover B contributions, unresolved eligibility, excluded-only records, sparse activity and high activity. The February 2025 customer-month with three eligible orders and one unresolved order correctly withholds complete measures and affected broader aggregates. Sparse histories remain retained; the three measures are dependent.
- evidence_reservation_and_reproducibility: Accept the verified source/specification fingerprints, artifact integrity, CSV/Parquet/schema agreement and original customer-level evidence reservation. All currencies of each customer retain one role; customer-bearing report tables and case selection use development evidence only. Reserved histories remain unavailable for tuning before method freeze. The reviewed artifacts consistently reference run 20261209T170718Z-e505bb02.
- phase3_handoff_and_remaining_restrictions: Accept the prepared example-data handoff with the canonical order table, monthly profiles, linked eligibility/quality evidence and unchanged reservation. Phase 3 must propagate unknown eligibility, B amount limitations and missing totals, keep currencies separate and derive comparison evidence requirements on development data. Detection settings are not adopted here. The documented B semantics, unresolved-status month and unknown extraction timestamp are accepted restrictions, not silently resolved facts.
## Evidence and verification
- [input_versions](outputs/exports/phase2/current/tables/input_versions.csv): 4 rows
- [phase1_prerequisites](outputs/exports/phase2/current/tables/phase1_prerequisites.csv): 3 rows
- [structural](outputs/exports/phase2/current/tables/structural.csv): 11 rows
- [relationships](outputs/exports/phase2/current/tables/relationships.csv): 3 rows
- [lookup_quality](outputs/exports/phase2/current/tables/lookup_quality.csv): 3 rows
- [header_conflicts](outputs/exports/phase2/current/tables/header_conflicts.csv): 0 rows
- [parse_issues](outputs/exports/phase2/current/tables/parse_issues.csv): 0 rows
- [evidence_role_counts](outputs/exports/phase2/current/tables/evidence_role_counts.csv): 2 rows
- [development_profiles](outputs/exports/phase2/current/tables/development_profiles.csv): 7488 rows
- [development_monthly_quality](outputs/exports/phase2/current/tables/development_monthly_quality.csv): 7488 rows
- [development_order_eligibility](outputs/exports/phase2/current/tables/development_order_eligibility.csv): 8349 rows
- [history_suitability](outputs/exports/phase2/current/tables/history_suitability.csv): 312 rows
- [monthly_overall](outputs/exports/phase2/current/tables/monthly_overall.csv): 48 rows
- [development_interval_summary](outputs/exports/phase2/current/tables/development_interval_summary.csv): 312 rows
- [monthly_industry](outputs/exports/phase2/current/tables/monthly_industry.csv): 144 rows
- [monthly_quality_summary](outputs/exports/phase2/current/tables/monthly_quality_summary.csv): 48 rows
- [selection_effects](outputs/exports/phase2/current/tables/selection_effects.csv): 8 rows
- [overlapping_issues](outputs/exports/phase2/current/tables/overlapping_issues.csv): 3 rows
- [development_amount_flags](outputs/exports/phase2/current/tables/development_amount_flags.csv): 2 rows
- [monthly_industry_quality](outputs/exports/phase2/current/tables/monthly_industry_quality.csv): 144 rows
- [interval_quality](outputs/exports/phase2/current/tables/interval_quality.csv): 312 rows
- [development_case_selection](outputs/exports/phase2/current/tables/development_case_selection.csv): 5 rows
- [selected_development_profiles](outputs/exports/phase2/current/tables/selected_development_profiles.csv): 120 rows
- [selected_development_orders](outputs/exports/phase2/current/tables/selected_development_orders.csv): 3477 rows
- [selected_development_quality](outputs/exports/phase2/current/tables/selected_development_quality.csv): 120 rows
- [synthetic_validation](outputs/exports/phase2/current/tables/synthetic_validation.csv): 23 rows
- [validation_results](outputs/exports/phase2/current/tables/validation_results.csv): 10 rows
- [preparation_policy](outputs/exports/phase2/current/tables/preparation_policy.csv): 8 rows
- [feature_specification](outputs/exports/phase2/current/tables/feature_specification.csv): 3 rows
- [researcher_review](outputs/exports/phase2/current/tables/researcher_review.csv): 6 rows
- [open_issues](outputs/exports/phase2/current/tables/open_issues.csv): 4 rows
![development_preparation_inventory](outputs/exports/phase2/current/figures/development_preparation_inventory.png)
## Canonical handoff
- [001_order_header_data.parquet](data/data-example/interim/001_order_header_data.parquet)
- [001_customer_monthly_profiles.parquet](data/data-example/processed/001_customer_monthly_profiles.parquet)
- [order_eligibility.parquet](data/data-example/processed/phase2_quality/current/order_eligibility.parquet)
- [monthly_quality.parquet](data/data-example/processed/phase2_quality/current/monthly_quality.parquet)
## Phase 3 requirements
Load profiles with linked quality and the unchanged evidence reservation. Use development customers only. Recompute longer-window averages from complete totals/counts and carry unknown eligibility, B limitations and currency scope. Select and justify detection evidence requirements in Phase 3.
## Later sensitivity
Predeclared complete B exclusion from the common order population; compare with fixed A/B primary policy
## Scope
Example-data preparation and software verification do not establish behavioural findings or final evaluation performance.

## Completion checklist
```
                                               CRITERION  SUPPORTED                                 EVIDENCE  REVIEWED_AND_SUPPORTED
             Observation and primary population explicit       True phase1_prerequisites, preparation_policy                    True
      Technical representation distinct from eligibility       True            structural, order_eligibility                    True
               Unique enriched orders and verified joins       True        relationships, validation_results                    True
               Documented monthly schema and unique keys       True     monthly_profiles, validation_results                    True
           Core measures reconciled with eligible orders       True                       validation_results                    True
Zero, missing amounts and uncertain eligibility distinct       True      monthly_quality, validation_results                    True
                       Suitability restrictions recorded       True   history_suitability, researcher_review                    True
 Outputs regenerated, reloaded and ready for comparisons       True         roundtrip_validation, run_record                    True
```

Phase completion supported: True. Technical exports do not replace researcher review.
