# Phase 3 detection and characterisation report
Run: `20261210T135943Z-19a2b465`; Phase 2: `20261209T185626Z-c75173e1`.
Scope: analysis of ERP-structured example data. Calibration and review use only the persisted development subset; the evaluation subset remains reserved.
Data origin: identifiers are consistently replaced and monetary amounts randomized, preserving zeros, signs and missingness. Original monetary rankings and trends are not preserved. Findings describe these example data.
No final evaluation or taxonomy assignment is performed in this phase.
## Findings from this run
```
                                   ITEM  COUNT                                                       DENOMINATOR
                              customers    312                     development customers represented in profiles
            customer_currency_histories    312                                             development histories
                     metric_comparisons   8112               two primary metric comparisons per full window pair
                    original_detections     71                                     qualifying metric comparisons
                                 events     30                                   bounded consolidated candidates
             possible_full_window_pairs   4056                calendar-grid support before metric/evidence gates
boundary_positions_without_full_windows   3120               monthly split positions outside full-window support
                           window_pairs   4056 full adjacent window pairs; mutually exclusive outcome categories
                         detected_pairs     53 full adjacent window pairs; mutually exclusive outcome categories
    fully_assessable_no_detection_pairs    522 full adjacent window pairs; mutually exclusive outcome categories
partially_assessable_no_detection_pairs    417 full adjacent window pairs; mutually exclusive outcome categories
                     unassessable_pairs   3064 full adjacent window pairs; mutually exclusive outcome categories
                    ORDERCOUNT:detected     32                                                metric comparisons
                ORDERCOUNT:no_detection    960                                                metric comparisons
                ORDERCOUNT:unassessable   3064                                                metric comparisons
            TOTALORDERNETVALUE:detected     39                                                metric comparisons
        TOTALORDERNETVALUE:no_detection    532                                                metric comparisons
        TOTALORDERNETVALUE:unassessable   3485                                                metric comparisons
```
## Adopted method
Adjacent complete windows; ORDERCOUNT OR TOTALORDERNETVALUE; AVGORDERNETVALUE descriptive.
Local reference AAD; strict variability exceedance; inclusive magnitude gates; conservative reference support.
Bounded count-priority peak grouping is operational and may leave close changes ambiguous.
Parameter status: calibrated. Numerical settings are study-specific operational choices, not statistically established critical values.
## Restrictions
Sparse/zero references may be unassessable. A missing complete metric is never zero. No detection does not prove stability.
Recorded nominal example values; B amount semantics unknown; no revenue, motive, churn or acquisition claims.
Seasonality is not adjusted. A window difference or follow-up aggregate does not establish a continuous duration.
Average-only changes may be missed; selected non-detections and the offsetting invented pilot document this limitation.
Feature rows retain their own comparison windows. Plots and order-review summaries use the event anchor windows; they do not summarise every member-metric window.
## Researcher interpretation and decisions
design: Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence review assisted by Codex. Previously adopted count OR money detection, descriptive average, customer-currency scope, AAD and 6+6 complete-month comparisons are retained. The researcher accepted conservative support requirements and restricted applicability in chat on 2026-12-10. No comparison implies statistical significance; adjacent rolling comparisons are dependent. GBP remains separate and is not empirically established by the available development evidence.
calibration: Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence review assisted by Codex. Retain 6+6 months, variability multiplier 2, 50% relative magnitude above the stated floors, monthly absolute minima 0.5 orders and 100 units of the respective currency, and reference support of three active months / three count orders / six money orders. These are operational choices, not estimated optimal or economically validated cutoffs. Multipliers 1.5/2/2.5 yield 47/30/19 events; event count is not an objective. The 3+3 configuration changes several coupled requirements and does not establish superiority. The 100-unit monetary minimum is a pragmatic safeguard combined with relative magnitude and AAD; no domain-validated financial materiality claim is made. Retention and its limitations are recorded in CALIBRATION_DECISIONS.
event_review: Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence review assisted by Codex. Inspected all 12 selected customers using full 24-month profiles and underlying selected orders; available monthly counts/totals reconcile. Reviewed all five available broad groups, sparse support, isolated-order concentration, excluded/unresolved orders, B contributions, opposite-direction events and follow-up. Reviewed saved plots for the newly added money/no-detection/insufficient-evidence cases. Case observations are explicitly analyst-authored in CASE_REVIEWS, separate from automatic candidates; they establish traceability/plausibility, not detection accuracy. One rebound case remains ambiguous. No reserved histories were inspected. The corrected selection in run 20261210T134904Z-921f11dd introduced CU602478734397; its full history and ten underlying eligible orders were additionally inspected and monthly values reconciled. The count-only decline is retained with single-order monetary/average support and unavailable follow-up explicitly noted. The retired CU703630681710 review remains historical evidence in the reconciliation ledger.
taxonomy_readiness: Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence review assisted by Codex. Twelve cases from twelve customers now include count-only, money-only and combined detections, both directions, a rebound/ambiguous case, assessable non-detection and wholly unassessable histories. The full 30-candidate register remains unchanged. This is sufficient to start exploratory taxonomy construction with explicit restrictions: 178/312 histories wholly unassessable, EUR-only selected collection, no established opposite-dimension combination, no standalone average trigger, no validated activation rule from zero reference, limited follow-up and unknown B amount semantics. Missing diversity is not evidence that a type does not exist. Phase 4 must preserve these limits; final evaluation remains reserved.
## Evidence tables
- [comparisons](outputs/exports/phase3/archive/tables/comparisons.csv): 8112 rows
- [events](outputs/exports/phase3/archive/tables/events.csv): 30 rows
- [event_links](outputs/exports/phase3/archive/tables/event_links.csv): 71 rows
- [feature_evidence](outputs/exports/phase3/archive/tables/feature_evidence.csv): 90 rows
- [processing_summary](outputs/exports/phase3/archive/tables/processing_summary.csv): 18 rows
- [unassessable_reasons](outputs/exports/phase3/archive/tables/unassessable_reasons.csv): 7 rows
- [pilot_summary](outputs/exports/phase3/archive/tables/pilot_summary.csv): 9 rows
- [calibration_summary](outputs/exports/phase3/archive/tables/calibration_summary.csv): 72 rows
- [calibration_events](outputs/exports/phase3/archive/tables/calibration_events.csv): 214 rows
- [calibration_decisions](outputs/exports/phase3/archive/tables/calibration_decisions.csv): 3 rows
- [cases](outputs/exports/phase3/archive/tables/cases.csv): 12 rows
- [case_review_reconciliation](outputs/exports/phase3/archive/tables/case_review_reconciliation.csv): 13 rows
- [order_review_evidence](outputs/exports/phase3/archive/tables/order_review_evidence.csv): 12 rows
- [selected_development_profiles](outputs/exports/phase3/archive/tables/selected_development_profiles.csv): 288 rows
- [selected_development_orders](outputs/exports/phase3/archive/tables/selected_development_orders.csv): 623 rows
- [selected_customer_activity_context](outputs/exports/phase3/archive/tables/selected_customer_activity_context.csv): 288 rows
- [synthetic_validation](outputs/exports/phase3/archive/tables/synthetic_validation.csv): 10 rows
- [validation_results](outputs/exports/phase3/archive/tables/validation_results.csv): 8 rows
- [researcher_review](outputs/exports/phase3/archive/tables/researcher_review.csv): 4 rows
## Figures
![comparison_assessability](outputs/exports/phase3/archive/figures/comparison_assessability.png)
![case-041f5cd7a331170af3055060](outputs/exports/phase3/archive/figures/case-041f5cd7a331170af3055060.png)
![case-f424c07e78dcf7291501a7aa](outputs/exports/phase3/archive/figures/case-f424c07e78dcf7291501a7aa.png)
![case-ccefddad7c88b234b44c6296](outputs/exports/phase3/archive/figures/case-ccefddad7c88b234b44c6296.png)
![case-e88424590422e38866ad4013](outputs/exports/phase3/archive/figures/case-e88424590422e38866ad4013.png)
![case-7228e1312868a045f57a7b58](outputs/exports/phase3/archive/figures/case-7228e1312868a045f57a7b58.png)
![case-277b2f0493e468a839c965b4](outputs/exports/phase3/archive/figures/case-277b2f0493e468a839c965b4.png)
## Phase 4 handoff
Reusable CSV/Parquet/schema evidence: `data/data-example/processed/phase3_evidence/current`.
## Review status and next phase
The selected-case review, parameter decisions and documented restrictions are confirmed. Publication appends the verified completion checklist.
Proceed to Phase 4 using the complete candidate register, original links and reviewed case collection. Unselected candidates retain their actual review status; candidate dimensions are not final taxonomy types.
Keep manual observations distinct from automatic detections and preserve ambiguity and applicability limits.
B-exclusion sensitivity remains predeclared for Phase 6. Reserved evaluation histories remain untouched until the complete method is frozen.

## Completion checklist
```
                                              CRITERION  SUPPORTED                                     EVIDENCE  REVIEWED_AND_SUPPORTED
 Comparison and operational significance rules explicit       True  detection_specification.json, configuration                    True
                     Reproducible development execution       True       validation_results, input fingerprints                    True
Unavailable comparisons and repeated detections handled       True comparisons, event_links, processing_summary                    True
       Traceable candidate measurements and limitations       True      feature_evidence, order_review_evidence                    True
            Consequential development checks documented       True       calibration_summary, researcher_review                    True
      Usable or explicitly restricted taxonomy evidence       True                     cases, researcher_review                    True
```

Phase completion supported: True. Empirical calibration and researcher review remain distinct from technical checks.
