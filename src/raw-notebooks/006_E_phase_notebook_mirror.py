#!/usr/bin/env python
# coding: utf-8

# # Phase 6 - Evaluate and discuss findings
# 
# ## 1 Purpose and context
# 
# Evaluate the frozen ERP customer-behaviour method on example data, separating detection, taxonomy applicability, assignment and descriptions. Main/SQ1–SQ4 are loaded from the project plan. Protocol `phase6-evaluation-v1.0.0` was confirmed in chat on 2026-12-14 before implementation and result exploration; this is not public preregistration.
# 
# The researcher executed and comprehensively reviewed the evaluation, culminating in confirmed run `20261218T234956626382Z-b43049f4`. The publication-only closure revision corrects completion metadata and consolidates that accepted assessment. It does not change scientific rules, labels, thresholds or accepted conclusions. Actual completion of each new publication still requires its exact source-bound release and all seven reviewed criteria. Framework 6.3–6.5 and P6.01–P6.27 define the scope.
# 

# ## 2 Inputs and prerequisites
# 
# Use the frozen Phase 5 handoff and original customer reservation. Verify sources, runs, hashes, codebook and assessment before behavioral loading. No reference labels exist until researcher review. EUR/GBP stay separate; randomized example money is not original economic evidence. Do not execute protected production paths. The retained protocol, review decisions and staged researcher instructions follow below.
# 
# ### Retained design and review decisions
# 
# The internally confirmed protocol was fixed before implementation/evaluation; it is not a public preregistration. The researcher reported only the repository-documented activities. Knowledge of the method and involvement in development limit reviewer independence; blinding concerns concrete automatic outputs. The [canonical protocol](docs/project/2026-12-14-phase6-protocol.json) retains the 27 scenario configurations, 200 realisations each, separate fixture/pilot/final/sampling seeds, compound count/value generator and exact scoring policy. Scenario families group related mechanisms, not extra samples or pooled accuracy targets. DGP changes are references independent of detector gates, not automatically positive taxonomy labels. Null, stress, weak, gradual and edge scenarios remain separate. Matching maximises one-to-one cardinality before minimising temporal distance; displacement is retrospective localisation, not online detection delay. Undefined denominators stay undefined; technical failures are not successful empty outputs.
# 
# The frozen method, all-currency customer reservation, A/B recorded-value policy, six-month comparisons and five logical types remain unchanged. The Phase-6-only role adapter replaces only the comparator's development-access guard, as explicitly approved; it does not relabel customers or change calculations. Exact Decimal restoration, native-integer comparator copies and empty-label-set scoring repairs are recorded in the retained JSON evidence. No primary tuning, favourable-seed selection, forced labels or composite performance score is introduced. B exclusion rebuilds all measures and quality on the same universe; matching sensitivities change scoring only. No user study or independent external second review is claimed.
# 
# #### Retained Phase 5 review
# 
# The full-register development review found no material rule, arithmetic, trace or text discrepancy requiring a method change. Thirty events were reviewed, including four with insufficient monetary reference support, five with different count/value windows, two ACT_ZERO cases, an ambiguous case and an event affected by unknown B semantics. All-event assignment coverage is expected from detected candidates and is not accuracy. Exact endpoints and differences are rounded separately for display. The researcher accepted all event reviews and six scientific assessments, then executed the verified frozen release; the source notebook's initial pending prose remains historical and its computed final status authoritative. The [initial proposals](docs/project/2026-12-14-phase5-review-proposals.json) and [confirmation](docs/project/2026-12-14-phase5-confirmation.json) retain their original intermediate statuses. Final accepted notes, bindings and results remain in the unchanged [Phase 5 notebook](src/notebooks/005_C_phase_notebook.ipynb) and its frozen handoff; development consistency is not independent evaluation.
# 
# ### Researcher execution and review
# 
# Use one mode per saved, restarted **Run All**. Keep prior approvals until the corresponding evidence changes; use truthful `REVIEWER` attribution. Actual analytical stages are researcher-managed, not agent verification.
# 
# | Stage | Mode / input | Gate and permitted next view |
# | --- | --- | --- |
# | Provenance | `readiness` | Verify frozen sources, releases, reservation and protocol before behavioural loading. |
# | Blind histories | `blind` | Inspect only selected profiles/quality; complete history references before seeing automatic anchors, labels, traces or text. |
# | History seal | `seal_history` | Seal reviewed/uncertain histories and justified events; copy the receipt hash to `HISTORY_RECEIPT_APPROVAL`. |
# | Isolated reference | `reference`, then `seal_reference` | Review primitive measurements, five type outcomes, taxonomy and required items independently; copy `REFERENCE_RECEIPT_APPROVAL`. |
# | Automatic disclosure | `disclose`, then `seal_items` | Complete extra required items for automatic events before text disclosure; retain initial reference items; copy `ITEMS_RECEIPT_APPROVAL`. |
# | Text/workflow review | `review`, then `seal_description` | Inventory all claims and assess items/workflow; copy `DESCRIPTION_RECEIPT_APPROVAL`. |
# | Controlled evaluation | `benchmark` with `RUN_FINAL_BENCHMARK=True` | Separate 27 × 200 controlled execution; never bypasses held-out review gates. Existing verified results can be reused. |
# | Final assessment | `final` | Complete `FINAL_ASSESSMENTS`, inspect the draft with confirmation False, then enter its exact `FINAL_ASSESSMENT_BINDING` and explicit confirmation. |
# | Optional supplements | `pilot`, `diagnose`, `adjudicate` | Separate pilot seeds; at most four additional diagnostic customers; append post-disclosure adjudication, excluded from initial primary reference scores. |
# 
# Selection retains twelve available customers with all currencies in disjoint quality/activity strata, with deterministic refill and explicit shortages. Missing references are not complete negatives. Editable forms live under `CONFIG.data_dir / "processed/phase6_evaluation/reviews/<binding>/"`: `history/forms.json`, `reference/<binding>/forms.json`, `operational_items/<binding>/forms.json`, and `description/<binding>/forms.json`. Each stage's `review_location` supplies the exact path. Sealing stores exact form bytes and a receipt under `sealed/<receipt_hash>/`; changing a sealed form is rejected. Routine reruns do not reseal or advance disclosure automatically.
# 
# - **History:** each customer needs `STATUS` (`reviewed`/`uncertain`) and substantive `NOTES`. Optional `events` need `REFERENCE_ID`, customer/currency, month-start `START`, `END`, `BOUNDARY`, and supporting/uncertainty notes. `START`/`END` locate an observed point/transition interval; independently chosen `BOUNDARY` defines the isolated 6+6 comparison. Keep intervals disjoint; combine simultaneous dimensions. Unobservable comparison windows are excluded, never moved to an automatic anchor.
# - **Reference/taxonomy:** retain the sealed history inventory. Give all five logical types `criteria_met`, `criteria_not_met`, `indeterminate`, or `not_applicable`, with decisive evidence. ACT_ZERO retains directly qualifying ACT_DOWN; opposing directions cannot both qualify. Taxonomy `REPRESENTATION` is `full`/`partial`/`none`/`uncertain`; `CLARITY`, `DISTINGUISHABILITY`, `COMBINATIONS`, `HIERARCHY`, `SCOPE` use `adequate`/`problematic`/`not_applicable`/`uncertain`. Explain `LIMIT_REASON` and `NOTES`; distinguish missing evidence, nonqualification, scope, detection omission and conceptual gaps.
# - **Required items:** stable `ITEM_ID`, `EXPECTED`, JSON-encoded `SOURCE_REF` (`table`, `key`, optional `field`), `REQUIRED` and `APPLICABILITY`. Preserve mandatory groups; optional/nonapplicable exclusions need a reason. Stable aliases include `reference_measurements`, `profiles`/`blind_profiles`, `quality`/`blind_quality`, `codebook`, then disclosed `primary_`/`reference_` evidence tables. Numeric evidence needs exactly one row and a field. Do not use generated text as its own completeness reference. Require context/currency, actual windows, before/after/change, labels/rationale, other-dimension status, consequential limits and linked three-measure evidence.
# - **Descriptions:** inventory every text with `STATUS="reviewed"`, `CLAIMS_COMPLETE=True` only after complete checking, and notes. Claims need `CLAIM_ID`, `DESCRIPTION_ID`, exact Python `START_CHAR`/`END_CHAR`, matching `CLAIM`, evidence, status, reason and `ERROR_CATEGORY`. Separate independently testable propositions without inflating the denominator through repeated context. Claim statuses are `correct`, `false`, `unsupported`, `misleading`, `unassessable`; item statuses are `correct`, `partial`, `missing`, `false`, `misleading`, `unassessable`, `not_applicable`. A sealed required item cannot be waived as not applicable after text disclosure. Only fully correct required items earn binary credit. Check counts/dates/units/currency exactly and display money/rates to two decimals, percentages to one with HALF_UP; gates use unrounded evidence. Resolvable links alone do not prove support or usefulness. Numeric claims additionally need `NUMERIC_KIND` (`count`, `rate`, `money`, `average`, `percent`) and `DISPLAY_VALUE` as a number without units. Percentages reference `RELATIVE_CHANGE` or explicitly declare `SOURCE_UNIT="fraction"`; the exact source fraction is multiplied by 100. Omitting `NUMERIC_KIND` skips the dedicated numeric check.
# - **Workflow:** cover every `reference:<id>` and `automatic:<id>` unit; `STATUS` is `reviewed`/`uncertain`. Explain `ERROR_ORIGIN` (`none`, `detection`, `consolidation`, `evidence`, `taxonomy`, `classification`, `description`, `quality`, `unassessable`, `unresolved`) and grouping/split effects. An additional detection is not a proven false positive without adequate references. Optional adjudication needs `ORIGINAL_ID`, `REVISED_JUDGMENT`, `RATIONALE` and reviewer; it leaves initial scores separate.
# 
# Final criterion entries need `status`, `notes`, `evidence`; MAIN/SQ1–SQ4 need `answer`, `evidence`, `limitations`, `unsupported_claims`. Negative/inconclusive results and justified infeasibility with consequences are valid conclusions; missing technical execution is not cured by prose or confirmation. Changed source/evidence invalidates affected bindings. The seven reviewed criteria, release, report, run record and handoff must agree. Preserve all staged runs and review bundles; `current` is a replaceable latest copy. No Phase 6 snapshot CLI target is assumed.
# 
# ### Retained machine-readable evidence
# 
# Protocol, initial review/confirmation records and the five historical repair records live in `docs/project/`, outside disposable implementation plans. The active [source-compatibility record](docs/project/phase6-source-compatibility.json) pins the exact path/Markdown-only revision and reconstructs the original evidence identity; it also maps historical plan paths to their retained JSON or this notebook. Historic signed payloads and executed-run provenance retain their recorded identities. This documentation move does not recalibrate the method or constitute a new execution/review. The next researcher-managed `final` run publishes the relocated source identity; keep benchmark rerunning disabled unless separately intended.
# 

# ## 3 Configuration
# 
# Each Run All executes exactly one mode. Default `readiness` reads provenance, not reserved behavior. Sealing requires manual completed forms and reviewer attribution; disclosure requires the separately entered receipt hash. Final benchmark and final sign-off require separate explicit inputs.
# 

# In[1]:


from pathlib import Path
import sys
for folder in (Path.cwd(), *Path.cwd().parents):
    if (folder / "src/config/example.py").is_file():
        repository_root = folder
        break
else:
    raise FileNotFoundError("Project root not found")
if str(repository_root / "src") not in sys.path:
    sys.path.insert(0, str(repository_root / "src"))
from config.example import CONFIG
MODE = 'final'
EXPECTED_PROTOCOL_HASH = "3c933c1e39a6eee22070dba3e414abc2e4e519861e040139be00d5a912817013"
REVIEWER = "Researcher (human review; AI-assisted design)"
HISTORY_RECEIPT_APPROVAL = 'b307cda95f8498d833145e6878bfd51b97eafc2bd73ad9b77778506e3cae5672'
REFERENCE_RECEIPT_APPROVAL = '0c9a474fc193530135948d95b73f0551ec2bb9a78d7c20df6fe5691991ae3e0f'
DESCRIPTION_RECEIPT_APPROVAL = '563ecea0f9c0958c5a932844411c3ab0c06c38a9ae3c16432965b8525c94e1f2'
ITEMS_RECEIPT_APPROVAL = 'cc583240ef0162de7469d99c1f8fe6446de76bafdf3296eef303cb3ec22153e3'
FINAL_ASSESSMENT_BINDING = '1b6e5a7036e24963b96f66944e8ade7513e1fb5f05189c5d150f8b3b8353704b'
RUN_FINAL_BENCHMARK = False
DIAGNOSTIC_CUSTOMERS = []
ADJUDICATION_CHANGES = []
FINAL_RESEARCHER_CONFIRMED = True
FINAL_ASSESSMENTS = {'core_assessments': {'status': 'infeasible_with_consequences',
                      'notes': 'The planned components were assessed using the available evidence: 5400 '
                               'controlled histories, twelve held-out customers, one isolated reference '
                               'case, five descriptions and the predefined sensitivities. The breadth of '
                               'independent positive taxonomy and assignment validation cannot be achieved '
                               'with the initially sealed reference: all five type judgments for the sole '
                               'reference event are determinately negative. Consequently, positive-type '
                               'accuracy and representative taxonomy coverage cannot be estimated; the '
                               'corresponding findings remain limited or inconclusive. The four disclosed '
                               'automatic events and development cases are not retrospectively treated as '
                               'independent positive references. Additional independent positive references '
                               'would require future work; no labels are forced and no primary settings are '
                               'recalibrated.',
                      'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; '
                                  'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; '
                                  'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; '
                                  'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; '
                                  'docs/framework/fuucce_framework.md sections 6.3 and 6.5'},
 'counts_denominators_references': {'status': 'supported',
                                    'notes': 'Controlled assessment: 27 configurations with 200 realisations '
                                             'each, no processing failures; primary tolerance ±2 months, '
                                             'supplementary ±1/±3. Scenario-specific denominators, undefined '
                                             'ratios and Monte Carlo variation remain separate. Observed '
                                             'histories: twelve customers, 288 customer-months, one manually '
                                             'specified reference event and four automatic events at two '
                                             'customers. Isolated assignment: exact match 1/1 for the empty '
                                             'positive type set; one determinate negative judgment per type, '
                                             'zero reference positives, and undefined precision/recall. The '
                                             'single unassigned reference case is an explained criteria '
                                             'non-match. Descriptions: five texts, 89 assessed factual '
                                             'claims; 19/35 text items and 14/20 evidence items fully '
                                             'satisfied. Overlapping windows, measures and events are '
                                             'dependent; these counts do not represent independent samples '
                                             'or prevalence estimates.',
                                    'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; '
                                                'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; '
                                                'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; '
                                                'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; '
                                                'outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md'},
 'taxonomy_distinct_from_conformity': {'status': 'supported',
                                       'notes': 'The five fixed types distinguish directed changes in '
                                                'ordering activity and recorded net order value; ACT_ZERO is '
                                                'the zero-order subtype of ACT_DOWN. Development evidence '
                                                'supports their construction but does not establish '
                                                'independent validity. In the isolated held-out reference '
                                                'case, a three-month interruption does not qualify for any '
                                                'type in the fixed six-month comparison. This documents a '
                                                'reach limit of the aggregation and significance criteria, '
                                                'rather than independently proving a conceptual gap. The '
                                                'four automatic events demonstrate executable '
                                                'individual/combined assignments, but do not independently '
                                                'confirm positive references. Distinctiveness, combinations '
                                                'and hierarchy cannot be conclusively assessed empirically '
                                                'from this single negative reference case.',
                                       'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; '
                                                   'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; '
                                                   'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; '
                                                   'data/data-example/processed/phase5_classification/current/phase6_handoff.json'},
 'description_distinct_from_usefulness': {'status': 'supported',
                                          'notes': 'All 89 assessed factual claims in five descriptions are '
                                                   'correct and source-supported, yielding text factual '
                                                   'correctness of 89/89. Completeness remains limited: '
                                                   '19/35 required text items (54.3%) and 14/20 evidence '
                                                   'items (70.0%); overall, 33 are fully satisfied, 21 '
                                                   'partially satisfied and one missing. Partially satisfied '
                                                   'items receive no binary credit. More concrete '
                                                   'quantitative rationale and relevant limitations are '
                                                   'particularly lacking; the short reference text does not '
                                                   'fully communicate before/after values. Linked evidence '
                                                   'must be distinguished from information communicated in '
                                                   'the text. This is a project-specific assessment, not an '
                                                   'original FineSurE implementation, a user study or '
                                                   'evidence of comprehensibility or practical usefulness.',
                                          'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; '
                                                      'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; '
                                                      'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; '
                                                      'outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md'},
 'workflow_and_sensitivities': {'status': 'supported',
                                'notes': 'The complete workflow was executed for twelve customers. The '
                                         'manually observed interruption is not detected; it does not meet '
                                         'the fixed type criteria in the selected 6+6 comparison. Without a '
                                         'complete independent reference, the four additional automatic '
                                         'events are not established false alarms. Four workflow assessments '
                                         'therefore remain uncertain; one documents a description omission '
                                         'for the reference case. B exclusion removes three orders in three '
                                         'customer-months; monthly profiles and individual window values '
                                         'change, while final window statuses and evidence gates, the four '
                                         'consolidated events, their memberships, types, event evidence and '
                                         'texts remain unchanged. The B-affected customers have no detected '
                                         'event under either variant. This is a local finding involving '
                                         'three excluded orders, not a general robustness guarantee or a '
                                         'clarification of B amount semantics. Matching ±1/±3 changes only '
                                         'the controlled scoring, not detection; primary settings remain '
                                         'unchanged.',
                                'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reviews.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_excluded_orders.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_profiles.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_pipeline_comparisons.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_correspondence.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_membership.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv'},
 'revisions_distinguishable': {'status': 'supported',
                               'notes': 'Original publications, reference forms and seals are retained; '
                                        'subsequent technical corrections and the reviewer-attribution '
                                        'correction are documented separately. The exact-match correction '
                                        'replaces missing scalar label values with empty sets without '
                                        'favouring positive references or failed cases; the original '
                                        'incorrect metric is retained historically, and the researcher reran '
                                        'the corrected 1/1 metric. The B input correction only normalises '
                                        'integer scalars on a copy. A narrowly pinned whole-source '
                                        'reconstruction preserves existing evidence identities; current '
                                        'publications bind the actual new source hash. This is not an '
                                        'independent replication or an improvement obtained by changing the '
                                        'taxonomy or thresholds. The evaluation was prepared with AI '
                                        'assistance and comprehensively reviewed by the researcher; the '
                                        'researcher knows and developed the method, and an independent '
                                        'second human review is absent.',
                               'evidence': 'docs/project/2026-12-18-phase6-decimal-repair.json; '
                                           'docs/project/2026-12-18-phase6-benchmark-count-repair.json; '
                                           'docs/project/2026-12-18-phase6-exact-match-repair.json; '
                                           'docs/project/2026-12-19-phase6-native-count-repair.json; '
                                           'outputs/exports/phase6/editorial_corrections/2026-12-18-reviewer-attribution/correction_record.json; '
                                           'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/run_record.json'},
 'research_questions_answered': {'status': 'supported',
                                 'notes': 'MAIN and SQ1–SQ4 are answered below using concrete results, '
                                          'including negative and inconclusive findings. Conceptual types, '
                                          'implementation and empirical support remain distinct. These '
                                          'findings do not establish general reliability, causal '
                                          'explanations, GBP validation, representative prevalence, '
                                          'statistical significance or demonstrated usefulness. Formal final '
                                          'confirmation concerns review of these newly formulated '
                                          'conclusions and is distinct from the preceding reviews.',
                                 'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/research_questions.csv; '
                                             'outputs/exports/phase6/analysis/20261218T233120525453Z-b43049f4/final_assessment_draft.json; '
                                             'docs/project/bachelor_thesis_project_plan.md; '
                                             'docs/framework/fuucce_framework.md section 6.3.7'},
 'research_questions': {'MAIN': {'question': 'What types of significant changes in purchasing behavior among '
                                             'B2B wholesale customers can be automatically identified, '
                                             'classified, and described in an explainable manner based on '
                                             'ERP order data?',
                                 'answer': 'The developed procedure can use monthly ERP order profiles to '
                                           'detect and assign directed changes in ordering activity '
                                           '(ACT_UP/ACT_DOWN), recorded net order value (VAL_UP/VAL_DOWN), '
                                           'and an entirely zero-order comparison window (ACT_ZERO as an '
                                           'ACT_DOWN subtype), and describe them through rules and actual '
                                           'window, measure and condition evidence. Combinations across the '
                                           'two core dimensions are supported by the design. Empirical '
                                           'performance is conditional, however: controlled detection varies '
                                           'substantially across scenarios; the held-out histories produce '
                                           'four automatically assigned events, but only one independently '
                                           'assessed initial type-reference case, whose judgments are all '
                                           'negative. The 89 assessed factual claims in the descriptions are '
                                           'correct, but only 19/35 required text items and 14/20 evidence '
                                           'items are fully satisfied. This supports implemented, traceable '
                                           'execution, but does not establish generally reliable detection, '
                                           'independent confirmation of every positive type or practical '
                                           'usefulness.',
                                 'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; '
                                             'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; '
                                             'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; '
                                             'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; '
                                             'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv',
                                 'limitations': 'Twenty-four months of example histories from a '
                                                'single-company context; twelve selected customers and a '
                                                'small initial reference base; empirical evidence only for '
                                                'EUR and randomised example monetary values; unknown B '
                                                'amount semantics; mathematically dependent measures and '
                                                'overlapping windows/events; AI assistance and a sole human '
                                                'reviewer familiar with the method. No user study. The three '
                                                'measures do not provide independent confirmation; '
                                                'AVGORDERNETVALUE remains descriptive. B exclusion preserves '
                                                'all four event results here, but affects only three orders.',
                                 'unsupported_claims': 'No general or cross-company reliability; no '
                                                       'independent validation of all five positive types; '
                                                       'no causal customer motives, realised revenue, '
                                                       'profitability/churn conclusions, statistical '
                                                       'significance or demonstrated usefulness.'},
                        'SQ1': {'question': 'To what extent can purchasing behaviour changes be detected '
                                            'through time-window-based comparisons of customer profiles '
                                            'derived from ERP data, according to the defined significance '
                                            'criteria?',
                                'answer': 'The fixed adjacent six-month windows detect selected changes when '
                                          'observation and evidence are sufficient, but do not capture every '
                                          'deviation. Across 27 controlled configurations with 200 '
                                          'realisations each, there are no processing failures. At the '
                                          'primary ±2-month tolerance, recall ranges from 22.5% to 75.5% for '
                                          'abrupt configurations and from 19.5% to 29.5% for weak changes; '
                                          'the sparse-change scenario reaches 3.0%. Ordinary null controls '
                                          'S01–S04 produce 328 alarms in 1600 observed history-years '
                                          '(0.205/year); isolated-large-order and seasonal stress cases '
                                          'remain separate. Short temporary states, nearby changes, missing '
                                          'evidence and incompletely observable edge positions limit '
                                          'detection. Matching sensitivity yields a total of 1409/1806/2180 '
                                          'matches at ±1/±2/±3, with identical detected events; this changes '
                                          'scoring. The incomplete reference in the real example histories '
                                          'does not permit a comprehensive estimate of detection accuracy.',
                                'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; '
                                            'outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md',
                                'limitations': 'The scenario mix and EUR generator do not support a '
                                               'universal accuracy estimate. MCSE describes simulation '
                                               'variation under each scenario, not uncertainty about a '
                                               'customer population. The gradual scenario uses a six-month '
                                               'reference interval; its recall of 83.5% is not directly '
                                               'comparable with point references. The edge cases lie outside '
                                               'fully observable 6+6 comparisons. Overlapping windows are '
                                               'dependent.',
                                'unsupported_claims': 'No general completeness or statistical significance; '
                                                      'no established false-alarm judgment for the four '
                                                      'additional real-history detections; no equation of '
                                                      'non-detection with unchanged behaviour.'},
                        'SQ2': {'question': 'Which interpretable change types can be developed from the '
                                            'examined behavioural patterns and conceptual and '
                                            'domain-informed reasoning, and which characteristics '
                                            'distinguish these types and support their combination?',
                                'answer': 'The taxonomy separates directed changes in ordering activity and '
                                          'recorded net order value and allows simultaneous types across '
                                          'dimensions. ACT_ZERO refines activity decrease through an '
                                          'entirely zero-order comparison window; averages supplement the '
                                          'description. These distinctions are defined and were constructed '
                                          'using development cases. The held-out reference provides a '
                                          'counterexample involving a three-month interruption followed by '
                                          'resumed ordering: three orders remain in the fixed comparison '
                                          'half-year, the activity decrease does not strictly exceed twice '
                                          'AAD, and the value decrease fails the variability condition. No '
                                          'type qualifies. This documents a reach limit of the fixed '
                                          'aggregation and operationalised significance criteria. The four '
                                          'automatic events illustrate individual types and ACT_UP combined '
                                          'with VAL_UP, but do not independently confirm their adequacy.',
                                'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_type_outcomes.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; '
                                            'data/data-example/processed/phase5_classification/current/phase6_handoff.json',
                                'limitations': 'Only one determinately negative isolated reference case and '
                                               'no independently labelled initial positive types. '
                                               'Combinations, hierarchy and distinctiveness are therefore '
                                               'not comprehensively assessed empirically. The researcher '
                                               'also developed the method; automatic assignments are not '
                                               'independent taxonomy validation.',
                                'unsupported_claims': 'No complete taxonomy validity, representative type '
                                                      'distribution or conceptual gap established solely by '
                                                      'this non-match; no retrospective reinterpretation of '
                                                      'the interruption as ACT_ZERO.'},
                        'SQ3': {'question': 'How reliably can detected change events be assigned to the '
                                            'developed types using documented rules, and which cases remain '
                                            'ambiguous or unassigned?',
                                'answer': 'In the isolated comparison of the directly supplied manual '
                                          'reference event, the automatic and manual positive type sets '
                                          'agree exactly: both are empty, yielding exact match 1/1. Each of '
                                          'the five types has exactly one determinate negative reference '
                                          'judgment; TP, FP and FN are all zero, reference positives are '
                                          'zero, and type-specific precision and recall are undefined. The '
                                          'case remains unassigned for explained unmet criteria (1/1); '
                                          'neither ambiguity nor a technical failure occurs in that case. In '
                                          'the automatic workflow, four events are assigned without '
                                          'conflicts, one with partial assessability of the other dimension. '
                                          'This execution is documented, while independent '
                                          'positive-assignment reliability remains unresolved because '
                                          'positive references are absent.',
                                'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_rule_conditions.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_type_outcomes.csv',
                                'limitations': 'A single empty reference set cannot establish positive '
                                               'sensitivity/precision, class discrimination or general '
                                               'accuracy. The four disclosed automatic events are not '
                                               'independently formed reference labels. Technical contract '
                                               'tests and development conformity do not replace this '
                                               'evidence.',
                                'unsupported_claims': 'No interpretation of 1/1 as general 100% accuracy, no '
                                                      'zero values for undefined positive-type metrics, and '
                                                      'no forced assignment when criteria are unmet or '
                                                      'evidence is insufficient.'},
                        'SQ4': {'question': 'To what extent do the generated descriptions represent the '
                                            'detected changes and the rationale for their type assignments '
                                            'accurately, completely and in a manner traceable to the '
                                            'underlying data?',
                                'answer': 'The five assessed descriptions contain 89 factual claims judged '
                                          'correct and source-supported, including 28 numeric claims; text '
                                          'factual correctness is 89/89. No incorrect values/units or '
                                          'unsupported causal or persistence statements were found. '
                                          'Completeness is substantially lower: 19 of 35 required text items '
                                          '(54.3%) and 14 of 20 evidence items (70.0%) are fully satisfied. '
                                          'Overall, 21 items remain partially satisfied and one is missing. '
                                          'Actual measure windows and linked three-measure values are '
                                          'traceable, but quantitative condition rationale and relevant '
                                          'limitations are not always fully communicated. In particular, the '
                                          'short negative-reference text lacks a complete quantitative '
                                          'before/after explanation. Factual correctness therefore coexists '
                                          'with consequential omissions.',
                                'evidence': 'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_description_evidence.csv; '
                                            'outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_description_records.csv; '
                                            'outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md',
                                'limitations': 'Project-specific atomic-claim and binary-item assessment '
                                               'under the predefined rounding policy; five texts, a small '
                                               'and dependent case base, and human review familiar with the '
                                               'method and assisted by AI. The evidence and text layers have '
                                               'different denominators, rather than providing two '
                                               'independent factual-correctness scores. The reference '
                                               'description record lacks a direct codebook version/hash '
                                               'entry; the global frozen provenance chain is available, and '
                                               'local completeness was assessed conservatively.',
                                'unsupported_claims': 'No demonstrated comprehensibility, usefulness or '
                                                      'acceptance by sales staff; no original FineSurE '
                                                      'evaluation, independent intersubjective agreement, or '
                                                      'inference of complete explanation from 89 correct '
                                                      'claims.'}}}


# In[2]:


from IPython.display import display, Markdown
import ast
import copy
import csv
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import shutil
import tempfile
from datetime import datetime, timezone
from decimal import Decimal, localcontext, ROUND_HALF_UP
from functools import lru_cache
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq


def json_value(value):
    if isinstance(value,dict):return {str(k):json_value(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [json_value(v) for v in value]
    if isinstance(value,Path):return str(value)
    if value is None or pd.isna(value):return None
    if isinstance(value,(pd.Timestamp,Decimal)):return str(value)
    if hasattr(value,'item'):return value.item()
    return value


def canonical_digest(value):
    return hashlib.sha256(json.dumps(json_value(value),sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()


def file_hash(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()


def safe_path(root, relative):
    p=Path(relative)
    forbidden=('src/.notebooks','data/data-prd','outputs/.exports')
    if p.is_absolute() or '..' in p.parts or any(p.as_posix()==x or p.as_posix().startswith(x+'/') for x in forbidden):
        raise ValueError('Unsafe/protected path reference')
    result=Path(root)/p
    if any(v.is_symlink() for v in [result,*result.parents]):raise ValueError('Symlink reference rejected')
    return result


def definitions(path, tag):
    path=Path(path)
    if any(p.is_symlink() for p in [path,*path.parents]):raise ValueError('Symlink source rejected')
    b=json.loads(path.read_text());ns={};found=False
    for c in b['cells']:
        if tag in c.get('metadata',{}).get('tags',[]):
            tree=ast.parse(''.join(c['source']));found=True
            if any(not isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef)) for n in tree.body):
                raise ValueError('Library must contain imports/functions only')
            exec(compile(tree,str(path),'exec'),ns)
    if not found:raise ValueError('Definition library not found')
    return ns


def evaluation_protocol(root):
    return json.loads(safe_path(root,'docs/project/2026-12-14-phase6-protocol.json').read_text())


def verify_protocol(protocol, expected_hash):
    if canonical_digest(protocol)!=expected_hash or protocol.get('approval',{}).get('status')!='confirmed':
        raise ValueError('Protocol is changed or not confirmed; approve a versioned amendment')
    if len(protocol['scenarios'])!=27 or protocol['repetitions']!=200:raise ValueError('Unexpected confirmed design')


def divide_exact(a,b):
    with localcontext() as c:
        c.prec=50
        return Decimal(a)/Decimal(b) if a is not None and b else None


def restore_detection_specification(specification,helpers):
    """Restore exact runtime types from the verified JSON without changing its identity."""
    runtime=copy.deepcopy(specification);config=runtime['configuration']
    def threshold(value):
        if isinstance(value,Decimal):return value
        if not isinstance(value,str):raise ValueError('Exact decimal-text threshold required; numeric coercion refused')
        try:return Decimal(value)
        except ArithmeticError as exc:raise ValueError('Invalid decimal-text threshold') from exc
    for key in ['variability_multiplier','relative','count_absolute']:
        config[key]=threshold(config[key])
    for key in ['money_absolute','relative_floor','average_relative_floor']:
        config[key]={name:threshold(value) for name,value in config[key].items()}
    helpers['validate_config'](config)
    if canonical_digest(runtime)!=canonical_digest(specification):raise ValueError('Detection specification identity changed during type restoration')
    return runtime


def verify_freeze(root, protocol, data_dir=None, output_dir=None):
    root=Path(root);out=Path(output_dir) if output_dir is not None else root/'outputs/exports';data=Path(data_dir) if data_dir is not None else root/'data/data-example'
    p5=definitions(safe_path(root,'src/notebooks/005_C_phase_notebook.ipynb'),'phase5-library')
    record=json.loads(safe_path(root,(out/'phase5/current/run_record.json').relative_to(root)).read_text())
    handoff=json.loads(safe_path(root,(data/'processed/phase5_classification/current/phase6_handoff.json').relative_to(root)).read_text())
    expected=protocol['method']
    check_handoff_identity(record,handoff,expected)
    for key in ['review_confirmed','technical_verified','roundtrip_verified','phase_complete','released_for_phase6']:
        if record.get(key) is not True:raise ValueError('Phase 5 release missing: '+key)
    if record.get('method_status')!='frozen' or record.get('final_evaluation_performed') is not False:raise ValueError('Unexpected prior evaluation/freeze state')
    if handoff.get('method')!=record['method'] or handoff.get('released_for_phase6') is not True:raise ValueError('Handoff mismatch')
    method=record['method']
    if method['version']!=expected['method_version'] or method['description_policy']['version']!=expected['policy_version']:
        raise ValueError('Frozen method/policy changed')
    source=safe_path(root,record['source_notebook'])
    for field,computed in [('source_notebook_sha256',p5['authored_fingerprint'](source)),('library_hash',p5['library_fingerprint'](source,'phase5-library'))]:
        if computed!=record[field]:raise ValueError('Phase 5 source changed: '+field)
    if p5['operational_fingerprint'](source)!=method['operational_source_hash'] or p5['digest'](method)!=record['method_hash']:
        raise ValueError('Operational/method hash changed')
    p3=definitions(safe_path(root,'src/notebooks/003_U_phase_notebook.ipynb'),'phase3-library')
    p4=definitions(safe_path(root,'src/notebooks/004_C_phase_notebook.ipynb'),'phase4-library')
    for phase in [3,4,5]:
        rr=json.loads(safe_path(root,(out/f'phase{phase}/current/run_record.json').relative_to(root)).read_text())
        for key in ['input_files','reusable_artifacts']:
            entries=rr[key]
            if len({e['FILE'] for e in entries})!=len({(e['FILE'],e['SHA256']) for e in entries}):raise ValueError('Conflicting duplicate fingerprint input')
            for e in entries:
                path=safe_path(root,e['FILE'])
                if file_hash(path)!=e['SHA256']:raise ValueError('Changed bound input: '+e['FILE'])
        p3['verify_manifest'](out/f'phase{phase}/current')
        if not rr.get('phase_complete') or not rr.get('review_confirmed'):raise ValueError('Unconfirmed predecessor')
        if phase<5:
            src=safe_path(root,rr['source_notebook'])
            if p5['authored_fingerprint'](src)!=rr['source_notebook_sha256']:raise ValueError('Predecessor source changed')
    runs={i:json.loads(safe_path(root,(out/f'phase{i}/current/run_record.json').relative_to(root)).read_text()) for i in [1,2,3,4]}
    if any(not runs[i].get('phase_complete') or not runs[i].get('review_confirmed') for i in runs):raise ValueError('Incomplete predecessor')
    for i in [2,3,4]:
        if runs[i]['phase1_run_id']!=runs[1]['run_id']:raise ValueError('Phase 1 provenance mismatch')
    if runs[3]['phase2_run_id']!=runs[2]['run_id'] or runs[4]['phase3_run_id']!=runs[3]['run_id'] or record['phase4_run_id']!=runs[4]['run_id']:
        raise ValueError('Run chain mismatch')
    if p5['authored_fingerprint'](safe_path(root,runs[2]['source_notebook']))!=runs[2]['source_notebook_sha256']:raise ValueError('Phase 2 source changed')
    for name,digest in runs[2]['evidence_file_sha256'].items():
        if file_hash(safe_path(root,(data/'interim/phase1_evidence/current'/name).relative_to(root)))!=digest:raise ValueError('Original reservation changed')
    manifest=p3['read_typed'](data/'interim/phase1_evidence/current/evidence_manifest')
    if manifest.CUSTOMER_ID.isna().any() or not manifest.CUSTOMER_ID.is_unique or manifest.ROLE.value_counts().to_dict()!={'development':327,'evaluation':83}:
        raise ValueError('Invalid original reservation')
    book=p3['read_typed'](data/'processed/phase4_taxonomy/current/codebook')
    if p5['legacy_codebook_hash'](book,method['detection_specification'],method['codebook_version'],p4)!=expected['codebook_hash']:
        raise ValueError('Codebook mismatch')
    reviews=p3['read_typed'](data/'processed/phase5_classification/current/review_template')
    if not reviews.STATUS.eq('confirmed').all() or p5['final_binding_current'](method,reviews,record['review_summaries'])!=record['assessment_binding']:
        raise ValueError('Accepted assessment changed')
    return dict(root=root,data=data,out=out,p3=p3,p4=p4,p5=p5,record=record,method=method,book=book,manifest=manifest,
                specification=restore_detection_specification(method['detection_specification'],p3),start=pd.Timestamp(protocol['start']),end=pd.Timestamp(protocol['end']),
                coverage=runs[2]['coverage'],checks=pd.DataFrame([dict(CHECK='frozen_chain_hashes_reservation_and_release',PASSED=True)]))


def load_reserved(context):
    # Called only by manually selected stages after readiness. No data loaded by module import.
    p3=context['p3'];data=context['data'];ids=set(context['manifest'].loc[context['manifest'].ROLE.eq('evaluation'),'CUSTOMER_ID'])
    p=p3['read_typed'](data/'processed/001_customer_monthly_profiles')
    q=p3['read_typed'](data/'processed/phase2_quality/current/monthly_quality')
    key=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
    if p.duplicated(key).any() or q.duplicated(key).any() or set(map(tuple,p[key].values))!=set(map(tuple,q[key].values)):
        raise ValueError('Profile/quality keys differ')
    if not set(p.CUSTOMER_ID).issubset(context['manifest'].CUSTOMER_ID):raise ValueError('Unknown reservation membership')
    p=p.loc[p.CUSTOMER_ID.isin(ids)].copy();q=q.loc[q.CUSTOMER_ID.isin(ids)].copy()
    for frame in [p,q]:
        frame['PERIODSTART']=pd.to_datetime(frame.PERIODSTART)
        frame['CUSTOMER_ID']=frame.CUSTOMER_ID.astype('string');frame['TRANSACTIONCURRENCY']=frame.TRANSACTIONCURRENCY.astype('string')
    return p,q


def select_histories(profiles,quality,manifest,seed,per_stratum=3):
    keys=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
    if manifest.CUSTOMER_ID.isna().any() or not manifest.CUSTOMER_ID.is_unique or not manifest.ROLE.isin(['development','evaluation']).all():raise ValueError('Invalid reservation')
    if profiles.duplicated(keys).any() or quality.duplicated(keys).any():raise ValueError('Duplicate monthly evidence')
    ids=set(manifest.loc[manifest.ROLE.eq('evaluation'),'CUSTOMER_ID']);p=profiles.loc[profiles.CUSTOMER_ID.isin(ids)].copy()
    q=quality.loc[quality.CUSTOMER_ID.isin(ids)].copy()
    joined=p.merge(q[keys+['COVERAGE','COUNT_ASSESSABLE','MONEY_ASSESSABLE']+[c for c in ['B_ORDERCOUNT','RESTRICTION'] if c in q]],on=keys,validate='one_to_one')
    if len(joined)!=len(p):raise ValueError('Missing quality evidence')
    rows=[]
    for customer in sorted(ids):
        g=joined.loc[joined.CUSTOMER_ID.eq(customer)]
        bad=not g.empty and bool((~g.COVERAGE.eq('covered')|~g.COUNT_ASSESSABLE|~g.MONEY_ASSESSABLE).any())
        if not g.empty and 'B_ORDERCOUNT' in g:bad=bad or bool(g.B_ORDERCOUNT.gt(0).any())
        if not g.empty and 'RESTRICTION' in g:bad=bad or bool((~g.RESTRICTION.fillna('').astype(str).str.strip().isin(['','None'])).any())
        active=g.loc[g.ORDERCOUNT.gt(0),'PERIODSTART'].nunique()
        stratum='quality' if bad else 'active_lt6' if active<6 else 'active_6_11' if active<12 else 'active_ge12'
        rows.append(dict(CUSTOMER_ID=customer,STRATUM=stratum,ACTIVE_MONTHS=active,CURRENCIES=';'.join(sorted(g.TRANSACTIONCURRENCY.unique())),
                         STATUS='available' if len(g) else 'no_in_window_history',RANK=canonical_digest([seed,customer]),SELECTED=False))
    inventory=pd.DataFrame(rows);chosen=[]
    for stratum in ['quality','active_lt6','active_6_11','active_ge12']:
        chosen+=inventory.loc[inventory.STATUS.eq('available')&inventory.STRATUM.eq(stratum)].sort_values('RANK').head(per_stratum).CUSTOMER_ID.tolist()
    remaining=inventory.loc[inventory.STATUS.eq('available')&~inventory.CUSTOMER_ID.isin(chosen)].sort_values('RANK')
    chosen+=remaining.head(max(0,4*per_stratum-len(chosen))).CUSTOMER_ID.tolist()
    inventory['SELECTED']=inventory.CUSTOMER_ID.isin(chosen)
    selected=inventory.loc[inventory.SELECTED].sort_values('RANK').copy();selected['EVIDENCE_ROLE']='heldout_primary'
    return selected.reset_index(drop=True),inventory


def seal_review(directory,binding,actor):
    directory=Path(directory)
    if not isinstance(actor,str) or not actor.strip():raise ValueError('Reviewer attribution required')
    if (directory/'receipt.json').exists():return verify_receipt(directory,binding)
    forms=directory/'forms.json'
    if not forms.is_file() or forms.is_symlink():raise ValueError('Manual forms missing')
    payload=json.loads(forms.read_text())
    if not payload:raise ValueError('Empty review cannot be sealed')
    receipt=dict(binding=binding,forms_sha256=file_hash(forms),actor=actor,confirmed_at_utc=datetime.now(timezone.utc).isoformat())
    receipt['receipt_hash']=canonical_digest(receipt)
    sealed=directory/'sealed'/receipt['receipt_hash'];sealed.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(forms,sealed/'forms.json');(sealed/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    pointer=directory/'receipt.json';pointer.write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt


def verify_receipt(directory,binding):
    directory=Path(directory);receipt=json.loads((directory/'receipt.json').read_text())
    h=receipt.get('receipt_hash');body={k:v for k,v in receipt.items() if k!='receipt_hash'}
    if h!=canonical_digest(body) or receipt['binding']!=binding:raise ValueError('Stale review receipt')
    sealed=directory/'sealed'/h
    if file_hash(directory/'forms.json')!=receipt['forms_sha256'] or file_hash(sealed/'forms.json')!=receipt['forms_sha256']:
        raise ValueError('Initial review changed; preserve it and create an amendment')
    if json.loads((sealed/'receipt.json').read_text())!=receipt:raise ValueError('Changed sealed receipt')
    return receipt


def require_release(mode,receipt,approval):
    if mode in {'disclose','review','seal_description','final'}:
        if not receipt or approval!=receipt.get('receipt_hash'):raise ValueError('Explicit approval of the sealed reference receipt required')


def month_index(value):
    value=pd.Timestamp(value)
    if value.day!=1 or value.tzinfo is not None:raise ValueError('Month-start timezone-free date required')
    return value.year*12+value.month-1


def match_events(references,detections,tolerance=2):
    if tolerance<0 or int(tolerance)!=tolerance:raise ValueError('Nonnegative integer tolerance required')
    contexts=['CUSTOMER_ID','TRANSACTIONCURRENCY','SCENARIO_ID','REALIZATION'];r=references.copy();d=detections.copy()
    for f,identity in [(r,'REFERENCE_ID'),(d,'EVENT_ID')]:
        for name in contexts:
            if name not in f:f[name]='heldout' if name=='SCENARIO_ID' else 0 if name=='REALIZATION' else None
        if f[contexts+[identity]].isna().any().any() or f.duplicated(contexts+[identity]).any():raise ValueError('Invalid event identity/context')
    columns=contexts+['REFERENCE_ID','EVENT_ID','REFERENCE_START','REFERENCE_END','BOUNDARY','DISTANCE','SIGNED_DISTANCE','TOLERANCE','STATUS']
    rows=[];groups=sorted(set(map(tuple,r[contexts].values))|set(map(tuple,d[contexts].values)),key=str)
    for key in groups:
        mask=lambda f:pd.Series([tuple(v)==key for v in f[contexts].values],index=f.index,dtype=bool)
        rr=r.loc[mask(r)].copy();dd=d.loc[mask(d)].copy()
        rr=rr.assign(_t=rr.START.map(month_index)).sort_values(['_t','REFERENCE_ID']).reset_index(drop=True)
        dd=dd.assign(_t=dd.BOUNDARY.map(month_index)).sort_values(['_t','EVENT_ID']).reset_index(drop=True)
        # Monotone dates and nonoverlapping reference intervals give a Monge distance.
        # Dynamic programming is a global maximum-cardinality/minimum-distance assignment, not greedy.
        intervals=[(month_index(x.START),month_index(x.END)) for x in rr.itertuples()]
        if any(a>b for a,b in intervals) or any(intervals[i][1]>=intervals[i+1][0] for i in range(len(intervals)-1)):
            raise ValueError('Reference intervals must be ordered and disjoint within a history')
        @lru_cache(None)
        def solve(i,j):
            if i==len(rr) or j==len(dd):return (0,0,())
            options=[solve(i+1,j),solve(i,j+1)];a,b=intervals[i];t=int(dd.iloc[j]._t);dist=max(a-t,0,t-b)
            if dist<=tolerance:
                n,c,pairs=solve(i+1,j+1);options.append((n+1,c+dist,((i,j),)+pairs))
            return min(options,key=lambda v:(-v[0],v[1],tuple((str(rr.iloc[a].REFERENCE_ID),str(dd.iloc[b].EVENT_ID)) for a,b in v[2])))
        pairs=solve(0,0)[2];usedr={i for i,j in pairs};usedd={j for i,j in pairs}
        for i,j in [*pairs,*[(i,None) for i in range(len(rr)) if i not in usedr],*[(None,j) for j in range(len(dd)) if j not in usedd]]:
            ref=rr.iloc[i] if i is not None else None;det=dd.iloc[j] if j is not None else None
            dist=signed=None
            if ref is not None and det is not None:
                a,b=intervals[i];t=month_index(det.BOUNDARY);signed=t-a if t<a else t-b if t>b else 0;dist=abs(signed)
            rows.append(dict(zip(contexts,key))|dict(REFERENCE_ID=ref.REFERENCE_ID if ref is not None else None,EVENT_ID=det.EVENT_ID if det is not None else None,
                REFERENCE_START=ref.START if ref is not None else None,REFERENCE_END=ref.END if ref is not None else None,BOUNDARY=det.BOUNDARY if det is not None else None,
                DISTANCE=dist,SIGNED_DISTANCE=signed,TOLERANCE=tolerance,STATUS='matched' if ref is not None and det is not None else 'unmatched_reference' if ref is not None else 'unmatched_detection'))
    return pd.DataFrame(rows,columns=columns)


def ratio(n,d):return n/d if d else None


def detection_scores(matches):
    tp=int(matches.STATUS.eq('matched').sum());fp=int(matches.STATUS.eq('unmatched_detection').sum());fn=int(matches.STATUS.eq('unmatched_reference').sum())
    return dict(TP=tp,FP=fp,FN=fn,PRECISION=ratio(tp,tp+fp),RECALL=ratio(tp,tp+fn),F1=ratio(2*tp,2*tp+fp+fn),
                PRECISION_DENOMINATOR=tp+fp,RECALL_DENOMINATOR=tp+fn,F1_DENOMINATOR=2*tp+fp+fn,UNDEFINED_REASON='zero_denominator where NA')


def generate_history(scenario,realization,role,protocol,allow_reserved=False):
    if role not in {'fixture','pilot','final'} or (role!='fixture' and not allow_reserved):raise ValueError('Reserved realizations require explicit manual stage authorization')
    sid=scenario['id'];child=int(hashlib.sha256(sid.encode()).hexdigest()[:8],16)
    seed=np.random.SeedSequence([protocol['seeds'][role],child,int(realization)]);rng=np.random.default_rng(seed)
    dates=pd.date_range(protocol['start'],periods=24,freq='MS');lam=scenario.get('activity',scenario['lam']);k=scenario.get('dispersion',scenario['k']);mu=scenario['mean']
    kind=scenario['kind'];factor=scenario.get('factor',2);rows=[];refs=[]
    boundary=scenario.get('boundary_month',scenario['change_month']);targets=[]
    if kind not in {'stationary','outlier','seasonal'}:
        targets=[(boundary,boundary)]
        if kind=='temporary':targets=[(scenario['start_month'],scenario['start_month']),(scenario['return_month'],scenario['return_month'])]
        if kind=='nearby':targets=[(scenario['first_month'],scenario['first_month']),(scenario['second_month'],scenario['second_month'])]
        if kind=='gradual':targets=[(scenario['start_month'],scenario['end_month'])]
    customer=f'{sid}-{realization:04}';currency=protocol['currency']
    for a,b in targets:
        refs.append(dict(REFERENCE_ID=f'ref-{customer}-{a}',CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,SCENARIO_ID=sid,REALIZATION=realization,
            START=dates[a-1],END=dates[b-1],REFERENCE_ROLE='known_DGP_transition',GROUP=scenario['group'],EVIDENCE_ROLE=role))
    for month,date in enumerate(dates,1):
        l,v=lam,mu
        if kind=='seasonal':l*=1+scenario['amplitude']*math.sin(2*math.pi*(month-1)/12)
        changed=month>=boundary
        if kind=='temporary':changed=scenario['start_month']<=month<scenario['return_month']
        if kind=='gradual':
            progress=min(1,max(0,(month-scenario['start_month']+1)/(scenario['end_month']-scenario['start_month']+1)));l*=1+(factor-1)*progress;changed=False
        if kind=='nearby':l*=factor**int(month>=scenario['first_month'])*factor**int(month>=scenario['second_month']);changed=False
        if changed:
            if kind=='activity':l*=factor;v/=factor
            elif kind=='money':v*=factor
            elif kind=='zero':l=0
            elif kind=='opposite':l*=factor;v*=scenario['value_factor']
            elif kind in {'combined','sparse','temporary','edge','missing_money','coverage'}:l*=factor
        count=int(rng.negative_binomial(k,k/(k+l))) if l else 0
        sigma=math.sqrt(math.log(1+scenario['cv']**2));values=rng.lognormal(math.log(v)-sigma*sigma/2,sigma,count)
        with localcontext() as ctx:
            ctx.prec=50;total=sum((Decimal(str(float(x))).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) for x in values),Decimal(0))
        if kind=='outlier' and month==13:count+=1;total+=Decimal(str(scenario['outlier_amount']))
        coverage='unknown' if kind=='coverage' and month in scenario['missing_months'] else 'covered'
        money_ok=coverage=='covered' and not (kind=='missing_money' and month in scenario['missing_months'] and count>0)
        count_ok=coverage=='covered';observed=total
        if not count_ok:count=None
        if not money_ok:total=None
        rows.append(dict(CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,PERIODSTART=date,INDUSTRY=None,INDUSTRY_TEXT=None,
            ORDERCOUNT=count,TOTALORDERNETVALUE=total,AVGORDERNETVALUE=divide_exact(total,count),COVERAGE=coverage,COUNT_ASSESSABLE=count_ok,
            MONEY_ASSESSABLE=money_ok,B_ORDERCOUNT=0,B_RECORDED_TOTAL=Decimal(0),UNRESOLVED_ORDERCOUNT=0,
            MISSING_AMOUNT_ORDERS=int(kind=='missing_money' and not money_ok and count_ok),OBSERVED_ELIGIBLE_TOTAL=observed if money_ok else None,RESTRICTION=None if money_ok else 'invented_missing_evidence'))
    f=pd.DataFrame(rows);f['EVIDENCE_ROLE']=role;f['ORDERCOUNT']=pd.array(f.ORDERCOUNT,dtype='Int64')
    return f,pd.DataFrame(refs,columns=['REFERENCE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','SCENARIO_ID','REALIZATION','START','END','REFERENCE_ROLE','GROUP','EVIDENCE_ROLE'])


def check_handoff_identity(record,handoff,expected):
    for key in ['run_id','method_hash','assessment_binding','codebook_hash','codebook_version']:
        value=handoff.get(key,handoff.get('method',{}).get(key))
        if record.get(key)!=expected[key] or value!=record.get(key):raise ValueError('Frozen identity mismatch: '+key)


# In[3]:


def classification_scores(references,outcomes,assignments):
    labels=['ACT_UP','ACT_DOWN','VAL_UP','VAL_DOWN','ACT_ZERO'];allowed={'criteria_met','criteria_not_met','indeterminate','not_applicable'}
    for frame in [references,outcomes]:
        if frame.duplicated(['EVENT_ID','TYPE_ID']).any() or not frame.OUTCOME.isin(allowed).all() or not set(frame.TYPE_ID).issubset(labels):raise ValueError('Invalid type/reference outcome')
    if assignments.EVENT_ID.duplicated().any():raise ValueError('Duplicate assignments')
    ref_ids=set(references.EVENT_ID)
    if any(set(g.TYPE_ID)!=set(labels) for _,g in references.groupby('EVENT_ID')):raise ValueError('Five explicit reference decisions required')
    if set(outcomes.EVENT_ID)-ref_ids or set(assignments.EVENT_ID)-ref_ids:raise ValueError('Foreign automatic event')
    predicted=outcomes.set_index(['EVENT_ID','TYPE_ID']).OUTCOME.to_dict();types=[];cases=[]
    for label in labels:
        tp=fp=fn=abstain=unknown=na=neg_abstain=0
        for row in references.loc[references.TYPE_ID.eq(label)].itertuples():
            pred=predicted.get((row.EVENT_ID,label),'technical_failure')
            if row.OUTCOME=='indeterminate':unknown+=1;continue
            if row.OUTCOME=='not_applicable':na+=1;continue
            positive=row.OUTCOME=='criteria_met';hit=pred=='criteria_met';withheld=pred in {'indeterminate','not_applicable','technical_failure'}
            tp+=int(positive and hit);fp+=int(not positive and hit);fn+=int(positive and not hit);abstain+=int(withheld);neg_abstain+=int(not positive and withheld)
        types.append(dict(TYPE_ID=label,TP=tp,FP=fp,FN=fn,REFERENCE_POSITIVES=tp+fn,DEFINITE_REFERENCE_DECISIONS=int(references.loc[references.TYPE_ID.eq(label),'OUTCOME'].isin(['criteria_met','criteria_not_met']).sum()),UNKNOWN_REFERENCES=unknown,NOT_APPLICABLE=na,
                          ABSTENTIONS=abstain,NEGATIVE_REFERENCE_ABSTENTIONS=neg_abstain,PRECISION=ratio(tp,tp+fp),RECALL=ratio(tp,tp+fn)))
    by_assignment=assignments.set_index('EVENT_ID')
    for event,g in references.groupby('EVENT_ID',sort=True):
        full=g.OUTCOME.isin(['criteria_met','criteria_not_met']).all();ref=set(g.loc[g.OUTCOME.eq('criteria_met'),'TYPE_ID'])
        raw_labels=by_assignment.loc[event,'LOGICAL_LABELS'] if event in by_assignment.index else None
        predicted_labels=set() if pd.isna(raw_labels) else set(str(raw_labels).split(';'))-{''}
        success=event in by_assignment.index and all((event,t) in predicted for t in labels)
        abstained=any(predicted.get((event,t),'technical_failure') in {'indeterminate','not_applicable','technical_failure'} for t in labels)
        # A withheld full set is not rewarded as an exact negative set.
        exact=bool(success and not abstained and ref==predicted_labels) if full else None
        cases.append(dict(EVENT_ID=event,FULL_REFERENCE=bool(full),EXACT=exact,REFERENCE_LABELS=';'.join(sorted(ref)),PREDICTED_LABELS=';'.join(sorted(predicted_labels)),
            OUTPUT_FAILURE=not success,AUTOMATIC_ABSTENTION=abstained,REFERENCE_PARTIAL=not full))
    case=pd.DataFrame(cases,columns=['EVENT_ID','FULL_REFERENCE','EXACT','REFERENCE_LABELS','PREDICTED_LABELS','OUTPUT_FAILURE','AUTOMATIC_ABSTENTION','REFERENCE_PARTIAL'])
    denom=int(case.FULL_REFERENCE.sum());correct=int(case.EXACT.eq(True).sum());processed=len(assignments)
    summary=pd.DataFrame([dict(EVENTS=len(ref_ids),PROCESSED=processed,FAILURES=len(ref_ids-set(assignments.EVENT_ID)),EXACT_CORRECT=correct,EXACT_DENOMINATOR=denom,
        EXACT_MATCH=ratio(correct,denom),UNASSIGNED=int((assignments.LOGICAL_LABELS.isna() | assignments.LOGICAL_LABELS.eq('')).sum()),UNASSIGNED_DENOMINATOR=processed,
        AMBIGUOUS=int(assignments.CONFLICT.sum()) if 'CONFLICT' in assignments else 0,AMBIGUOUS_DENOMINATOR=processed)])
    return dict(types=pd.DataFrame(types),cases=case,summary=summary)


def numeric_claim_matches(actual,expected,kind):
    if expected is None or pd.isna(expected):return actual is None or pd.isna(actual)
    if actual is None or pd.isna(actual):return False
    try:
        a=Decimal(str(actual));e=Decimal(str(expected))
        if not a.is_finite() or not e.is_finite():return False
        if kind=='count':return e==e.to_integral_value() and a==e
        places=1 if kind=='percent' else 2
        with localcontext() as c:
            c.prec=max(80,len(e.as_tuple().digits)+20)
            return a==e.quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP)
    except (ValueError,TypeError,ArithmeticError):return False


def description_scores(descriptions,claims,items):
    claim_states={'correct','false','unsupported','misleading','unassessable'};item_states=claim_states|{'partial','missing','not_applicable'}
    if not claims.empty and (claims.CLAIM_ID.duplicated().any() or not claims.STATUS.isin(claim_states).all()):raise ValueError('Invalid claim review')
    if not items.empty and (items.ITEM_ID.duplicated().any() or not items.STATUS.isin(item_states).all()):raise ValueError('Invalid item review')
    if descriptions.DESCRIPTION_ID.duplicated().any():raise ValueError('Duplicate description')
    actual=set(descriptions.loc[descriptions.TEXT.fillna('').str.strip().ne(''),'DESCRIPTION_ID'])
    ids=sorted(set(descriptions.DESCRIPTION_ID)|set(claims.DESCRIPTION_ID)|set(items.DESCRIPTION_ID));rows=[]
    for desc in ids:
        cc=claims.loc[claims.DESCRIPTION_ID.eq(desc)];ii=items.loc[items.DESCRIPTION_ID.eq(desc)]
        assessed=int(cc.STATUS.ne('unassessable').sum());correct=int(cc.STATUS.eq('correct').sum());unknown=int(cc.STATUS.eq('unassessable').sum())
        for layer in ['text','evidence']:
            group=ii.loc[ii.LAYER.eq(layer)&ii.REQUIRED.eq(True)&ii.STATUS.ne('not_applicable')]
            communicated=int(group.STATUS.eq('correct').sum()) if desc in actual or layer=='evidence' else 0
            rows.append(dict(DESCRIPTION_ID=desc,LAYER=layer,CORRECT_CLAIMS=correct,ASSESSED_CLAIMS=assessed,UNASSESSABLE_CLAIMS=unknown,
                FACTUAL_CORRECTNESS=ratio(correct,assessed),CLAIM_ASSESSMENT_COVERAGE=ratio(assessed,len(cc)),REQUIRED_ITEMS=len(group),CORRECT_ITEMS=communicated,
                COMPLETENESS=ratio(communicated,len(group)),OUTPUT_FAILURE=desc not in actual))
    per=pd.DataFrame(rows,columns=['DESCRIPTION_ID','LAYER','CORRECT_CLAIMS','ASSESSED_CLAIMS','UNASSESSABLE_CLAIMS','FACTUAL_CORRECTNESS','CLAIM_ASSESSMENT_COVERAGE','REQUIRED_ITEMS','CORRECT_ITEMS','COMPLETENESS','OUTPUT_FAILURE'])
    summaries=[]
    for layer,g in per.groupby('LAYER',sort=True):
        # Claim counts belong to text. Linked evidence gets independent completeness, not duplicated claims.
        summaries.append(dict(LAYER=layer,DESCRIPTIONS=len(g),CORRECT_CLAIMS=int(g.CORRECT_CLAIMS.sum()),ASSESSED_CLAIMS=int(g.ASSESSED_CLAIMS.sum()),
            FACTUAL_CORRECTNESS=ratio(g.CORRECT_CLAIMS.sum(),g.ASSESSED_CLAIMS.sum()) if layer=='text' else None,
            REQUIRED_ITEMS=int(g.REQUIRED_ITEMS.sum()),CORRECT_ITEMS=int(g.CORRECT_ITEMS.sum()),COMPLETENESS=ratio(g.CORRECT_ITEMS.sum(),g.REQUIRED_ITEMS.sum()),
            OUTPUT_FAILURES=int(g.OUTPUT_FAILURE.sum())))
    return dict(descriptions=per,summary=pd.DataFrame(summaries,columns=['LAYER','DESCRIPTIONS','CORRECT_CLAIMS','ASSESSED_CLAIMS','FACTUAL_CORRECTNESS','REQUIRED_ITEMS','CORRECT_ITEMS','COMPLETENESS','OUTPUT_FAILURES']))


def validate_reference_reviews(forms,selection):
    required=['histories','events','labels','taxonomy','required_items']
    if any(k not in forms or not isinstance(forms[k],list) for k in required):raise ValueError('Missing reference review sections')
    histories=forms['histories'];selected=set(selection.CUSTOMER_ID)
    if len(histories)!=len(selected) or {r['CUSTOMER_ID'] for r in histories}!=selected:raise ValueError('Every selected customer needs a history review, including no-event histories')
    for row in histories:
        if row.get('STATUS') not in {'reviewed','uncertain'} or not row.get('NOTES','').strip():raise ValueError('Substantive history review missing')
    events=forms['events'];ids=[r['REFERENCE_ID'] for r in events]
    if len(ids)!=len(set(ids)) or any(r['CUSTOMER_ID'] not in selected for r in events):raise ValueError('Invalid reference membership')
    labels=pd.DataFrame(forms['labels'],columns=['EVENT_ID','TYPE_ID','OUTCOME','NOTES'])
    if set(labels.EVENT_ID)!=set(ids) or labels.duplicated(['EVENT_ID','TYPE_ID']).any():raise ValueError('Labels missing/duplicate/foreign')
    for event,g in labels.groupby('EVENT_ID'):
        if set(g.TYPE_ID)!={'ACT_UP','ACT_DOWN','ACT_ZERO','VAL_UP','VAL_DOWN'} or not g.OUTCOME.isin(['criteria_met','criteria_not_met','indeterminate','not_applicable']).all() or not g.NOTES.fillna('').str.strip().ne('').all():raise ValueError('Five substantive manual type decisions required')
        pos=set(g.loc[g.OUTCOME.eq('criteria_met'),'TYPE_ID'])
        if ('ACT_ZERO' in pos and 'ACT_DOWN' not in pos) or {'ACT_UP','ACT_DOWN'}.issubset(pos) or {'VAL_UP','VAL_DOWN'}.issubset(pos):raise ValueError('Inconsistent manual hierarchy/directions')
    taxonomy=forms['taxonomy']
    validate_taxonomy_rows(taxonomy,ids)
    if {r['EVENT_ID'] for r in taxonomy}!=set(ids) or len(taxonomy)!=len(ids):raise ValueError('Taxonomy review missing')
    for r in taxonomy:
        if r.get('REPRESENTATION') not in {'full','partial','none','uncertain'} or not r.get('NOTES','').strip() or not r.get('LIMIT_REASON','').strip():raise ValueError('Substantive taxonomy review required')
    items=forms['required_items']
    if len({r['ITEM_ID'] for r in items})!=len(items):raise ValueError('Duplicate required item')
    if {r['EVENT_ID'] for r in items}!=set(ids):raise ValueError('Independent required information missing')
    for r in items:
        if r.get('LAYER') not in {'text','evidence'} or type(r.get('REQUIRED')) is not bool or not r.get('EXPECTED','').strip() or not r.get('SOURCE_REF','').strip():raise ValueError('Invalid independent item')


def completion_status(evidence,assessments,final_review):
    criteria=['core_assessments','counts_denominators_references','taxonomy_distinct_from_conformity','description_distinct_from_usefulness',
              'workflow_and_sensitivities','revisions_distinguishable','research_questions_answered']
    rows=[]
    for key in criteria:
        assessment=assessments.get(key,{})
        approved=assessment.get('status') in {'supported','infeasible_with_consequences'} and bool(assessment.get('notes','').strip()) and bool(assessment.get('evidence','').strip())
        supported=bool(evidence.get(key,False))
        rows.append(dict(CRITERION=key,SUPPORTED=supported,REVIEWED_AND_SUPPORTED=bool(supported and approved and final_review),
            RESTRICTION=assessment.get('notes','Not yet evaluated/reviewed')))
    return pd.DataFrame(rows)


def schema_phase6(frame):
    # Explicit field types, including logical exact-decimal text and typed all-null fields.
    fields=[];normalized=frame.copy()
    integer_names={'REALIZATION','TP','FP','FN','DISTANCE','SIGNED_DISTANCE','TOLERANCE','ORDERCOUNT','ACTIVE_MONTHS','REFERENCE_ORDERS','COMPARISON_ORDERS',
        'BOUNDARIES','COUNT_ASSESSABLE_BOUNDARIES','MONEY_ASSESSABLE_BOUNDARIES','UNION_ASSESSABLE_BOUNDARIES','REPETITIONS','ITEM_COUNT','CLAIM_COUNT'}
    for name in frame.columns:
        col=frame[name];values=list(col.dropna())
        if pd.api.types.is_datetime64_any_dtype(col.dtype):kind=pa.timestamp('ns')
        elif values and all(isinstance(v,Decimal) for v in values):
            normalized[name]=col.map(lambda v:None if pd.isna(v) else str(v))
            fields.append(pa.field(name,pa.string(),metadata={b'logical_type':b'decimal-text',b'encoding':b'python-decimal-string'}));continue
        elif pd.api.types.is_bool_dtype(col.dtype) or (values and all(isinstance(v,(bool,np.bool_)) for v in values)):kind=pa.bool_()
        elif name in integer_names or pd.api.types.is_integer_dtype(col.dtype):kind=pa.int64();normalized[name]=pd.array(col,dtype='Int64')
        elif pd.api.types.is_float_dtype(col.dtype):kind=pa.float64()
        else:
            kind=pa.string()
            # Nested scenario metadata is JSON text; test containers before scalar missingness.
            normalized[name]=col.map(lambda v:json.dumps(json_value(v),ensure_ascii=False,sort_keys=True,allow_nan=False)
                if isinstance(v,(dict,list,tuple)) else None if pd.isna(v) else str(v))
        fields.append(pa.field(name,kind))
    return normalized,pa.schema(fields)


def write_table(frame,stem):
    stem=Path(stem);stem.parent.mkdir(parents=True,exist_ok=True);normalized,schema=schema_phase6(frame)
    table=pa.Table.from_pandas(normalized,schema=schema,preserve_index=False).replace_schema_metadata(None)
    # QUOTE_NOTNULL distinguishes a quoted empty label-set string from an unquoted missing field.
    with stem.with_suffix('.csv').open('w',encoding='utf-8',newline='') as stream:
        writer=csv.writer(stream,delimiter=';',quoting=csv.QUOTE_NOTNULL,lineterminator='\n')
        writer.writerow(normalized.columns)
        for row in normalized.itertuples(index=False,name=None):
            writer.writerow([None if pd.isna(v) else v.strftime('%Y-%m-%d') if isinstance(v,pd.Timestamp) else v for v in row])
    loaded=pacsv.read_csv(stem.with_suffix('.csv'),parse_options=pacsv.ParseOptions(delimiter=';'),convert_options=pacsv.ConvertOptions(column_types={f.name:f.type for f in schema},null_values=[''],strings_can_be_null=True,quoted_strings_can_be_null=False))
    if not table.equals(loaded,check_metadata=False):raise ValueError('CSV value/null/schema roundtrip failed: '+stem.name)
    loaded=loaded.cast(schema);pq.write_table(loaded,stem.with_suffix('.parquet'),compression='zstd')
    if not table.equals(pq.read_table(stem.with_suffix('.parquet')),check_metadata=True):raise ValueError('Parquet roundtrip failed')
    stem.with_suffix('.schema.json').write_text(json.dumps([dict(field=f.name,arrow_type=str(f.type),nullable=f.nullable,metadata={k.decode():v.decode() for k,v in (f.metadata or {}).items()}) for f in schema],indent=2)+'\n')


def read_phase6(stem):
    stem=Path(stem);t=pq.read_table(stem.with_suffix('.parquet'));expected=json.loads(stem.with_suffix('.schema.json').read_text())
    actual=[dict(field=f.name,arrow_type=str(f.type),nullable=f.nullable,metadata={k.decode():v.decode() for k,v in (f.metadata or {}).items()}) for f in t.schema]
    if actual!=expected:raise ValueError('Phase 6 schema sidecar changed')
    check=pacsv.read_csv(stem.with_suffix('.csv'),parse_options=pacsv.ParseOptions(delimiter=';'),convert_options=pacsv.ConvertOptions(column_types={f.name:f.type for f in t.schema},null_values=[''],strings_can_be_null=True,quoted_strings_can_be_null=False))
    if not t.equals(check,check_metadata=False):raise ValueError('CSV/Parquet mismatch')
    result=t.to_pandas()
    for field in t.schema:
        if (field.metadata or {}).get(b'logical_type')==b'decimal-text':result[field.name]=result[field.name].map(lambda v:None if pd.isna(v) else Decimal(v))
    return result


def publication_complete(stage,tables,payloads):
    """Only a released final publication with all seven exact criteria is complete."""
    criteria={'core_assessments','counts_denominators_references','taxonomy_distinct_from_conformity',
              'description_distinct_from_usefulness','workflow_and_sensitivities','revisions_distinguishable','research_questions_answered'}
    completion=tables.get('completion',pd.DataFrame())
    release=(payloads or {}).get('final_assessment_binding',{})
    if stage!='final' or release.get('confirmed') is not True or not isinstance(release.get('binding'),str) or len(release['binding'])!=64:return False
    if not {'CRITERION','SUPPORTED','REVIEWED_AND_SUPPORTED'}.issubset(completion.columns):return False
    if len(completion)!=len(criteria) or set(completion.CRITERION)!=criteria:return False
    return bool(completion[['SUPPORTED','REVIEWED_AND_SUPPORTED']].notna().all().all() and completion[['SUPPORTED','REVIEWED_AND_SUPPORTED']].eq(True).all().all())

def publish_stage(context,tables,payloads,stage,protocol):
    # Immutable execution provenance is distinct from user-managed archive snapshots.
    base=context['out']/'phase6';base.mkdir(parents=True,exist_ok=True)
    stage_dir=Path(tempfile.mkdtemp(prefix='.staging-',dir=base));current=base/'current';backup=base/'.previous-current'
    run_id=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'-'+canonical_digest([stage,context['record']['method_hash']])[:8]
    run=base/'runs'/run_id
    try:
        for name,frame in tables.items():
            if not name.replace('_','').isalnum():raise ValueError('Invalid table name')
            if not len(frame.columns):raise ValueError('Empty table must retain columns')
            write_table(frame,stage_dir/'tables'/name)
        for name,value in payloads.items():
            rel=Path(name)
            if rel.is_absolute() or '..' in rel.parts:raise ValueError('Invalid publication payload')
            p=stage_dir/rel;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(value if isinstance(value,str) else json.dumps(json_value(value),indent=2)+'\n')
        figure_names=make_figures(tables,stage_dir/'figures',stage)
        if figure_names and (stage_dir/'phase6_report.md').exists():
            with (stage_dir/'phase6_report.md').open('a') as report:
                report.write('\n## Figures\n\n'+'\n'.join(f'![{name}](outputs/exports/phase6/current/figures/{name})' for name in figure_names)+'\n')
        (stage_dir/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n')
        source=context['root']/'src/notebooks/006_E_phase_notebook.ipynb'
        record=dict(run_id=run_id,stage=stage,implementation_hash=implementation_hash(context['root']),protocol_hash=canonical_digest(protocol),method_hash=context['record']['method_hash'],
            assessment_binding=context['record']['assessment_binding'],executed_at_utc=datetime.now(timezone.utc).isoformat(),
            source_authored_hash=canonical_digest([dict(cell_type=c['cell_type'],source=''.join(c['source'])) for c in json.loads(source.read_text())['cells']]) if source.exists() and source.stat().st_size else None,
            phase_complete=publication_complete(stage,tables,payloads),execution_scope='user-managed analytical stage; technical tests use invented temporary roots')
        (stage_dir/'run_record.json').write_text(json.dumps(record,indent=2)+'\n')
        if stage=='final':
            handoff=dict(version='phase6-final-handoff-v1',run_id=run_id,phase_complete=record['phase_complete'],
                implementation_hash=record['implementation_hash'],evidence_implementation_hash=evidence_implementation_hash(context['root']),
                method_hash=record['method_hash'],protocol_hash=record['protocol_hash'],
                final_assessment_binding=payloads.get('final_assessment_binding',{}),
                artifacts=dict(protocol='protocol.json',controlled_results='tables/controlled_summary.parquet',
                    real_case_assessment=['tables/taxonomy_review.parquet','tables/classification_types.parquet','tables/description_summary.parquet'],
                    workflow_and_sensitivity=['tables/workflow_reviews.parquet','tables/sensitivity_correspondence.parquet','tables/sensitivity_membership.parquet'],
                    research_questions='research_question_assessment',assessments='final_assessments',completion='tables/completion.parquet',
                    report='phase6_report.md',integrity='artifacts/artifact_manifest.parquet'),
                retention='Keep this publication, the referenced benchmark and preceding evidence runs, original sealed review bundles and documented correction/source-compatibility records. See outputs/exports/phase6/README.md. No archive/snapshot is generated.',
                scope='Example-data evaluation; confirmed limited/inconclusive findings do not establish positive taxonomy validity or user usefulness.')
            (stage_dir/'phase6_handoff.json').write_text(json.dumps(handoff,indent=2)+'\n')
        entries=[]
        for p in sorted(stage_dir.rglob('*')):
            if p.is_file():entries.append(dict(FILE=p.relative_to(stage_dir).as_posix(),BYTES=p.stat().st_size,SHA256=file_hash(p)))
        write_table(pd.DataFrame(entries,columns=['FILE','BYTES','SHA256']),stage_dir/'artifacts/artifact_manifest')
        run.parent.mkdir(exist_ok=True);stage_dir.rename(run)
        temp=base/('.current-'+run_id);shutil.copytree(run,temp)
        if backup.exists():raise ValueError('Unresolved prior publication backup; inspect before replacing')
        if current.exists():current.rename(backup)
        try:temp.rename(current)
        except Exception:
            if backup.exists():backup.rename(current)
            raise
        if backup.exists():shutil.rmtree(backup)
        return run
    except Exception:
        if stage_dir.exists():shutil.rmtree(stage_dir)
        raise

def evidence_implementation_hash(root):
    """Reuse unchanged evidence only across the explicitly pinned scalar and publication repairs.

    Publications/final sign-off still bind implementation_hash(root), the actual source.
    This separate identity retains original blind reviews and the untouched benchmark.
    """
    root=Path(root);record_path=root/'docs/project/phase6-source-compatibility.json'
    if not record_path.is_file():return implementation_hash(root)
    record=json.loads(record_path.read_text())
    if canonical_digest(record)!='34aa93bb7d54db9181702f017f7ae94ce6549af6cbbd2ada571774d410e7d162':raise ValueError('Scoring repair record changed; evidence reuse rejected')
    transient={'MODE','REVIEWER','HISTORY_RECEIPT_APPROVAL','REFERENCE_RECEIPT_APPROVAL','ITEMS_RECEIPT_APPROVAL','DESCRIPTION_RECEIPT_APPROVAL',
               'ADJUDICATION_CHANGES','RUN_FINAL_BENCHMARK','RUN_PILOT_BENCHMARK','BENCHMARK_ROLE','DIAGNOSTIC_CUSTOMERS','FINAL_RESEARCHER_CONFIRMED','FINAL_ASSESSMENTS','FINAL_ASSESSMENT_BINDING'}
    material=[];seen=set();guards=0;added=set();markdown_seen=set()
    for index,cell in enumerate(json.loads((root/'src/notebooks/006_E_phase_notebook.ipynb').read_text())['cells']):
        source=''.join(cell['source'])
        if cell['cell_type']=='markdown' and str(index) in record.get('markdown_replacements',{}):
            replacement=record['markdown_replacements'][str(index)]
            if canonical_digest(source)!=replacement['allowed_source_hash']:raise ValueError('Unapproved publication Markdown; evidence reuse rejected')
            markdown_seen.add(str(index));source=replacement['previous_source']
        if cell['cell_type']=='code':
            tree=ast.parse(source);body=[]
            for node in tree.body:
                if isinstance(node,ast.FunctionDef) and node.name=='evidence_implementation_hash':
                    guards+=1;guard=ast.parse(ast.unparse(node)).body[0]
                    for token in ast.walk(guard):
                        if isinstance(token,ast.Constant) and token.value==canonical_digest(record):token.value='RECORD_DIGEST'
                    if canonical_digest(ast.dump(guard,include_attributes=False))!=record['guard_template_ast_hash']:
                        raise ValueError('Scoring repair guard changed; evidence reuse rejected')
                    continue
                if isinstance(node,ast.FunctionDef) and node.name in record.get('added_function_ast_hashes',{}):
                    if node.name in added or canonical_digest(ast.dump(node,include_attributes=False))!=record['added_function_ast_hashes'][node.name]:raise ValueError('Unapproved publication helper; evidence reuse rejected')
                    added.add(node.name);continue
                if isinstance(node,ast.FunctionDef) and node.name in record['old_functions']:
                    if node.name in seen or canonical_digest(ast.dump(node,include_attributes=False))!=record['allowed_repaired_function_ast_hashes'][node.name]:
                        raise ValueError('Source exceeds the pinned scoring correction; evidence reuse rejected')
                    seen.add(node.name);node=ast.parse(record['old_functions'][node.name]).body[0]
                if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in transient:continue
                body.append(node)
            tree.body=body;source=ast.dump(tree,include_attributes=False)
        material.append(dict(cell_type=cell['cell_type'],source=source))
    baseline=canonical_digest(material)
    if seen!=set(record['old_functions']) or added!=set(record.get('added_function_ast_hashes',{})) or markdown_seen!=set(record.get('markdown_replacements',{})) or guards!=1 or baseline!=record['previous_implementation_hash']:
        raise ValueError('Source outside the scoring repair changed; evidence reuse rejected')
    return baseline


# In[4]:


def joined_history(profiles,quality,start,end):
    keys=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
    if profiles[keys].isna().any().any() or quality[keys].isna().any().any() or profiles.duplicated(keys).any() or quality.duplicated(keys).any():raise ValueError('Invalid monthly keys')
    if set(map(tuple,profiles[keys].values))!=set(map(tuple,quality[keys].values)):raise ValueError('Profile/quality grid mismatch')
    additions=[c for c in quality if c not in profiles or c in keys]
    result=profiles.merge(quality[additions],on=keys,validate='one_to_one')
    expected=set(pd.date_range(start,end,freq='MS',inclusive='left'))
    for _,g in result.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY']):
        if set(pd.to_datetime(g.PERIODSTART))!=expected or len(g)!=len(expected):raise ValueError('Complete monthly grid required')
    for r in result.itertuples():
        if not isinstance(r.CUSTOMER_ID,str) or not r.CUSTOMER_ID:raise ValueError('String customer required')
        if pd.isna(r.COUNT_ASSESSABLE) or pd.isna(r.MONEY_ASSESSABLE):raise ValueError('Explicit assessability required')
        count=r.ORDERCOUNT;total=r.TOTALORDERNETVALUE;avg=r.AVGORDERNETVALUE
        if bool(r.COUNT_ASSESSABLE)!=bool(pd.notna(count)) or bool(r.MONEY_ASSESSABLE)!=bool(pd.notna(total)):raise ValueError('Measure availability/quality mismatch')
        if r.COVERAGE!='covered' and (pd.notna(count) or pd.notna(total)):raise ValueError('Unknown coverage is not zero')
        if r.UNRESOLVED_ORDERCOUNT and (pd.notna(count) or pd.notna(total)):raise ValueError('Unresolved eligibility is not zero')
        if pd.notna(count) and (count<0 or int(count)!=count):raise ValueError('Integral nonnegative count required')
        if pd.notna(total) and (not isinstance(total,Decimal) or not total.is_finite()):raise ValueError('Finite Decimal required')
        if pd.notna(count) and count==0 and pd.notna(total) and total!=0:raise ValueError('Zero count contradicts total')
        expected_avg=divide_exact(total,count) if pd.notna(total) and pd.notna(count) and count else None
        if (expected_avg is None and pd.notna(avg)) or (expected_avg is not None and (pd.isna(avg) or avg!=expected_avg)):raise ValueError('Average differs from total/count')
    return result.sort_values(keys).reset_index(drop=True)


def evaluate_histories(history,context,generate_text=True):
    p3=context['p3'];p5=context['p5'];spec=context['specification']
    evidence=p3['detect_changes'](history,spec['configuration'])
    if evidence['events'].empty:
        assignments=pd.DataFrame(columns=['EVENT_ID','LOGICAL_LABELS','DIRECT_LABELS','IMPLIED_LABELS','DISPLAY_LABELS','ASSIGNMENT_STATUS','CONFLICT'])
        outcomes=pd.DataFrame(columns=['EVENT_ID','TYPE_ID','OUTCOME']);conditions=pd.DataFrame(columns=['EVENT_ID','TYPE_ID','TRACE_ID'])
        descriptions={n:pd.DataFrame(columns=['EVENT_ID','DESCRIPTION_ID','TEXT'] if n=='descriptions' else ['EVENT_ID','DESCRIPTION_ID']) for n in ['descriptions','description_records','description_components','description_evidence']}
        return evidence|dict(assignments=assignments,type_outcomes=outcomes,rule_conditions=conditions)|descriptions
    evidence['cases']=pd.DataFrame(columns=['CASE_ID','EVENT_ID','CUSTOMER_ID'])
    result=p5['classify_events'](evidence,context['book'],spec,context['p4'])
    versions=dict(evidence_partition=context.get('evidence_partition','evaluation'),method_version=context['method']['version'],codebook_version=context['method']['codebook_version'],codebook_hash=context['method']['codebook_hash'])
    desc=p5['describe_events'](result,evidence,versions,context['method']['description_policy']) if generate_text else {}
    return evidence|result|desc


def reference_evidence(history,references,specification,helpers):
    # Windows come exclusively from sealed researcher references. No detect_changes/consolidate call.
    comps=[];events=[];links=[];rows=[];excluded=[]
    for ref in references.to_dict('records'):
        boundary=pd.Timestamp(ref.get('BOUNDARY',ref['START']));h=history.loc[history.CUSTOMER_ID.eq(ref['CUSTOMER_ID'])&history.TRANSACTIONCURRENCY.eq(ref['TRANSACTIONCURRENCY'])]
        if boundary-pd.DateOffset(months=6)<h.PERIODSTART.min() or boundary+pd.DateOffset(months=6)>h.PERIODSTART.max()+pd.DateOffset(months=1):
            excluded.append(dict(EVENT_ID=ref['REFERENCE_ID'],REASON='reference_window_outside_observation'));continue
        measured=helpers['compare_history'](h,specification['configuration']);pair=measured.loc[measured.BOUNDARY.eq(boundary)].copy()
        if len(pair)!=2:raise ValueError('Reference boundary unavailable')
        # Distinct operational identifiers preserve independent event provenance.
        prefix=ref['REFERENCE_ID'];pair['DETECTION_ID']=pair.DETECTION_ID.map(lambda v:prefix+'-'+str(v))
        anchor=pair.loc[pair.METRIC.eq('ORDERCOUNT')].iloc[0]
        ev=dict(EVENT_ID=prefix,CONFIG_ID=specification['config_id'],CUSTOMER_ID=ref['CUSTOMER_ID'],TRANSACTIONCURRENCY=ref['TRANSACTIONCURRENCY'],
            ANCHOR_DETECTION_ID=anchor.DETECTION_ID,REFERENCE_START=anchor.REFERENCE_START,BOUNDARY=boundary,COMPARISON_END=anchor.COMPARISON_END,
            FIRST_BOUNDARY=boundary,LAST_BOUNDARY=boundary,METRICS=';'.join(pair.loc[pair.STATUS.eq('detected'),'METRIC']),DIRECTIONS='',RAW_DETECTIONS=int(pair.STATUS.eq('detected').sum()),
            REVIEW_STATUS='independent_reference',CONSOLIDATION_LIMITATION='Researcher supplied reference window; operational gates are not manual reference labels')
        members=pd.DataFrame([dict(EVENT_ID=prefix,DETECTION_ID=r.DETECTION_ID) for r in pair.loc[pair.STATUS.eq('detected')].itertuples()],columns=['EVENT_ID','DETECTION_ID'])
        features=helpers['feature_evidence'](pd.DataFrame([ev]),pair,h,specification['configuration'],members)
        comps.append(pair);events.append(ev);links.extend(members.to_dict('records'));rows.append(features)
    empty_events=pd.DataFrame(columns=['EVENT_ID','CONFIG_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','ANCHOR_DETECTION_ID','REFERENCE_START','BOUNDARY','COMPARISON_END','FIRST_BOUNDARY','LAST_BOUNDARY','METRICS','DIRECTIONS','RAW_DETECTIONS','REVIEW_STATUS','CONSOLIDATION_LIMITATION'])
    empty_comparisons=pd.DataFrame(columns=helpers['comparison_columns']())
    empty_links=pd.DataFrame(columns=['EVENT_ID','DETECTION_ID'])
    empty=dict(events=empty_events,comparisons=empty_comparisons,feature_evidence=helpers['feature_evidence'](empty_events,empty_comparisons,history,specification['configuration'],empty_links))
    evidence=dict(events=pd.DataFrame(events,columns=empty['events'].columns),comparisons=pd.concat(comps,ignore_index=True) if comps else empty['comparisons'],
        event_links=pd.DataFrame(links,columns=['EVENT_ID','DETECTION_ID']),feature_evidence=pd.concat(rows,ignore_index=True) if rows else empty['feature_evidence'],
        cases=pd.DataFrame(columns=['CASE_ID','EVENT_ID','CUSTOMER_ID']))
    return evidence,pd.DataFrame(excluded,columns=['EVENT_ID','REASON'])


def exclude_b(orders,eligibility,start,end,coverage,universe,helpers):
    alternative=eligibility.copy();mask=alternative.IS_B.eq(True)&alternative.ELIGIBILITY.eq('eligible')
    excluded_ids=set(alternative.loc[mask,'SALESORDER']);alternative.loc[mask,'ELIGIBILITY']='excluded'
    # Preserve unresolved B orders: excluding unknown eligibility would manufacture complete months.
    p,q=helpers['build_phase2_profiles'](orders,alternative,start,end,coverage)
    keys=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
    if set(map(tuple,p[keys].values))!=set(map(tuple,universe[keys].values)):raise ValueError('B sensitivity changed original history universe')
    affected=orders.loc[orders.SALESORDER.isin(excluded_ids)].copy();affected['PERIODSTART']=affected.SALESORDERDATE.dt.to_period('M').dt.to_timestamp()
    return dict(profiles=p,quality=q,eligibility=alternative,excluded_orders=affected,
        summary=pd.DataFrame([dict(EXCLUDED_B_ORDERS=len(affected),CUSTOMERS=affected.SOLDTOPARTY.nunique(),HISTORIES=len(affected[['SOLDTOPARTY','TRANSACTIONCURRENCY']].drop_duplicates()),MONTHS=len(affected[['SOLDTOPARTY','TRANSACTIONCURRENCY','PERIODSTART']].drop_duplicates()))]))


def phase2_definitions(root):
    path=safe_path(root,'src/notebooks/002_U_phase_notebook.ipynb');helpers={}
    for cell in json.loads(path.read_text())['cells']:
        if 'phase2-library' in cell.get('metadata',{}).get('tags',[]):
            nodes=[n for n in ast.parse(''.join(cell['source'])).body if isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef))]
            exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),helpers)
    wanted={'PROFILE_COLUMNS','QUALITY_COLUMNS'}
    for c in json.loads(path.read_text())['cells']:
        if c['cell_type']=='code':
            for node in ast.parse(''.join(c['source'])).body:
                if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in wanted:
                    helpers[node.targets[0].id]=ast.literal_eval(node.value)
    if not wanted.issubset(helpers):raise ValueError('Phase 2 schema constants absent')
    return helpers


def compare_runs(primary,alternative):
    a=primary['events'].copy();b=alternative['events'].copy()
    refs=a.rename(columns={'EVENT_ID':'REFERENCE_ID','BOUNDARY':'START'});refs['END']=refs.START
    # Multiple primary anchors at the same month are grouped only for comparison diagnostics, never for reference scoring.
    if refs.duplicated(['CUSTOMER_ID','TRANSACTIONCURRENCY','START']).any():
        refs=refs.sort_values('REFERENCE_ID').drop_duplicates(['CUSTOMER_ID','TRANSACTIONCURRENCY','START'])
    correspondence=match_events(refs,b,2)
    rows=[]
    for r in correspondence.itertuples():
        old=primary['assignments'].loc[primary['assignments'].EVENT_ID.eq(r.REFERENCE_ID)]
        new=alternative['assignments'].loc[alternative['assignments'].EVENT_ID.eq(r.EVENT_ID)]
        oldtext=primary['descriptions'].loc[primary['descriptions'].EVENT_ID.eq(r.REFERENCE_ID)]
        newtext=alternative['descriptions'].loc[alternative['descriptions'].EVENT_ID.eq(r.EVENT_ID)]
        rows.append(dict(PRIMARY_EVENT=r.REFERENCE_ID,ALTERNATIVE_EVENT=r.EVENT_ID,STATUS=r.STATUS,DISTANCE=r.DISTANCE,
            PRIMARY_LABELS=old.iloc[0].LOGICAL_LABELS if len(old) else None,ALTERNATIVE_LABELS=new.iloc[0].LOGICAL_LABELS if len(new) else None,
            DESCRIPTION_CHANGED=canonical_digest(oldtext.to_dict('records'))!=canonical_digest(newtext.to_dict('records'))))
    overlap=[]
    for x in a.itertuples():
        for y in b.loc[b.CUSTOMER_ID.eq(x.CUSTOMER_ID)&b.TRANSACTIONCURRENCY.eq(x.TRANSACTIONCURRENCY)].itertuples():
            if abs(month_index(x.BOUNDARY)-month_index(y.BOUNDARY))<=5:
                old=set(primary['event_links'].loc[primary['event_links'].EVENT_ID.eq(x.EVENT_ID),'DETECTION_ID']);new=set(alternative['event_links'].loc[alternative['event_links'].EVENT_ID.eq(y.EVENT_ID),'DETECTION_ID'])
                overlap.append(dict(PRIMARY_EVENT=x.EVENT_ID,ALTERNATIVE_EVENT=y.EVENT_ID,SHARED_MEMBERS=len(old&new),PRIMARY_MEMBERS=len(old),ALTERNATIVE_MEMBERS=len(new)))
    return dict(correspondence=pd.DataFrame(rows,columns=['PRIMARY_EVENT','ALTERNATIVE_EVENT','STATUS','DISTANCE','PRIMARY_LABELS','ALTERNATIVE_LABELS','DESCRIPTION_CHANGED']),
                membership=pd.DataFrame(overlap,columns=['PRIMARY_EVENT','ALTERNATIVE_EVENT','SHARED_MEMBERS','PRIMARY_MEMBERS','ALTERNATIVE_MEMBERS']))


def run_benchmark(context,protocol,role):
    if role not in {'fixture','pilot','final'}:raise ValueError('Unknown benchmark role')
    collections={name:[] for name in ['profiles','references','comparisons','events','event_links','feature_evidence','matches']};scores=[];failures=[]
    repetitions=protocol['repetitions'] if role=='final' else 2
    for scenario in protocol['scenarios']:
        for realization in range(repetitions):
            history,refs=generate_history(scenario,realization,role,protocol,allow_reserved=True)
            collections['profiles'].append(history.assign(SCENARIO_ID=scenario['id'],REALIZATION=realization,EVIDENCE_ROLE=role))
            collections['references'].append(refs)
            try:
                # Nullable Int64 iteration yields numpy integers, unlike the frozen comparator's native scalar inputs.
                comparison_history=history.copy()
                comparison_history['ORDERCOUNT']=pd.Series([None if pd.isna(v) else int(v) for v in history.ORDERCOUNT],index=history.index,dtype=object)
                evidence=context['p3']['detect_changes'](comparison_history,context['specification']['configuration'])
                detections=evidence['events'].assign(SCENARIO_ID=scenario['id'],REALIZATION=realization)
                for name in ['comparisons','events','event_links','feature_evidence']:
                    collections[name].append(evidence[name].assign(SCENARIO_ID=scenario['id'],REALIZATION=realization))
                cmp=evidence['comparisons'];assess=cmp.assign(ASSESSABLE=cmp.STATUS.ne('unassessable'))
                counts={m:int(g.ASSESSABLE.sum()) for m,g in assess.groupby('METRIC')}
                union=int(assess.groupby('BOUNDARY').ASSESSABLE.any().sum())
                for tolerance in [protocol['matching']['primary'],*protocol['matching']['sensitivities']]:
                    match=match_events(refs,detections,tolerance);collections['matches'].append(match)
                    score=detection_scores(match);score.update(SCENARIO_ID=scenario['id'],GROUP=scenario['group'],REALIZATION=realization,TOLERANCE=tolerance,
                        REFERENCE_EVENTS=len(refs),DETECTIONS=len(detections),OBSERVED_YEARS=2.,BOUNDARIES=13,COUNT_ASSESSABLE_BOUNDARIES=counts.get('ORDERCOUNT',0),
                        MONEY_ASSESSABLE_BOUNDARIES=counts.get('TOTALORDERNETVALUE',0),UNION_ASSESSABLE_BOUNDARIES=union,
                        FALSE_ALARMS=len(detections) if refs.empty else None,ASSESSABLE_BOUNDARY_YEARS=union/12,PROCESSING_OK=True)
                    scores.append(score)
            except Exception as exc:
                failures.append(dict(SCENARIO_ID=scenario['id'],REALIZATION=realization,REFERENCE_EVENTS=len(refs),ERROR_TYPE=type(exc).__name__,ERROR=str(exc)))
    tables={name:pd.concat(frames,ignore_index=True) if frames else pd.DataFrame(columns=['STATUS']) for name,frames in collections.items()}
    tables['scores']=pd.DataFrame(scores,columns=['TP','FP','FN','PRECISION','RECALL','F1','PRECISION_DENOMINATOR','RECALL_DENOMINATOR','F1_DENOMINATOR','UNDEFINED_REASON','SCENARIO_ID','GROUP','REALIZATION','TOLERANCE','REFERENCE_EVENTS','DETECTIONS','OBSERVED_YEARS','BOUNDARIES','COUNT_ASSESSABLE_BOUNDARIES','MONEY_ASSESSABLE_BOUNDARIES','UNION_ASSESSABLE_BOUNDARIES','FALSE_ALARMS','ASSESSABLE_BOUNDARY_YEARS','PROCESSING_OK']);tables['failures']=pd.DataFrame(failures,columns=['SCENARIO_ID','REALIZATION','REFERENCE_EVENTS','ERROR_TYPE','ERROR'])
    summaries=[]
    for scenario in protocol['scenarios']:
        for tol in [protocol['matching']['primary'],*protocol['matching']['sensitivities']]:
            g=tables['scores'].loc[tables['scores'].SCENARIO_ID.eq(scenario['id'])&tables['scores'].TOLERANCE.eq(tol)] if len(scores) else pd.DataFrame()
            f=tables['failures'].loc[tables['failures'].SCENARIO_ID.eq(scenario['id'])];tp=int(g.TP.sum()) if len(g) else 0;fp=int(g.FP.sum()) if len(g) else 0;fn=int(g.FN.sum()) if len(g) else 0
            failedrefs=int(f.REFERENCE_EVENTS.sum());recalls=g.RECALL.dropna() if len(g) else pd.Series(dtype=float)
            summaries.append(dict(SCENARIO_ID=scenario['id'],GROUP=scenario['group'],TOLERANCE=tol,ATTEMPTED=repetitions,PROCESSED=len(g),FAILED=len(f),TP=tp,FP=fp,FN=fn,
                PRECISION=ratio(tp,tp+fp),RECALL=ratio(tp,tp+fn),F1=ratio(2*tp,2*tp+fp+fn),FAILED_REFERENCES=failedrefs,ATTEMPTED_REFERENCE_COVERAGE=ratio(tp,tp+fn+failedrefs),
                RECALL_MEAN=recalls.mean() if len(recalls) else None,RECALL_MCSE=recalls.std(ddof=1)/math.sqrt(len(recalls)) if len(recalls)>1 else None,
                FALSE_ALARMS=int(g.FALSE_ALARMS.sum()) if len(g) and g.FALSE_ALARMS.notna().any() else None,
                FALSE_ALARMS_PER_OBSERVED_YEAR=ratio(g.FALSE_ALARMS.sum(),g.OBSERVED_YEARS.sum()) if len(g) and g.FALSE_ALARMS.notna().any() else None,
                FALSE_ALARMS_PER_ASSESSABLE_BOUNDARY_YEAR=ratio(g.FALSE_ALARMS.sum(),g.ASSESSABLE_BOUNDARY_YEARS.sum()) if len(g) and g.FALSE_ALARMS.notna().any() else None))
    tables['summary']=pd.DataFrame(summaries)
    return tables


# In[5]:


def evaluation_helpers(context,role,authorization):
    """User-approved 2026-12-14 access adapter. Numerical/detection AST stays unchanged."""
    if role not in {'fixture','pilot','final','evaluation'} or not authorization:raise ValueError('Evaluation access authorization missing')
    source=context['root']/'src/notebooks/003_U_phase_notebook.ipynb'
    helpers=definitions(source,'phase3-library');found=None
    for c in json.loads(source.read_text())['cells']:
        if 'phase3-library' in c.get('metadata',{}).get('tags',[]):
            for node in ast.parse(''.join(c['source'])).body:
                if isinstance(node,ast.FunctionDef) and node.name=='compare_history':found=node
    if found is None:raise ValueError('Frozen comparator missing')
    original=copy.deepcopy(found);guard=found.body[1]
    expected=ast.parse("if not group.ROLE.eq('development').all():\n    raise ValueError('Detection accepts development histories only')").body[0]
    if ast.dump(guard,include_attributes=False)!=ast.dump(expected,include_attributes=False):raise ValueError('Unexpected role guard; refuse to adapt')
    replacement=ast.parse("if 'EVIDENCE_ROLE' not in group or not group.EVIDENCE_ROLE.eq(PHASE6_ALLOWED_ROLE).all():\n    raise ValueError('Unauthorized Phase 6 evidence role')").body[0]
    found.body[1]=replacement
    a=copy.deepcopy(original);b=copy.deepcopy(found);a.body.pop(1);b.body.pop(1)
    if ast.dump(a,include_attributes=False)!=ast.dump(b,include_attributes=False):raise ValueError('Adapter changed scientific calculation')
    helpers['PHASE6_ALLOWED_ROLE']=role
    exec(compile(ast.fix_missing_locations(ast.Module(body=[found],type_ignores=[])),'phase6-access-adapter','exec'),helpers)
    adapter=dict(approval='Researcher explicitly approved separate Phase 6 access adapter in chat, 2026-12-14',role=role,
        authorization=authorization,source_guard=ast.dump(guard,include_attributes=False),replacement_guard=ast.dump(replacement,include_attributes=False),
        scientific_body_hash=canonical_digest(ast.dump(a,include_attributes=False)))
    return helpers,adapter


def records(frame):return json_value(frame.to_dict('records'))


def write_forms(directory,forms):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True);target=directory/'forms.json'
    if not target.exists():target.write_text(json.dumps(json_value(forms),indent=2,ensure_ascii=False)+'\n')
    return target


def stage_state(context,protocol,profiles,quality):
    selection,inventory=select_histories(profiles,quality,context['manifest'],protocol['seeds']['sampling'])
    ids=set(selection.CUSTOMER_ID);p=profiles.loc[profiles.CUSTOMER_ID.isin(ids)].sort_values(['CUSTOMER_ID','TRANSACTIONCURRENCY','PERIODSTART'])
    q=quality.loc[quality.CUSTOMER_ID.isin(ids)].sort_values(['CUSTOMER_ID','TRANSACTIONCURRENCY','PERIODSTART'])
    binding=canonical_digest(dict(implementation=evidence_implementation_hash(context['root']),protocol=canonical_digest(protocol),method=context['record']['method_hash'],selection=records(selection),profiles=records(p),quality=records(q)))
    base=context['data']/'processed/phase6_evaluation/reviews'/binding
    return dict(selection=selection,inventory=inventory,profiles=p,quality=q,binding=binding,base=base)


def validate_history_review(forms,state):
    if not isinstance(forms.get('histories'),list) or not isinstance(forms.get('events'),list):raise ValueError('History and event arrays required')
    selection=state['selection'];selected=set(selection.CUSTOMER_ID)
    if len(forms['histories'])!=len(selected) or {r['CUSTOMER_ID'] for r in forms['histories']}!=selected:raise ValueError('Every selected customer needs a review')
    if any(r.get('STATUS') not in {'reviewed','uncertain'} or not r.get('NOTES','').strip() for r in forms['histories']):raise ValueError('Pending history judgments')
    ids=[]
    for r in forms['events']:
        ids.append(r['REFERENCE_ID'])
        if r['CUSTOMER_ID'] not in selected or not r.get('NOTES','').strip():raise ValueError('Invalid reference membership/notes')
        if r['TRANSACTIONCURRENCY'] not in set(state['profiles'].loc[state['profiles'].CUSTOMER_ID.eq(r['CUSTOMER_ID']),'TRANSACTIONCURRENCY']):raise ValueError('Foreign reference currency')
        for k in ['START','END','BOUNDARY']:month_index(r[k])
        if month_index(r['START'])>month_index(r['END']):raise ValueError('Inverted reference interval')
    if len(set(ids))!=len(ids):raise ValueError('Duplicate reference event')
    for key,group in itertools.groupby(sorted(forms['events'],key=lambda r:(r['CUSTOMER_ID'],r['TRANSACTIONCURRENCY'],r['START'])),key=lambda r:(r['CUSTOMER_ID'],r['TRANSACTIONCURRENCY'])):
        intervals=[(month_index(r['START']),month_index(r['END'])) for r in group]
        if any(intervals[i][1]>=intervals[i+1][0] for i in range(len(intervals)-1)):raise ValueError('Combine simultaneous dimensions into one reference event; distinct intervals must be disjoint before sealing')
    return True


def item_templates(event_ids,prefix='initial'):
    rows=[]
    groups={'text':['context_currency','actual_windows','before_after_change','logical_types','rationale','other_dimension_status','consequential_limits'],
            'evidence':['three_measure_evidence','actual_windows','rationale','consequential_limits']}
    for event in event_ids:
        for layer,names in groups.items():
            for name in names:rows.append(dict(ITEM_ID=f'{prefix}:{event}:{layer}:{name}',EVENT_ID=event,LAYER=layer,GROUP=name,
                REQUIRED=True,EXPECTED='',SOURCE_REF='',APPLICABILITY='required'))
    return rows


def validate_required_items(items,event_ids):
    if {r['EVENT_ID'] for r in items}!=set(event_ids) or len({r['ITEM_ID'] for r in items})!=len(items):raise ValueError('Required-item coverage/identity missing')
    mandatory={'text':{'context_currency','actual_windows','before_after_change','logical_types','rationale','other_dimension_status','consequential_limits'},
               'evidence':{'three_measure_evidence','actual_windows','rationale','consequential_limits'}}
    for event in event_ids:
        for layer,groups in mandatory.items():
            subset=[r for r in items if r['EVENT_ID']==event and r['LAYER']==layer]
            if not groups.issubset({r['GROUP'] for r in subset}):raise ValueError('Required content group missing')
    for r in items:
        if r.get('LAYER') not in mandatory or type(r.get('REQUIRED')) is not bool or not r.get('EXPECTED','').strip() or not r.get('SOURCE_REF','').strip():raise ValueError('Independent required item lacks evidence/content')
        if not r['REQUIRED'] and r.get('APPLICABILITY') not in {'not_applicable','optional'}:raise ValueError('Excluded item needs applicability explanation')


def resolve_evidence(reference,tables):
    try:
        ref=json.loads(reference);frame=tables[ref['table']];key=ref['key']
        for col,value in key.items():frame=frame.loc[frame[col].astype(str).eq(str(value))]
        if not len(frame):raise ValueError('Evidence row not found')
        if ref.get('field') and ref['field'] not in frame:raise ValueError('Evidence field missing')
        return frame
    except (KeyError,TypeError,json.JSONDecodeError) as exc:raise ValueError('Invalid evidence reference; use table/key/optional field JSON') from exc


def validate_description_review(forms,descriptions,required_items,tables):
    expected=set(descriptions.DESCRIPTION_ID)
    inventory=forms.get('description_inventory',[])
    if len(inventory)!=len(expected) or {r['DESCRIPTION_ID'] for r in inventory}!=expected:raise ValueError('Description inventory review incomplete')
    for row in inventory:
        if row.get('STATUS')!='reviewed' or row.get('CLAIMS_COMPLETE') is not True or not row.get('NOTES','').strip():raise ValueError('Claim inventory requires actual coverage attestation')
    claims=forms.get('claims',[]);by_id=descriptions.set_index('DESCRIPTION_ID');seen=set()
    for r in claims:
        if r['CLAIM_ID'] in seen or r['DESCRIPTION_ID'] not in expected:raise ValueError('Duplicate/foreign claim')
        seen.add(r['CLAIM_ID']);text=by_id.loc[r['DESCRIPTION_ID'],'TEXT'];a,b=r.get('START_CHAR'),r.get('END_CHAR')
        if type(a) is not int or type(b) is not int or not (0<=a<b<=len(text)) or text[a:b]!=r.get('CLAIM'):raise ValueError('Claim span does not match actual text')
        if r.get('STATUS') not in {'correct','false','unsupported','misleading','unassessable'} or not r.get('NOTES','').strip():raise ValueError('Substantive factual assessment required')
        if r.get('SOURCE_REF'):resolve_evidence(r['SOURCE_REF'],tables)
        elif r['STATUS']=='correct':raise ValueError('Correct claim needs source support')
        validate_numeric_review(r,tables)
    for desc in expected:
        text=by_id.loc[desc,'TEXT']
        if isinstance(text,str) and text.strip() and not any(r['DESCRIPTION_ID']==desc for r in claims):raise ValueError('Nonempty description needs assessed atomic claims')
    required={r['ITEM_ID']:r for r in required_items};reviews=forms.get('item_reviews',[])
    if len(reviews)!=len(required) or {r['ITEM_ID'] for r in reviews}!=set(required):raise ValueError('All pre-text items need review')
    for row in reviews:
        if row.get('STATUS') not in {'correct','partial','missing','false','misleading','unassessable','not_applicable'} or not row.get('NOTES','').strip():raise ValueError('Item review pending')
        if row['STATUS']=='not_applicable' and required[row['ITEM_ID']]['REQUIRED']:raise ValueError('Cannot drop a sealed required item after viewing text')
    if not isinstance(forms.get('workflow_reviews'),list):raise ValueError('Workflow review register required')
    validate_workflow_reviews(forms['workflow_reviews'],tables.get('initial_reference_events',pd.DataFrame(columns=['REFERENCE_ID'])).REFERENCE_ID.tolist(),tables.get('primary_events',pd.DataFrame(columns=['EVENT_ID'])).EVENT_ID.tolist())


def reference_classification(history,forms,context,generate_text=False):
    refs=pd.DataFrame(forms['events'],columns=['REFERENCE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','START','END','BOUNDARY','NOTES'])
    evidence,excluded=reference_evidence(history,refs,context['specification'],context['p3'])
    if evidence['events'].empty:
        result=dict(assignments=pd.DataFrame(columns=['EVENT_ID','LOGICAL_LABELS','ASSIGNMENT_STATUS','CONFLICT']),type_outcomes=pd.DataFrame(columns=['EVENT_ID','TYPE_ID','OUTCOME']),rule_conditions=pd.DataFrame(columns=['EVENT_ID','TYPE_ID']))
        desc={name:pd.DataFrame(columns=['EVENT_ID','DESCRIPTION_ID','TEXT']) for name in ['descriptions','description_records','description_components','description_evidence']} if generate_text else {}
    else:
        result=context['p5']['classify_events'](evidence,context['book'],context['specification'],context['p4'])
        desc=context['p5']['describe_events'](result,evidence,dict(evidence_partition='independent_reference',method_version=context['method']['version']),context['method']['description_policy']) if generate_text else {}
    references=pd.DataFrame(forms['labels'],columns=['EVENT_ID','TYPE_ID','OUTCOME','NOTES']);eligible=set(evidence['events'].EVENT_ID)
    scores=classification_scores(references.loc[references.EVENT_ID.isin(eligible)],result['type_outcomes'],result['assignments'])
    return evidence|result|desc|dict(classification_exclusions=excluded),scores


def review_tables(forms,required_items,descriptions):
    desc_ids=descriptions.set_index('EVENT_ID').DESCRIPTION_ID.to_dict()
    reviews={r['ITEM_ID']:r for r in forms['item_reviews']};items=[]
    for item in required_items:
        row=item.copy();row.update(reviews[item['ITEM_ID']]);row['DESCRIPTION_ID']=desc_ids.get(item['EVENT_ID'],'missing:'+item['EVENT_ID']);items.append(row)
    claims=pd.DataFrame(forms['claims'],columns=['CLAIM_ID','DESCRIPTION_ID','START_CHAR','END_CHAR','CLAIM','STATUS','SOURCE_REF','NOTES','ERROR_CATEGORY'])
    item_frame=pd.DataFrame(items,columns=['ITEM_ID','EVENT_ID','DESCRIPTION_ID','LAYER','GROUP','REQUIRED','EXPECTED','SOURCE_REF','STATUS','NOTES'])
    return claims,item_frame


def report_text(stage,tables,status,payloads=None):
    payloads=payloads or {}
    complete=publication_complete(stage,tables,payloads)
    lines=['# Phase 6 - '+stage,'',status,'','Method and protocol are frozen. Completion is derived from the exact final release and all seven reviewed criteria.','']
    if stage=='final':
        lines+=['## Completion and evidence scope','',f'Phase complete: **{complete}**.','',
            'Controlled detection evidence, held-out example histories, rule conformity and description quality answer different claims. A second independent human review and a user study are absent.','',
            'The researcher reviewed the released AI-assisted final assessment.' if complete else 'Final researcher release is pending; supplied statements are draft assessments.','']
        completion=tables.get('completion',pd.DataFrame())
        if {'CRITERION','SUPPORTED','REVIEWED_AND_SUPPORTED'}.issubset(completion.columns):
            lines+=['| Criterion | Supported | Reviewed and supported |','| --- | --- | --- |']
            lines += [f'| {r.CRITERION} | {r.SUPPORTED} | {r.REVIEWED_AND_SUPPORTED} |' for r in completion.itertuples()]
        assessments=payloads.get('final_assessments',{})
        lines+=['','## Findings, decisions and limits','']
        for key in ['core_assessments','counts_denominators_references','taxonomy_distinct_from_conformity','description_distinct_from_usefulness','workflow_and_sensitivities','revisions_distinguishable']:
            item=assessments.get(key,{})
            if item.get('notes'):lines += ['### '+key,'',str(item['notes']),'','Evidence: '+str(item.get('evidence','')),'']
        answers=payloads.get('research_question_assessment',{})
        lines+=['## Research-question assessment','']
        if not answers:lines+=['The evidence-based answers have not yet been supplied; this publication remains incomplete.','']
        for key in ['MAIN','SQ1','SQ2','SQ3','SQ4']:
            item=answers.get(key,{})
            if not item:continue
            lines += ['### '+key,'',str(item.get('question','')),'',str(item.get('answer','')),'',
                '**Evidence:** '+str(item.get('evidence','')),'',
                '**Limitations:** '+str(item.get('limitations','')),'',
                '**Unsupported claims:** '+str(item.get('unsupported_claims','')),'']
        lines+=['## Final artifacts and retention','',
            '[Final handoff](outputs/exports/phase6/current/phase6_handoff.json) links the protocol, controlled results, real-case assessment, workflow/sensitivity results, answers, exact final release and integrity inventory. Paths inside that handoff are relative to its publication directory.','',
            '[Evidence index](outputs/exports/phase6/README.md) records the retained benchmark, staged publications, original sealed reviews and correction chain. Keep those dependencies; current is only the latest replaceable publication copy. No snapshot or session handover is generated.','']
    lines+=['## Complete table inventory','']
    for name,frame in tables.items():
        lines.append(f'- [{name}](outputs/exports/phase6/current/tables/{name}.csv): {len(frame)} rows')
    lines+=['','Controlled and held-out findings remain separate. Initial references and later adjudication must not be overwritten.']
    return '\n'.join(lines)+'\n'



def publish_result(context,protocol,mode,tables,payloads=None,status='Stage complete; research review may remain pending'):
    payloads=dict(payloads or {});payloads['phase6_report.md']=report_text(mode,tables,status,payloads)
    run=publish_stage(context,tables,payloads,mode,protocol)
    return dict(status=status,run=str(run),summary=tables.get('summary',pd.DataFrame([dict(STAGE=mode,STATUS=status)])))


def execute_stage(context,protocol,mode,options):
    modes={'readiness','blind','seal_history','reference','seal_reference','benchmark','disclose','seal_items','review','seal_description','final','diagnose','adjudicate','pilot'}
    if mode not in modes:raise ValueError('Unknown execution mode')
    if mode=='readiness':
        return publish_result(context,protocol,mode,dict(readiness=context['checks'],scenarios=pd.DataFrame(protocol['scenarios']),research_questions=research_questions(context['root'])),
            dict(readiness=dict(protocol_hash=canonical_digest(protocol),method_hash=context['record']['method_hash'],independent_evaluation_performed=False)),status='Ready for blind preparation; no reserved behavioral data loaded')
    if mode in {'benchmark','pilot'}:
        if mode=='benchmark' and options.get('run_final_benchmark') is not True:raise ValueError('Set RUN_FINAL_BENCHMARK=True only for manual final controlled evaluation')
        role='final' if mode=='benchmark' else 'pilot'
        helpers,adapter=evaluation_helpers(context,role,'explicit_manual_'+mode+'_mode');runtime=context|dict(p3=helpers)
        tables=run_benchmark(runtime,protocol,role)
        return publish_result(context,protocol,mode,tables,dict(access_adapter=adapter),status='Controlled evaluation executed; inspect failures and scenario-specific results')
    profiles,quality=load_reserved(context);state=stage_state(context,protocol,profiles,quality);base=state['base'];history_dir=base/'history'
    history_form=dict(histories=[dict(CUSTOMER_ID=c,STATUS='pending',NOTES='') for c in state['selection'].CUSTOMER_ID],events=[])
    if mode=='blind':
        formpath=write_forms(history_dir,history_form)
        tables=dict(selection=state['selection'],reservation_inventory=state['inventory'],blind_profiles=state['profiles'],blind_quality=state['quality'])
        return publish_result(context,protocol,mode,tables,dict(review_location=dict(history_forms=str(formpath.relative_to(context['root'])),binding=state['binding'])),status='Blind history package prepared; automatic detection/labels/traces/text have not run')
    history=json.loads((history_dir/'forms.json').read_text());validate_history_review(history,state)
    if mode=='seal_history':
        receipt=seal_review(history_dir,state['binding'],options.get('reviewer',''))
        return publish_result(context,protocol,mode,dict(selection=state['selection']),dict(history_receipt=receipt),status='Initial history references sealed; enter its receipt hash for reference preparation')
    history_receipt=verify_receipt(history_dir,state['binding'])
    if options.get('history_approval')!=history_receipt['receipt_hash']:raise ValueError('Enter HISTORY_RECEIPT_APPROVAL from prior sealed-history publication')
    reference_binding=canonical_digest([state['binding'],history_receipt['receipt_hash']]);reference_dir=base/'reference'/reference_binding
    helpers,adapter=evaluation_helpers(context,'evaluation',history_receipt['receipt_hash']);runtime=context|dict(p3=helpers)
    selected_history=joined_history(state['profiles'],state['quality'],context['start'],context['end']).assign(EVIDENCE_ROLE='evaluation')
    ids=[r['REFERENCE_ID'] for r in history['events']]
    ref_form=history|dict(labels=[dict(EVENT_ID=e,TYPE_ID=t,OUTCOME='',NOTES='') for e in ids for t in protocol['labels']],
        taxonomy=[dict(EVENT_ID=e,REPRESENTATION='',CLARITY='',DISTINGUISHABILITY='',COMBINATIONS='',HIERARCHY='',SCOPE='',LIMIT_REASON='',NOTES='') for e in ids],required_items=item_templates(ids))
    if mode in {'reference','seal_reference'}:
        ref_evidence,excluded=reference_evidence(selected_history,pd.DataFrame(history['events'],columns=['REFERENCE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','START','END','BOUNDARY','NOTES']),context['specification'],helpers)
        # Only primitive measurements are disclosed. Operational gate/status/direction results remain hidden.
        measurements=ref_evidence['comparisons'].drop(columns=[c for c in ref_evidence['comparisons'] if any(w in c for w in ['STATUS','REASON','_MET','DIRECTION'])])
        if mode=='seal_reference':
            candidate=json.loads((reference_dir/'forms.json').read_text())
            for item in candidate.get('required_items',[]):resolve_evidence(item['SOURCE_REF'],evidence_registry({},state,context,measurements))
        formpath=write_forms(reference_dir,ref_form)
        if mode=='reference':return publish_result(context,protocol,mode,dict(reference_measurements=measurements,reference_window_exclusions=excluded,blind_profiles=state['profiles'],blind_quality=state['quality'],codebook=context['book']),
            dict(review_location=dict(reference_forms=str(formpath.relative_to(context['root'])),binding=reference_binding),access_adapter=adapter),status='Independent reference measurements prepared; no automatic labels, traces or texts exposed')
    forms=json.loads((reference_dir/'forms.json').read_text())
    # C2 may add judgments/items, never rewrite the sealed initial event inventory or history notes.
    if forms.get('histories')!=history['histories'] or forms.get('events')!=history['events']:raise ValueError('Initial history reference changed; create an explicit amendment')
    validate_reference_reviews(forms,state['selection']);validate_required_items(forms['required_items'],ids)
    if mode=='seal_reference':
        receipt=seal_review(reference_dir,reference_binding,options.get('reviewer',''))
        return publish_result(context,protocol,mode,dict(selection=state['selection']),dict(reference_receipt=receipt),status='Initial labels/taxonomy/required items sealed; disclosure requires separate receipt approval')
    reference_receipt=verify_receipt(reference_dir,reference_binding);require_release(mode,reference_receipt,options.get('reference_approval',''))
    # seal_items also requires explicit reference release.
    if options.get('reference_approval')!=reference_receipt['receipt_hash']:raise ValueError('REFERENCE_RECEIPT_APPROVAL required')
    if mode=='diagnose':
        diagnostic=options.get('diagnostic_customers',[])
        permitted=set(context['manifest'].loc[context['manifest'].ROLE.eq('evaluation'),'CUSTOMER_ID'])-set(state['selection'].CUSTOMER_ID)
        if not diagnostic or len(diagnostic)>4 or len(set(diagnostic))!=len(diagnostic) or not set(diagnostic).issubset(permitted):raise ValueError('Choose one to four additional reserved customers, distinct from primary selection')
        register_diagnostic(base,diagnostic,permitted)
        dp=profiles.loc[profiles.CUSTOMER_ID.isin(diagnostic)];dq=quality.loc[quality.CUSTOMER_ID.isin(diagnostic)]
        dh=joined_history(dp,dq,context['start'],context['end']).assign(EVIDENCE_ROLE='evaluation')
        result=evaluate_histories(dh,runtime|dict(evidence_partition='diagnostic'))
        return publish_result(context,protocol,mode,{'diagnostic_'+k:v for k,v in result.items()},dict(diagnostic_selection=dict(customers=diagnostic,role='post-disclosure purposive; not independent reference metrics')),status='Diagnostic supplement only; initial primary references remain unchanged')
    primary=evaluate_histories(selected_history,runtime,generate_text=False)
    reference,classification=reference_classification(selected_history,forms,runtime,generate_text=False)
    tables={**{'primary_'+k:v for k,v in primary.items()},**{'reference_'+k:v for k,v in reference.items()},**{'classification_'+k:v for k,v in classification.items()}}
    tables['reference_measurements']=primitive_measurements(reference['comparisons'])
    tables['initial_reference_events']=pd.DataFrame(history['events'],columns=['REFERENCE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','START','END','BOUNDARY','NOTES'])
    tables['taxonomy_review']=pd.DataFrame(forms['taxonomy'],columns=['EVENT_ID','REPRESENTATION','CLARITY','DISTINGUISHABILITY','COMBINATIONS','HIERARCHY','SCOPE','LIMIT_REASON','NOTES'])
    actual_ids=primary['events'].EVENT_ID.tolist();items_binding=canonical_digest([reference_receipt['receipt_hash'],records(primary['events']),records(primary['assignments']),records(primary['feature_evidence'])]);items_dir=base/'operational_items'/items_binding
    all_items=forms['required_items']+item_templates(actual_ids,'operational')
    if mode=='disclose':
        formpath=write_forms(items_dir,dict(required_items=all_items))
        return publish_result(context,protocol,mode,tables,dict(review_location=dict(pretext_items=str(formpath.relative_to(context['root']))),access_adapter=adapter),status='Automatic detection/assignments disclosed; texts still hidden until operational required items are sealed')
    item_forms=json.loads((items_dir/'forms.json').read_text());all_items=item_forms['required_items']
    if [r for r in all_items if r['EVENT_ID'] in ids]!=forms['required_items']:raise ValueError('Initial reference required items changed')
    validate_required_items(all_items,ids+actual_ids)
    for item in all_items:resolve_evidence(item['SOURCE_REF'],evidence_registry(tables,state,context,tables['reference_measurements']))
    if mode=='seal_items':
        receipt=seal_review(items_dir,items_binding,options.get('reviewer',''))
        return publish_result(context,protocol,mode,dict(selection=state['selection']),dict(items_receipt=receipt),status='Operational required items sealed before text disclosure')
    items_receipt=verify_receipt(items_dir,items_binding)
    if options.get('items_approval')!=items_receipt['receipt_hash']:raise ValueError('Enter ITEMS_RECEIPT_APPROVAL before revealing texts')
    primary=evaluate_histories(selected_history,runtime,generate_text=True);reference,classification=reference_classification(selected_history,forms,runtime,generate_text=True)
    tables.update({'primary_'+k:v for k,v in primary.items()});tables.update({'reference_'+k:v for k,v in reference.items()})
    descriptions=pd.concat([primary['descriptions'],reference['descriptions']],ignore_index=True)
    desc_binding=canonical_digest([items_receipt['receipt_hash'],records(descriptions)]);desc_dir=base/'description'/desc_binding
    reviewform=dict(description_inventory=[dict(DESCRIPTION_ID=r.DESCRIPTION_ID,STATUS='pending',CLAIMS_COMPLETE=False,NOTES='') for r in descriptions.itertuples()],claims=[],
        item_reviews=[dict(ITEM_ID=r['ITEM_ID'],STATUS='',NOTES='') for r in all_items],workflow_reviews=[dict(UNIT_ID='reference:'+str(e),STATUS='pending',ERROR_ORIGIN='',NOTES='') for e in ids]+[dict(UNIT_ID='automatic:'+str(e),STATUS='pending',ERROR_ORIGIN='',NOTES='') for e in actual_ids])
    tables['all_descriptions']=descriptions
    if mode=='review':
        formpath=write_forms(desc_dir,reviewform)
        return publish_result(context,protocol,mode,tables,dict(review_location=dict(description_forms=str(formpath.relative_to(context['root'])),binding=desc_binding)),status='Texts revealed after pre-text items; actual claim/item/traceability and workflow review required')
    if mode=='adjudicate':
        path=append_adjudication(reference_dir,reference_receipt['receipt_hash'],options.get('adjudication_changes',[]),options.get('reviewer',''))
        return publish_result(context,protocol,mode,dict(selection=state['selection']),dict(adjudication=json.loads(path.read_text())),status='Post-disclosure adjudication appended; primary initial-reference scores remain unchanged')
    descforms=json.loads((desc_dir/'forms.json').read_text());validate_description_review(descforms,descriptions,all_items,evidence_registry(tables,state,context,tables['reference_measurements']))
    if mode=='seal_description':
        receipt=seal_review(desc_dir,desc_binding,options.get('reviewer',''))
        return publish_result(context,protocol,mode,dict(selection=state['selection']),dict(description_receipt=receipt),status='Actual description review sealed; final evaluation remains a separate stage')
    desc_receipt=verify_receipt(desc_dir,desc_binding)
    if options.get('description_approval')!=desc_receipt['receipt_hash']:raise ValueError('DESCRIPTION_RECEIPT_APPROVAL required for final assessment')
    claims,item_frame=review_tables(descforms,all_items,descriptions);description=description_scores(descriptions,claims,item_frame)
    tables.update({'description_'+k:v for k,v in description.items()});tables['claims']=claims;tables['required_items']=item_frame
    tables['workflow_reviews']=pd.DataFrame(descforms['workflow_reviews']) if descforms['workflow_reviews'] else pd.DataFrame(columns=['EVENT_ID','STATUS','NOTES','ERROR_ORIGIN'])
    orders=context['p3']['read_typed'](context['data']/'interim/001_order_header_data')
    eligibility=context['p3']['read_typed'](context['data']/'processed/phase2_quality/current/order_eligibility')
    selected_ids=set(state['selection'].CUSTOMER_ID);orders=orders.loc[orders.SOLDTOPARTY.isin(selected_ids)].copy();eligibility=eligibility.loc[eligibility.SALESORDER.isin(orders.SALESORDER)].copy()
    b=exclude_b(orders,eligibility,context['start'],context['end'],context['coverage'],state['profiles'],phase2_definitions(context['root']))
    # Keep exported rebuilt profiles intact; normalize only the comparator input copy.
    b_comparison_profiles=b['profiles'].copy()
    b_comparison_profiles['ORDERCOUNT']=pd.Series([None if pd.isna(v) else int(v) for v in b['profiles'].ORDERCOUNT],index=b['profiles'].index,dtype=object)
    alternative=evaluate_histories(joined_history(b_comparison_profiles,b['quality'],context['start'],context['end']).assign(EVIDENCE_ROLE='evaluation'),runtime)
    tables.update({'b_'+k:v for k,v in b.items()});tables.update({'b_pipeline_'+k:v for k,v in alternative.items()});tables.update({'sensitivity_'+k:v for k,v in compare_runs(primary,alternative).items()})
    # Correspondence to limited human observations is not exhaustive real-history detection accuracy.
    realrefs=pd.DataFrame(history['events'],columns=['REFERENCE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','START','END','BOUNDARY','NOTES'])
    tables['workflow_reference_correspondence']=match_events(realrefs,primary['events'],2)
    validate_workflow_reviews(descforms['workflow_reviews'],ids,actual_ids)
    workflow_covered=True
    evidence=dict(core_assessments=False,counts_denominators_references=True,taxonomy_distinct_from_conformity=True,description_distinct_from_usefulness=True,
                  workflow_and_sensitivities=workflow_covered,revisions_distinguishable=True,research_questions_answered=False)
    tables['research_questions']=research_questions(context['root'])
    # The benchmark must be located and verified, never inferred from an arbitrary flag.
    benchmark_runs=[]
    for p in (context['out']/'phase6/runs').glob('*/run_record.json'):
        rr=verify_publication(p.parent)
        if rr.get('implementation_hash') not in {implementation_hash(context['root']),evidence_implementation_hash(context['root'])}:continue
        if rr.get('stage')=='benchmark' and rr.get('protocol_hash')==canonical_digest(protocol) and rr.get('method_hash')==context['record']['method_hash']:
            benchmark_runs.append(p.parent)
    if benchmark_runs:
        bench=read_phase6(sorted(benchmark_runs)[-1]/'tables/summary')
        evidence['core_assessments']=benchmark_supported(bench,protocol)
        tables['controlled_summary']=bench
    assessments=options.get('assessments',{})
    if classification['types'].DEFINITE_REFERENCE_DECISIONS.sum()==0 and assessments.get('core_assessments',{}).get('status')!='infeasible_with_consequences':
        evidence['core_assessments']=False
    answers=assessments.get('research_questions',{})
    evidence['research_questions_answered']=set(answers)=={'MAIN','SQ1','SQ2','SQ3','SQ4'} and all(isinstance(v,dict) and all(v.get(k,'').strip() for k in ['answer','evidence','limitations','unsupported_claims']) for v in answers.values())
    assessment_binding=canonical_digest(dict(implementation=implementation_hash(context['root']),protocol=canonical_digest(protocol),method=context['record']['method_hash'],reviews=[history_receipt['receipt_hash'],reference_receipt['receipt_hash'],items_receipt['receipt_hash'],desc_receipt['receipt_hash']],tables={k:records(v) for k,v in sorted(tables.items())},assessments=assessments))
    final_approved=bool(options.get('final_confirmed') and options.get('final_binding')==assessment_binding)
    completion=completion_status(evidence,assessments,final_approved);tables['completion']=completion
    result=publish_result(context,protocol,mode,tables,dict(research_question_assessment=answers,assessment_template=assessment_template(context['root']),final_assessments=assessments,final_assessment_binding=dict(binding=assessment_binding,confirmed=final_approved),access_adapter=adapter),status='Final assessment publication; consult actual completion checklist')
    result['completion']=completion
    return result


def implementation_hash(root):
    p=Path(root)/'src/notebooks/006_E_phase_notebook.ipynb'
    if not p.exists() or not p.stat().st_size:return None
    transient={'MODE','REVIEWER','HISTORY_RECEIPT_APPROVAL','REFERENCE_RECEIPT_APPROVAL','ITEMS_RECEIPT_APPROVAL','DESCRIPTION_RECEIPT_APPROVAL',
               'ADJUDICATION_CHANGES','RUN_FINAL_BENCHMARK','RUN_PILOT_BENCHMARK','BENCHMARK_ROLE','DIAGNOSTIC_CUSTOMERS','FINAL_RESEARCHER_CONFIRMED','FINAL_ASSESSMENTS','FINAL_ASSESSMENT_BINDING'}
    material=[]
    for c in json.loads(p.read_text())['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='code':
            tree=ast.parse(s);tree.body=[n for n in tree.body if not (isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in transient)]
            s=ast.dump(tree,include_attributes=False)
        material.append(dict(cell_type=c['cell_type'],source=s))
    return canonical_digest(material)


def verify_publication(directory):
    directory=Path(directory);manifest=read_phase6(directory/'artifacts/artifact_manifest')
    if manifest.FILE.duplicated().any():raise ValueError('Duplicate manifest path')
    for row in manifest.itertuples():
        path=safe_path(directory,row.FILE)
        if not path.is_file() or file_hash(path)!=row.SHA256 or path.stat().st_size!=int(row.BYTES):raise ValueError('Stage publication is changed: '+row.FILE)
    return json.loads((directory/'run_record.json').read_text())


def benchmark_supported(summary,protocol):
    expected={(s['id'],t) for s in protocol['scenarios'] for t in [protocol['matching']['primary'],*protocol['matching']['sensitivities']]}
    return bool(len(summary)==len(expected) and set(zip(summary.SCENARIO_ID,summary.TOLERANCE))==expected and
                summary.ATTEMPTED.eq(protocol['repetitions']).all() and summary.PROCESSED.eq(protocol['repetitions']).all() and summary.FAILED.eq(0).all())


def validate_taxonomy_rows(rows,event_ids):
    if len(rows)!=len(event_ids) or {r['EVENT_ID'] for r in rows}!=set(event_ids):raise ValueError('Taxonomy coverage missing')
    for row in rows:
        if row.get('REPRESENTATION') not in {'full','partial','none','uncertain'}:raise ValueError('Representation review pending')
        for field in ['CLARITY','DISTINGUISHABILITY','COMBINATIONS','HIERARCHY','SCOPE']:
            if row.get(field) not in {'adequate','problematic','not_applicable','uncertain'}:raise ValueError('Taxonomy dimension pending: '+field)
        if not row.get('LIMIT_REASON','').strip() or not row.get('NOTES','').strip():raise ValueError('Taxonomy rationale missing')


def validate_workflow_reviews(rows,reference_ids,event_ids):
    expected={'reference:'+str(v) for v in reference_ids}|{'automatic:'+str(v) for v in event_ids}
    if len(rows)!=len(expected) or {r.get('UNIT_ID') for r in rows}!=expected:raise ValueError('Workflow review must cover every initial reference and detected event')
    origins={'none','detection','consolidation','evidence','taxonomy','classification','description','quality','unassessable','unresolved'}
    for row in rows:
        if row.get('STATUS') not in {'reviewed','uncertain'} or row.get('ERROR_ORIGIN') not in origins or not row.get('NOTES','').strip():raise ValueError('Workflow judgment pending')


def append_adjudication(directory,initial_receipt,changes,actor):
    if not actor.strip() or not changes or any(not r.get('ORIGINAL_ID') or not r.get('RATIONALE','').strip() or not r.get('REVISED_JUDGMENT') for r in changes):
        raise ValueError('Adjudication needs original IDs, actual revised judgments and substantive reasons')
    if not (Path(directory)/'sealed'/initial_receipt/'receipt.json').is_file():raise ValueError('Initial receipt does not exist')
    payload=dict(initial_receipt=initial_receipt,actor=actor,changes=changes,at_utc=datetime.now(timezone.utc).isoformat(),role='post-disclosure adjudication; never initial independent reference')
    digest=canonical_digest(payload);target=Path(directory)/'adjudication'/(digest+'.json');target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('x') as stream:stream.write(json.dumps(payload,indent=2)+'\n')
    return target


def validate_numeric_review(claim,tables):
    kind=claim.get('NUMERIC_KIND')
    if not kind:return
    if kind not in {'count','rate','money','average','percent'}:raise ValueError('Unknown numeric claim kind')
    reference=json.loads(claim['SOURCE_REF']);source=resolve_evidence(claim['SOURCE_REF'],tables)
    if len(source)!=1 or not reference.get('field'):raise ValueError('Numeric claims need exactly one source row and field')
    expected=source.iloc[0][reference['field']]
    if kind=='percent' and pd.notna(expected):
        if reference['field']!='RELATIVE_CHANGE' and claim.get('SOURCE_UNIT')!='fraction':raise ValueError('Percent source must be a declared fraction')
        with localcontext() as c:
            c.prec=80;expected=Decimal(str(expected))*100
    supported=numeric_claim_matches(claim.get('DISPLAY_VALUE'),expected,kind)
    if claim['STATUS']=='correct' and not supported:raise ValueError('Claim marked correct contradicts exact source rounding')


def make_figures(tables,directory,mode):
    import matplotlib.pyplot as plt
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True);names=[]
    if 'blind_profiles' in tables:
        for (customer,currency),group in tables['blind_profiles'].groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY'],sort=True):
            fig,axes=plt.subplots(3,1,figsize=(10,7),sharex=True)
            for ax,metric in zip(axes,['ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE']):
                ax.plot(group.PERIODSTART,[float(v) if pd.notna(v) else np.nan for v in group[metric]],marker='o',markersize=3)
                ax.set_ylabel(metric,fontsize=8);ax.grid(alpha=.2)
            axes[0].set_title(f'{customer} / {currency}: blind monthly evidence (gaps are missing, not zero)');fig.autofmt_xdate();fig.tight_layout()
            name='blind_'+canonical_digest([customer,currency])[:16]+'.png';fig.savefig(directory/name,dpi=130);plt.close(fig);names.append(name)
    if 'summary' in tables and {'SCENARIO_ID','TOLERANCE','PRECISION','RECALL','F1'}.issubset(tables['summary']):
        g=tables['summary'].loc[tables['summary'].TOLERANCE.eq(2)].copy();fig,axes=plt.subplots(1,3,figsize=(13,max(5,len(g)*.24)),sharey=True)
        for ax,metric in zip(axes,['PRECISION','RECALL','F1']):
            values=pd.to_numeric(g[metric],errors='coerce');positions=np.arange(len(g));ax.barh(positions,values.fillna(0),color='#346a95')
            for y,v in zip(positions,values):
                if pd.isna(v):ax.text(.02,y,'NA',va='center',color='#8c3933')
            ax.set_xlim(0,1.05);ax.set_title(metric);ax.set_yticks(positions,g.SCENARIO_ID);ax.grid(axis='x',alpha=.2)
        fig.suptitle('Controlled scenarios, ±2 months; NA remains undefined');fig.tight_layout();fig.savefig(directory/'controlled_metrics.png',dpi=140);plt.close(fig);names.append('controlled_metrics.png')
        if 'scores' in tables and not tables['scores'].empty:
            x=tables['scores'].loc[tables['scores'].TOLERANCE.eq(2)].groupby('SCENARIO_ID').UNION_ASSESSABLE_BOUNDARIES.mean()/13
            fig,ax=plt.subplots(figsize=(11,4));x.plot.bar(ax=ax,color='#5a8066');ax.set_ylabel('Mean assessable boundary fraction (union)');ax.set_ylim(0,1.05);fig.tight_layout();fig.savefig(directory/'controlled_assessability.png',dpi=130);plt.close(fig);names.append('controlled_assessability.png')
    if 'classification_types' in tables and not tables['classification_types'].empty:
        g=tables['classification_types'].set_index('TYPE_ID')[['TP','FP','FN']];fig,ax=plt.subplots(figsize=(9,4));g.plot.bar(ax=ax);ax.set_ylabel('Assignments; labels/events are dependent');fig.tight_layout();fig.savefig(directory/'classification_counts.png',dpi=130);plt.close(fig);names.append('classification_counts.png')
    if 'description_summary' in tables and not tables['description_summary'].empty:
        g=tables['description_summary'];fig,ax=plt.subplots(figsize=(7,4));ax.bar(g.LAYER,g.CORRECT_ITEMS,color='#487b60',label='correct required items');ax.bar(g.LAYER,g.REQUIRED_ITEMS-g.CORRECT_ITEMS,bottom=g.CORRECT_ITEMS,color='#ae625b',label='remaining required items');ax.set_ylabel('Items; text and linked evidence separate');ax.legend();fig.tight_layout();fig.savefig(directory/'description_item_counts.png',dpi=130);plt.close(fig);names.append('description_item_counts.png')
    return names


def primitive_measurements(comparisons):
    return comparisons.drop(columns=[c for c in comparisons if any(w in c for w in ['STATUS','REASON','_MET','DIRECTION'])])


def evidence_registry(tables,state,context,measurements):
    return tables|dict(profiles=state['profiles'],quality=state['quality'],blind_profiles=state['profiles'],blind_quality=state['quality'],reference_measurements=measurements,codebook=context['book'])


def research_questions(root):
    import re
    text=safe_path(root,'docs/project/bachelor_thesis_project_plan.md').read_text()
    main=re.search(r'\*\*Key research question in English:\*\*\s*\n_(.*?)_',text,re.S)
    rows=[dict(QUESTION_ID='MAIN',QUESTION=main.group(1).strip())] if main else []
    for key,question in re.findall(r'^- \*\*(SQ[1-4])[^\n]*?\*\*\s*_(.*?)_\s*$',text,re.M):rows.append(dict(QUESTION_ID=key,QUESTION=question.strip()))
    if {r['QUESTION_ID'] for r in rows}!={'MAIN','SQ1','SQ2','SQ3','SQ4'}:raise ValueError('Authoritative research questions could not be parsed')
    return pd.DataFrame(rows)


def assessment_template(root):
    criteria=['core_assessments','counts_denominators_references','taxonomy_distinct_from_conformity','description_distinct_from_usefulness','workflow_and_sensitivities','revisions_distinguishable','research_questions_answered']
    result={k:dict(status='pending',notes='',evidence='') for k in criteria}
    result['research_questions']={r.QUESTION_ID:dict(question=r.QUESTION,answer='',evidence='',limitations='',unsupported_claims='') for r in research_questions(root).itertuples()}
    return result


def register_diagnostic(directory,customers,permitted):
    if not customers or len(customers)>4 or len(set(customers))!=len(customers) or not set(customers).issubset(permitted):raise ValueError('Choose at most four additional reserved customers')
    path=Path(directory)/'diagnostic_registry.json';existing=set(json.loads(path.read_text())) if path.exists() else set()
    combined=existing|set(customers)
    if len(combined)>4:raise ValueError('The cumulative diagnostic supplement already reaches four customers')
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(sorted(combined),indent=2)+'\n')
    return sorted(combined)


# ## 4 Execution
# 
# The approved design separates 27 controlled configurations × 200 final realizations, twelve primary held-out customers and at most four separately diagnosed customers. Detection matching is maximum-cardinality, then minimum total distance, then stable IDs; primary ±2 months, score-only ±1/±3. Root seeds 61001/61002/61003/61004 separate fixtures/pilot/final/sampling. See the protocol for all denominator and missingness rules.
# 
# Methodological anchors: [Truong et al. (2020)](https://doi.org/10.1016/j.sigpro.2019.107299) supports time-tolerant offline detection evaluation; [Morris et al. (2019)](https://doi.org/10.1002/sim.8086) informs ADEMP scenario planning and Monte Carlo uncertainty. [Kundisch et al. (2022)](https://doi.org/10.1007/s12599-021-00723-x) distinguishes taxonomy development and purpose-specific evaluation. [Zhang and Zhou (2014)](https://doi.org/10.1109/TKDE.2013.39) motivates exact label-set and per-label assessment; [Opitz (2024)](https://aclanthology.org/2024.tacl-1.46/) motivates explicit metric/denominator interpretation. [Song et al. (2024)](https://aclanthology.org/2024.acl-long.51/) informs the separation of factual support and completeness. The scenario values, ±2-month tolerance, matching optimization, manual ERP claim checklist and review stages are project-specific adaptations, not externally validated universal settings or the original FineSurE evaluator.
# 

# In[6]:


PROTOCOL = evaluation_protocol(repository_root)
verify_protocol(PROTOCOL, EXPECTED_PROTOCOL_HASH)
CONTEXT = verify_freeze(repository_root, PROTOCOL, CONFIG.data_dir, CONFIG.output_dir)
STAGE_RESULT = execute_stage(CONTEXT, PROTOCOL, MODE, dict(reviewer=REVIEWER, history_approval=HISTORY_RECEIPT_APPROVAL, reference_approval=REFERENCE_RECEIPT_APPROVAL, description_approval=DESCRIPTION_RECEIPT_APPROVAL, items_approval=ITEMS_RECEIPT_APPROVAL, final_binding=FINAL_ASSESSMENT_BINDING, run_final_benchmark=RUN_FINAL_BENCHMARK, diagnostic_customers=DIAGNOSTIC_CUSTOMERS, adjudication_changes=ADJUDICATION_CHANGES, final_confirmed=FINAL_RESEARCHER_CONFIRMED, assessments=FINAL_ASSESSMENTS))


# ## 5 Validation of results
# 
# Technical fixtures are run outside analytical orchestration. Passing tests do not establish independent performance. Runtime checks enforce input hashes, evidence membership, complete monthly grids, review receipts and schema-preserving exports. Scores include raw counts, missing-reference cases, failures and explicit NA denominators.
# 

# In[7]:


display(CONTEXT["checks"])
display(pd.DataFrame([dict(STAGE=MODE, STATUS=STAGE_RESULT["status"], RUN=STAGE_RESULT.get("run", "not published"))]))


# ## 6 Findings and decisions
# 
# ### Confirmed findings and interpretation
# 
# The following interpretation is anchored to the researcher-confirmed evaluation `20261218T234956626382Z-b43049f4`; numerical tables and exact release state for the selected execution are displayed/exported separately. The complete accepted MAIN/SQ1–SQ4 assessment is rendered in the final report, including evidence references and unsupported claims.
# 
# - **Detection:** 27 configurations × 200 realisations produced 5400 controlled histories, with no processing failures. At primary ±2 months, abrupt-scenario recall ranges from 22.5% to 75.5%; weak-change recall is 19.5–29.5%, and sparse-change recall 3%. Ordinary null controls produce 328 alarms in 1600 observed history-years (0.205/year). Stress cases and interval references remain separate. Score-only ±1/±3 sensitivities do not change detection.
# - **Taxonomy and assignment:** Twelve held-out customers were examined. The sole independently formed initial event has five determinate negative type judgments; exact match is 1/1 for empty positive sets. No positive-reference precision/recall is estimable. The observed three-month interruption does not qualify in the fixed six-month comparison; this establishes a reach limit, not by itself a conceptual taxonomy defect. Four automatic events at two customers illustrate rule execution but do not independently validate positive types. One has partial assessability of the other dimension.
# - **Descriptions:** Five descriptions contain 89 assessed correct source-supported factual claims (28 numeric). Completeness is 19/35 required text items and 14/20 evidence items; 21 items are partial and one missing. Quantitative rationale and consequential limits are incompletely communicated. Correct facts do not imply complete explanations or demonstrated user usefulness.
# - **Workflow and sensitivity:** Additional automatic detections cannot be labelled false positives without exhaustive independent reference evidence. Four workflow reviews remain uncertain. Excluding three B orders changes three monthly profiles and 30/312 metric-window comparison rows, including internal criteria in four rows. Final comparison statuses, four events, memberships, types, event evidence and descriptions remain unchanged. The affected B customers have no detected event, limiting this robustness finding.
# 
# ### Decisions and limits
# 
# Retain the primary method and all negative/inconclusive findings. No evaluation-driven threshold, taxonomy or template tuning was performed. Limited positive reference coverage is explicitly accepted with consequences under Framework 6.5; it is not replaced by development cases or forced labels. The 24-month, single-company example scope, randomised monetary values, EUR-only empirical evidence, unknown B amount semantics, dependent measures/windows/events and method-knowing human reviewer with AI assistance limit interpretation. No second independent human review or user study establishes broader validity, comprehensibility or usefulness.
# 

# In[8]:


display(STAGE_RESULT.get("summary", pd.DataFrame([dict(STATUS="No evaluated results in this stage")])) )


# ## 7 Exports and report
# 
# Final publications retain all typed CSV/Parquet/schema tables, two configured figures, the actual assessment and the complete report under `outputs/exports/phase6/current/`, with immutable execution provenance under `outputs/exports/phase6/runs/`. The report renders the already accepted findings and MAIN/SQ1–SQ4 answers with their limitations; the full report is linked rather than repeated inline.
# 
# `phase6_handoff.json` identifies the exact run, actual source/method/protocol identities, final release, completion checklist and the five required evidence groups. Paths in that handoff are relative to its publication directory. The manifest covers the handoff and all other published payloads. Keep the referenced benchmark and staged evidence runs, original review bundles under `data/data-example/processed/phase6_evaluation/reviews/`, and documented correction/source-compatibility records; the output evidence index lists their roles. `current` is a replaceable latest copy, not extra independent evidence. No snapshot/archive, documentation site, raw Python mirror or session handover is generated.
# 

# In[9]:


if STAGE_RESULT.get("run"):
    display(Markdown("Stage report: [phase6_report.md](outputs/exports/phase6/current/phase6_report.md)"))


# ## 8 Completion and handoff
# 
# The displayed seven-row checklist implements Framework 6.5. Final publication completion requires MODE=final, an exact confirmed assessment binding and all seven distinct criteria both supported and reviewed. Missing, duplicate, false or unreviewed criteria cannot establish completion. `run_record.phase_complete`, the report and `phase6_handoff.json` use the same completion predicate.
# 
# The accepted scope includes explicitly explained inconclusive positive taxonomy/assignment evidence, incomplete description content and reviewer/data limits. Completion does not imply a favourable performance threshold, external validity or demonstrated user usefulness. The publication-only correction retains the original reviews, benchmark and historical results with a pinned source-reconstruction proof; new publication metadata and release still bind the actual updated source.
# 
# The final handoff supplies the evaluation protocol, controlled results, real-case assessment, workflow/sensitivity findings and research-question assessment for thesis reporting. There is no subsequent analytical phase. Optional independent review, user testing or additional scenarios are future work requiring their own evidence. Repository-wide status maintenance is outside this revision; session closure remains an explicit separate user action.
# 

# In[10]:


COMPLETION = STAGE_RESULT.get("completion", completion_status({}, {}, False))
display(COMPLETION)
print("Phase 6 complete:", bool(COMPLETION.REVIEWED_AND_SUPPORTED.all()))

