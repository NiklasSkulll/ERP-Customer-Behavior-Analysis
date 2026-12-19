# Phase 6: Confirmed evaluation status and remaining repository completion work

Review date: 2026-12-19 (Europe/Berlin). User run `20261218T234956626382Z-b43049f4`. The basis is the saved user run, BACKLOG P6.01–P6.27, Framework 6.3–6.5 and the shared notebook template. The review reported by the researcher covers all provided content, including the final assessment. No analytical re-execution by the agent.

## Overall assessment

The evaluation and its limited conclusions have actually been executed, checked and confirmed by the researcher. `final_assessment_binding.confirmed=True`; all seven `SUPPORTED` and `REVIEWED_AND_SUPPORTED` values are True. The confirmation binds the previously published research question answers and results without changes. This constitutes substantive completion within the explicitly limited scope of claims, not confirmation of general positive taxonomy or assignment validity.

Completion across the repository is not yet consistent. The claim that no work remained after the last confirmation run was too broad: status metadata, several current status statements and the final presentation in the actual notebook/phase report still need correction. These gaps require no recalibration, new reference labels or another controlled benchmark.

## Newly verified completion run

- Both publication manifests and all 60 CSV/Parquet/schema triplets are valid.
- All ten saved code cells were executed without a saved exception; the saved source matches the source binding of the published run.
- All four review receipts are valid. Assessment content and all 59 scientific result tables match the previously reviewed publication; the confirmed completion checklist has changed.
- The final binding was independently recalculated from the actual implementation hash, protocol, method, four receipts, tables and actual assessments:
  `fd13de3f07c6c5b221d50fd173ae84f29188e8a529265ba87ab8f59f34237310`.
- Detailed evidence: [verification.json](outputs/exports/phase6/analysis/20261218T234956626382Z-b43049f4/verification.json).

## What is available

| Backlog | Verified status | Limit of the claim |
| --- | --- | --- |
| P6.01–P6.04 | Protocol confirmed before result exploration; fixed method/data/review boundaries, matching, denominators, text checklist and sensitivities. | Chat confirmation is not public preregistration; the methodologically knowledgeable reviewer and AI assistance are disclosed. |
| P6.05–P6.09 | 27 configurations × 200 realisations = 5400 controlled histories, 4600 reference events, 3743 detections, no processing errors. Scenario-specific scores, NA denominators, Monte Carlo variability and matching ±1/±2/±3 are available. | Results apply under the respective scenario assumptions; overlapping windows are dependent. |
| P6.10–P6.12 | Twelve reserved customers with complete histories reviewed; one initial manual observation and documented taxonomy review. Four automatic events for two customers examined separately. | Planned breadth of independent positive-type examples not achieved. Only one determinably negative reference case; combinations, discrimination and hierarchy not independently validated comprehensively. Consequences explicitly documented and confirmed. |
| P6.13–P6.16 | Direct isolated classification of the manual reference event; all five type judgements determinably negative. Exact match 1/1; type-specific denominators and non-assignment reported. | Zero reference positives: precision and recall undefined per type. 1/1 is agreement between empty sets, not general 100-% accuracy. |
| P6.17–P6.19 | Five descriptions, 89 assessed factual claims including 28 numerical claims; 55 required content items; actual texts and evidence reviewed and sealed. | 89/89 claims correct, but only 19/35 text items and 14/20 evidence items fully met. 21 items partial, one missing. No user study. |
| P6.20–P6.23 | Complete workflow, five workflow assessments and predefined B-exclusion/matching sensitivities executed. | Incomplete behavioural reference does not permit blanket real-world FP/FN claims; four workflow cases remain uncertain. |
| P6.24–P6.25 | MAIN and SQ1–SQ4 answered in full with reference to evidence, including negative/indeterminate findings, published and confirmed by a human. | The answers explicitly limit their claims; they do not replace missing positive references or external validation. |
| P6.26 | All five result groups from Framework 6.4 are available as protocol, benchmark, tables, reviews, sensitivities and research question assessment; supplementary detailed analyses connect the findings. | The central completion presentation in the notebook/phase report and an unambiguous final export/handoff reference are still incomplete; see below. |
| P6.27 | Seven actual completion criteria supported and confirmed; limited breadth of positive validation explained with consequences. | Technical status in the run record contradicts the actual confirmed checklist. |

The grouped assessment does not constitute a blanket check-off of all original ambitions. In particular, the unachieved breadth of positive references remains a real scientific limitation; the framework permits completion with justified indeterminate results.

## Central results

Detection clearly depends on the scenario: at ±2 months, recall for abrupt configurations ranges from 22.5 to 75.5 %, for weak changes from 19.5 to 29.5 %, and is 3 % for the sparse change scenario. Ordinary null controls produce 328 alarms in 1600 observed history-years (0.205/year). Stress cases, boundary positions and interval references must be interpreted separately. The controlled assessment alone does not test taxonomy validity.

The isolated real reference case is a three-month interruption followed by resumption that meets no type in the fixed six-month comparison. This shows a scope limitation of the aggregation and criteria; it does not by itself imply a conceptual gap. The four additional automatic detections are not demonstrated false alarms because a complete independent reference is lacking.

B exclusion removes three orders in three different customer-months with a total recorded net order value of 155342.68 EUR. 30 of 312 measure-window comparison rows change, including internal criteria in four rows. The final window statuses, four consolidated events, their memberships, types, event evidence and texts remain the same. The B-affected customers differ from the event customers; this considerably limits the robustness claim. This does not clarify B semantics.

The descriptions convey correct checked facts but omit parts of the quantitative justification and relevant limitations. Factual correctness is neither completeness nor demonstrated comprehensibility or usefulness.

## What is still missing

1. **Technical status consistency.** `current/run_record.json` still contains `phase_complete=False`, although the confirmed binding and all seven actual review completion values are True. Static source inspection confirms the cause: `publish_stage` fixes the field at False for every stage. This is a status publication error, not a failed benchmark or revoked research review. A correction should derive the value from the actual stage, confirmed binding and completion checklist and test it with invented fixtures. Historical publications must not be silently rewritten. Changed source requires explicitly documented compatibility/version handling; existing seals and judgements are preserved.
2. **Finalise the notebook and actual phase report.** Section 1 of the notebook still says the evaluation has not been executed or confirmed. Section 6 contains no concrete final interpretation and instead refers generally to exports. The current `phase6_report.md` is largely a table/row inventory without an integrated synthesis of results. The eight headings are present, but the notebook template also requires concrete findings, decisions, limitations and a completion presentation. The already confirmed synthesis can be used for this; new favourable conclusions or text optimisation are unnecessary. A final reference to the actual protocol, benchmark, review, sensitivity and research question artifacts to be retained should complete P6.26. This is substantive export/handoff, not a session handover in HANDOVER.md.
3. **Align current repository status documentation.** BACKLOG still says “not yet implemented” with 27 open checkboxes; README and automatically managed AGENTS status sections also describe the final evaluation as unimplemented. The verified final status and its limitations must be recorded there consistently during the planned completion/status maintenance. Historical handover/planning statements must not be retroactively falsified. BACKLOG is not routinely rewritten in this analysis; the session rule provides for consolidated status maintenance at explicit closure or on explicit request.

The new analysis/continuation references are adjusted to the confirmed run. Source code, sealed reviews and published run payloads were not changed in this analysis.

## What is not mandatory outstanding work

No additional benchmark, retrospective threshold/taxonomy calibration or forced positive labels. A second independent reviewer or a user study (P6.O1), additional scenarios/another detector (P6.O2) are optional extensions. Claims of independent positive-type accuracy, broader taxonomy validity or practical usability require additional suitable evidence; the current confirmed conclusions do not make those claims.

An additional Phase-6 snapshot command is not a framework completion criterion; the actually referenced runs, reviews/seals and correction chains must already be retained. Commit, push, snapshot creation and session handover were neither requested nor performed.

## Next sensible step

Consistently complete status publication and the central completion documentation without changing analytical rules or confirmed conclusions. Only after this clearly limited repository follow-up work would the statement “Phase 6 fully completed in the repository” be appropriate without qualification. This analysis requires no renewed notebook run. If the bound notebook source is changed for the corrections, the technical source binding and actual publication must subsequently be checked again specifically; this does not justify repeating the controlled benchmark without first checking whether that is needed.

## Evidence

- [Current completion checklist](outputs/exports/phase6/current/tables/completion.csv)
- [Confirmed final binding](outputs/exports/phase6/current/final_assessment_binding)
- [Actual final assessments](outputs/exports/phase6/current/final_assessments)
- [Confirmed research question answers](outputs/exports/phase6/current/research_question_assessment)
- [Detailed scientific synthesis](outputs/exports/phase6/analysis/20261218T233120525453Z-b43049f4/final_draft_review.md)
- [Framework, Phase 6](docs/framework/fuucce_framework.md#phase-6---evaluate-and-discuss-findings)
- [Backlog, Phase 6](BACKLOG.md#phase-6---evaluate-and-discuss-findings)
