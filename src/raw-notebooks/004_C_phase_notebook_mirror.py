#!/usr/bin/env python
# coding: utf-8

# # Phase 4 - Construct the change taxonomy
#
# ## 1 Purpose and context
#
# Construct a compact, interpretable event-level taxonomy for SQ2 using the approved
# development evidence. The classified object is an event within a customer-currency
# history, not a permanent customer category. This notebook applies the thesis method
# to **ERP-structured example data**: randomized monetary amounts preserve neither
# original monetary ranks nor trends. Independent invented software fixtures are separate.
#
# The researcher accepted the six starting decisions in chat on 2026-12-12:
# two dimensions with compatible labels; actual metric-window provenance; a provisional
# zero-activity subtype; average as descriptor; restricted empirical scope and two
# targeted additional cases; conceptual decisions completed here before Phase 5.
# This acceptance authorizes development, not final empirical approval of these types.
#
# See [project plan](docs/project/bachelor_thesis_project_plan.md),
# [FUUCCE Phase 4](docs/framework/fuucce_framework.md#phase-4---construct-the-change-taxonomy),
# [data contracts](docs/project/data_description.md),
# [shared template](docs/project/notebook_template.md) and [P4.01-P4.17](BACKLOG.md).
#
# ### Purpose, perspective and scientific method - P4.02/P4.04
#
# Intended users are the researcher and thesis readers. The purpose is descriptive:
# structure observable changes and their relationships for reproducible interpretation.
# Meta-characteristic: **observable changes within a customer's purchasing behaviour
# at the focal wholesaler, represented through differences in behavioural dimensions
# between documented reference and subsequent periods**.
#
# Nickerson et al. (2013, pp. 340-346) motivate a meta-characteristic and iterative
# conceptual-to-empirical (C2E) / empirical-to-conceptual (E2C) development.
# Kundisch et al. (2022, sections 5.1-5.6, Table 3) make purpose, users, evaluation
# goals and transparent iteration records explicit. Their formal MECE requirements
# apply within dimensions, not to one global label. This project adapts those methods
# to a non-exhaustive event-label structure: assessable non-matches and uncovered cases
# are allowed; uncertainty is not a behavioural characteristic. We do not claim literal
# fulfilment of all original ending conditions or theoretical saturation.
#
# Sources: [Nickerson et al.](https://doi.org/10.1057/ejis.2012.26),
# [Kundisch et al.](https://doi.org/10.1007/s12599-021-00723-x),
# [project literature notes](docs/literature/literature_overview.md).
# These are methodological foundations, not published validation of our ERP types.
#
# ### Development plan and backlog coverage
#
# 1. Verify the approved Phase 3 publication, original reservation and actual windows
#    (P4.01). Keep its 12 cases and add the two accepted candidates (P4.03).
# 2. C2E: specify ACT_UP, ACT_DOWN, VAL_UP, VAL_DOWN and provisional ACT_ZERO, their
#    boundaries, parameters and relationships (P4.02/P4.04/P4.07-P4.12).
# 3. E2C: compare selected histories, original observations, provisional outcomes and
#    counterexamples. Record actual new observations before deciding revisions
#    (P4.05/P4.06/P4.13). No E2C review is claimed before manual examination.
# 4. Reassess affected cases after any revision; finish a separate development pass
#    and confirm scope, interpretive value and absence of conceptual contradictions
#    (P4.14). No target label count or assignment rate is an objective.
# 5. Export the overview, codebook, case record, decision/revision history and gated
#    Phase 5 handoff (P4.15-P4.17). Final evaluation remains Phase 6 work.
#
# Four directional labels alone largely restate detection. The scientific review must
# assess whether explicit dimension relationships, the zero subtype, counterexamples
# and evidence boundaries add useful structure. Do not retain distinctions merely to
# increase the number of types or the assignment rate.

# ## 2 Inputs and prerequisites
#
# Use reviewed Phase 3 run `20261210T135943Z-19a2b465`, Phase 2 publication
# `20261209T185626Z-c75173e1` and original Phase 1 reservation. Run records, input hashes,
# manifests, reusable references, authored notebook fingerprints and schema companions
# must agree. No archive fallback, redetection, recalibration or input rewriting occurs.
#
# | Input | Meaning |
# | --- | --- |
# | processed/phase3_evidence/current/{events,event_links,comparisons,feature_evidence,cases} | Approved candidate identities and actual source comparisons |
# | Phase 3 current report/run/specification and review reconciliation | Method, interpretation and immutable prior review provenance |
# | interim/phase1_evidence/current/evidence_manifest | Existing customer roles; all currencies stay together |
# | Phase 2 canonical profiles, monthly quality, orders and eligibility | Selected development histories/order evidence only, loaded using Parquet predicates |
#
# All paths above are relative to CONFIG.data_dir except report bundles under
# CONFIG.output_dir. Parquet is authoritative for loading; CSV/schema companions are
# verified. Identifiers remain strings, missing is not zero, and exact Decimal/logical
# decimal-text metadata is preserved. No converter command is needed for these approved inputs.
#
# The observation interval remains 2024-10-01 inclusive to 2026-10-01 exclusive.
# Use otherwise eligible OR/A and OR/B orders with recorded amounts; exclude C.
# Unknown eligibility restricts complete measures. B semantics and extraction time
# remain unknown; B-exclusion sensitivity belongs to Phase 6. Only development IDs
# are admitted before behavioural inspection. Protected production roots are never
# accessed by agent verification; private execution is researcher-managed.

# ## 3 Configuration
#
# The public profile is explicit. In a researcher-managed private copy deliberately
# change the profile discovery/import and SOURCE_NOTEBOOK; do not auto-detect a machine.
# The upstream run must describe that deliberately selected data basis.
#
# CODEBOOK_VERSION identifies meaning; CODEBOOK_HASH also includes complete definitions,
# relationships and inherited parameters. CASE_REVIEWS below is a separate Phase 4
# ledger. Copy each current REVIEW_BINDING from the exported review template, enter a
# reviewer, substantive NOTES and STATUS='confirmed' or 'needs_revision'. Keep old
# entries when a binding changes. A Phase 3 review never confirms Phase 4.
#
# Confirming a case means examining all five provisional outcomes, same/different
# windows, quality concerns, any non-coverage and relevant counterexamples, not merely
# agreeing with generated labels. An ambiguous Phase 3 case can be reviewed with its
# restriction retained; unresolved conceptual contradictions require needs_revision.
#
# After all case reviews, write FINAL_REVIEW_SUMMARIES for the six named criteria.
# Record the displayed ASSESSMENT_BINDING in FINAL_REVIEW_BINDING and only then set
# RESEARCHER_REVIEW_CONFIRMED=True. Changed code, evidence, selection or definitions
# invalidate this binding. A flag alone cannot release the codebook.

# In[1]:


from pathlib import Path
import sys

cwd = Path.cwd()
for folder in (cwd, *cwd.parents):
    if (folder / 'src/config/example.py').is_file():
        sys.path.insert(0, str(folder / 'src'))
        break
else:
    raise RuntimeError('Open this notebook inside the project checkout')
from config.example import CONFIG

SOURCE_NOTEBOOK = folder / 'src/notebooks/004_C_phase_notebook.ipynb'
EXPECTED_PHASE3_RUN = '20261210T135943Z-19a2b465'
CODEBOOK_VERSION = 'phase4-taxonomy-v0.1.0'
ADDITIONAL_CUSTOMERS = ['CU184014210345', 'CU532277907562']
PREVIEW_ROWS = 8
CASE_REVIEWS = [{'CASE_ID': 'case-041f5cd7a331170af3055060',
  'REVIEW_BINDING': 'f6212b367601153445fa5583116719eedd4447aca9ad0cd96be0b220f98c2df2',
  'STATUS': 'confirmed',
  'NOTES': 'Five reference orders versus one subsequent order support the count-decrease definition. Money '
           'types remain indeterminate: five reference orders are below the adopted six-order monetary '
           'minimum. The later count contrast is not supported. Retain sparse support and the single '
           'subsequent order as interpretation limits, rather than inventing a money non-match or '
           'persistence. Researcher confirmed this assessment and its restrictions on 2026-12-13 after '
           'reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-f424c07e78dcf7291501a7aa',
  'REVIEW_BINDING': '48a543fb1794995823b91d83d4d2df4070518c35d8e07c63dcb23ce05bab001c',
  'STATUS': 'confirmed',
  'NOTES': 'Both directional criteria are met, but count uses September 2025 and money October 2025 '
           'boundaries. Later rebound and unsupported follow-up retain the Phase 3 ambiguous status. This '
           'supports event-scope labels with an explicit restriction, not a simultaneous, permanent or '
           'exactly dated decline. No conflict in the directional definitions was identified. Researcher '
           'confirmed this assessment and its restrictions on 2026-12-13 after reviewing run '
           '20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-ccefddad7c88b234b44c6296',
  'REVIEW_BINDING': '382b07f2d52eb268c4e5ed991a4d3767b6944dd04057a69fd789022d6afd13c8',
  'STATUS': 'confirmed',
  'NOTES': 'Recorded value decreases from 419526.12 to 51335.96 EUR across the two six-month windows. Count '
           'also falls from seven to three orders, but does not pass its variability criterion. This is a '
           'useful counterexample to interpreting a money-only label as unchanged activity. The average '
           'remains descriptive and monetary follow-up is not supported. Researcher confirmed this '
           'assessment and its restrictions on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-e88424590422e38866ad4013',
  'REVIEW_BINDING': '579c3896946d4b2996b1e003c84f2d9b1b79c07c99377d4c8d31c259aec0f5d9',
  'STATUS': 'confirmed',
  'NOTES': 'Five orders over the complete history do not provide supported automatic comparisons. Three '
           'active final months remain a separately documented manual observation, with no automatic event '
           'identity or supported activation rule. Event-type probes are not applicable because there is no '
           'automatic event; insufficient detection support is retained in the original case record. Do not '
           'infer stability or acquisition. Researcher confirmed this assessment and its restrictions on '
           '2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-7228e1312868a045f57a7b58',
  'REVIEW_BINDING': '2888c6b2e18fed4ab93fdc8e9b5b852ffc1cec1dac44e13c9ede756d569ca5ab',
  'STATUS': 'confirmed',
  'NOTES': 'The sparse history has six orders, four assessable count comparisons without qualification and '
           'no adequately supported monetary comparison. Retain it as a history-level contrast case without '
           'an automatic event. Not-applicable event probes do not establish unchanged behaviour or prove '
           'absence of a monetary change. Recurring seasonality is not established. Researcher confirmed '
           'this assessment and its restrictions on 2026-12-13 after reviewing run '
           '20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-277b2f0493e468a839c965b4',
  'REVIEW_BINDING': '925db61a4224fb9869a2c53be0123f8c4b9c75b4673568e8dd4f1adef11da394',
  'STATUS': 'confirmed',
  'NOTES': 'Count decreases from 40 to 16 orders and both primary metrics qualify in identical '
           'reference/comparison windows. Both disjoint follow-up contrasts support the direction. This '
           'supports the compatible combination, not uninterrupted persistence. The history-level B order '
           'lies outside the event windows; the event-level B count is zero. Do not attribute this event to '
           'that order. Researcher confirmed this assessment and its restrictions on 2026-12-13 after '
           'reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-f0e35947371b1f9c2bdd8c90',
  'REVIEW_BINDING': '41eaa22add42e9f5e07522c044023fdf83912daa310a792bc53aa726e0e59dba',
  'STATUS': 'confirmed',
  'NOTES': 'Thirty-one reference orders versus zero subsequent orders support the zero-activity subtype; the '
           'recorded monetary comparison also meets its own adopted gates. The subsequent average is '
           'undefined, not zero. ACT_ZERO entails ACT_DOWN and should replace duplicate parent wording in '
           'display. Subsequent observed zeros and supported follow-up do not establish churn or customer '
           'motives. Researcher confirmed this assessment and its restrictions on 2026-12-13 after reviewing '
           'run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-30747f3b9eaf50047b623a54',
  'REVIEW_BINDING': '24d077b78620f3e143c0b075a7f9862d6b989438229ae676f4a7939ffc8dca82',
  'STATUS': 'confirmed',
  'NOTES': 'Eleven reference orders versus three subsequent orders and the recorded money contrast support '
           'both decrease labels in the same windows. A complete three-month follow-up is unavailable at the '
           'observation end. Retain the compatible labels with duration unassessable; a higher descriptive '
           'average is not an independently supported additional type. Researcher confirmed this assessment '
           'and its restrictions on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-0d285290ee385dc1716aa9bd',
  'REVIEW_BINDING': '7d38c95b866adc826b9751308cbc6e743f89732f312fab26408e99d622be05f3',
  'STATUS': 'confirmed',
  'NOTES': 'Fifty-two reference orders versus 21 subsequent orders support the activity decline; the money '
           'comparison also qualifies. The unresolved February 2025 order makes that historical month '
           'unavailable but lies outside the September 2025-August 2026 event comparison. Do not confuse a '
           'history-level quality issue with unavailable event evidence. Full follow-up is unavailable. '
           'Researcher confirmed this assessment and its restrictions on 2026-12-13 after reviewing run '
           '20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-8a1611c407f8d7750ce08385',
  'REVIEW_BINDING': '1c9c3181fb28d07f940465fc120c570a5f56b7545bd50f7f0f4ad92bce6a1a10',
  'STATUS': 'confirmed',
  'NOTES': 'Six reference orders versus zero subsequent orders meet ACT_ZERO. The money decrease to zero '
           'does not meet its variability gate, so VAL_DOWN is not inferred automatically from the activity '
           'subtype. This is an important boundary example for the hierarchy and separate monetary '
           'qualification. The subsequent average is undefined; the boundary is not an exact cessation date. '
           'Researcher confirmed this assessment and its restrictions on 2026-12-13 after reviewing run '
           '20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-c50567667645c68aad15e895',
  'REVIEW_BINDING': '63274a1292fee8412b9b283d82bad7b764badca7f36e3fc6a89e30b51b2b7f7d',
  'STATUS': 'confirmed',
  'NOTES': 'Six reference orders versus one subsequent order meet the count-decrease criteria. Money fails '
           'its variability gate. The average increases from 32411.775 to 91230.43 EUR/order, but the '
           'subsequent value represents one order only. Retain average as descriptor and avoid a structural, '
           'quantity or permanent-change claim. No follow-up months are observed. Researcher confirmed this '
           'assessment and its restrictions on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'case-016de95ebdd879bbb4e1f73e',
  'REVIEW_BINDING': '4ea502640f90b5416daeca529015da8d28fd100b0b388e71d24e2522532469b6',
  'STATUS': 'confirmed',
  'NOTES': 'Both increase labels are supported at event scope. Their strongest linked comparisons have '
           'different boundaries: August 2025 for count, June 2025 for money. The average uses the anchor '
           'window. Do not combine these feature values into one count-total-average identity or claim an '
           'exact shared beginning. Neither follow-up contrast supports the detected increase. Researcher '
           'confirmed this assessment and its restrictions on 2026-12-13 after reviewing run '
           '20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'p4-case-fecdc972dcce42981a9b4a70',
  'REVIEW_BINDING': '0fa5c07af5d87bf91cc59c32967103a6392ebd62617fb7c572313dc0f21cc040',
  'STATUS': 'confirmed',
  'NOTES': 'The approved count-only increase addition has six reference orders versus twelve subsequent '
           'orders. Count passes its gates; money increases descriptively but fails its variability gate. '
           'Count follow-up supports the direction. Largest-order share across both windows is approximately '
           '9.2 percent, not evidence of one-order dominance. This adds an increase boundary case without '
           'requiring a second qualifying dimension. Researcher confirmed this assessment and its '
           'restrictions on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'},
 {'CASE_ID': 'p4-case-4ab2e13b980672d54ef0e6da',
  'REVIEW_BINDING': 'b746daa5381b765b7ed07ba4ec99ff3a7e83a7c5cc797bcdc556a7b083c4ed62',
  'STATUS': 'confirmed',
  'NOTES': 'The approved money-only increase addition has recorded means of approximately 97578.802 and '
           '230650.792 EUR/month. Count rises from fifteen to 23 orders but fails its variability gate. '
           'Largest-order share across both windows is approximately 4.9 percent; B count is zero in those '
           'windows although a B order occurs elsewhere in the history. Monetary follow-up is not supported. '
           'Retain the monetary example-data and duration restrictions. Researcher confirmed this assessment '
           'and its restrictions on 2026-12-13 after reviewing run 20261213T133403Z-e6113aff.',
  'REVIEWER': 'Researcher (explicit chat approval, 2026-12-13)'}]
# Analyst drafts below are not researcher confirmations.
ANALYST_CASE_REVIEWS = [{'CASE_ID': 'case-041f5cd7a331170af3055060',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '398b4e30a1fc8ff4db6cd2179dde6d96d022a909580fc6cce9970c2605825026',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN',
  'NOTES': 'Five reference orders versus one subsequent order support the count-decrease definition. Money '
           'types remain indeterminate: five reference orders are below the adopted six-order monetary '
           'minimum. The later count contrast is not supported. Retain sparse support and the single '
           'subsequent order as interpretation limits, rather than inventing a money non-match or '
           'persistence.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-f424c07e78dcf7291501a7aa',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'b62fb235eccf88c1c211a289bbde1eb5468c691ed8906a64829ba0333725e31e',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN;VAL_DOWN',
  'NOTES': 'Both directional criteria are met, but count uses September 2025 and money October 2025 '
           'boundaries. Later rebound and unsupported follow-up retain the Phase 3 ambiguous status. This '
           'supports event-scope labels with an explicit restriction, not a simultaneous, permanent or '
           'exactly dated decline. No conflict in the directional definitions was identified.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-ccefddad7c88b234b44c6296',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '1310adb9dcb4ecf5b4c8bb7bba04314770c72478a830e232d8af8eb23008d398',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'VAL_DOWN',
  'NOTES': 'Recorded value decreases from 419526.12 to 51335.96 EUR across the two six-month windows. Count '
           'also falls from seven to three orders, but does not pass its variability criterion. This is a '
           'useful counterexample to interpreting a money-only label as unchanged activity. The average '
           'remains descriptive and monetary follow-up is not supported.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-e88424590422e38866ad4013',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '02acea3fd11a97aa2b46496fc0c337e1e8bfd4cd72df75fff3343a30bc793309',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': None,
  'NOTES': 'Five orders over the complete history do not provide supported automatic comparisons. Three '
           'active final months remain a separately documented manual observation, with no automatic event '
           'identity or supported activation rule. Event-type probes are not applicable because there is no '
           'automatic event; insufficient detection support is retained in the original case record. Do not '
           'infer stability or acquisition.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-7228e1312868a045f57a7b58',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'e0ef2ed82f83f28a4c9dbcb43a1acd36f3f2d83e12e71dcd44607caad6ecb306',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': None,
  'NOTES': 'The sparse history has six orders, four assessable count comparisons without qualification and '
           'no adequately supported monetary comparison. Retain it as a history-level contrast case without '
           'an automatic event. Not-applicable event probes do not establish unchanged behaviour or prove '
           'absence of a monetary change. Recurring seasonality is not established.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-277b2f0493e468a839c965b4',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'ec55bed1da9b7126613852ba6b6548b28745757c1f376cf7af330052cb85f3da',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN;VAL_DOWN',
  'NOTES': 'Count decreases from 40 to 16 orders and both primary metrics qualify in identical '
           'reference/comparison windows. Both disjoint follow-up contrasts support the direction. This '
           'supports the compatible combination, not uninterrupted persistence. The history-level B order '
           'lies outside the event windows; the event-level B count is zero. Do not attribute this event to '
           'that order.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-f0e35947371b1f9c2bdd8c90',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '7d2c32e667bb658c712007be340a94e0d33008dd233c40b82e4e4ab64ba2b7e5',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_ZERO;VAL_DOWN',
  'NOTES': 'Thirty-one reference orders versus zero subsequent orders support the zero-activity subtype; the '
           'recorded monetary comparison also meets its own adopted gates. The subsequent average is '
           'undefined, not zero. ACT_ZERO entails ACT_DOWN and should replace duplicate parent wording in '
           'display. Subsequent observed zeros and supported follow-up do not establish churn or customer '
           'motives.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-30747f3b9eaf50047b623a54',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '5b47bd443e41a5bb1842fb272e32fe0e862113594aa02c66ec1d6ca6eb0a4155',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN;VAL_DOWN',
  'NOTES': 'Eleven reference orders versus three subsequent orders and the recorded money contrast support '
           'both decrease labels in the same windows. A complete three-month follow-up is unavailable at the '
           'observation end. Retain the compatible labels with duration unassessable; a higher descriptive '
           'average is not an independently supported additional type.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-0d285290ee385dc1716aa9bd',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '624d8b750be86cd85fa0d4c4312ba518a9e043b9f7fbe1aed474e70661da09db',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN;VAL_DOWN',
  'NOTES': 'Fifty-two reference orders versus 21 subsequent orders support the activity decline; the money '
           'comparison also qualifies. The unresolved February 2025 order makes that historical month '
           'unavailable but lies outside the September 2025-August 2026 event comparison. Do not confuse a '
           'history-level quality issue with unavailable event evidence. Full follow-up is unavailable.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-8a1611c407f8d7750ce08385',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '14aaf92cc28618b767b90f61368d9a3476b7270610480f633ac57ea4b498ee46',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_ZERO',
  'NOTES': 'Six reference orders versus zero subsequent orders meet ACT_ZERO. The money decrease to zero '
           'does not meet its variability gate, so VAL_DOWN is not inferred automatically from the activity '
           'subtype. This is an important boundary example for the hierarchy and separate monetary '
           'qualification. The subsequent average is undefined; the boundary is not an exact cessation date.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-c50567667645c68aad15e895',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'b0ea5ed0fa86448913124d3d739c1964fdfcca4fcdc95113f2f2c81c8c9a2eab',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_DOWN',
  'NOTES': 'Six reference orders versus one subsequent order meet the count-decrease criteria. Money fails '
           'its variability gate. The average increases from 32411.775 to 91230.43 EUR/order, but the '
           'subsequent value represents one order only. Retain average as descriptor and avoid a structural, '
           'quantity or permanent-change claim. No follow-up months are observed.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'case-016de95ebdd879bbb4e1f73e',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'c0fc69c70279955e63bc9d8e2e7d5ef7820495b44ca7dbf37a35d82f71dbca8e',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_UP;VAL_UP',
  'NOTES': 'Both increase labels are supported at event scope. Their strongest linked comparisons have '
           'different boundaries: August 2025 for count, June 2025 for money. The average uses the anchor '
           'window. Do not combine these feature values into one count-total-average identity or claim an '
           'exact shared beginning. Neither follow-up contrast supports the detected increase.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'p4-case-fecdc972dcce42981a9b4a70',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': '8892c1e7a45a9ff055b7e018d5ee374654f196644b19e3e6cd4da2009b36feb9',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'ACT_UP',
  'NOTES': 'The approved count-only increase addition has six reference orders versus twelve subsequent '
           'orders. Count passes its gates; money increases descriptively but fails its variability gate. '
           'Count follow-up supports the direction. Largest-order share across both windows is approximately '
           '9.2 percent, not evidence of one-order dominance. This adds an increase boundary case without '
           'requiring a second qualifying dimension.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'},
 {'CASE_ID': 'p4-case-4ab2e13b980672d54ef0e6da',
  'SOURCE_RUN_ID': '20261212T232351Z-6b0273a0',
  'SOURCE_REVIEW_BINDING': 'fac857b2a882a3c4119fe92457ec1fd6abf240308ba36133e4b5ab110eb6e1d7',
  'CODEBOOK_HASH': '2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152',
  'PHASE3_RUN_ID': '20261210T135943Z-19a2b465',
  'RECOMMENDED_TYPES': 'VAL_UP',
  'NOTES': 'The approved money-only increase addition has recorded means of approximately 97578.802 and '
           '230650.792 EUR/month. Count rises from fifteen to 23 orders but fails its variability gate. '
           'Largest-order share across both windows is approximately 4.9 percent; B count is zero in those '
           'windows although a B order occurs elsewhere in the history. Monetary follow-up is not supported. '
           'Retain the monetary example-data and duration restrictions.',
  'AUTHOR': 'Codex-assisted evidence review, 2026-12-13',
  'STATUS': 'analyst_reviewed_pending_researcher'}]
REVISION_LOG = []
RESEARCHER_REVIEW_CONFIRMED = True
FINAL_REVIEW_BINDING = '90cb70626451c6fffbb13413e5dd725decdd0505dfe1bb53e5d544965e9a2423'
FINAL_REVIEW_SUMMARIES = {'purpose_and_scope': 'Researcher-confirmed assessment on 2026-12-13 of run 20261213T133403Z-e6113aff: '
                      'retain the five-type, event-level descriptive taxonomy of ordering activity and '
                      'recorded net order value at the focal wholesaler. All fourteen case assessments and '
                      'six scientific summaries were explicitly approved in chat. Empirical support remains '
                      'EUR example data; randomized amounts do not establish monetary trends outside the transformed examples.',
 'interpretive_value_and_type_boundaries': 'Retain ACT_UP, ACT_DOWN, VAL_UP, VAL_DOWN and ACT_ZERO. Four '
                                           'directional labels operationalize interpretable dimensions but '
                                           'mostly reuse detection; the distinct zero-order end state, '
                                           'explicit hierarchy and window/evidence boundaries provide '
                                           'additional structure. ACT_ZERO entails ACT_DOWN and requires a '
                                           'qualifying count decrease to exactly zero in its complete '
                                           'comparison window. Average and temporal properties remain '
                                           'descriptors; no new threshold is justified.',
 'evidence_and_counterexamples': 'The reviewed saved run contains fourteen cases from fourteen customers, '
                                 'including twelve automatic events and two history cases. All five '
                                 'candidates have provisional supporting examples. The two additions supply '
                                 'count-only and money-only increases. CU100404718326 shows that ACT_ZERO '
                                 'need not qualify monetarily; CU699179840824 shows that money-only does not '
                                 'imply unchanged activity; CU602478734397 cautions against an average type '
                                 'based on one subsequent order. These are development observations, not '
                                 'independent evaluation labels.',
 'combinations_conflicts_and_uncovered_cases': 'No conflicting provisional label combination was found. Two '
                                               'selected combined events use different strongest feature '
                                               'windows and must retain that distinction. History cases '
                                               'without automatic events remain outside event-level probes '
                                               'while manual activity and insufficient evidence stay '
                                               'visible. Missing monetary support remains indeterminate. No '
                                               'Other, activation, persistence, average-change or '
                                               'single-order-driven type is added merely to increase '
                                               'coverage.',
 'revision_reassessment_no_unresolved_contradictions': 'The researcher confirmed the fourteen case '
                                                       'assessments and six scientific summaries on '
                                                       '2026-12-13 after review of run '
                                                       '20261213T133403Z-e6113aff. No unresolved conceptual '
                                                       'contradiction was identified within the five '
                                                       'retained definitions under their stated '
                                                       'restrictions. No type meaning, eligibility rule, '
                                                       'detector threshold, event identity or upstream '
                                                       'review changed; no semantic revision or reassessment '
                                                       'is required. The missing-parent rendering correction '
                                                       'was verified in the reviewed run. The next '
                                                       'publication records the approved release if all '
                                                       'existing checks pass.',
 'phase5_readiness_and_restrictions': 'The researcher approved this version for Phase 5 on 2026-12-13 after '
                                      'reviewing run 20261213T133403Z-e6113aff. The specification is '
                                      'operationally explicit for the adopted core with no new numerical '
                                      'calibration deferred. Current case bindings and the final assessment '
                                      'binding are confirmed; release remains conditional on their agreement '
                                      'and successful technical/export checks in the next run. Preserve '
                                      'actual metric windows, the four outcomes, dependent-measure and '
                                      'quality restrictions, EUR-only support and unknown B semantics. '
                                      'Independent evaluation and the later full-method freeze remain Phase '
                                      '5/6 work.'}


# ### Definition-only helpers
#
# Tagged cells contain imports and function definitions only. Tests load these definitions
# with entirely invented fixtures, never orchestration or repository customer data.
# Serialization, logical decimal metadata and rollback behaviour reuse the verified
# Phase 3 patterns without importing or executing an upstream analysis notebook.

# In[2]:


import csv
import hashlib
import itertools
import json
import shutil
import uuid
from decimal import Decimal, localcontext
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq


def export_typed(frame, stem, schema):
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    if set(frame.columns)!=set(schema.names):
        raise ValueError('Export schema columns differ')
    frame = frame[schema.names].copy()
    # decimal256 has a 76-digit fixed-scale limit across the entire column.
    # Preserve out-of-range logical decimals as exact text, never floats or rounded values.
    for field in schema:
        if pa.types.is_integer(field.type):
            # As in Phase 2, align CSV representation with the explicit Arrow type.
            # int/None rows otherwise become pandas floats and serialize as e.g. 6.0.
            # Nullable integers preserve blanks and reject fractional values without rounding.
            dtype = ('Int' if pa.types.is_signed_integer(field.type) else 'UInt') + str(field.type.bit_width)
            frame[field.name] = pd.array(frame[field.name], dtype=dtype)
        if (field.metadata or {}).get(b'logical_type') == b'decimal-text':
            values = frame[field.name].dropna()
            if any(not isinstance(value, Decimal) or not value.is_finite() for value in values):
                raise TypeError('Finite Decimal values required: '+field.name)
            frame[field.name] = frame[field.name].map(lambda value: None if pd.isna(value) else str(value))
    table = pa.Table.from_pandas(frame, schema=schema, preserve_index=False).replace_schema_metadata(None)
    frame.to_csv(stem.with_suffix('.csv'), sep=';', index=False, encoding='utf-8', na_rep='', date_format='%Y-%m-%d')
    column_types = {f.name: pa.string() if pa.types.is_decimal256(f.type) else f.type for f in schema}
    csv_table = pacsv.read_csv(stem.with_suffix('.csv'), parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=column_types, null_values=[''], strings_can_be_null=True, quoted_strings_can_be_null=True)).cast(schema)
    if not table.equals(csv_table):
        raise ValueError('CSV round trip changed values/schema/nulls: '+stem.name)
    pq.write_table(csv_table, stem.with_suffix('.parquet'), compression='zstd')
    if not table.equals(pq.read_table(stem.with_suffix('.parquet'))):
        raise ValueError('Parquet round trip changed values/schema/nulls: '+stem.name)
    stem.with_suffix('.schema.json').write_text(json.dumps(schema_description(schema), indent=2)+'\n')
    return dict(TABLE=stem.name, ROWS=len(frame), ROUNDTRIP_VERIFIED=True,
                CSV_SHA256=sha256_file(stem.with_suffix('.csv')), PARQUET_SHA256=sha256_file(stem.with_suffix('.parquet')))

def publish_targets(targets):
    token = uuid.uuid4().hex
    stages, backups, installed = [], [], []
    try:
        for source,target in targets:
            source,target = Path(source),Path(target)
            reject_symlink_path(target)
            target.parent.mkdir(parents=True,exist_ok=True)
            stage = target.parent/('.phase4-stage-'+token+'-'+target.name)
            backup = target.parent/('.phase4-backup-'+token+'-'+target.name)
            stages.append((stage,target,backup))
            shutil.copytree(source,stage)
        for stage,target,backup in stages:
            if target.exists():
                target.replace(backup); backups.append((backup,target))
            stage.replace(target); installed.append(target)
    except BaseException:
        for target in reversed(installed):
            shutil.rmtree(target)
        for backup,target in reversed(backups):
            backup.replace(target)
        raise
    finally:
        for stage,_,_ in stages:
            if stage.exists():
                shutil.rmtree(stage)
    for backup,_ in backups:
        shutil.rmtree(backup)

def read_typed(stem):
    stem = Path(stem)
    for suffix in ('.csv', '.parquet', '.schema.json'):
        reject_symlink_path(stem.with_suffix(suffix))
    table = pq.read_table(stem.with_suffix('.parquet'))
    expected = schema_description(table.schema)
    if json.loads(stem.with_suffix('.schema.json').read_text()) != expected:
        raise ValueError('Stored schema mismatch: '+stem.name)
    types = {f.name: pa.string() if pa.types.is_decimal256(f.type) else f.type for f in table.schema}
    csv_table = pacsv.read_csv(stem.with_suffix('.csv'), parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=types, null_values=[''], strings_can_be_null=True, quoted_strings_can_be_null=True)).cast(table.schema)
    if not table.equals(csv_table, check_metadata=False):
        raise ValueError('Stored CSV/Parquet mismatch: '+stem.name)
    frame = table.to_pandas()
    for field in table.schema:
        if (field.metadata or {}).get(b'logical_type') == b'decimal-text':
            frame[field.name] = frame[field.name].map(lambda value: None if pd.isna(value) else Decimal(value))
            if any(not value.is_finite() for value in frame[field.name].dropna()):
                raise ValueError('Nonfinite logical decimal: '+field.name)
    return frame

def reject_symlink_path(path):
    path = Path(path)
    if '..' in path.parts:
        raise ValueError('Parent traversal is not supported')
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('Symlink paths are not supported')

def schema_description(schema):
    description = []
    for field in schema:
        item = dict(field=field.name, arrow_type=str(field.type), nullable=field.nullable)
        if field.metadata:
            item['metadata'] = {key.decode('utf-8'): value.decode('utf-8')
                                for key, value in sorted(field.metadata.items())}
        description.append(item)
    return description

def schema_for(frame):
    dates = {'PERIODSTART','SALESORDERDATE','REFERENCE_START','BOUNDARY','COMPARISON_END','FIRST_BOUNDARY','LAST_BOUNDARY','FOLLOWUP_START','FOLLOWUP_END'}
    decimals = {'REFERENCE_TOTAL','COMPARISON_TOTAL','REFERENCE_AVERAGE','COMPARISON_AVERAGE','REFERENCE_MEAN','COMPARISON_MEAN',
                'REFERENCE_AAD','ABSOLUTE_CHANGE','RELATIVE_CHANGE','ABSOLUTE_THRESHOLD','RELATIVE_THRESHOLD','VARIABILITY_MULTIPLIER',
                'B_RECORDED_TOTAL','REFERENCE_VALUE','COMPARISON_VALUE','FOLLOWUP_VALUE','TOTALNETAMOUNT','TOTALORDERNETVALUE',
                'AVGORDERNETVALUE','OBSERVED_ELIGIBLE_TOTAL','REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR','LARGEST_ABSOLUTE_AMOUNT_SHARE','LARGEST_ABSOLUTE_AMOUNT','ABSOLUTE_AMOUNT_SUM'}
    integers = {'REFERENCE_MONTHS','COMPARISON_MONTHS','REFERENCE_ORDERS','COMPARISON_ORDERS','REFERENCE_ACTIVE_MONTHS',
                'COMPARISON_ACTIVE_MONTHS','B_ORDERS','UNRESOLVED_ORDERS','RAW_DETECTIONS','FOLLOWUP_MONTHS','COUNT','ROWS','BYTES','EVENT_COUNT','CUSTOMER_COUNT','CASE_COUNT',
                'FOLLOWUP_B_ORDERS','ORDERCOUNT','B_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT',
                'EXCLUDED_ORDERCOUNT','SOURCE_ROWS','CONTRIBUTING_ROWS'}
    booleans = {'CONFLICT','EVIDENCE_MET','VARIABILITY_MET','MAGNITUDE_MET','ROUNDTRIP_VERIFIED','PASSED','SUPPORTED','REVIEWED_AND_SUPPORTED',
                'COUNT_ASSESSABLE','MONEY_ASSESSABLE','IS_B','IN_OBSERVATION_WINDOW','REVIEWED','PRIOR_EXPOSURE_RECORDED'}
    fields = []
    for name in frame:
        if name in dates:
            kind = pa.timestamp('ns')
        elif name in decimals:
            values = list(frame[name].dropna())
            if any(not isinstance(v,Decimal) or not v.is_finite() for v in values):
                raise TypeError('Decimal field lost precision: '+name)
            scale = max([max(0,-v.as_tuple().exponent) for v in values] or [50])
            integer_digits = max([max(0, v.adjusted()+1) for v in values] or [1])
            precision = max(1, scale+integer_digits)
            if precision>76:
                # A mixed magnitude/exponent range may exceed Arrow capacity even
                # when every individual Decimal has only 50 significant digits.
                fields.append(pa.field(name,pa.string(),metadata={
                    b'logical_type':b'decimal-text',
                    b'encoding':b'python-decimal-string',
                    b'reason':b'fixed-scale precision exceeds decimal256 capacity'}))
                continue
            kind = pa.decimal256(precision,scale)
        elif name in integers:
            kind = pa.int64()
        elif name in booleans:
            kind = pa.bool_()
        else:
            kind = pa.string()
        fields.append(pa.field(name,kind))
    return pa.schema(fields)

def sha256_file(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def source_fingerprint(path):
    notebook = json.loads(Path(path).read_text(encoding='utf-8'))
    material = [dict(cell_type=c['cell_type'], source=''.join(c['source'])) for c in notebook['cells']]
    return hashlib.sha256(json.dumps(material, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def verify_fingerprints(root, entries):
    from config.publication_integrity import file_identity_matches
    for entry in entries:
        relative = Path(entry['FILE'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Invalid input fingerprint path')
        path = Path(root) / relative
        reject_symlink_path(path)
        if not path.is_file() or not file_identity_matches(root, path, entry['SHA256']):
            raise ValueError('Input fingerprint mismatch: '+relative.as_posix())

def verify_manifest(directory):
    directory = Path(directory)
    reject_symlink_path(directory)
    with (directory/'artifacts/artifact_manifest.csv').open(encoding='utf-8', newline='') as stream:
        entries = list(csv.DictReader(stream, delimiter=';'))
    if not entries or len({r['FILE'] for r in entries}) != len(entries):
        raise ValueError('Empty or duplicate artifact manifest')
    for entry in entries:
        relative = Path(entry['FILE'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Invalid artifact path')
        path = directory/relative
        reject_symlink_path(path)
        if not path.is_file() or path.stat().st_size != int(entry['BYTES']) or sha256_file(path) != entry['SHA256']:
            raise ValueError('Artifact integrity mismatch: '+relative.as_posix())
    return entries


# In[3]:


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def make_codebook(specification):
    """Researcher-approved starting candidates, not algorithmically discovered types."""
    rows = []
    definitions = [
        ('ACT_UP', 'Increase in ordering activity', 'ORDERCOUNT', 'increase', None,
         'A qualifying increase in eligible orders per month in the documented customer-currency comparison.',
         'Does not establish shorter intervals, increased quantities, or permanent customer growth.'),
        ('ACT_DOWN', 'Decrease in ordering activity', 'ORDERCOUNT', 'decrease', None,
         'A qualifying decrease in eligible orders per month, including a possible decline to zero.',
         'A reduced ordering rate is not verified churn or a prediction.'),
        ('VAL_UP', 'Increase in recorded net order value level', 'TOTALORDERNETVALUE', 'increase', None,
         'A qualifying increase in recorded eligible net order value per month within one currency.',
         'Not realised revenue, profitability, price, quantity, or monetary trends outside the transformed examples.'),
        ('VAL_DOWN', 'Decrease in recorded net order value level', 'TOTALORDERNETVALUE', 'decrease', None,
         'A qualifying decrease in recorded eligible net order value per month within one currency.',
         'Not realised revenue, profitability, customer motive, or a confirmed loss to competitors.'),
        ('ACT_ZERO', 'Ordering activity absent in the comparison window', 'ORDERCOUNT', 'decrease', 'ACT_DOWN',
         'A qualifying ordering-activity decrease ending in exactly zero eligible orders throughout its complete comparison window.',
         'A subtype of ACT_DOWN; neither a precise cessation date, proven interruption with resumption, nor verified churn.'),
    ]
    for type_id, name, metric, direction, parent, definition, boundary in definitions:
        rule = dict(metric=metric, direction=direction, require_event_member=True,
                    comparison_status='detected', evidence_met=True, variability_met=True, magnitude_met=True)
        if type_id == 'ACT_ZERO':
            rule['comparison_orders_eq'] = 0
        rows.append(dict(TYPE_ID=type_id, TYPE_VERSION='1', NAME=name,
            DIMENSION='ordering_activity' if metric=='ORDERCOUNT' else 'recorded_net_value_level',
            DEFINITION=definition, DISTINCTION=boundary, METRIC=metric,
            UNIT='orders/month' if metric=='ORDERCOUNT' else 'transaction_currency/month',
            CURRENCIES='EUR;GBP', EMPIRICAL_SUPPORT_SCOPE='EUR example data only; GBP adequacy not established',
            PARENT_ID=parent, RULE_JSON=json.dumps(rule,sort_keys=True),
            WINDOW_POLICY='Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates',
            EVIDENCE_REQUIREMENT='Verified Phase 3 membership and comparison gates; no additional follow-up requirement',
            PARAMETER_REFERENCE=specification['config_id'],
            RATIONALE='Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim',
            SOURCES='Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4',
            DECISION_IDS='D01;D02;D03' if parent else 'D01;D02;D04;D05;D06',
            DEFINITION_STATUS='researcher_approved_starting_candidate', CALIBRATION_TASK=None,
            LIMITATIONS='Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits'))
    return pd.DataFrame(rows)


def validate_codebook(book):
    required = {'TYPE_ID','TYPE_VERSION','NAME','DIMENSION','DEFINITION','DISTINCTION','METRIC','UNIT',
                'CURRENCIES','PARENT_ID','RULE_JSON','WINDOW_POLICY','EVIDENCE_REQUIREMENT',
                'PARAMETER_REFERENCE','RATIONALE','SOURCES','DECISION_IDS','DEFINITION_STATUS','LIMITATIONS'}
    if not required.issubset(book.columns) or book.empty:
        raise ValueError('Missing codebook definitions')
    if book.TYPE_ID.isna().any() or not book.TYPE_ID.is_unique or book.NAME.isna().any() or not book.NAME.is_unique:
        raise ValueError('Missing or duplicate type identity')
    known = {'ACT_UP':('ORDERCOUNT','increase'), 'ACT_DOWN':('ORDERCOUNT','decrease'),
             'VAL_UP':('TOTALORDERNETVALUE','increase'), 'VAL_DOWN':('TOTALORDERNETVALUE','decrease'),
             'ACT_ZERO':('ORDERCOUNT','decrease')}
    for row in book.to_dict('records'):
        if row['TYPE_ID'] not in known:
            raise ValueError('A new conceptual type requires a supported specification revision')
        for field in required-{'PARENT_ID'}:
            if pd.isna(row[field]) or not str(row[field]).strip():
                raise ValueError('Incomplete type definition: '+field)
        metric,direction=known[row['TYPE_ID']]
        expected=dict(metric=metric,direction=direction,require_event_member=True,
                      comparison_status='detected',evidence_met=True,variability_met=True,magnitude_met=True)
        if row['TYPE_ID']=='ACT_ZERO':expected['comparison_orders_eq']=0
        if json.loads(row['RULE_JSON']) != expected or row['METRIC']!=metric:
            raise ValueError('Unsupported or contradictory assignment conditions')
        expected_unit='orders/month' if metric=='ORDERCOUNT' else 'transaction_currency/month'
        if row['UNIT']!=expected_unit or row['CURRENCIES']!='EUR;GBP':
            raise ValueError('Invalid unit or undeclared currency scope')
        parent=row['PARENT_ID']
        if pd.notna(parent) and (parent not in set(book.TYPE_ID) or parent==row['TYPE_ID']):
            raise ValueError('Invalid parent reference')
        if (row['TYPE_ID']=='ACT_ZERO' and parent!='ACT_DOWN') or (row['TYPE_ID']!='ACT_ZERO' and pd.notna(parent)):
            raise ValueError('Unexpected hierarchy')
    return True


def type_relationships(book):
    validate_codebook(book)
    rows=[]
    for a,b in itertools.combinations(book.to_dict('records'),2):
        ra,rb=json.loads(a['RULE_JSON']),json.loads(b['RULE_JSON'])
        if a['TYPE_ID']==b['PARENT_ID'] or b['TYPE_ID']==a['PARENT_ID']:
            relation='subtype_entails_parent'
        elif a['DIMENSION']==b['DIMENSION'] and ra['direction']!=rb['direction']:
            relation='exclusive'
        else:relation='compatible_event_scope'
        rows.append(dict(TYPE_A=a['TYPE_ID'],TYPE_B=b['TYPE_ID'],RELATION=relation,
            TEMPORAL_REQUIREMENT='Retain each actual window; same-window statements require identical dates'))
    return pd.DataFrame(rows,columns=['TYPE_A','TYPE_B','RELATION','TEMPORAL_REQUIREMENT'])


def require_development(tables, manifest):
    if not {'CUSTOMER_ID','ROLE'}.issubset(manifest) or manifest.CUSTOMER_ID.isna().any() or not manifest.CUSTOMER_ID.is_unique:
        raise ValueError('Invalid persisted customer reservation')
    if not manifest.ROLE.isin(['development','evaluation']).all():
        raise ValueError('Unknown evidence role')
    allowed=set(manifest.loc[manifest.ROLE.eq('development'),'CUSTOMER_ID'])
    for name,frame in tables.items():
        if 'CUSTOMER_ID' in frame and (frame.CUSTOMER_ID.isna().any() or not set(frame.CUSTOMER_ID).issubset(allowed)):
            raise ValueError('Non-development or unassigned evidence: '+name)
        if 'ROLE' in frame and not frame.ROLE.eq('development').all():
            raise ValueError('Reserved evidence role: '+name)
    return allowed


def validate_evidence(tables, manifest):
    require_development(tables,manifest)
    events,links,comparisons,features,cases=(tables[n] for n in ('events','event_links','comparisons','feature_evidence','cases'))
    for frame,key in [(events,['EVENT_ID']),(comparisons,['DETECTION_ID']),
                      (links,['EVENT_ID','DETECTION_ID']),(features,['EVENT_ID','METRIC']),(cases,['CASE_ID'])]:
        if frame[key].isna().any().any() or frame.duplicated(key).any():raise ValueError('Missing or duplicate evidence key')
    event_map=events.set_index('EVENT_ID');comparison_map=comparisons.set_index('DETECTION_ID')
    if set(links.EVENT_ID)!=set(events.EVENT_ID) or not set(links.DETECTION_ID).issubset(set(comparisons.DETECTION_ID)):
        raise ValueError('Broken event/detection references')
    if links.DETECTION_ID.duplicated().any():raise ValueError('A detection belongs to more than one event')
    if not set(features.EVENT_ID).issubset(set(events.EVENT_ID)) or len(features)!=3*len(events):
        raise ValueError('Incomplete event feature grid')
    for row in links.itertuples():
        event,comparison=event_map.loc[row.EVENT_ID],comparison_map.loc[row.DETECTION_ID]
        if comparison.STATUS!='detected' or not all(comparison[k]==event[k] for k in ('CUSTOMER_ID','TRANSACTIONCURRENCY','CONFIG_ID')):
            raise ValueError('Foreign or unqualified detection link')
    member_pairs=set(zip(links.EVENT_ID,links.DETECTION_ID))
    for row in features.to_dict('records'):
        if row['METRIC'] not in {'ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE'}:
            raise ValueError('Unknown feature metric')
        if row['DETECTION_ID'] not in comparison_map.index:raise ValueError('Missing feature source')
        source=comparison_map.loc[row['DETECTION_ID']];event=event_map.loc[row['EVENT_ID']]
        if not all(row[k]==source[k]==event[k] for k in ('CUSTOMER_ID','TRANSACTIONCURRENCY')):
            raise ValueError('Foreign feature source')
        if not all(row[k]==source[k] for k in ('REFERENCE_START','BOUNDARY','COMPARISON_END')):
            raise ValueError('Feature dates differ from source comparison')
        average=row['METRIC']=='AVGORDERNETVALUE'
        if source.METRIC!=('ORDERCOUNT' if average else row['METRIC']):raise ValueError('Feature/source metric mismatch')
        if row['ANCHOR_STATUS']=='detected' and (row['EVENT_ID'],row['DETECTION_ID']) not in member_pairs:
            raise ValueError('Feature is not a qualifying member of its event')
        for key,source_key in [('REFERENCE_VALUE','REFERENCE_AVERAGE' if average else 'REFERENCE_MEAN'),
                               ('COMPARISON_VALUE','COMPARISON_AVERAGE' if average else 'COMPARISON_MEAN')]:
            left,right=row[key],source[source_key]
            if not ((pd.isna(left) and pd.isna(right)) or (pd.notna(left) and pd.notna(right) and left==right)):
                raise ValueError('Feature values differ from their source')
    if not set(cases.EVENT_ID.dropna()).issubset(set(events.EVENT_ID)):raise ValueError('Unknown reviewed event')
    return True


def probe_type(type_row, event, features, comparisons, links):
    """Bounded development aid, not a Phase 5 all-event classifier."""
    metric=type_row['METRIC'];rule=json.loads(type_row['RULE_JSON'])
    result=dict(TYPE_ID=type_row.name if type_row.name in {'ACT_UP','ACT_DOWN','ACT_ZERO','VAL_UP','VAL_DOWN'} else type_row.get('TYPE_ID'),
        EVENT_ID=event.EVENT_ID,OUTCOME='indeterminate',REASON='required_feature_unavailable',
        DETECTION_ID=None,REFERENCE_START=None,BOUNDARY=None,COMPARISON_END=None,
        REFERENCE_VALUE=None,COMPARISON_VALUE=None,QUALITY_RESTRICTION=None,
        EMPIRICAL_SCOPE='EUR_example_only' if event.TRANSACTIONCURRENCY=='EUR' else 'GBP_not_established',
        FOLLOWUP_STATUS=None)
    if event.TRANSACTIONCURRENCY not in type_row['CURRENCIES'].split(';'):
        return {**result,'OUTCOME':'not_applicable','REASON':'currency_outside_definition'}
    selected=features.loc[features.EVENT_ID.eq(event.EVENT_ID)&features.METRIC.eq(metric)]
    if len(selected)>1:raise ValueError('Duplicate event metric')
    if selected.empty:return result
    feature=selected.iloc[0]
    for key in ('DETECTION_ID','REFERENCE_START','BOUNDARY','COMPARISON_END','REFERENCE_VALUE','COMPARISON_VALUE','QUALITY_RESTRICTION','FOLLOWUP_STATUS'):
        result[key]=feature[key]
    if feature.ANCHOR_STATUS=='unassessable' or pd.isna(feature.REFERENCE_VALUE) or pd.isna(feature.COMPARISON_VALUE):
        return {**result,'REASON':'required_comparison_evidence_unavailable'}
    if feature.ANCHOR_STATUS in {'no_detection','detected_other_event'}:
        return {**result,'OUTCOME':'criteria_not_met','REASON':'no_qualifying_member_for_this_dimension; no_absence_of_change_claim'}
    sources=comparisons.loc[comparisons.DETECTION_ID.eq(feature.DETECTION_ID)]
    if len(sources)!=1:raise ValueError('Missing or duplicate comparison source')
    source=sources.iloc[0]
    if not all(source[k]==event[k] for k in ('CUSTOMER_ID','TRANSACTIONCURRENCY')):
        raise ValueError('Foreign comparison')
    if not links.loc[links.EVENT_ID.eq(event.EVENT_ID),'DETECTION_ID'].eq(source.DETECTION_ID).any():
        raise ValueError('Unlinked comparison cannot qualify this event')
    if source.STATUS!='detected' or source.METRIC!=metric or not all(source[k]==True for k in ('EVIDENCE_MET','VARIABILITY_MET','MAGNITUDE_MET')):
        raise ValueError('Inconsistent qualifying source')
    matched=source.DIRECTION==rule['direction']
    if 'comparison_orders_eq' in rule:
        if pd.isna(source.COMPARISON_ORDERS):return {**result,'REASON':'comparison_order_count_missing'}
        matched=matched and source.COMPARISON_ORDERS==rule['comparison_orders_eq']
    return {**result,'OUTCOME':'criteria_met' if matched else 'criteria_not_met',
            'REASON':'documented_conditions_met' if matched else 'direction_or_zero_condition_not_met'}


def window_relation(features):
    qualifying=features.loc[features.ANCHOR_STATUS.eq('detected') & features.METRIC.isin(['ORDERCOUNT','TOTALORDERNETVALUE'])]
    if len(qualifying)<2:return 'single_qualifying_dimension'
    return 'same_comparison_windows' if len(qualifying[['REFERENCE_START','BOUNDARY','COMPARISON_END']].drop_duplicates())==1 else 'different_comparison_windows'


def case_bindings(cases, codebook_hash, evidence_hash):
    result=cases.copy()
    collection_hash=canonical_hash(cases.sort_values('CASE_ID').where(cases.notna(),None).to_dict('records'))
    result['REVIEW_BINDING']=[canonical_hash(dict(case=row,codebook=codebook_hash,evidence=evidence_hash,collection=collection_hash))
                            for row in cases.where(cases.notna(),None).to_dict('records')]
    return result


def reconcile_reviews(bound_cases, reviews):
    fields=['CASE_ID','REVIEW_BINDING','STATUS','NOTES','REVIEWER']
    history=pd.DataFrame(reviews,columns=fields)
    if not history.empty:
        if history[fields].isna().any().any() or history.duplicated(['CASE_ID','REVIEW_BINDING']).any():
            raise ValueError('Incomplete or duplicate Phase 4 review')
        if not history.STATUS.isin(['confirmed','needs_revision']).all():raise ValueError('Unknown review disposition')
        if not history.NOTES.str.strip().ne('').all() or not history.REVIEWER.str.strip().ne('').all():
            raise ValueError('Substantive notes and reviewer required')
    current=bound_cases.copy();statuses=[];notes=[]
    for row in bound_cases.itertuples():
        matches=history.loc[history.CASE_ID.eq(row.CASE_ID)&history.REVIEW_BINDING.eq(row.REVIEW_BINDING)]
        statuses.append(matches.iloc[0].STATUS if len(matches) else 'stale' if history.CASE_ID.eq(row.CASE_ID).any() else 'pending')
        notes.append(matches.iloc[0].NOTES if len(matches) else None)
    current['PHASE4_REVIEW_STATUS']=statuses;current['PHASE4_REVIEW_NOTES']=notes
    return current,history


def completion_phase4(cases, researcher_confirmed, final_review_supported, technical_verified, roundtrip_verified):
    reviewed=not cases.empty and cases.PHASE4_REVIEW_STATUS.eq('confirmed').all()
    definitions=bool(final_review_supported)
    rows=[('purpose_and_perspective',True),('assessable_definitions',technical_verified),
          ('combinations_and_conflicts',technical_verified),('insufficient_and_unrepresented_cases',reviewed),
          ('final_development_review_no_unresolved_contradictions',reviewed and definitions),
          ('versioned_implementation_ready_handoff',technical_verified and roundtrip_verified and reviewed and definitions)]
    return pd.DataFrame([dict(CRITERION=name,SUPPORTED=bool(support),
        REVIEWED_AND_SUPPORTED=bool(support and researcher_confirmed),
        RESTRICTION='Development on EUR example evidence; independent evaluation remains reserved') for name,support in rows])


# In[4]:


def read_selected_typed(stem, customer_field, customer_ids):
    """Predicate loading of approved selected development evidence, never held-out rows."""
    stem=Path(stem)
    for suffix in ('.csv','.parquet','.schema.json'):reject_symlink_path(stem.with_suffix(suffix))
    schema=pq.read_schema(stem.with_suffix('.parquet'))
    if json.loads(stem.with_suffix('.schema.json').read_text())!=schema_description(schema):
        raise ValueError('Canonical schema changed: '+stem.name)
    table=pq.read_table(stem.with_suffix('.parquet'),filters=[(customer_field,'in',sorted(customer_ids))])
    frame=table.to_pandas()
    for field in table.schema:
        if (field.metadata or {}).get(b'logical_type')==b'decimal-text':
            frame[field.name]=frame[field.name].map(lambda v: None if pd.isna(v) else Decimal(v))
    if not set(frame[customer_field]).issubset(customer_ids):raise ValueError('Parquet selection boundary failed')
    return frame


def load_selected_context(data_dir, cases, manifest):
    require_development({'selected_cases':cases},manifest)
    ids=set(cases.CUSTOMER_ID);data_dir=Path(data_dir)
    profiles=read_selected_typed(data_dir/'processed/001_customer_monthly_profiles','CUSTOMER_ID',ids)
    quality=read_selected_typed(data_dir/'processed/phase2_quality/current/monthly_quality','CUSTOMER_ID',ids)
    orders=read_selected_typed(data_dir/'interim/001_order_header_data','SOLDTOPARTY',ids)
    eligibility=read_selected_typed(data_dir/'processed/phase2_quality/current/order_eligibility','CUSTOMER_ID',ids)
    require_development({'profiles':profiles,'quality':quality,'eligibility':eligibility},manifest)
    for frame,key in [(profiles,['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']),
                      (quality,['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']),
                      (orders,['SALESORDER']),(eligibility,['SALESORDER'])]:
        if frame[key].isna().any().any() or frame.duplicated(key).any():raise ValueError('Duplicate selected context key')
    keys=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
    if set(map(tuple,profiles[keys].values))!=set(map(tuple,quality[keys].values)):
        raise ValueError('Selected profile/quality keys differ')
    if set(orders.SALESORDER)!=set(eligibility.SALESORDER):raise ValueError('Selected order/eligibility keys differ')
    for frame in (orders,eligibility):frame['SALESORDER']=frame.SALESORDER.astype('string')
    orders=orders.merge(eligibility,on='SALESORDER',validate='one_to_one')
    if not orders.SOLDTOPARTY.eq(orders.CUSTOMER_ID).all():raise ValueError('Order customer mismatch')
    profiles=profiles.merge(quality,on=keys,validate='one_to_one')
    return profiles,orders,quality


def load_phase4_inputs(data_dir, output_dir, expected_run):
    from config.publication_integrity import source_identity_matches
    data_dir,output_dir=Path(data_dir),Path(output_dir);root=data_dir.parent.parent
    current=output_dir/'phase3/current';reusable=data_dir/'processed/phase3_evidence/current'
    manifest_entries=verify_manifest(current);read_typed(current/'artifacts/artifact_manifest')
    record_path=current/'run_record.json';record=json.loads(record_path.read_text())
    if record.get('run_id')!=expected_run or not all(record.get(k) for k in ('phase_complete','review_confirmed','roundtrip_verified')):
        raise ValueError('Expected reviewed and verified Phase 3 publication')
    expected_reusable={str((reusable/(name+suffix)).relative_to(root))
        for name in ('comparisons','events','event_links','feature_evidence','cases') for suffix in ('.csv','.parquet','.schema.json')}
    expected_reusable|={str((reusable/name).relative_to(root)) for name in ('run_reference.json','detection_specification.json')}
    references=record['reusable_artifacts']
    if len(references)!=len(expected_reusable) or {r['FILE'] for r in references}!=expected_reusable:
        raise ValueError('Unexpected Phase 3 reusable artifact set')
    verify_fingerprints(root,references)
    canonical={str((data_dir/(name+suffix)).relative_to(root)) for name in (
        'interim/001_order_header_data','processed/001_customer_monthly_profiles',
        'processed/phase2_quality/current/monthly_quality','processed/phase2_quality/current/order_eligibility',
        'interim/phase1_evidence/current/evidence_manifest') for suffix in ('.csv','.parquet','.schema.json')}
    expected_inputs=canonical|{str((data_dir/'interim/phase1_evidence/current/evidence_record.json').relative_to(root))}
    expected_inputs|={str((output_dir/phase/'current/run_record.json').relative_to(root)) for phase in ('phase1','phase2')}
    expected_inputs|={'docs/project/bachelor_thesis_project_plan.md','docs/framework/fuucce_framework.md',
                     'docs/project/data_description.md','docs/project/notebook_template.md'}
    if len(record['input_files'])!=len(expected_inputs) or {r['FILE'] for r in record['input_files']}!=expected_inputs:
        raise ValueError('Unexpected Phase 3 upstream input set')
    verify_fingerprints(root,record['input_files'])
    fingerprint_inputs=[dict(FILE=r['FILE'],SHA256=r['SHA256']) for r in record['input_files']+references]
    fingerprint_inputs.append(dict(FILE=str(record_path.relative_to(root)),SHA256=sha256_file(record_path)))
    fingerprint_inputs.extend(dict(FILE=str((current/r['FILE']).relative_to(root)),SHA256=r['SHA256']) for r in manifest_entries)
    for phase in ('phase2','phase3'):
        phase_record=record if phase=='phase3' else json.loads((output_dir/'phase2/current/run_record.json').read_text())
        source=Path(phase_record['source_notebook'])
        if source.is_absolute() or '..' in source.parts or source.suffix!='.ipynb':raise ValueError('Invalid upstream source reference')
        reject_symlink_path(root/source)
        if not source_identity_matches(root, root/source, 'authored', source_fingerprint(root/source), phase_record['source_notebook_sha256']):
            raise ValueError('Upstream authored source changed: '+phase)
        fingerprint_inputs.append(dict(FILE=str(source),SHA256=sha256_file(root/source)))
        if phase=='phase2' and phase_record['run_id']!=record['phase2_run_id']:raise ValueError('Phase 2 run identity mismatch')
    reference=json.loads((reusable/'run_reference.json').read_text())
    if reference.get('run_id')!=expected_run or reference.get('config_id')!=record['config_id'] or not reference.get('phase_complete'):
        raise ValueError('Reusable run reference mismatch')
    spec=json.loads((reusable/'detection_specification.json').read_text())
    if spec['config_id']!=record['config_id'] or spec['configuration']!=record['configuration']:
        raise ValueError('Specification and run configuration differ')
    manifest=read_typed(data_dir/'interim/phase1_evidence/current/evidence_manifest')
    phase2=json.loads((output_dir/'phase2/current/run_record.json').read_text())
    phase1=json.loads((output_dir/'phase1/current/run_record.json').read_text())
    evidence_record=json.loads((data_dir/'interim/phase1_evidence/current/evidence_record.json').read_text())
    if phase1['run_id']!=record['phase1_run_id'] or evidence_record!=phase2['evidence_record'] or evidence_record!=phase1['evidence_record']:
        raise ValueError('Original reservation provenance changed')
    if 'PRIOR_EXPOSURE_RECORDED' in manifest and (manifest.ROLE.eq('evaluation') & manifest.PRIOR_EXPOSURE_RECORDED).any():
        raise ValueError('Reserved customers have prior exposure')
    allowed=require_development({},manifest)
    tables={}
    for name in ('events','cases','feature_evidence','comparisons'):
        metadata=pq.read_table(reusable/(name+'.parquet'),columns=['CUSTOMER_ID']).to_pandas()
        require_development({name:metadata},manifest)
        tables[name]=read_typed(reusable/name)
    tables['event_links']=read_typed(reusable/'event_links')
    validate_evidence(tables,manifest)
    tables['phase3_review_history']=read_typed(current/'tables/case_review_reconciliation')
    tables['processing_summary']=read_typed(current/'tables/processing_summary')
    start,end=pd.Timestamp(record['observation_start']),pd.Timestamp(record['observation_end_exclusive'])
    if start+pd.DateOffset(months=24)!=end:raise ValueError('Observation interval changed')
    return dict(tables=tables,manifest=manifest,specification=spec,record=record,
                input_files=fingerprint_inputs,start=start,end=end,root=root)


def publish_phase4(data_dir, output_dir, tables, figures, record, report_text):
    data_dir,output_dir=Path(data_dir),Path(output_dir);root=data_dir.parent.parent
    parent=output_dir/'phase4';reject_symlink_path(parent);parent.mkdir(parents=True,exist_ok=True)
    validate_codebook(tables['codebook'])
    with TemporaryDirectory(prefix='.phase4-run-',dir=parent) as temporary:
        stage=Path(temporary);current=stage/'current';reusable=stage/'reusable'
        current.mkdir();reusable.mkdir();roundtrips=[]
        for name,frame in tables.items():
            clean=frame.copy().replace({'':None})
            roundtrips.append(export_typed(clean,current/'tables'/name,schema_for(clean)))
        trips=pd.DataFrame(roundtrips)
        export_typed(trips,current/'tables/roundtrip_validation',schema_for(trips))
        checks=completion_phase4(tables['cases'],record['review_confirmed'],record['final_review_supported'],record['technical_verified'],True)
        export_typed(checks,current/'tables/completion_checklist',schema_for(checks))
        released=bool(checks.REVIEWED_AND_SUPPORTED.all())
        published={**record,'roundtrip_verified':True,'phase_complete':released,'released_for_phase5':released,
            'codebook_status':'released_for_phase5' if released else 'provisional_development',
            'final_evaluation_released':False}
        for name,figure in figures.items():
            target=current/'figures'/f'{name}.png';target.parent.mkdir(exist_ok=True)
            figure.savefig(target,dpi=150,bbox_inches='tight')
        overview=taxonomy_overview(tables,published)
        codebook_text=codebook_markdown(tables['codebook'],published)
        handoff=phase5_handoff(tables,published)
        for name,text in [('taxonomy_overview.md',overview),('type_codebook.md',codebook_text),('phase5_handoff.md',handoff)]:
            (current/name).write_text(text,encoding='utf-8');(reusable/name).write_text(text,encoding='utf-8')
        reusable_names=[name for name in ('codebook','parameters','relationships','cases','case_probes','combinations',
            'type_examples','analyst_case_reviews','decisions','revisions','iterations','review_history','scope_restrictions') if name in tables]
        for name in reusable_names:
            for suffix in ('.csv','.parquet','.schema.json'):
                shutil.copy2(current/'tables'/(name+suffix),reusable/(name+suffix))
        reference={k:published[k] for k in ('run_id','phase3_run_id','codebook_version','codebook_hash','codebook_status','released_for_phase5','final_evaluation_released')}
        (reusable/'run_reference.json').write_text(json.dumps(reference,indent=2)+'\n')
        published['reusable_artifacts']=[dict(FILE=str((data_dir/'processed/phase4_taxonomy/current'/p.name).relative_to(root)),
            BYTES=p.stat().st_size,SHA256=sha256_file(p)) for p in sorted(reusable.iterdir())]
        (current/'run_record.json').write_text(json.dumps(published,indent=2,default=str)+'\n')
        report_text+='\n## Completion checklist\n```\n'+checks.to_string(index=False)+'\n```\n'
        report_text+='\nPhase completion and Phase 5 release: '+str(released)+'. Final evaluation remains reserved.\n'
        (current/'phase4_report.md').write_text(report_text,encoding='utf-8')
        manifest=pd.DataFrame([dict(FILE=p.relative_to(current).as_posix(),KIND=p.suffix.lstrip('.'),
            BYTES=p.stat().st_size,SHA256=sha256_file(p)) for p in sorted(current.rglob('*')) if p.is_file()])
        export_typed(manifest,current/'artifacts/artifact_manifest',schema_for(manifest))
        verify_manifest(current);verify_fingerprints(root,record['input_files'])
        if record.get('source_notebook') and source_fingerprint(root/record['source_notebook'])!=record['source_notebook_sha256']:
            raise ValueError('Phase 4 authored source changed during execution; restart and rerun')
        publish_targets([(reusable,data_dir/'processed/phase4_taxonomy/current'),(current,parent/'current')])
    return parent/'current',published


# In[5]:


def parameter_table(specification):
    cfg=specification['configuration'];rows=[]
    settings=[('window_months',cfg['window_months'],'months','==','Complete adjacent reference and comparison windows'),
        ('variability_multiplier',cfg['variability_multiplier'],'AAD multiplier','>','Strict absolute contrast exceedance'),
        ('relative',cfg['relative'],'fraction','>=','Absolute relative contrast only for positive reference at/above floor'),
        ('count_absolute',cfg['count_absolute'],'orders/month','>=','Absolute contrast'),
        ('reference_active_months',cfg['reference_active_months'],'active months','>=','Reference support'),
        ('reference_orders_count',cfg['reference_orders_count'],'orders','>=','Count reference support'),
        ('reference_orders_money',cfg['reference_orders_money'],'orders','>=','Money reference support')]
    for currency in ('EUR','GBP'):
        settings.extend([(f'money_absolute:{currency}',cfg['money_absolute'][currency],currency+'/month','>=','Separate nominal currencies; no FX equivalence'),
            (f'relative_floor:{currency}',cfg['relative_floor'][currency],currency+'/month','>=','Relative comparison valid only above positive floor')])
    settings.extend([('relative_floor:ORDERCOUNT',cfg['relative_floor']['ORDERCOUNT'],'orders/month','>=','Positive reference floor'),
                     ('ACT_ZERO_comparison_orders',0,'orders','==','New subtype boundary; no added duration parameter')])
    for key,value,unit,operator,reason in settings:
        rows.append(dict(PARAMETER_ID=key,VALUE=str(value),UNIT=unit,OPERATOR=operator,
            STATUS='researcher_approved_subtype_boundary' if key.startswith('ACT_ZERO') else 'inherited_accepted_phase3',
            RATIONALE=reason,CONFIG_ID=specification['config_id']))
    return pd.DataFrame(rows)


def codebook_fingerprint(book, specification, version):
    validate_codebook(book)
    return canonical_hash(dict(version=version,definitions=book.where(book.notna(),None).to_dict('records'),
        parameters=parameter_table(specification).to_dict('records'),relationships=type_relationships(book).to_dict('records'),
        upstream_specification=specification))


def select_development_cases(original, events, additional_customers):
    if original.CASE_ID.isna().any() or not original.CASE_ID.is_unique:
        raise ValueError('Invalid original case identities')
    rows=[]
    if len(set(additional_customers))!=len(additional_customers):raise ValueError('Duplicate requested additional customer')
    for customer in additional_customers:
        candidates=events.loc[events.CUSTOMER_ID.eq(customer)&~events.EVENT_ID.isin(original.EVENT_ID.dropna())]
        if len(candidates)!=1:
            raise ValueError('Select one explicit development event for each additional customer')
        event=candidates.iloc[0]
        rows.append(dict(CASE_ID='p4-case-'+canonical_hash(event.EVENT_ID)[:24],CUSTOMER_ID=customer,
            TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY,EVENT_ID=event.EVENT_ID,
            SELECTION_GROUP='phase4_targeted_addition',SELECTION_REASON='Targeted increase case: '+event.DIRECTIONS,
            SOURCE='automatic',REVIEW_STATUS=event.REVIEW_STATUS,REVIEW_NOTES=None,MANUAL_OBSERVATION=None))
    selected=pd.concat([original,pd.DataFrame(rows,columns=original.columns)],ignore_index=True)
    selected['PHASE3_CASE_ID']=[row.CASE_ID if row.CASE_ID in set(original.CASE_ID) else None for row in selected.itertuples()]
    selected['PHASE4_SELECTION_REASON']=[
        'Reuse reviewed Phase 3 development collection, including history/manual cases' if cid in set(original.CASE_ID)
        else 'Accepted additional increase case; inspect activity/value distinction and available follow-up'
        for cid in selected.CASE_ID]
    return selected


def development_probes(cases, book, evidence):
    validate_codebook(book);rows=[]
    for case in cases.itertuples():
        for type_id,type_row in book.set_index('TYPE_ID').iterrows():
            if pd.isna(case.EVENT_ID):
                result=dict(TYPE_ID=type_id,EVENT_ID=None,OUTCOME='not_applicable',
                    REASON='history_review_without_automatic_event; manual_observation_is_separate',
                    DETECTION_ID=None,REFERENCE_START=None,BOUNDARY=None,COMPARISON_END=None,
                    REFERENCE_VALUE=None,COMPARISON_VALUE=None,QUALITY_RESTRICTION=None,
                    EMPIRICAL_SCOPE='EUR_example_only' if case.TRANSACTIONCURRENCY=='EUR' else 'GBP_not_established',FOLLOWUP_STATUS=None)
            else:
                event=evidence['events'].loc[evidence['events'].EVENT_ID.eq(case.EVENT_ID)]
                if len(event)!=1:raise ValueError('Missing selected event')
                result=probe_type(type_row,event.iloc[0],evidence['feature_evidence'],evidence['comparisons'],evidence['event_links'])
            rows.append(dict(CASE_ID=case.CASE_ID,CUSTOMER_ID=case.CUSTOMER_ID,
                             TRANSACTIONCURRENCY=case.TRANSACTIONCURRENCY,**result))
    fields=['CASE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','TYPE_ID','EVENT_ID','OUTCOME','REASON','DETECTION_ID',
            'REFERENCE_START','BOUNDARY','COMPARISON_END','REFERENCE_VALUE','COMPARISON_VALUE','QUALITY_RESTRICTION','EMPIRICAL_SCOPE','FOLLOWUP_STATUS']
    return pd.DataFrame(rows,columns=fields)


def combination_review(probes, book):
    relations=type_relationships(book);rows=[]
    for case_id,group in probes.groupby('CASE_ID',sort=False):
        matches=set(group.loc[group.OUTCOME.eq('criteria_met'),'TYPE_ID']);conflicts=[]
        for relation in relations.itertuples():
            if relation.RELATION=='exclusive' and {relation.TYPE_A,relation.TYPE_B}.issubset(matches):
                conflicts.append(relation.TYPE_A+'/'+relation.TYPE_B)
        display=matches.copy()
        if 'ACT_ZERO' in display:display.discard('ACT_DOWN')
        rows.append(dict(CASE_ID=case_id,MATCHED_LABELS=';'.join(sorted(matches)) or None,
            DISPLAY_LABELS=';'.join(sorted(display)) or None,CONFLICT=bool(conflicts),
            CONFLICT_REASON=';'.join(conflicts) or None,
            ASSESSABILITY='partial' if group.OUTCOME.eq('indeterminate').any() else 'no_event' if group.OUTCOME.eq('not_applicable').all() else 'assessable'))
    return pd.DataFrame(rows,columns=['CASE_ID','MATCHED_LABELS','DISPLAY_LABELS','CONFLICT','CONFLICT_REASON','ASSESSABILITY'])


def coverage_table(events,cases,features):
    rows=[];selected=set(cases.EVENT_ID.dropna())
    for (metrics,directions,currency),group in events.groupby(['METRICS','DIRECTIONS','TRANSACTIONCURRENCY'],sort=True):
        subset=group.loc[group.EVENT_ID.isin(selected)]
        rows.append(dict(METRICS=metrics,DIRECTIONS=directions,TRANSACTIONCURRENCY=currency,
            EVENT_COUNT=len(group),CUSTOMER_COUNT=group.CUSTOMER_ID.nunique(),CASE_COUNT=len(subset),
            COVERAGE_NOTE='Purposive selection; counts are not population prevalence'))
    return pd.DataFrame(rows,columns=['METRICS','DIRECTIONS','TRANSACTIONCURRENCY','EVENT_COUNT','CUSTOMER_COUNT','CASE_COUNT','COVERAGE_NOTE'])


def type_examples(probes,cases):
    rows=[]
    for probe in probes.itertuples():
        case=cases.loc[cases.CASE_ID.eq(probe.CASE_ID)].iloc[0]
        rows.append(dict(TYPE_ID=probe.TYPE_ID,CASE_ID=probe.CASE_ID,EVENT_ID=probe.EVENT_ID,
            RELATION='provisional_support' if probe.OUTCOME=='criteria_met' else 'counterexample_or_boundary' if probe.OUTCOME=='criteria_not_met' else probe.OUTCOME,
            REASON=probe.REASON,PHASE4_REVIEW_STATUS=case.PHASE4_REVIEW_STATUS,
            LIMITATION='Provisional software probe; becomes reviewed support only after current case examination'))
    return pd.DataFrame(rows,columns=['TYPE_ID','CASE_ID','EVENT_ID','RELATION','REASON','PHASE4_REVIEW_STATUS','LIMITATION'])


def decision_record():
    decisions=[
        ('D01','Two dimensions and compatible directional labels','Composite labels for every combination','Avoid combinatorial proliferation; retain interpretable activity/value distinctions'),
        ('D02','Actual per-feature windows; event-scope combinations','Treat all event members as simultaneous','Shared event membership is not proof of identical comparison windows or exact onset'),
        ('D03','Investigate ACT_ZERO as ACT_DOWN subtype','Only a magnitude descriptor','Zero eligible orders is a distinct observed boundary; no follow-up or churn requirement'),
        ('D04','Average remains descriptive','Independent average type family','No justified type-specific support or magnitude rule; avoid false independent evidence'),
        ('D05','EUR empirical scope; two targeted additions','General currency/ERP applicability','Example monetary randomization and missing GBP support limit inference'),
        ('D06','Conceptual rules fixed in Phase 4','Resolve type meanings in Phase 5 code','No new numerical calibration parameter required by the accepted core'),
    ]
    return pd.DataFrame([dict(DECISION_ID=i,DATE='2026-12-12',ITERATION_ID='C2E-01',
        PREVIOUS_OPTION=old,DECISION=decision,RATIONALE=why,STATUS='researcher_accepted_starting_design',
        PROVENANCE='Researcher accepted recommendations C1-C6 in chat; not a completed empirical iteration',
        AFFECTED_TYPES='ACT_UP;ACT_DOWN;ACT_ZERO;VAL_UP;VAL_DOWN',REASSESSMENT='Current case review required before freeze')
        for i,decision,old,why in decisions])


def context_reconciliation(profiles, orders):
    rows=[]
    for row in profiles.itertuples():
        group=orders.loc[orders.SOLDTOPARTY.eq(row.CUSTOMER_ID)&orders.TRANSACTIONCURRENCY.eq(row.TRANSACTIONCURRENCY)
            &orders.SALESORDERDATE.ge(row.PERIODSTART)&orders.SALESORDERDATE.lt(row.PERIODSTART+pd.DateOffset(months=1))]
        eligible=group.loc[group.ELIGIBILITY.eq('eligible')]
        count_ok=pd.isna(row.ORDERCOUNT) or int(row.ORDERCOUNT)==len(eligible)
        amounts=list(eligible.TOTALNETAMOUNT)
        with localcontext() as ctx:
            ctx.prec=100
            total=sum(amounts,Decimal(0)) if all(pd.notna(v) for v in amounts) else None
        money_ok=pd.isna(row.TOTALORDERNETVALUE) or (total is not None and row.TOTALORDERNETVALUE==total)
        rows.append(dict(CUSTOMER_ID=row.CUSTOMER_ID,PERIODSTART=row.PERIODSTART,TRANSACTIONCURRENCY=row.TRANSACTIONCURRENCY,
            PASSED=bool(count_ok and money_ok),REASON='Available canonical count/total reconciled; unavailable measures remain unavailable'))
    result=pd.DataFrame(rows,columns=['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY','PASSED','REASON'])
    if not result.empty and not result.PASSED.all():raise ValueError('Selected monthly evidence does not reconcile with eligible orders')
    return result


def revision_table(revisions):
    fields=['REVISION_ID','FROM_VERSION','TO_VERSION','PREVIOUS_DEFINITION','IDENTIFIED_WEAKNESS',
            'NEW_DEFINITION','RATIONALE','AFFECTED_TYPES','AFFECTED_CASES','ASSIGNMENT_IMPACT',
            'REASSESSMENT_STATUS','CONFIRMATION_STATUS']
    for row in revisions:
        if set(row)!=set(fields) or any(not isinstance(row[k],str) or not row[k].strip() for k in fields):
            raise ValueError('Revision requires definitions, rationale, impact and explicit reassessment')
        if row['FROM_VERSION']==row['TO_VERSION']:raise ValueError('Meaning changes require a new version')
        if row['CONFIRMATION_STATUS'] not in {'proposed','confirmed','rejected'}:
            raise ValueError('Unknown revision disposition')
        if row['REASSESSMENT_STATUS'] not in {'pending','completed','not_required'}:
            raise ValueError('Unknown reassessment status')
        if row['CONFIRMATION_STATUS']=='rejected' and row['REASSESSMENT_STATUS']!='not_required':
            raise ValueError('Rejected proposal is not an applied revision')
    table=pd.DataFrame(revisions,columns=fields)
    if table.REVISION_ID.duplicated().any():raise ValueError('Duplicate revision ID')
    return table


def assessment_binding(cases, codebook_hash, library_hash, revisions=None):
    return canonical_hash(dict(codebook=codebook_hash,library=library_hash,
        cases=cases[['CASE_ID','REVIEW_BINDING']].sort_values('CASE_ID').to_dict('records'),
        revisions=[] if revisions is None else revisions.to_dict('records')))


def library_fingerprint(path):
    notebook=json.loads(Path(path).read_text())
    return canonical_hash([''.join(cell['source']) for cell in notebook['cells']
        if 'phase4-library' in cell.get('metadata',{}).get('tags',[])])


def final_review_supported(summaries, expected_binding, current_binding, revisions, version):
    required={'purpose_and_scope','interpretive_value_and_type_boundaries','evidence_and_counterexamples',
        'combinations_conflicts_and_uncovered_cases','revision_reassessment_no_unresolved_contradictions',
        'phase5_readiness_and_restrictions'}
    if set(summaries)!=required or not all(isinstance(v,str) and bool(v.strip()) for v in summaries.values()):return False
    if not expected_binding or expected_binding!=current_binding:return False
    # Proposed changes block release; rejected proposals remain historical, unapplied.
    if not revisions.empty:
        revision_table(revisions.to_dict('records'))
        if revisions.CONFIRMATION_STATUS.eq('proposed').any():return False
        applied=revisions.loc[revisions.CONFIRMATION_STATUS.eq('confirmed')]
        if not applied.empty:
            if not applied.REASSESSMENT_STATUS.eq('completed').all() or applied.TO_VERSION.iloc[-1]!=version:return False
            if applied.TO_VERSION.duplicated().any():return False
            for previous,current in zip(applied.to_dict('records'),applied.to_dict('records')[1:]):
                if previous['TO_VERSION']!=current['FROM_VERSION']:return False
    return True


def review_draft_table(cases, drafts, codebook_hash, phase3_run):
    fields=['CASE_ID','SOURCE_RUN_ID','SOURCE_REVIEW_BINDING','CODEBOOK_HASH','PHASE3_RUN_ID',
            'RECOMMENDED_TYPES','NOTES','AUTHOR','STATUS']
    for row in drafts:
        if set(row)!=set(fields) or any(pd.isna(row[k]) or not str(row[k]).strip()
                                       for k in set(fields)-{'RECOMMENDED_TYPES'}):
            raise ValueError('Incomplete analyst review provenance or notes')
        if row['CODEBOOK_HASH']!=codebook_hash or row['PHASE3_RUN_ID']!=phase3_run:
            raise ValueError('Analyst drafts need re-examination for the current codebook/evidence')
        if row['STATUS']!='analyst_reviewed_pending_researcher':
            raise ValueError('Analyst draft cannot assert researcher confirmation')
    table=pd.DataFrame(drafts,columns=fields)
    if table.CASE_ID.duplicated().any():raise ValueError('Duplicate analyst case draft')
    if not table.empty and set(table.CASE_ID)!=set(cases.CASE_ID):
        raise ValueError('Analyst drafts must cover exactly the current collection or be empty')
    return table


def review_template_for(cases, drafts):
    template=cases[['CASE_ID','REVIEW_BINDING']].merge(drafts[['CASE_ID','NOTES']],on='CASE_ID',how='left',validate='one_to_one')
    template['STATUS']='pending'
    template['REVIEWER']=None
    return template[['CASE_ID','REVIEW_BINDING','STATUS','NOTES','REVIEWER']]


# In[6]:


def taxonomy_overview(tables,record):
    lines=['# Taxonomy overview',f"Version: `{record['codebook_version']}`; status: `{record.get('codebook_status','provisional_development')}`.",
        'Purpose: distinguish observable event-level ordering-activity and recorded-net-value changes for the researcher and thesis readers.',
        'Object: an event in one customer-currency history. Meta-characteristic: differences in behavioural dimensions between documented reference and subsequent periods at the focal wholesaler.',
        'ACT_UP / ACT_DOWN describe ordering rate; ACT_ZERO specialises ACT_DOWN. VAL_UP / VAL_DOWN describe recorded net value per month. Compatible labels coexist at event scope; each retains actual comparison dates.',
        'Average order value, magnitude, timing, concentration and follow-up are descriptors. Missing evidence, review ambiguity and quality restrictions are separate statuses.',
        'Examples are ERP-structured example data. Monetary randomization does not preserve monetary trends outside the transformed examples. Empirical support is EUR-only; GBP adequacy is not established.',
        'The structure adapts Nickerson et al. (2013) and Kundisch et al. (2022). It is deliberately non-exhaustive; no theoretical saturation, general detection performance or demonstrated stakeholder usefulness is claimed.',
        'The zero subtype marks absence of eligible orders in a complete comparison window, not churn. Same-window descriptions require identical actual windows; no exact onset or uninterrupted persistence follows.',
        'Counterexamples and uncovered cases remain visible; no undefined Other category forces a label. Phase 4 probes selected development cases only.']
    return '\n\n'.join(lines)+'\n'


def codebook_markdown(book,record):
    lines=['# Type codebook',f"Version: `{record['codebook_version']}`. Hash: `{record['codebook_hash']}`.",
        'Status: '+record.get('codebook_status','provisional_development')+'. Definitions are researcher-approved starting candidates until the current development review is complete.',
        'Assignment uses verified event-member comparisons. Phase 3 evidence, strict AAD exceedance and inclusive magnitude gates are inherited unchanged. A missing relative value for a small/nonpositive reference is not zero; the adopted absolute-only branch remains authoritative.',
        'Four outcomes: criteria_met; criteria_not_met (assessable definition not satisfied, not stability); indeterminate (required evidence unavailable); not_applicable (outside the defined scope or no automatic event for this probe).',
        'Numeric matches do not override event-level quality or review concerns. No additional persistence, average-change or intensity threshold is introduced.']
    for row in book.to_dict('records'):
        lines+=['## '+row['TYPE_ID']+' - '+row['NAME'],row['DEFINITION'],
            '**Boundary:** '+row['DISTINCTION'],
            '**Required evidence:** '+row['EVIDENCE_REQUIREMENT']+'. '+row['WINDOW_POLICY']+'.',
            '**Conditions (conjunction):** `'+row['RULE_JSON']+'`.',
            '**Units:** '+row['UNIT']+'. **Currency applicability:** '+row['CURRENCIES']+'. '+row['EMPIRICAL_SUPPORT_SCOPE']+'.',
            '**Parent:** '+(str(row['PARENT_ID']) if pd.notna(row['PARENT_ID']) else 'none')+'. **Parameters:** '+row['PARAMETER_REFERENCE']+'.',
            '**Rationale:** '+row['RATIONALE']+'. **Sources:** '+row['SOURCES']+'. **Decisions:** '+row['DECISION_IDS']+'.',
            '**Limits:** '+row['LIMITATIONS']+'.']
    lines+=['## Relationships and examples',
        'Opposite directions in the same dimension are exclusive for a defined comparison. Cross-dimension labels are compatible at event scope, including conceptually possible opposite directions that are not established in the current register.',
        'ACT_ZERO entails ACT_DOWN; display the specific subtype once. VAL_DOWN does not follow automatically from ACT_ZERO because it retains its own qualification requirement.',
        'See the accompanying relationships, parameters and type_examples tables for explicit pairs, boundary operators and case-linked provisional examples/counterexamples with review status. These records are development evidence, not independent evaluation labels.',
        'Literature: Nickerson et al. (2013), https://doi.org/10.1057/ejis.2012.26; Kundisch et al. (2022), https://doi.org/10.1007/s12599-021-00723-x. Type meanings and rules are project-specific decisions, not externally validated ERP categories.']
    return '\n\n'.join(lines)+'\n'


def phase5_handoff(tables,record):
    return '\n\n'.join(['# Phase 5 handoff',
        f"Run: `{record['run_id']}`; Phase 3: `{record['phase3_run_id']}`; codebook: `{record['codebook_version']}` / `{record['codebook_hash']}`.",
        'Release status: '+record.get('codebook_status','provisional_development')+'. released_for_phase5='+str(record.get('released_for_phase5',False))+'. A provisional export is inspectable, not permission to treat the codebook as frozen.',
        'Inputs: verified Phase 3 events, comparisons, event_links, feature_evidence and quality provenance; this versioned codebook, parameters, relationships and scope_restrictions. Honour decimal-text metadata; do not infer types or round conditions.',
        'Required source fields: event/customer/currency/config IDs; feature metric/source detection/actual reference-boundary-end dates; corresponding comparison STATUS, DIRECTION, EVIDENCE_MET, VARIABILITY_MET, MAGNITUDE_MET and COMPARISON_ORDERS; event membership links; quality and follow-up restrictions.',
        'Evaluate applicability, required evidence and all explicit conditions. Retain all four outcomes and compatible labels, flag conflicting matches, and display ACT_ZERO without duplicate parent wording. A nonqualifying metric does not establish no change.',
        'Preserve actual per-feature windows. Do not combine differently dated count/total/average values into one identity. Average is anchored descriptive evidence. Full-history B/concentration markers and event-window markers have different scopes.',
        'Numeric agreement and quality concerns are separate. Preserve Phase 3 ambiguity and separate Phase 4 reviews; development probes are not independent reference labels. Descriptions must avoid motives, churn, revenue, exact onset and unproved persistence.',
        'No new numerical calibration is currently deferred. New type meanings or average/persistence thresholds require a new Phase 4 revision and affected-case review, not a hidden implementation choice.',
        'Final preparation/detection/assignment/description freeze and held-out evaluation remain Phase 5/6 work. Reserved histories are unavailable for tuning. Phase 6 retains the separate B-exclusion sensitivity.'])+'\n'


def scope_restrictions():
    rows=[('randomized_money','Monetary example patterns do not establish monetary ranks, trends or economic materiality outside the transformed examples'),
        ('EUR_only_support','Current candidate evidence is EUR-only; GBP rules have no established empirical adequacy'),
        ('reference_support','Sparse/zero references may be unassessable; average-only shifts and activation can be missed'),
        ('timing','6+6 complete-month contrasts and bounded consolidation do not establish exact onset; follow-up is aggregate only'),
        ('quality','B amounts use unknown semantics; extraction timestamp unknown; missing/unknown is not zero'),
        ('dependence','Count, total and average are dependent; overlapping windows and same-customer events are not independent support'),
        ('development','Purposive selected-case checks develop the taxonomy, not prevalence, accuracy or stakeholder usefulness')]
    return pd.DataFrame([dict(RESTRICTION_ID=k,DESCRIPTION=v) for k,v in rows])


def extension_candidates():
    return pd.DataFrame([dict(CANDIDATE=name,STATUS=status,REASON=reason) for name,status,reason in [
        ('Average-order-value change','descriptor_only','No established type-specific evidence/magnitude criteria; not an independent trigger'),
        ('Activation or resumption','conceptual_extension','Zero-reference patterns are not supported by the adopted detector; manual observation is separate'),
        ('Temporary decline or rebound','descriptor_only','Requires explicit linked-event temporal definition; current follow-up does not establish completed duration'),
        ('Persistent change','not_retained','Limited aggregate follow-up cannot establish uninterrupted persistence'),
        ('Single-order-driven change','diagnostic_only','Concentration alone is not evidence that an order explains the event'),
        ('Seasonal/rhythm change','not_retained','Not established by current detector or 24-month evidence')]])


def plot_case_context(case,profiles,features,start,end):
    import matplotlib.pyplot as plt
    history=profiles.loc[profiles.CUSTOMER_ID.eq(case.CUSTOMER_ID)&profiles.TRANSACTIONCURRENCY.eq(case.TRANSACTIONCURRENCY)].sort_values('PERIODSTART')
    fig,axes=plt.subplots(3,1,figsize=(10,6.8),sharex=True)
    for ax,metric,unit in zip(axes,['ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE'],['orders/month',case.TRANSACTIONCURRENCY+'/month',case.TRANSACTIONCURRENCY+'/order']):
        values=[float(v) if pd.notna(v) else float('nan') for v in history[metric]]
        ax.plot(history.PERIODSTART,values,marker='o',markersize=3,linewidth=1)
        selected=features.loc[features.EVENT_ID.eq(case.EVENT_ID)&features.METRIC.eq(metric)] if pd.notna(case.EVENT_ID) else features.iloc[0:0]
        if len(selected)==1:
            feature=selected.iloc[0]
            ax.axvspan(feature.REFERENCE_START,feature.BOUNDARY,color='#83b6d9',alpha=.25)
            ax.axvspan(feature.BOUNDARY,feature.COMPARISON_END,color='#e7b565',alpha=.25)
            ax.set_title(f'{metric}: actual source boundary {feature.BOUNDARY:%Y-%m-%d}; {feature.ANCHOR_STATUS}',fontsize=9)
        else:ax.set_title(metric+'; history/manual review without automatic event',fontsize=9)
        ax.set_ylabel(unit);ax.grid(alpha=.2);ax.set_xlim(start,end)
    fig.suptitle(f'Development example {case.CUSTOMER_ID} / {case.CASE_ID}\nBlue: reference; amber: comparison. Gaps are unavailable, zero-order averages undefined.',fontsize=10)
    fig.tight_layout();return fig


def plot_case_type_matrix(probes):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap,BoundaryNorm
    codes={'criteria_met':0,'criteria_not_met':1,'indeterminate':2,'not_applicable':3}
    pivot=probes.pivot(index='CASE_ID',columns='TYPE_ID',values='OUTCOME')
    fig,ax=plt.subplots(figsize=(8,max(3,len(pivot)*.34)))
    if pivot.empty:
        ax.text(.5,.5,'No selected development cases',ha='center',va='center');ax.axis('off');return fig
    values=[[codes[v] for v in row] for row in pivot.values]
    palette=ListedColormap(['#5291ba','#edf1f4','#e7b565','#999999'])
    picture=ax.imshow(values,cmap=palette,norm=BoundaryNorm([-.5,.5,1.5,2.5,3.5],4),aspect='auto')
    ax.set_xticks(range(len(pivot.columns)),pivot.columns)
    ax.set_yticks(range(len(pivot.index)),pivot.index,fontsize=7)
    fig.colorbar(picture,ax=ax,ticks=range(4)).ax.set_yticklabels(['met','not met','indeterminate','not applicable'])
    ax.set_title('Provisional selected-development criteria probes\nNot independent evaluation or confirmed type support')
    fig.tight_layout();return fig


def show_table(frame, maximum=8):
    from IPython.display import display,Markdown
    display(Markdown(f'Showing {min(len(frame),maximum)} of {len(frame)} rows; full evidence is exported.'))
    display(frame.head(maximum))


def phase4_report(tables,record):
    prefix='outputs/exports/phase4/current/'
    # The configured prefix supports deliberate private copies without exposing workstation paths.
    prefix=record.get('report_prefix',prefix)
    lines=['# Phase 4 taxonomy-development report',
        f"Run `{record['run_id']}`; upstream `{record['phase3_run_id']}`; codebook `{record['codebook_version']}`.",
        'Scope: development on ERP-structured example data, randomized monetary amounts, EUR-only empirical support. No independent evaluation or automatic full-register classification.',
        '## Current development state',
        f"Selected cases: {len(tables['cases'])}; customers: {tables['cases'].CUSTOMER_ID.nunique()}; automatic events: {tables['cases'].EVENT_ID.nunique()}. Phase 4 reviews: "+str(tables['cases'].PHASE4_REVIEW_STATUS.value_counts().to_dict()),
        'Provisional matches are criteria probes, not researcher-confirmed labels. Original Phase 3 review fields and manual observations remain unchanged.',
        '## Scientific interpretation and remaining work',
        'The following summaries are analyst-prepared assessments. Researcher confirmation: '+str(record.get('review_confirmed',False))+'. Per-case provenance is retained in analyst_case_reviews.']
    for topic,text in record.get('final_review_summaries',{}).items():lines.append(topic+': '+(text.strip() or 'Pending researcher examination; no completed judgement claimed.'))
    lines+=['## Required outputs',
        f'[Taxonomy overview]({prefix}taxonomy_overview.md)',f'[Type codebook]({prefix}type_codebook.md)',
        f'[Phase 5 handoff]({prefix}phase5_handoff.md)',
        '## Evidence tables']
    for name,frame in tables.items():lines.append(f'[{name}]({prefix}tables/{name}.csv): {len(frame)} rows')
    lines+=['## Restrictions','No monetary trends outside the transformed examples, churn, motives, realised revenue, exact onset or uninterrupted persistence follow. Same-event labels can use different windows. No detection is not stability. B-exclusion sensitivity remains Phase 6 work.',
        '## Manual review','Inspect every selected case, actual per-feature windows, counterexamples and quality restrictions. Enter binding-specific Phase 4 reviews and final summaries before release. Revisions require affected-case re-examination. No precision/recall/F1 is computed for these development probes.']
    return '\n\n'.join(lines)+'\n'


# ## 4 Execution
#
# ### 4.1 Verify the publication and retain the development boundary - P4.01
#
# The loader verifies the exact approved publication and all upstream inputs before
# reading behavioural evidence. Phase 3 tables must contain development IDs only.
# Only selected development IDs are used in predicate reads of canonical histories.

# In[7]:


from datetime import datetime, timezone
from importlib.metadata import version
from IPython.display import display, Markdown
import matplotlib.pyplot as plt

RUN_ID = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex[:8]
SOURCE_FINGERPRINT = source_fingerprint(SOURCE_NOTEBOOK)
LIBRARY_HASH = library_fingerprint(SOURCE_NOTEBOOK)
inputs = load_phase4_inputs(CONFIG.data_dir, CONFIG.output_dir, EXPECTED_PHASE3_RUN)
evidence = inputs['tables']
book = make_codebook(inputs['specification'])
validate_codebook(book)
BOOK_HASH = codebook_fingerprint(book, inputs['specification'], CODEBOOK_VERSION)
parameters = parameter_table(inputs['specification'])
relationships = type_relationships(book)
display(Markdown(f"Verified Phase 3 run: `{inputs['record']['run_id']}`. Codebook `{CODEBOOK_VERSION}` has its release status determined by the completion checks in Section 8."))
show_table(book[['TYPE_ID','NAME','DIMENSION','PARENT_ID','DEFINITION_STATUS']], PREVIEW_ROWS)
show_table(parameters, PREVIEW_ROWS)


# ### 4.2 Coverage and targeted case collection - P4.03/P4.05
#
# Retain all original case identities, review fields and manual observations. Add only
# CU184014210345 (count-only increase, missing from the previously selected collection)
# and CU532277907562 (money-only increase; the selected money-only case was a decline).
# These additions were accepted by the researcher. They are new Phase 4 cases, not
# retrospectively approved Phase 3 reviews. A third same-window example is not added:
# the existing collection already provides same-window and differing-window contrasts.
#
# The complete event register is used for coverage counts, not full automatic type
# assignment. Selected non-detections are not verified no-change controls. Preserve
# history/manual cases without manufacturing automatic event identities.

# In[8]:


selected = select_development_cases(evidence['cases'], evidence['events'], ADDITIONAL_CUSTOMERS)
require_development({'selected': selected}, inputs['manifest'])
EVIDENCE_HASH = canonical_hash(inputs['input_files'])
selected = case_bindings(selected, canonical_hash([BOOK_HASH, LIBRARY_HASH]), EVIDENCE_HASH)
cases, review_history = reconcile_reviews(selected, CASE_REVIEWS)
revisions = revision_table(REVISION_LOG)
ASSESSMENT_BINDING = assessment_binding(cases, BOOK_HASH, LIBRARY_HASH, revisions)
profiles, orders, quality = load_selected_context(CONFIG.data_dir, cases, inputs['manifest'])
profiles = profiles.loc[profiles.PERIODSTART.ge(inputs['start']) & profiles.PERIODSTART.lt(inputs['end'])].copy()
orders = orders.loc[orders.SALESORDERDATE.ge(inputs['start']) & orders.SALESORDERDATE.lt(inputs['end'])].copy()
context_checks = context_reconciliation(profiles, orders)
coverage = coverage_table(evidence['events'], cases, evidence['feature_evidence'])
show_table(coverage, PREVIEW_ROWS)
show_table(cases[['CASE_ID','CUSTOMER_ID','SOURCE','REVIEW_STATUS','PHASE4_REVIEW_STATUS','REVIEW_BINDING']], PREVIEW_ROWS)
display(Markdown(f'**Current ASSESSMENT_BINDING:** `{ASSESSMENT_BINDING}`'))


# ### 4.3 Provisional selected-case probes and relationships - P4.07-P4.13
#
# The explicit rules reuse qualification of an event-member comparison. This is a
# starting operationalization of directional level changes, not discovery of types
# from trigger groups. No average-type threshold or independent corroboration is added.
#
# Four outcomes are retained per case/type. A history without an automatic event is
# not applicable to this event-level probe; its manual observations remain available
# for conceptual non-coverage review. A qualifying numeric match is not a scientific
# confirmation. ACT_ZERO entails ACT_DOWN; display the specific subtype once.

# In[9]:


probes = development_probes(cases, book, evidence)
combinations = combination_review(probes, book)
selected_event_ids = set(cases.EVENT_ID.dropna())
selected_features = evidence['feature_evidence'].loc[evidence['feature_evidence'].EVENT_ID.isin(selected_event_ids)].copy()
window_rows = []
for event in evidence['events'].itertuples():
    window_rows.append(dict(EVENT_ID=event.EVENT_ID, CUSTOMER_ID=event.CUSTOMER_ID,
        WINDOW_RELATION=window_relation(evidence['feature_evidence'].loc[evidence['feature_evidence'].EVENT_ID.eq(event.EVENT_ID)]),
        SELECTED='selected' if event.EVENT_ID in selected_event_ids else 'register_only'))
window_relations = pd.DataFrame(window_rows, columns=['EVENT_ID','CUSTOMER_ID','WINDOW_RELATION','SELECTED'])
show_table(relationships, PREVIEW_ROWS)
show_table(probes[['CASE_ID','TYPE_ID','OUTCOME','REASON','BOUNDARY','QUALITY_RESTRICTION']], PREVIEW_ROWS)
show_table(combinations, PREVIEW_ROWS)
show_table(window_relations, PREVIEW_ROWS)
FIGURES = {'case_type_matrix': plot_case_type_matrix(probes)}
display(FIGURES['case_type_matrix'])
plt.close(FIGURES['case_type_matrix'])
for case in cases.itertuples():
    figure = plot_case_context(case, profiles, evidence['feature_evidence'], inputs['start'], inputs['end'])
    FIGURES[case.CASE_ID] = figure
    if case.CUSTOMER_ID in ADDITIONAL_CUSTOMERS:
        display(figure)
    plt.close(figure)


# ## 5 Validation of results
#
# ### Structural and current-run checks - P4.11/P4.13
#
# Check codebook consistency, membership, complete selected case/type accounting,
# conflicting labels and selected monthly reconciliation. Passing these software/data
# checks does not establish conceptual validity or independent classification accuracy.
# Standalone tests in setup/tests/test_phase4_contracts.py use invented fixtures;
# no analytic cell or actual customer history is executed by those tests.

# In[10]:


validation = pd.DataFrame([
    dict(CHECK='verified_upstream_and_development_only', PASSED=True),
    dict(CHECK='codebook_and_relationship_consistency', PASSED=validate_codebook(book)),
    dict(CHECK='case_type_accounting', PASSED=len(probes)==len(cases)*len(book)),
    dict(CHECK='no_conflicting_provisional_matches', PASSED=not combinations.CONFLICT.any()),
    dict(CHECK='selected_profile_order_reconciliation', PASSED=bool(not context_checks.empty and context_checks.PASSED.all())),
])
if not validation.PASSED.all():
    raise ValueError('Phase 4 technical invariants failed; inspect validation')
display(validation)
revisions = revision_table(REVISION_LOG)


# ## 6 Findings and decisions
#
# ### Researcher-confirmed development assessment - 2026-12-13
#
# After examination of run `20261213T133403Z-e6113aff` and its full exports, the
# researcher explicitly approved all fourteen case assessments and six scientific
# summaries in chat and requested their binding-specific confirmation in this source.
# `CASE_REVIEWS` records the approved case notes, current bindings and reviewer
# attribution; `FINAL_REVIEW_BINDING` identifies the approved overall assessment.
# D08 records this final decision. D01-D07 retain the preceding design and retention
# decisions as history. Release is determined by the existing completion checks.
#
# Retain ACT_UP, ACT_DOWN, VAL_UP, VAL_DOWN and the ACT_ZERO subtype. No new type,
# threshold or semantic revision is warranted; REVISION_LOG remains empty. Average
# order value, magnitude and follow-up remain descriptors. The fourteen cases include
# twelve automatic events and two history cases without automatic events. All five
# types have supporting development examples; no conflicting combination was found.
# The 70 probes contain 20 met, 38 not-met, two indeterminate and ten not-applicable
# outcomes. Positive counts ACT_DOWN=8, VAL_DOWN=6, ACT_ZERO=2, ACT_UP=2 and VAL_UP=2
# overlap and do not estimate prevalence.
#
# The approved boundaries include monetary qualification without unchanged activity,
# different feature windows within one event, zero activity without monetary
# qualification, sparse monetary evidence, a one-order average, ambiguous rebound,
# unavailable follow-up and manual activity without an automatic event. Preserve these
# restrictions in Phase 5. No churn, motives, exact onset or uninterrupted persistence
# is inferred. EUR example support and unknown B semantics remain explicit; independent
# evaluation and B-exclusion sensitivity remain later work.
#
# ### Review provenance and version control
#
# ANALYST_CASE_REVIEWS preserves the original analyst drafts and the source run
# `20261212T232351Z-6b0273a0`; its pending wording is historical authorship metadata,
# not the current researcher-review status. Current confirmations are separate in
# CASE_REVIEWS and the researcher-review table. The reviewed later run verified the
# missing-parent presentation correction and consistent exports. Type meanings and
# CODEBOOK_VERSION remain unchanged.
#
# Meaningful future revisions require a REVISION_LOG entry with previous/new meaning,
# rationale, affected types/cases, version chain, confirmation and completed
# reassessment. Changed codebook, library, evidence or selection invalidates the
# relevant review bindings. Keep previous reviews as history and reassess affected
# bindings; never bypass the release checks. Unsupported extensions remain separate.
#

# In[11]:


analyst_reviews = review_draft_table(cases, ANALYST_CASE_REVIEWS, BOOK_HASH, inputs['record']['run_id'])
decisions = pd.concat([decision_record(), pd.DataFrame([dict(
    DECISION_ID='D07', DATE='2026-12-13', ITERATION_ID='E2C-01',
    PREVIOUS_OPTION='Revise or extend the five starting candidates after the first run',
    DECISION='Retain all five candidates for continued development',
    RATIONALE='Saved-run review found usable examples, coherent boundaries and no required conceptual change',
    STATUS='researcher_accepted_candidate_retention; final_review_pending',
    PROVENANCE='Researcher accepted the retention recommendation in chat after review of run 20261212T232351Z-6b0273a0',
    AFFECTED_TYPES='ACT_UP;ACT_DOWN;ACT_ZERO;VAL_UP;VAL_DOWN',
    REASSESSMENT='Current case bindings and final scientific summaries still require researcher confirmation')])], ignore_index=True)
decisions = pd.concat([decisions, pd.DataFrame([dict(
    DECISION_ID='D08', DATE='2026-12-13', ITERATION_ID='E2C-01',
    PREVIOUS_OPTION='Analyst case assessments and scientific summaries awaiting final researcher approval',
    DECISION='Confirm all fourteen current case assessments and six scientific summaries; approve this taxonomy for Phase 5 subject to existing release checks',
    RATIONALE='Researcher examined the reviewed outputs, accepted their assessments and restrictions, and explicitly requested confirmation flags',
    STATUS='researcher_confirmed' if RESEARCHER_REVIEW_CONFIRMED else 'confirmation_not_current',
    PROVENANCE='Explicit researcher chat approval on 2026-12-13 after review of run 20261213T133403Z-e6113aff; binding-specific confirmations in CASE_REVIEWS and FINAL_REVIEW_BINDING',
    AFFECTED_TYPES='ACT_UP;ACT_DOWN;ACT_ZERO;VAL_UP;VAL_DOWN',
    REASSESSMENT='No semantic revision; release requires current bindings, all case confirmations and successful technical/export checks')])], ignore_index=True)
iterations = pd.DataFrame([
    dict(ITERATION_ID='C2E-01', APPROACH='conceptual_to_empirical',
        OBJECTIVE='Operationalize the researcher-approved starting distinctions and counterexamples',
        STATUS='researcher_reviewed' if RESEARCHER_REVIEW_CONFIRMED else 'starting_design_accepted; definitions_pending_development_review'),
    dict(ITERATION_ID='E2C-01', APPROACH='empirical_to_conceptual',
        OBJECTIVE='Review the selected cases and revise only for substantive conceptual/evidence reasons',
        STATUS='researcher_reviewed' if cases.PHASE4_REVIEW_STATUS.eq('confirmed').all() else 'analyst_reviewed_pending_researcher_confirmation'),
])
final_supported = final_review_supported(FINAL_REVIEW_SUMMARIES, FINAL_REVIEW_BINDING,
    ASSESSMENT_BINDING, revisions, CODEBOOK_VERSION)
review_summary = pd.DataFrame([dict(TOPIC=k, ASSESSMENT=v or None,
    REVIEWED=bool(RESEARCHER_REVIEW_CONFIRMED and final_supported)) for k,v in FINAL_REVIEW_SUMMARIES.items()])
show_table(analyst_reviews[['CASE_ID','RECOMMENDED_TYPES','NOTES','STATUS']], PREVIEW_ROWS)
show_table(decisions, PREVIEW_ROWS)
display(iterations)
display(review_summary)
if not (RESEARCHER_REVIEW_CONFIRMED and final_supported and cases.PHASE4_REVIEW_STATUS.eq('confirmed').all()):
    display(Markdown('**Not released:** complete current per-case reviews and the final scientific review. See the full review_template export.'))


# ## 7 Exports and report
#
# Publish complete tables and all case figures under CONFIG.output_dir / phase4/current.
# Reusable specification and development records belong under CONFIG.data_dir /
# processed/phase4_taxonomy/current. They are provisional until the release gate passes.
# The five required outputs are taxonomy_overview.md, type_codebook.md, case records,
# decision/revision records and phase5_handoff.md.
#
# CSV-first export, explicit Arrow schemas, logical decimal-text metadata, nullable
# integer normalization and Parquet reloads preserve source precision and missingness.
# Stage both destinations before replacement and restore predecessors on replacement
# failure. This is rollback for ordinary failures, not multi-writer atomic publication.
# Input/source checks are repeated before publication. No original phase output changes.
#
# After a confirmed run, the researcher may manually snapshot matching outputs and
# taxonomy targets using setup/archive_snapshot.py --target phase4-outputs and
# --target phase4-taxonomy (add --overwrite only deliberately). No archive, docsite
# or raw-Python mirror is generated by this notebook or by agent verification.

# In[12]:


review_template = review_template_for(cases, analyst_reviews)
# Preserve the current confirmed disposition in the exported review document.
for row in review_history.itertuples():
    current = review_template.CASE_ID.eq(row.CASE_ID) & review_template.REVIEW_BINDING.eq(row.REVIEW_BINDING)
    review_template.loc[current, ['STATUS', 'NOTES', 'REVIEWER']] = [row.STATUS, row.NOTES, row.REVIEWER]
TABLES = dict(codebook=book, parameters=parameters, relationships=relationships, cases=cases,
    case_probes=probes, combinations=combinations, type_examples=type_examples(probes,cases),
    decisions=decisions, revisions=revisions, iterations=iterations, review_history=review_history,
    review_template=review_template, analyst_case_reviews=analyst_reviews, researcher_review=review_summary,
    scope_restrictions=scope_restrictions(), extension_candidates=extension_candidates(),
    register_coverage=coverage, register_windows=window_relations,
    phase3_cases=evidence['cases'], phase3_review_history=evidence['phase3_review_history'],
    processing_summary=evidence['processing_summary'], selected_features=selected_features,
    selected_comparisons=evidence['comparisons'].loc[evidence['comparisons'].CUSTOMER_ID.isin(set(cases.CUSTOMER_ID))].copy(),
    selected_profiles=profiles, selected_orders=orders, selected_quality=quality,
    context_reconciliation=context_checks, validation_results=validation)
record = dict(run_id=RUN_ID, executed_at_utc=datetime.now(timezone.utc).isoformat(),
    source_notebook=SOURCE_NOTEBOOK.relative_to(inputs['root']).as_posix(), source_notebook_sha256=SOURCE_FINGERPRINT,
    source_fingerprint_scope='Ordered authored Markdown/code cells, outputs/counters excluded',
    library_hash=LIBRARY_HASH, phase3_run_id=inputs['record']['run_id'],
    phase2_run_id=inputs['record']['phase2_run_id'], phase1_run_id=inputs['record']['phase1_run_id'],
    codebook_version=CODEBOOK_VERSION, codebook_hash=BOOK_HASH, assessment_binding=ASSESSMENT_BINDING,
    observation_start=str(inputs['start'].date()), observation_end_exclusive=str(inputs['end'].date()),
    analyst_review_source_run='20261212T232351Z-6b0273a0',
    review_confirmed=RESEARCHER_REVIEW_CONFIRMED, final_review_supported=bool(final_supported),
    final_review_summaries=FINAL_REVIEW_SUMMARIES, technical_verified=bool(validation.PASSED.all()),
    input_files=inputs['input_files'], detection_specification=inputs['specification'],
    report_prefix=(CONFIG.output_dir/'phase4/current').relative_to(inputs['root']).as_posix()+'/',
    packages={name:version(name) for name in ('pandas','pyarrow','matplotlib','ipykernel')},
    calibration_tasks=[], evidence_scope='development only; EUR example support; no original monetary trends')
artifact_directory, published = publish_phase4(CONFIG.data_dir, CONFIG.output_dir, TABLES, FIGURES,
    record, phase4_report(TABLES,record))
display(Markdown(f"[Phase 4 report]({record['report_prefix']}phase4_report.md) | [Codebook]({record['report_prefix']}type_codebook.md) | [Review template]({record['report_prefix']}tables/review_template.csv)"))


# ## 8 Completion and handoff
#
# The researcher confirmed all fourteen case assessments and six scientific summaries
# on 2026-12-13 after reviewing run `20261213T133403Z-e6113aff`. These confirmations
# are stored against the reviewed bindings, not inferred from execution success.
#
# **Final publication:** save/reload this source, select the project interpreter,
# restart the kernel and Run All. Check `phase_complete=True`,
# `released_for_phase5=True` and all six `REVIEWED_AND_SUPPORTED` checklist values.
# The existing gate still requires current bindings and successful technical and
# round-trip checks; a confirmation flag alone cannot release the codebook.
#
# Only that verified publication establishes the completed Phase 4 version for
# Phase 5. Final-evaluation release remains False; the later full-method freeze and
# independent evaluation remain Phase 5/6 work. Changes to definitions, library,
# evidence or case selection require affected reviews again. Notebook completion
# does not close this session.
#

# In[13]:


completion = read_typed(artifact_directory/'tables/completion_checklist')
display(completion)
display(Markdown(f"**Phase 4 complete: {published['phase_complete']}; codebook released for Phase 5: {published['released_for_phase5']}.**"))
display(Markdown(f"[Versioned handoff]({record['report_prefix']}phase5_handoff.md). Independent evaluation remains reserved."))
