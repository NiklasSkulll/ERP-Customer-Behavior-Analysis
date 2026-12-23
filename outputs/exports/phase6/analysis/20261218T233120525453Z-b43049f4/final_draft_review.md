# Phase 6: Final draft and research-question assessment

As of 2026-12-19 (Europe/Berlin). Based on the final draft `20261218T233120525453Z-b43049f4`, executed and comprehensively reviewed by the researcher.

The following synthesis was subsequently formulated from the verified results with AI assistance. It is a new final assessment for review; the preceding human reviews and their seals remain acknowledged and unchanged. Final confirmation of these newly formulated conclusions is not presumed.

## Result verification

Both publication manifests and all 60 CSV/Parquet/schema triplets are valid. Before the subsequent preparation of the new execution configuration, the researcher-saved notebook matched the published authored-source binding exactly; all ten code cells were executed without a saved exception. All four receipts are valid. The consolidated controlled results table matches the verified benchmark in every checked table value. No analysis was rerun.

## B exclusion

Three B orders affect three different customer-months and a total recorded net order value of 155342.68 EUR. The monthly comparison universe remains unchanged at 288 rows for twelve customers. Independent arithmetic checks confirm for every month that the count difference equals the number of excluded orders and the total-value difference equals their recorded amounts; averages are calculated from the remaining totals and counts. A month becoming zero-order has an undefined average rather than a zero average. Details of the affected months are in `verification.json`.

The four consolidated events remain identical, including timing, memberships, labels, assessability, measure/rule evidence and texts. Individual window values and subordinate criteria change for B-affected customers; final window statuses and evidence gates remain unchanged. In total, 30 of the 312 metric-window comparison rows change. Relative-reference assessment changes in four rows, and the variability condition changes from unmet to met in four rows; final non-match decisions remain unchanged. Changed subordinate criteria are counted in verification.json. The B-affected customers differ from the two customers with automatic events. These findings therefore show local stability under this particular limited B exposure, rather than general robustness or clarified ERP amount semantics. Unchanged event texts do not constitute an additional independent description evaluation.

Across the fixed scenario mix, matching variants of ±1/±2/±3 months yield 1409/1806/2180 TP, 2334/1937/1563 FP and 3191/2794/2420 FN. References and detections remain identical; only the scoring correspondence changes. Scenario-specific results are authoritative; aggregate counts are not universal performance estimates.

## Complete-workflow interpretation

The sole initial manual observation has no corresponding automatic detection. It meets no type in the isolated fixed-window comparison, so the missing workflow match is not an established assignment error. Four automatic detections have no matching initial manual reference. Without complete ground truth, they cannot be described as four established false alarms. Four workflow reviews consequently remain uncertain. Detailed evidence supports the executed assignments but cannot replace a missing independent behavioural reference. Description omissions remain separate negative findings.

## Research questions

### MAIN

What types of significant changes in purchasing behavior among B2B wholesale customers can be automatically identified, classified, and described in an explainable manner based on ERP order data?

The developed procedure can use monthly ERP order profiles to detect and assign directed changes in ordering activity (ACT_UP/ACT_DOWN), recorded net order value (VAL_UP/VAL_DOWN), and an entirely zero-order comparison window (ACT_ZERO as an ACT_DOWN subtype), and describe them through rules and actual window, measure and condition evidence. Combinations across the two core dimensions are supported by the design. Empirical performance is conditional, however: controlled detection varies substantially across scenarios; the held-out histories produce four automatically assigned events, but only one independently assessed initial type-reference case, whose judgments are all negative. The 89 assessed factual claims in the descriptions are correct, but only 19/35 required text items and 14/20 evidence items are fully satisfied. This supports implemented, traceable execution, but does not establish generally reliable detection, independent confirmation of every positive type or practical usefulness.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv

**Limitations:** Twenty-four months of example histories from a single example business setting; twelve selected customers and a small initial reference base; empirical evidence only for EUR and randomised example monetary values; unknown B amount semantics; mathematically dependent measures and overlapping windows/events; AI assistance and a sole human reviewer familiar with the method. No user study. The three measures do not provide independent confirmation; AVGORDERNETVALUE remains descriptive. B exclusion preserves all four event results here, but affects only three orders.

**Unsupported claims:** No general or cross-company reliability; no independent validation of all five positive types; no causal customer motives, realised revenue, profitability/churn conclusions, statistical significance or demonstrated usefulness.

### SQ1

To what extent can purchasing behaviour changes be detected through time-window-based comparisons of customer profiles derived from ERP data, according to the defined significance criteria?

The fixed adjacent six-month windows detect selected changes when observation and evidence are sufficient, but do not capture every deviation. Across 27 controlled configurations with 200 realisations each, there are no processing failures. At the primary ±2-month tolerance, recall ranges from 22.5% to 75.5% for abrupt configurations and from 19.5% to 29.5% for weak changes; the sparse-change scenario reaches 3.0%. Ordinary null controls S01–S04 produce 328 alarms in 1600 observed history-years (0.205/year); isolated-large-order and seasonal stress cases remain separate. Short temporary states, nearby changes, missing evidence and incompletely observable edge positions limit detection. Matching sensitivity yields a total of 1409/1806/2180 matches at ±1/±2/±3, with identical detected events; this changes scoring. The incomplete reference in the observed example histories does not permit a comprehensive estimate of detection accuracy.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md

**Limitations:** The scenario mix and EUR generator do not support a universal accuracy estimate. MCSE describes simulation variation under each scenario, not uncertainty about a customer population. The gradual scenario uses a six-month reference interval; its recall of 83.5% is not directly comparable with point references. The edge cases lie outside fully observable 6+6 comparisons. Overlapping windows are dependent.

**Unsupported claims:** No general completeness or statistical significance; no established false-alarm judgment for the four additional example-history detections; no equation of non-detection with unchanged behaviour.

### SQ2

Which interpretable change types can be developed from the examined behavioural patterns and conceptual and domain-informed reasoning, and which characteristics distinguish these types and support their combination?

The taxonomy separates directed changes in ordering activity and recorded net order value and allows simultaneous types across dimensions. ACT_ZERO refines activity decrease through an entirely zero-order comparison window; averages supplement the description. These distinctions are defined and were constructed using development cases. The held-out reference provides a counterexample involving a three-month interruption followed by resumed ordering: three orders remain in the fixed comparison half-year, the activity decrease does not strictly exceed twice AAD, and the value decrease fails the variability condition. No type qualifies. This documents a reach limit of the fixed aggregation and operationalised significance criteria. The four automatic events illustrate individual types and ACT_UP combined with VAL_UP, but do not independently confirm their adequacy.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_type_outcomes.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; data/data-example/processed/phase5_classification/current/phase6_handoff.json

**Limitations:** Only one determinately negative isolated reference case and no independently labelled initial positive types. Combinations, hierarchy and distinctiveness are therefore not comprehensively assessed empirically. The researcher also developed the method; automatic assignments are not independent taxonomy validation.

**Unsupported claims:** No complete taxonomy validity, representative type distribution or conceptual gap established solely by this non-match; no retrospective reinterpretation of the interruption as ACT_ZERO.

### SQ3

How reliably can detected change events be assigned to the developed types using documented rules, and which cases remain ambiguous or unassigned?

In the isolated comparison of the directly supplied manual reference event, the automatic and manual positive type sets agree exactly: both are empty, yielding exact match 1/1. Each of the five types has exactly one determinate negative reference judgment; TP, FP and FN are all zero, reference positives are zero, and type-specific precision and recall are undefined. The case remains unassigned for explained unmet criteria (1/1); neither ambiguity nor a technical failure occurs in that case. In the automatic workflow, four events are assigned without conflicts, one with partial assessability of the other dimension. This execution is documented, while independent positive-assignment reliability remains unresolved because positive references are absent.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_rule_conditions.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_type_outcomes.csv

**Limitations:** A single empty reference set cannot establish positive sensitivity/precision, class discrimination or general accuracy. The four disclosed automatic events are not independently formed reference labels. Technical contract tests and development conformity do not replace this evidence.

**Unsupported claims:** No interpretation of 1/1 as general 100% accuracy, no zero values for undefined positive-type metrics, and no forced assignment when criteria are unmet or evidence is insufficient.

### SQ4

To what extent do the generated descriptions represent the detected changes and the rationale for their type assignments accurately, completely and in a manner traceable to the underlying data?

The five assessed descriptions contain 89 factual claims judged correct and source-supported, including 28 numeric claims; text factual correctness is 89/89. No incorrect values/units or unsupported causal or persistence statements were found. Completeness is substantially lower: 19 of 35 required text items (54.3%) and 14 of 20 evidence items (70.0%) are fully satisfied. Overall, 21 items remain partially satisfied and one is missing. Actual measure windows and linked three-measure values are traceable, but quantitative condition rationale and relevant limitations are not always fully communicated. In particular, the short negative-reference text lacks a complete quantitative before/after explanation. Factual correctness therefore coexists with consequential omissions.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_description_evidence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_description_records.csv; outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md

**Limitations:** Project-specific atomic-claim and binary-item assessment under the predefined rounding policy; five texts, a small and dependent case base, and human review familiar with the method and assisted by AI. The evidence and text layers have different denominators, rather than providing two independent factual-correctness scores. The reference description record lacks a direct codebook version/hash entry; the global frozen provenance chain is available, and local completeness was assessed conservatively.

**Unsupported claims:** No demonstrated comprehensibility, usefulness or acceptance by sales staff; no original FineSurE evaluation, independent intersubjective agreement, or inference of complete explanation from 89 correct claims.

## Framework and backlog alignment

The five required output groups from Framework 6.4 are available: frozen protocol, controlled benchmark, actual case/assignment/description assessment, workflow and predefined sensitivities, and this research-question synthesis. P6.01–P6.09 are documented through the protocol and benchmark. P6.10–P6.16 were performed with the actually available blinded reference but do not achieve broad independent positive taxonomy/assignment validation; the consequences are explicitly bounded rather than claiming complete case coverage. P6.17–P6.23 are supported by sealed claim/item/workflow assessments and actual sensitivities. A completed assessment is now available for P6.24–P6.27; its publication and final human confirmation are pending. The backlog file is not rewritten here as routine session maintenance.

The seven completion criteria are filled in `final_assessment_draft.json`. The first criterion explicitly uses `infeasible_with_consequences` for the breadth of positive validation that cannot be attained with this reference base; it does not assert technical impossibility or replace a failed computation. The other criteria assess traceable completion rather than desired performance values. Under Framework 6.5, negative or inconclusive results do not prevent completion when limitations and consequences are disclosed and confirmed.

## Next step

The notebook contains the complete assessment structure in FINAL_ASSESSMENTS. MODE remains final, RUN_FINAL_BENCHMARK=False and FINAL_RESEARCHER_CONFIRMED=False; the exact final binding remains empty for now. Reload the notebook from disk, restart the kernel, Run All and save. This run publishes the completed research-question answers and produces their exact new final binding. The concrete conclusions and seven criteria must then be reviewed and explicitly confirmed. The benchmark and preceding seals do not need to be repeated. Until then, current remains the unchanged, still unconfirmed first final draft.
