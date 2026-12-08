# Phase 1 assessment report
Run: `20261208T224414Z-318f2659`
Behavioural procedures executed: **True**
This report records an assessment run. Empirical completion additionally requires researcher review.
## Required outputs
### Data inventory and structural assessment
- [input_versions](outputs/exports/phase1/current/tables/input_versions.csv): 4 rows
- [field_inventory](outputs/exports/phase1/current/tables/field_inventory.csv): 16 rows
- [structural](outputs/exports/phase1/current/tables/structural.csv): 11 rows
- [relationships](outputs/exports/phase1/current/tables/relationships.csv): 3 rows
- [lookup_quality](outputs/exports/phase1/current/tables/lookup_quality.csv): 3 rows
- [header_conflicts](outputs/exports/phase1/current/tables/header_conflicts.csv): 0 rows
- [parse_issues](outputs/exports/phase1/current/tables/parse_issues.csv): 0 rows
### Coverage and eligibility assessment
- [date_inventory](outputs/exports/phase1/current/tables/date_inventory.csv): 1 rows
- [code_inventory](outputs/exports/phase1/current/tables/code_inventory.csv): 24 rows
- [amount_flags](outputs/exports/phase1/current/tables/amount_flags.csv): 2 rows
- [development_order_assessment](outputs/exports/phase1/current/tables/development_order_assessment.csv): 7021 rows
- [provisional_monthly_profiles](outputs/exports/phase1/current/tables/provisional_monthly_profiles.csv): 7488 rows
### Focused exploratory findings
- [monthly_overall](outputs/exports/phase1/current/tables/monthly_overall.csv): 48 rows
- [monthly_industry](outputs/exports/phase1/current/tables/monthly_industry.csv): 144 rows
- [development_case_selection](outputs/exports/phase1/current/tables/development_case_selection.csv): 5 rows
- [selected_development_histories](outputs/exports/phase1/current/tables/selected_development_histories.csv): 120 rows
- [selected_development_orders](outputs/exports/phase1/current/tables/selected_development_orders.csv): 2809 rows
### Measure and suitability assessment
- [history_assessment](outputs/exports/phase1/current/tables/history_assessment.csv): 312 rows
- [comparison_support](outputs/exports/phase1/current/tables/comparison_support.csv): 936 rows
- [validation_results](outputs/exports/phase1/current/tables/validation_results.csv): 2 rows
### Preparation decisions and open issues
- [preparation_decisions](outputs/exports/phase1/current/tables/preparation_decisions.csv): 9 rows
- [open_issues](outputs/exports/phase1/current/tables/open_issues.csv): 1 rows
- [researcher_review](outputs/exports/phase1/current/tables/researcher_review.csv): 6 rows
- [completion_checklist](outputs/exports/phase1/current/tables/completion_checklist.csv): 7 rows
### Evidence-use record
- [evidence_manifest](outputs/exports/phase1/current/tables/evidence_manifest.csv): 410 rows
- [evidence_role_counts](outputs/exports/phase1/current/tables/evidence_role_counts.csv): 2 rows
## Findings and interpretation
### Observed findings from the current run
- Structure: 146,447 source rows, 128,139 identical surplus rows, 10,000 represented orders and 410 ordering customers. Consistent repeated header amounts are retained once, not summed across items.
- Relationships: 0 customer-master misses; 0 conflicting header records and 0 parsing issues. Missing optional context remains visible in the relationship tables.
- Evidence: 327 development customers and 83 reserved evaluation customers; behavioural findings exclude the latter.
- In-window development inventory: 7,021 recorded orders; 6,936 eligible, 75 excluded and 10 unresolved. These are observed records under the working policy.
- Customer activity: 312 customers have recorded in-window orders; 104 have at most two eligible orders. They remain in the assessment; low activity does not establish stability or inactivity.
- Concentration: the largest customer contributes 32.0% of observed eligible orders; the largest five contribute 50.3%. Overall movements therefore do not establish a typical customer's change.
- Coverage and measures: 24 month(s) have declared complete coverage. Of 7,488 customer-month-currency rows, complete ORDERCOUNT is available for 7,478, complete TOTALORDERNETVALUE for 7,478, and complete AVGORDERNETVALUE for 1,978. Covered months follow the declared coverage evidence; unresolved eligibility and missing amounts are assessed separately.
- 1-month comparison diagnostics: 7,159 complete frequency pairs and 7,159 complete monetary pairs. Lack of complete pairs is not evidence that no behavioural change exists.
- 3-month comparison diagnostics: 5,888 complete frequency pairs and 5,888 complete monetary pairs. Lack of complete pairs is not evidence that no behavioural change exists.
- 6-month comparison diagnostics: 4,011 complete frequency pairs and 4,011 complete monetary pairs. Lack of complete pairs is not evidence that no behavioural change exists.

Researcher sign-off recorded: **True**. Prepared summaries require final review when False.
- structure_and_relationships: Use one consistently represented SALESORDER, with its header amount retained once. Collapse only identical full rows; verify unique mapping keys and left joins. Preserve originals and otherwise usable orders with missing context.
- coverage_and_eligibility: The user reports no customer/type/status filters. The user explicitly confirmed complete inclusion of orders throughout the declared 24-month interval; all 24 months are marked covered on that basis. Apply the agreed OR/A rule, exclude C, keep B and unknown rejection statuses unresolved, and distinguish no recorded orders from zero eligible orders affected by excluded or unresolved statuses.
- development_findings: Use overall/industry summaries and varied selected development histories to assess suitability. Keep sparse customers, including those with at most two eligible orders, and distinguish low activity, excluded-only records and insufficient evidence. Aggregate concentration cannot establish an individual change.
- measures_and_comparison_support: Distinct eligible orders, once-per-order amounts and total/count averages describe the observed inventory. Complete monthly measures and comparisons remain unavailable where coverage or eligibility is unresolved. The three measures are dependent; monetary histories remain currency-specific.
- phase2_recommendations_and_blockers: Adopt the documented parsing, duplicate, join, eligibility and missing-value rules. Carry the user-confirmed coverage into Phase 2, reassess it if the source scope changes, and settle partially rejected amount treatment before primary profiles. Select evidence thresholds/windows on development evidence in Phase 3; do not impose an arbitrary customer-wide activity cutoff now.
- evidence_roles_and_independence: Reuse the persisted customer-level reservation with all currencies together. Development findings must not inspect reserved evaluation behaviour. Freeze preparation, detection, taxonomy and description rules before final evaluation; overlapping comparisons are dependent.
## Consequential blockers and restrictions
- Unresolved eligibility affects development months: obtain ERP clarification before primary profiles.
## Preparation recommendations
```
                      TOPIC                                    DECISION_STATUS                                                                                                                                                                                  RULE_AND_RATIONALE                                                                         EVIDENCE_REFERENCE                                                                                                                                                       NEXT_ACTION
       Observation/coverage        Confirmed by user for the declared interval                                Use 2024-10-01 through 2026-09-30 with all 24 months covered, based on the user confirmation that every order is included and no customer/type/status filters apply. P1.09 / provisional_monthly_profiles / explicit user confirmation of interval completeness                  Carry this coverage declaration into Phase 2; reassess if inputs or bounds change. Resolve eligibility/missing-value restrictions independently.
       Order representation                 Adopted preparation recommendation                                               Collapse only identical full normalized source rows; require consistent headers and retain each order/header amount once. Preserve original extracts.                                                   P1.04–05 / structural / header_conflicts                      Implement and reconcile the unique Phase 2 order table; investigate repeated rows and resolve any conflicting identities/headers before use.
                   Mappings                 Adopted preparation recommendation                                                              Use unique reference keys and validated left joins; never match missing keys. Keep otherwise usable orders with missing industry/text.                                                     P1.05 / relationships / lookup_quality                                              Report unmatched context and deduplication effects; investigate conflicting assignments without arbitrary selection.
    Document/status/reasons   Agreed working policy; exceptions remain visible                         Use OR/A; exclude C. B and missing/unknown rejection remain unresolved. Processing incompleteness alone does not exclude; reasons are contextual unless verified otherwise.      P1.06 / code_inventory / development_order_assessment / user-confirmed working policy                                                Apply consistently to the three measures; review new codes and document any verified additional reason exclusions.
 Partially rejected amounts Unresolved inclusion; outside provisional measures                                                       Keep B outside eligible summaries and report its extent. Do not reconstruct non-rejected amounts or merge unresolved B with fully rejected C.                                             P1.14–15 / code_inventory / comparison_support              Clarify TOTALNETAMOUNT semantics with the ERP owner; record the adopted primary-population treatment and effects before generating primary profiles.
      Missing/unusual money                               Adopted measure rule                                       An eligible missing amount remains counted but invalidates its complete total/average. No zero imputation or blanket exclusion of zero/negative/large values.                                         P1.11 / amount_flags / selected_development_orders                                       Carry measure-specific missingness and investigate unusual values; justify corrections using evidence, not magnitude alone.
Customer/currency histories         Adopted retention and assessment principle Retain sparse customers, including at most two eligible orders. Assess each comparison; keep unknown industry, continue justified observation after last purchase and separate monetary currencies.           P1.10–12 / history_assessment / monthly_industry / development_customer_activity   Define covered customer-currency intervals in Phase 2; retain insufficient-evidence outcomes and do not claim meaningful GBP comparisons from isolated records.
         Comparison support   Diagnostics retained; detection choices deferred                                                                     Keep 1/3/6-month support diagnostics; do not adopt a fixed customer activity cutoff. Counts, totals and averages are dependent.                            P1.11–13 / comparison_support / monthly_development_eligibility             Develop and justify comparison windows, magnitude/variability criteria and minimum evidence on development data in Phase 3; freeze before evaluation.
        Evidence boundaries                     Adopted persistent reservation                                                               Reuse the existing customer-level manifest, keeping all currencies together; behavioural exploration uses development customers only.                                        P1.07–08 / evidence_manifest / evidence_record.json Preserve roles in later phases; freeze preparation, detection, taxonomy and descriptions before reserved evaluation. Report dependence and prior-exposure limits.
```
## Validation
```
                                                                                       CHECK  PASSED            DETAIL
                                                                embedded synthetic contracts    True         30 checks
development membership, keys, counts, currency sums, zero/missing and formula reconciliation    True Assertions passed
```
## Evidence and reproducibility
Evidence manifest: `data/data-example/interim/phase1_evidence/current`
See run_record.json and artifacts/artifact_manifest.csv for input, specification, software, configuration and artifact references.
No held-out customer behaviour is used for exploration. Previously exposed evidence is not untouched evaluation evidence.
## Phase 2 handoff
Confirm source/coverage/eligibility decisions and resolve the listed blockers before constructing primary profiles. Load the reserved evidence manifest and preserve its roles.
## Completion checklist
```
                                            CRITERION  REVIEWED_AND_SUPPORTED                                                                        EVIDENCE
      Source granularity and relationships understood                    True                                       structural, relationships, lookup_quality
       Quality, code meanings and coverage documented                    True                         code_inventory, date_inventory, run_record, open_issues
                              Three measures assessed                    True                                provisional_monthly_profiles, validation_results
Recorded/eligible/excluded/unresolved distinguishable                    True                      development_order_assessment, provisional_monthly_profiles
                Varied development histories reviewed                    True selected_development_histories, selected_development_orders, comparison_support
         Evidence roles and prior exposure documented                    True                                         evidence_manifest, evidence_record.json
          Actionable Phase 2 recommendations reviewed                    True                                              preparation_decisions, open_issues
```
Phase completion supported: True.

![monthly_development_measures](outputs/exports/phase1/current/figures/monthly_development_measures.png)

![selected_development_counts](outputs/exports/phase1/current/figures/selected_development_counts.png)

![development_customer_activity](outputs/exports/phase1/current/figures/development_customer_activity.png)

![monthly_development_eligibility](outputs/exports/phase1/current/figures/monthly_development_eligibility.png)
