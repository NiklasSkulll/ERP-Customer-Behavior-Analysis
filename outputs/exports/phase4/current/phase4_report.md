# Phase 4 taxonomy-development report

Run `20261213T143844Z-5a568dd5`; upstream `20261210T135943Z-19a2b465`; codebook `phase4-taxonomy-v0.1.0`.

Scope: development on ERP-structured example data, randomized monetary amounts, EUR-only empirical support. No independent evaluation or automatic full-register classification.

## Current development state

Selected cases: 14; customers: 14; automatic events: 12. Phase 4 reviews: {'confirmed': 14}

Provisional matches are criteria probes, not researcher-confirmed labels. Original Phase 3 review fields and manual observations remain unchanged.

## Scientific interpretation and remaining work

The following summaries are analyst-prepared assessments. Researcher confirmation: True. Per-case provenance is retained in analyst_case_reviews.

purpose_and_scope: Researcher-confirmed assessment on 2026-12-13 of run 20261213T133403Z-e6113aff: retain the five-type, event-level descriptive taxonomy of ordering activity and recorded net order value at the focal wholesaler. All fourteen case assessments and six scientific summaries were explicitly approved in chat. Empirical support remains EUR example data; randomized amounts do not establish monetary trends outside the transformed examples.

interpretive_value_and_type_boundaries: Retain ACT_UP, ACT_DOWN, VAL_UP, VAL_DOWN and ACT_ZERO. Four directional labels operationalize interpretable dimensions but mostly reuse detection; the distinct zero-order end state, explicit hierarchy and window/evidence boundaries provide additional structure. ACT_ZERO entails ACT_DOWN and requires a qualifying count decrease to exactly zero in its complete comparison window. Average and temporal properties remain descriptors; no new threshold is justified.

evidence_and_counterexamples: The reviewed saved run contains fourteen cases from fourteen customers, including twelve automatic events and two history cases. All five candidates have provisional supporting examples. The two additions supply count-only and money-only increases. CU100404718326 shows that ACT_ZERO need not qualify monetarily; CU699179840824 shows that money-only does not imply unchanged activity; CU602478734397 cautions against an average type based on one subsequent order. These are development observations, not independent evaluation labels.

combinations_conflicts_and_uncovered_cases: No conflicting provisional label combination was found. Two selected combined events use different strongest feature windows and must retain that distinction. History cases without automatic events remain outside event-level probes while manual activity and insufficient evidence stay visible. Missing monetary support remains indeterminate. No Other, activation, persistence, average-change or single-order-driven type is added merely to increase coverage.

revision_reassessment_no_unresolved_contradictions: The researcher confirmed the fourteen case assessments and six scientific summaries on 2026-12-13 after review of run 20261213T133403Z-e6113aff. No unresolved conceptual contradiction was identified within the five retained definitions under their stated restrictions. No type meaning, eligibility rule, detector threshold, event identity or upstream review changed; no semantic revision or reassessment is required. The missing-parent rendering correction was verified in the reviewed run. The next publication records the approved release if all existing checks pass.

phase5_readiness_and_restrictions: The researcher approved this version for Phase 5 on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff. The specification is operationally explicit for the adopted core with no new numerical calibration deferred. Current case bindings and the final assessment binding are confirmed; release remains conditional on their agreement and successful technical/export checks in the next run. Preserve actual metric windows, the four outcomes, dependent-measure and quality restrictions, EUR-only support and unknown B semantics. Independent evaluation and the later full-method freeze remain Phase 5/6 work.

## Required outputs

[Taxonomy overview](outputs/exports/phase4/current/taxonomy_overview.md)

[Type codebook](outputs/exports/phase4/current/type_codebook.md)

[Phase 5 handoff](outputs/exports/phase4/current/phase5_handoff.md)

## Evidence tables

[codebook](outputs/exports/phase4/current/tables/codebook.csv): 5 rows

[parameters](outputs/exports/phase4/current/tables/parameters.csv): 13 rows

[relationships](outputs/exports/phase4/current/tables/relationships.csv): 10 rows

[cases](outputs/exports/phase4/current/tables/cases.csv): 14 rows

[case_probes](outputs/exports/phase4/current/tables/case_probes.csv): 70 rows

[combinations](outputs/exports/phase4/current/tables/combinations.csv): 14 rows

[type_examples](outputs/exports/phase4/current/tables/type_examples.csv): 70 rows

[decisions](outputs/exports/phase4/current/tables/decisions.csv): 8 rows

[revisions](outputs/exports/phase4/current/tables/revisions.csv): 0 rows

[iterations](outputs/exports/phase4/current/tables/iterations.csv): 2 rows

[review_history](outputs/exports/phase4/current/tables/review_history.csv): 14 rows

[review_template](outputs/exports/phase4/current/tables/review_template.csv): 14 rows

[analyst_case_reviews](outputs/exports/phase4/current/tables/analyst_case_reviews.csv): 14 rows

[researcher_review](outputs/exports/phase4/current/tables/researcher_review.csv): 6 rows

[scope_restrictions](outputs/exports/phase4/current/tables/scope_restrictions.csv): 7 rows

[extension_candidates](outputs/exports/phase4/current/tables/extension_candidates.csv): 6 rows

[register_coverage](outputs/exports/phase4/current/tables/register_coverage.csv): 6 rows

[register_windows](outputs/exports/phase4/current/tables/register_windows.csv): 30 rows

[phase3_cases](outputs/exports/phase4/current/tables/phase3_cases.csv): 12 rows

[phase3_review_history](outputs/exports/phase4/current/tables/phase3_review_history.csv): 13 rows

[processing_summary](outputs/exports/phase4/current/tables/processing_summary.csv): 18 rows

[selected_features](outputs/exports/phase4/current/tables/selected_features.csv): 36 rows

[selected_comparisons](outputs/exports/phase4/current/tables/selected_comparisons.csv): 364 rows

[selected_profiles](outputs/exports/phase4/current/tables/selected_profiles.csv): 336 rows

[selected_orders](outputs/exports/phase4/current/tables/selected_orders.csv): 751 rows

[selected_quality](outputs/exports/phase4/current/tables/selected_quality.csv): 336 rows

[context_reconciliation](outputs/exports/phase4/current/tables/context_reconciliation.csv): 336 rows

[validation_results](outputs/exports/phase4/current/tables/validation_results.csv): 5 rows

## Restrictions

No monetary trends outside the transformed examples, churn, motives, realised revenue, exact onset or uninterrupted persistence follow. Same-event labels can use different windows. No detection is not stability. B-exclusion sensitivity remains Phase 6 work.

## Manual review

Inspect every selected case, actual per-feature windows, counterexamples and quality restrictions. Enter binding-specific Phase 4 reviews and final summaries before release. Revisions require affected-case re-examination. No precision/recall/F1 is computed for these development probes.

## Completion checklist
```
                                            CRITERION  SUPPORTED  REVIEWED_AND_SUPPORTED                                                                  RESTRICTION
                              purpose_and_perspective       True                    True Development on EUR example evidence; independent evaluation remains reserved
                               assessable_definitions       True                    True Development on EUR example evidence; independent evaluation remains reserved
                           combinations_and_conflicts       True                    True Development on EUR example evidence; independent evaluation remains reserved
                 insufficient_and_unrepresented_cases       True                    True Development on EUR example evidence; independent evaluation remains reserved
final_development_review_no_unresolved_contradictions       True                    True Development on EUR example evidence; independent evaluation remains reserved
               versioned_implementation_ready_handoff       True                    True Development on EUR example evidence; independent evaluation remains reserved
```

Phase completion and Phase 5 release: True. Final evaluation remains reserved.
