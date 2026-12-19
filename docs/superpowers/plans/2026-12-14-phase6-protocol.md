# Confirmed Phase 6 evaluation protocol

Protocol: `phase6-evaluation-v1.0.0`. Status: researcher-confirmed in this conversation on 2026-12-14, after the first protocol proposal and before implementation/final evaluation. This is internal protocol fixation, not public preregistration. The user reports only the activities documented in the repository; no additional off-record behavioral exposure is reported. Structural exposure and reviewer involvement in development remain limitations.

The companion JSON is canonical scientific configuration and is hashed in the notebook. Amendments require a new version, rationale, approval and preservation of original results. Editing JSON alone never silently confirms a changed protocol.

## Frozen method

Use the Phase 5 handoff from `20261213T232713Z-34aa53f6`, method `phase5-assignment-description-v0.1.0`, policy `phase5-description-v0.1.0`, taxonomy `phase4-taxonomy-v0.1.0`. Keep A/B recorded values, six-month adjacent windows, accepted AAD/magnitude/support gates, event consolidation and all five logical labels unchanged. Confirm all upstream hashes/releases before use. Phase 1's old notebook byte fingerprint is historical, not equivalent to later authored fingerprints; verify its reservation against bound Phase 2 evidence and its archive.

## Evidence and scenarios

Separate invented software fixtures, pilot realizations, final controlled realizations, exposed development data, held-out example histories, initial manual references, automatic results and subsequent adjudication. Root seeds: fixture 61001, pilot 61002, final 61003, sampling 61004. Use reproducible child streams by scenario/realization. Final benchmark: 27 configurations × 200 independent histories of 24 months. No primary-method tuning or favorable-seed selection.

Compound profiles: negative-binomial monthly counts, default mean 4 and dispersion k=8; positive lognormal order values with mean 200 and CV 0.5; sums/counts generate totals/averages, zero counts imply zero totals and undefined averages. No claim that these distributions reproduce production money. Scenario rows specify departures. GBP technical probes remain separate from EUR empirical support.

Scenario families and exact configurations are in JSON. Standard abrupt change is before month 13. Weak changes, abrupt central changes, gradual/temporary/close changes, edge cases, missingness, outlier and seasonality stresses remain distinguishable. DGP changes are references independent of detector gates; DGP expectation is not automatically an operational type label. Outlier/seasonal alarms are interpreted against the declared structural target, not automatically as code defects.

## Matching and detection metrics

Match within customer, currency, scenario and realization. Point distance is absolute month distance; gradual distance is distance to the closed transition interval. Primary tolerance is inclusive ±2 months; score-only sensitivities ±1/±3. Maximize number of one-to-one pairs, minimize total absolute distance, then resolve ties with stable sorted IDs. Do not condition primary temporal matching on automatic type/direction. Keep unmatched/merged/split cases explicit. Anchor displacement is retrospective contrast localization, not online detection delay.

TP=matched pairs, FP=unmatched detections only where exhaustive reference supports this, FN=unmatched known references. Precision=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Zero denominator is NA with reason. Sparse/unassessable references remain in unconditional detection recall and are separately stratified; technical failures are never successful empty outputs. Report processing success and conservative attempted-reference coverage separately.

No-change false alarms are normalized by all 24 observed months/12 and, separately, assessable boundary-months/12. At 6+6 months there are 13 candidate boundaries. Report count and money assessability separately and their union. Do not call nonqualifying windows true negatives. Scenario scores pool counts within scenario; variability/Monte Carlo uncertainty uses independent realizations, not events/windows. No universal performance pass threshold or cross-component overall score.

## Held-out selection and review stages

Reuse original customer partition unchanged (327 development/83 evaluation); all currencies stay together. After protocol verification, list missing histories and sample 12 available customers: three with relevant quality limitations, then three with <6 active months, three with 6–11, three with >=12. Groups are disjoint and selected by reproducible ranks; underfilled groups use global remaining ranks. Activity uses observed count-positive months across currencies; unknown months do not become zero. Do not require recent purchases, industry or automatic detection. Optional diagnostic supplement: at most four customers, explicitly selection-dependent and reported separately. No inferred population prevalence.

Modes: A readiness; B blind histories; C1 sealed history reference; C2 independent reference-event evidence/type/taxonomy/required-item review; D explicit disclosure after sealed reference confirmation; E description/diagnostic assessment; F final scores/discussion. Each Run All runs only its configured mode. Before C1: no auto anchors/windows. Before C2 seal: no labels, traces, generated texts or result-bearing filenames. Researcher knows method/codebook; blinding is to concrete outputs, not developer-independent review. Preserve initial reviews and append adjudication separately. Missing/stale reviews never authorize disclosure.

## Classification and taxonomy

Directly supply independent reference events to frozen classifier; do not make manual references from classifier output. Retain all five per-type outcomes and direct/implied/logical/display labels. Fully determinate reference sets (including empty) enter exact match; partial references enter only determinate per-type metrics. Unknown reference is not negative. Positive-reference automatic abstention is a missed positive and separately reported; do not award correct-negative credit for abstention. Report technical failures, uncertainty, unassigned/ambiguous proportions and denominators.

Taxonomy checklist: observed pattern/dimensions; full/partial/no/uncertain representation; clarity/distinction; combinations/hierarchy; operational evidence; scope; conceptual gap vs missing evidence vs nonqualification vs detection omission. Preserve counterexamples and qualitative notes, without weighted taxonomy score. Codebook conformity is not conceptual validity.

## Descriptions

Initial required items come from independent evidence and policy before viewing text. Assess short text separately from linked three-measure evidence. Atomic claims have exact text span, category, expected fact, evidence, status, reason and reviewer. Statuses: correct, false, unsupported, misleading, unassessable. Factual correctness is correct/(correct+false+unsupported+misleading); report excluded unassessable counts and coverage. Missing/no-claim descriptions have NA correctness and explicit output failure.

Completeness is correctly communicated required items/all required items; binary credit only. Partial/false/misleading/missing=0; nonapplicable items excluded. If an unknown value is relevant, reporting its unavailability is required. Missing descriptions score zero for required text items. Mandatory text: context/currency/windows, affected dimensions, before/after and magnitude, labels/reasons, other-dimension status, consequential limits. Linked evidence retains all three measures with actual feature windows and anchor average. Store optional/nonapplicable items separately.

Counts/dates/units/currency exact; rates/money/averages round half up to two decimals, percentages one. Compare with rounded exact source, not a freely enlarged tolerance; unrounded numbers determine gates. Correct technical links do not establish factual support. Do not infer motives, causation, churn, realized revenue, continuous persistence, common onset or practical user usefulness. Report micro counts and per-description summaries distinctly.

## Workflow, sensitivity and conclusions

Separate missed detection, event grouping, evidence error, taxonomy gap, assignment mismatch and text error. A faithful account of a wrong assignment is not a correct end-to-end account.

Mandatory B exclusion rebuilds counts, totals, averages and quality from canonical orders/eligibility, preserving original history universe and unresolved eligibility. Alternative data are separate; frozen primary sources/canonical tables never change. Score-only matching tolerances leave automatic outputs unchanged. No additional window/threshold search. Compare variants by history/time and memberships, not exact event IDs alone; retain split/merge diagnostics. No favorable alternative becomes primary.

Outputs: protocol, controlled results, real-case assessment, workflow/sensitivity findings, main/SQ1–SQ4 assessment with raw counts/denominators/evidence links. Reserved example money is randomized, observations cover one company and 24 months, evidence and labels are dependent and human reference may be sole-author. No general validity, external generalizability or comprehensibility claim follows automatically.

Phase completion requires actual execution/reviews, valid references, all required evaluations or justified infeasibility and consequences, sensitivities, evidence-based answers and explicit final researcher confirmation. Implementation and software tests alone cannot complete Phase 6.
