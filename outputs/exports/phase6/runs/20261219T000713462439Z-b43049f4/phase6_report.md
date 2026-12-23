# Phase 6 - final

Final assessment publication; consult actual completion checklist

Method and protocol are frozen. Completion is derived from the exact final release and all seven reviewed criteria.

## Completion and evidence scope

Phase complete: **True**.

Controlled detection evidence, held-out example histories, rule conformity and description quality answer different claims. A second independent human review and a user study are absent.

The researcher reviewed the released AI-assisted final assessment.

| Criterion | Supported | Reviewed and supported |
| --- | --- | --- |
| core_assessments | True | True |
| counts_denominators_references | True | True |
| taxonomy_distinct_from_conformity | True | True |
| description_distinct_from_usefulness | True | True |
| workflow_and_sensitivities | True | True |
| revisions_distinguishable | True | True |
| research_questions_answered | True | True |

## Findings, decisions and limits

### core_assessments

The planned components were assessed using the available evidence: 5400 controlled histories, twelve held-out customers, one isolated reference case, five descriptions and the predefined sensitivities. The breadth of independent positive taxonomy and assignment validation cannot be achieved with the initially sealed reference: all five type judgments for the sole reference event are determinately negative. Consequently, positive-type accuracy and representative taxonomy coverage cannot be estimated; the corresponding findings remain limited or inconclusive. The four disclosed automatic events and development cases are not retrospectively treated as independent positive references. Additional independent positive references would require future work; no labels are forced and no primary settings are recalibrated.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; docs/framework/fuucce_framework.md sections 6.3 and 6.5

### counts_denominators_references

Controlled assessment: 27 configurations with 200 realisations each, no processing failures; primary tolerance ±2 months, supplementary ±1/±3. Scenario-specific denominators, undefined ratios and Monte Carlo variation remain separate. Observed histories: twelve customers, 288 customer-months, one manually specified reference event and four automatic events at two customers. Isolated assignment: exact match 1/1 for the empty positive type set; one determinate negative judgment per type, zero reference positives, and undefined precision/recall. The single unassigned reference case is an explained criteria non-match. Descriptions: five texts, 89 assessed factual claims; 19/35 text items and 14/20 evidence items fully satisfied. Overlapping windows, measures and events are dependent; these counts do not represent independent samples or prevalence estimates.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md

### taxonomy_distinct_from_conformity

The five fixed types distinguish directed changes in ordering activity and recorded net order value; ACT_ZERO is the zero-order subtype of ACT_DOWN. Development evidence supports their construction but does not establish independent validity. In the isolated held-out reference case, a three-month interruption does not qualify for any type in the fixed six-month comparison. This documents a reach limit of the aggregation and significance criteria, rather than independently proving a conceptual gap. The four automatic events demonstrate executable individual/combined assignments, but do not independently confirm positive references. Distinctiveness, combinations and hierarchy cannot be conclusively assessed empirically from this single negative reference case.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; data/data-example/processed/phase5_classification/current/phase6_handoff.json

### description_distinct_from_usefulness

All 89 assessed factual claims in five descriptions are correct and source-supported, yielding text factual correctness of 89/89. Completeness remains limited: 19/35 required text items (54.3%) and 14/20 evidence items (70.0%); overall, 33 are fully satisfied, 21 partially satisfied and one missing. Partially satisfied items receive no binary credit. More concrete quantitative rationale and relevant limitations are particularly lacking; the short reference text does not fully communicate before/after values. Linked evidence must be distinguished from information communicated in the text. This is a project-specific assessment, not an original FineSurE implementation, a user study or evidence of comprehensibility or practical usefulness.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md

### workflow_and_sensitivities

The complete workflow was executed for twelve customers. The manually observed interruption is not detected; it does not meet the fixed type criteria in the selected 6+6 comparison. Without a complete independent reference, the four additional automatic events are not established false alarms. Four workflow assessments therefore remain uncertain; one documents a description omission for the reference case. B exclusion removes three orders in three customer-months; monthly profiles and individual window values change, while final window statuses and evidence gates, the four consolidated events, their memberships, types, event evidence and texts remain unchanged. The B-affected customers have no detected event under either variant. This is a local finding involving three excluded orders, not a general robustness guarantee or a clarification of B amount semantics. Matching ±1/±3 changes only the controlled scoring, not detection; primary settings remain unchanged.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reviews.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_excluded_orders.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_profiles.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_pipeline_comparisons.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_correspondence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_membership.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv

### revisions_distinguishable

Original publications, reference forms and seals are retained; subsequent technical corrections and the reviewer-attribution correction are documented separately. The exact-match correction replaces missing scalar label values with empty sets without favouring positive references or failed cases; the original incorrect metric is retained historically, and the researcher reran the corrected 1/1 metric. The B input correction only normalises integer scalars on a copy. A narrowly pinned whole-source reconstruction preserves existing evidence identities; current publications bind the actual new source hash. This is not an independent replication or an improvement obtained by changing the taxonomy or thresholds. The evaluation was prepared with AI assistance and comprehensively reviewed by the researcher; the researcher knows and developed the method, and an independent second human review is absent.

Evidence: docs/project/2026-12-18-phase6-decimal-repair.json; docs/project/2026-12-18-phase6-benchmark-count-repair.json; docs/project/2026-12-18-phase6-exact-match-repair.json; docs/project/2026-12-19-phase6-native-count-repair.json; outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/run_record.json

## Research-question assessment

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

## Final artifacts and retention

[Final handoff](outputs/exports/phase6/current/phase6_handoff.json) links the protocol, controlled results, example-case assessment, workflow/sensitivity results, answers, exact final release and integrity inventory. Paths inside that handoff are relative to its publication directory.

[Evidence index](outputs/exports/phase6/README.md) records the retained benchmark, staged publications, original sealed reviews and correction chain. Keep those dependencies; current is only the latest replaceable publication copy. No snapshot or session handover is generated.

## Complete table inventory

- [primary_comparisons](outputs/exports/phase6/current/tables/primary_comparisons.csv): 312 rows
- [primary_events](outputs/exports/phase6/current/tables/primary_events.csv): 4 rows
- [primary_event_links](outputs/exports/phase6/current/tables/primary_event_links.csv): 8 rows
- [primary_feature_evidence](outputs/exports/phase6/current/tables/primary_feature_evidence.csv): 12 rows
- [primary_cases](outputs/exports/phase6/current/tables/primary_cases.csv): 0 rows
- [primary_type_outcomes](outputs/exports/phase6/current/tables/primary_type_outcomes.csv): 20 rows
- [primary_rule_conditions](outputs/exports/phase6/current/tables/primary_rule_conditions.csv): 324 rows
- [primary_assignments](outputs/exports/phase6/current/tables/primary_assignments.csv): 4 rows
- [reference_events](outputs/exports/phase6/current/tables/reference_events.csv): 1 rows
- [reference_comparisons](outputs/exports/phase6/current/tables/reference_comparisons.csv): 2 rows
- [reference_event_links](outputs/exports/phase6/current/tables/reference_event_links.csv): 0 rows
- [reference_feature_evidence](outputs/exports/phase6/current/tables/reference_feature_evidence.csv): 3 rows
- [reference_cases](outputs/exports/phase6/current/tables/reference_cases.csv): 0 rows
- [reference_type_outcomes](outputs/exports/phase6/current/tables/reference_type_outcomes.csv): 5 rows
- [reference_rule_conditions](outputs/exports/phase6/current/tables/reference_rule_conditions.csv): 81 rows
- [reference_assignments](outputs/exports/phase6/current/tables/reference_assignments.csv): 1 rows
- [reference_classification_exclusions](outputs/exports/phase6/current/tables/reference_classification_exclusions.csv): 0 rows
- [classification_types](outputs/exports/phase6/current/tables/classification_types.csv): 5 rows
- [classification_cases](outputs/exports/phase6/current/tables/classification_cases.csv): 1 rows
- [classification_summary](outputs/exports/phase6/current/tables/classification_summary.csv): 1 rows
- [reference_measurements](outputs/exports/phase6/current/tables/reference_measurements.csv): 2 rows
- [initial_reference_events](outputs/exports/phase6/current/tables/initial_reference_events.csv): 1 rows
- [taxonomy_review](outputs/exports/phase6/current/tables/taxonomy_review.csv): 1 rows
- [primary_description_records](outputs/exports/phase6/current/tables/primary_description_records.csv): 4 rows
- [primary_description_components](outputs/exports/phase6/current/tables/primary_description_components.csv): 26 rows
- [primary_description_evidence](outputs/exports/phase6/current/tables/primary_description_evidence.csv): 12 rows
- [primary_descriptions](outputs/exports/phase6/current/tables/primary_descriptions.csv): 4 rows
- [reference_description_records](outputs/exports/phase6/current/tables/reference_description_records.csv): 1 rows
- [reference_description_components](outputs/exports/phase6/current/tables/reference_description_components.csv): 4 rows
- [reference_description_evidence](outputs/exports/phase6/current/tables/reference_description_evidence.csv): 3 rows
- [reference_descriptions](outputs/exports/phase6/current/tables/reference_descriptions.csv): 1 rows
- [all_descriptions](outputs/exports/phase6/current/tables/all_descriptions.csv): 5 rows
- [description_descriptions](outputs/exports/phase6/current/tables/description_descriptions.csv): 10 rows
- [description_summary](outputs/exports/phase6/current/tables/description_summary.csv): 2 rows
- [claims](outputs/exports/phase6/current/tables/claims.csv): 89 rows
- [required_items](outputs/exports/phase6/current/tables/required_items.csv): 55 rows
- [workflow_reviews](outputs/exports/phase6/current/tables/workflow_reviews.csv): 5 rows
- [b_profiles](outputs/exports/phase6/current/tables/b_profiles.csv): 288 rows
- [b_quality](outputs/exports/phase6/current/tables/b_quality.csv): 288 rows
- [b_eligibility](outputs/exports/phase6/current/tables/b_eligibility.csv): 644 rows
- [b_excluded_orders](outputs/exports/phase6/current/tables/b_excluded_orders.csv): 3 rows
- [b_summary](outputs/exports/phase6/current/tables/b_summary.csv): 1 rows
- [b_pipeline_comparisons](outputs/exports/phase6/current/tables/b_pipeline_comparisons.csv): 312 rows
- [b_pipeline_events](outputs/exports/phase6/current/tables/b_pipeline_events.csv): 4 rows
- [b_pipeline_event_links](outputs/exports/phase6/current/tables/b_pipeline_event_links.csv): 8 rows
- [b_pipeline_feature_evidence](outputs/exports/phase6/current/tables/b_pipeline_feature_evidence.csv): 12 rows
- [b_pipeline_cases](outputs/exports/phase6/current/tables/b_pipeline_cases.csv): 0 rows
- [b_pipeline_type_outcomes](outputs/exports/phase6/current/tables/b_pipeline_type_outcomes.csv): 20 rows
- [b_pipeline_rule_conditions](outputs/exports/phase6/current/tables/b_pipeline_rule_conditions.csv): 324 rows
- [b_pipeline_assignments](outputs/exports/phase6/current/tables/b_pipeline_assignments.csv): 4 rows
- [b_pipeline_description_records](outputs/exports/phase6/current/tables/b_pipeline_description_records.csv): 4 rows
- [b_pipeline_description_components](outputs/exports/phase6/current/tables/b_pipeline_description_components.csv): 26 rows
- [b_pipeline_description_evidence](outputs/exports/phase6/current/tables/b_pipeline_description_evidence.csv): 12 rows
- [b_pipeline_descriptions](outputs/exports/phase6/current/tables/b_pipeline_descriptions.csv): 4 rows
- [sensitivity_correspondence](outputs/exports/phase6/current/tables/sensitivity_correspondence.csv): 4 rows
- [sensitivity_membership](outputs/exports/phase6/current/tables/sensitivity_membership.csv): 6 rows
- [workflow_reference_correspondence](outputs/exports/phase6/current/tables/workflow_reference_correspondence.csv): 5 rows
- [research_questions](outputs/exports/phase6/current/tables/research_questions.csv): 5 rows
- [controlled_summary](outputs/exports/phase6/current/tables/controlled_summary.csv): 81 rows
- [completion](outputs/exports/phase6/current/tables/completion.csv): 7 rows

Controlled and held-out findings remain separate. Initial references and later adjudication must not be overwritten.

## Figures

![classification_counts.png](outputs/exports/phase6/current/figures/classification_counts.png)
![description_item_counts.png](outputs/exports/phase6/current/figures/description_item_counts.png)

Historical documentation paths in bound payloads resolve through [the retained source-compatibility mapping](docs/project/phase6-source-compatibility.json); the original protocol/review/repair JSON contents are preserved in docs/project.
