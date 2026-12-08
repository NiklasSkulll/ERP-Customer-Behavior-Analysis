# Phase 1 assessment report
Run: `20261208T150851Z-34208dfd`
Behavioural procedures executed: **True**
This report records an assessment run. Empirical completion additionally requires researcher review.
## Required outputs
### Data inventory and structural assessment
- [input_versions](tables/input_versions.csv): 4 rows
- [field_inventory](tables/field_inventory.csv): 16 rows
- [structural](tables/structural.csv): 11 rows
- [relationships](tables/relationships.csv): 3 rows
- [lookup_quality](tables/lookup_quality.csv): 3 rows
- [header_conflicts](tables/header_conflicts.csv): 0 rows
- [parse_issues](tables/parse_issues.csv): 0 rows
### Coverage and eligibility assessment
- [date_inventory](tables/date_inventory.csv): 1 rows
- [code_inventory](tables/code_inventory.csv): 24 rows
- [amount_flags](tables/amount_flags.csv): 2 rows
- [development_order_assessment](tables/development_order_assessment.csv): 7021 rows
- [provisional_monthly_profiles](tables/provisional_monthly_profiles.csv): 7488 rows
### Focused exploratory findings
- [monthly_overall](tables/monthly_overall.csv): 48 rows
- [monthly_industry](tables/monthly_industry.csv): 144 rows
- [development_case_selection](tables/development_case_selection.csv): 5 rows
- [selected_development_histories](tables/selected_development_histories.csv): 120 rows
- [selected_development_orders](tables/selected_development_orders.csv): 2809 rows
### Measure and suitability assessment
- [history_assessment](tables/history_assessment.csv): 312 rows
- [comparison_support](tables/comparison_support.csv): 936 rows
- [validation_results](tables/validation_results.csv): 2 rows
### Preparation decisions and open issues
- [preparation_decisions](tables/preparation_decisions.csv): 9 rows
- [open_issues](tables/open_issues.csv): 5 rows
- [researcher_review](tables/researcher_review.csv): 6 rows
- [completion_checklist](tables/completion_checklist.csv): 7 rows
### Evidence-use record
- [evidence_manifest](tables/evidence_manifest.csv): 410 rows
- [evidence_role_counts](tables/evidence_role_counts.csv): 2 rows
## Findings and interpretation
- structure_and_relationships: Pending researcher interpretation.
- coverage_and_eligibility: Pending researcher interpretation.
- development_findings: Pending researcher interpretation.
- measures_and_comparison_support: Pending researcher interpretation.
- phase2_recommendations_and_blockers: Pending researcher interpretation.
- evidence_roles_and_independence: Pending researcher interpretation.
## Consequential blockers and restrictions
- Extraction metadata missing: extraction_date; supply and review its consequences.
- Extraction metadata missing: filters; supply and review its consequences.
- Extraction metadata missing: coverage_evidence; supply and review its consequences.
- Some months lack complete coverage: verify or explicitly restrict comparisons in Phase 2.
- Unresolved eligibility affects development months: obtain ERP clarification before primary profiles.
## Preparation recommendations
```
                      TOPIC                        DECISION_STATUS                                                                                                                      RULE_AND_RATIONALE                                    EVIDENCE_REFERENCE                                                                                                                                                                      NEXT_ACTION
       Observation/coverage          Await extraction confirmation                                                            Use exact declared 24-month bounds; unknown/incomplete months are not zeros. P1.09 / date_inventory / provisional_monthly_profiles                                                                                             Verify extraction date, filters, gaps and MONTH_COVERAGE against extraction records.
       Order representation             Provisional technical rule             Only consistent headers; retain amount once. Quarantine contradictions; investigate missing identities and item duplicates.              P1.04–05 / structural / header_conflicts                                            Exact full-row duplicates are collapsed in memory and counted; resolve conflicting headers and investigate repetition before Phase 2.
                   Mappings                        Documented rule                                         Unique lookup keys, no missing-key matches, validated left joins; retain unknown industry/text.                P1.05 / relationships / lookup_quality Remove only identical complete reference rows and report effects; resolve conflicting mappings. Investigate unmatched assignments without excluding solely for missing industry.
    Document/status/reasons Provisional, requires ERP confirmation    OR and rejection A provisionally included; C excluded; B/unknown codes unresolved. Processing incompleteness alone is not exclusion. P1.06 / code_inventory / development_order_assessment                                                                                                  Confirm observed ERP meanings and any reason exclusions with business evidence.
 Partially rejected amounts             ERP blocker where B occurs                       B stays outside provisional eligible measures, explicitly unresolved until TOTALNETAMOUNT semantics are verified.        P1.14–15 / code_inventory / comparison_support                                                                         Ask ERP owner whether stored header values include rejected portions and specify a consistent treatment.
      Missing/unusual money                Documented measure rule     Missing eligible amounts leave counts available and complete total/average unavailable; retain zero/negative/large values as flags.    P1.11 / amount_flags / selected_development_orders                                                                                              Investigate invalid parsing and unusual values without unsupported blanket filters.
Customer/currency histories            Provisional assessment rule    Grid observed pairs across declared interval; continue after last purchase; keep EUR/GBP separate and unknown industry in summaries.      P1.10–12 / history_assessment / monthly_industry                                                                                        Verify relevant observation intervals; do not impose annual/recent activity requirements.
         Comparison support         Diagnostic, not detection rule Inspect 1/3/6-month adjacent windows; distinguish frequency/money support and zero denominators. Measures are mathematically dependent.                         P1.11–13 / comparison_support                                                                                       Choose and justify detection windows/evidence criteria on development evidence in Phase 3.
        Evidence boundaries                Persisted when declared                              Customer-level hash partition; all currencies together; behavioural exploration restricted to development.   P1.07–08 / evidence_manifest / evidence_record.json                                                                     Load the manifest in later phases; preserve prior-exposure limitations and freeze methods before evaluation.
```
## Validation
```
                                                                                       CHECK  PASSED            DETAIL
                                                                embedded synthetic contracts    True         30 checks
development membership, keys, counts, currency sums, zero/missing and formula reconciliation    True Assertions passed
```
## Evidence and reproducibility
Evidence manifest: `/mnt/d/gitProjekte/ERP-Customer-Behavior-Analysis/data/data-example/interim/phase1_evidence/current`
See run_record.json and artifacts/artifact_manifest.csv for input, specification, software, configuration and artifact references.
No held-out customer behaviour is used for exploration. Previously exposed evidence is not untouched evaluation evidence.
## Phase 2 handoff
Confirm source/coverage/eligibility decisions and resolve the listed blockers before constructing primary profiles. Load the reserved evidence manifest and preserve its roles.
## Completion checklist
```
                                            CRITERION  REVIEWED_AND_SUPPORTED                                                                        EVIDENCE
      Source granularity and relationships understood                   False                                       structural, relationships, lookup_quality
       Quality, code meanings and coverage documented                   False                         code_inventory, date_inventory, run_record, open_issues
                              Three measures assessed                   False                                provisional_monthly_profiles, validation_results
Recorded/eligible/excluded/unresolved distinguishable                    True                      development_order_assessment, provisional_monthly_profiles
                Varied development histories reviewed                   False selected_development_histories, selected_development_orders, comparison_support
         Evidence roles and prior exposure documented                   False                                         evidence_manifest, evidence_record.json
          Actionable Phase 2 recommendations reviewed                   False                                              preparation_decisions, open_issues
```
Phase completion supported: False.

![monthly_development_measures](figures/monthly_development_measures.png)

![selected_development_counts](figures/selected_development_counts.png)

![development_customer_activity](figures/development_customer_activity.png)

![monthly_development_eligibility](figures/monthly_development_eligibility.png)
