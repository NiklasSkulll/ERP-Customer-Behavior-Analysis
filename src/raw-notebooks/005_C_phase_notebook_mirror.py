#!/usr/bin/env python
# coding: utf-8

# # Phase 5 - Classify and explain changes
#
# ## 1 Purpose and context
#
# Implement the released event-level taxonomy as reproducible explicit rules and produce descriptions traceable to measurements and executed criteria. This implements [P5.01–P5.18](BACKLOG.md#phase-5---classify-and-explain-changes) and [FUUCCE Phase 5](docs/framework/fuucce_framework.md#phase-5---classify-and-explain-changes), contributing to SQ3 and SQ4.
#
# **Status:** implementation awaiting manual execution and researcher review. Saved outputs, if present, describe their recorded run only. Independent evaluation is Phase 6 work.
#
# **Scientific basis:** interpretable decision procedures expose the actual computation rather than approximate it after the decision (Rudin, 2019). Content selection, organisation and template realisation adapt data-to-text tasks described by Gatt & Krahmer (2018). The five types, numerical rules, four outcomes, trace schemas and templates are project-specific decisions, not externally validated ERP categories. The taxonomy is inherited from the researcher-confirmed Phase 4 development, informed by Nickerson et al. (2013) and Kundisch et al. (2022).
#
# **Claim boundary:** descriptions report observed eligible orders, recorded net values and rule decisions at the focal wholesaler. They do not interpret customer motives, satisfaction, profitability, competitive behaviour, churn or future activity. No causal/customer-level interpretation is licensed merely by a matched label; a literature citation would not establish a cause for an individual customer either. AAD qualification is not statistical significance.
#
# Sources: [Rudin (2019)](https://doi.org/10.1038/s42256-019-0048-x); [Gatt & Krahmer (2018), sections 2–3](https://doi.org/10.1613/jair.5477); [Nickerson et al. (2013)](https://doi.org/10.1057/ejis.2012.26); [Kundisch et al. (2022)](https://doi.org/10.1007/s12599-021-00723-x). Factual-correctness/completeness checks are project-specific; they are not the LLM evaluator in [FineSurE (Song et al., 2024)](https://aclanthology.org/2024.acl-long.51/) and do not establish comprehensibility or usefulness without a user study.

# ## 2 Inputs and prerequisites
#
# Use the reviewed Phase 3 register and Phase 4 release through their Parquet/schema contracts. Preserve October 2024–September 2026, A/B eligibility and C exclusion, unknown B amount semantics, missing-versus-zero distinctions, the original customer reservation and all actual metric windows.
#
# | Input | Purpose |
# | --- | --- |
# | `processed/phase3_evidence/current/` | Events, comparisons, links and feature evidence |
# | `processed/phase4_taxonomy/current/` | Released codebook, parameters, relationships, restrictions and review provenance |
# | `interim/phase1_evidence/current/` | Unchanged customer-level development/evaluation reservation |
# | `outputs/exports/phase3/current/`, `outputs/exports/phase4/current/` | Run records and integrity manifests |
# | Phase 2 canonical profiles, quality and orders | Verified upstream provenance; selected development context only |
#
# All paths above are under the configured example roots. Inputs are never rewritten. The Phase 4 loader verifies canonical/source fingerprints and development IDs before loading behavioural rows. Evaluation customers are not available for exploration or text design. No fallback to archives or unconfirmed versions occurs.
#
# The legacy codebook hash is reproduced with its authored all-null `CALIBRATION_TASK` object/None representation after byte-level artifact verification. This is compatibility, not a codebook revision. The original hash and artifacts remain unchanged.
#
# Phase 4's fourteen selected cases and seventy probes are development evidence. Two history-only cases do not become automatic events. All confirmed Phase 3 development events are processed, irrespective of selection or review status.

# ## 3 Configuration
#
# The machine-readable codebook/specification supply all scientific thresholds. There are no deferred numerical calibration tasks and no local threshold search. The configuration below controls provenance, presentation and review only.
#
# The primary logical label space contains all five types. ACT_DOWN is evaluated directly and its implication from ACT_ZERO is retained separately. Display suppresses redundant parent wording. Compatible labels are evaluated together; conflicts withhold acceptance.
#
# **Researcher workflow:** after the first run, inspect every event and its evidence. Enter binding-specific `EVENT_REVIEWS`, six substantive summaries and the displayed `FINAL_REVIEW_BINDING`; set confirmation True only after review. Restart and Run All. A flag cannot override failed checks or stale bindings.

# In[1]:


from pathlib import Path
import sys

for folder in (Path.cwd(), *Path.cwd().parents):
    if (folder / 'src/config/example.py').is_file():
        sys.path.insert(0, str(folder / 'src'))
        break
else:
    raise RuntimeError('Open this notebook inside the project checkout')
from config.example import CONFIG

SOURCE_NOTEBOOK = folder / 'src/notebooks/005_C_phase_notebook.ipynb'
IMPLEMENTATION_VERSION = 'phase5-assignment-description-v0.1.0'
EXPECTED = dict(run_id='20261213T143844Z-5a568dd5', phase3_run_id='20261210T135943Z-19a2b465',
    codebook_version='phase4-taxonomy-v0.1.0', codebook_hash='2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152')
PREVIEW_ROWS = 12
RUN_INVENTED_TESTS = True
# At most four automatic events for inline history displays; all descriptions export.
CONTEXT_EVENT_IDS = []
# Researcher explicitly confirmed the full development review on 2026-12-14.
# Notes/summaries were AI-assisted and accepted by the user; no reviewer name is invented.
# The operational method is unchanged; retained event bindings remain current.
# Final run status is computed in Sections 6-8, not asserted by this configuration.
# Preserve the empty baseline plus the confirmed review entries.
EVENT_REVIEWS = [] + [{'EVENT_ID': 'evt-0fe24b73c99f39393c97bb5b',
  'REVIEW_BINDING': '587a41ffdd81f5809708c5c068a47e6611add342c537ebec8f8c7b9fb96774b3',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-1507f6ede82d018e845db591',
  'REVIEW_BINDING': '1a9eeb8c8e1e7757da42262c85e87fedce7bf3470a6728331d517784666b9758',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference '
           'labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-1711052391e1561206e268e5',
  'REVIEW_BINDING': 'fd9de9ce75d9b053bf18d08ff4422bfc318d88c16b7b3f8c243f05761f204d52',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-2c3bfcdee401ee25e6c29ab9',
  'REVIEW_BINDING': 'fa90f28cdcfe0c681d9bb49ef11f0785f8d3927e6eb8306c324d32f16a1fdf34',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-303159adc3a7ee86c31c6f3e',
  'REVIEW_BINDING': '9ab7a99f9f5471ccf2c96449ba71c5c42b9c4ffec84d1bcccf03cbcaf07e38cf',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence. Monetary types indeterminate: reference orders '
           'below 6; activity assignment remains assessable. Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-3679afdcff050b96e378ab01',
  'REVIEW_BINDING': '4deb38e6328a80ff8c8f51323c2b372e9ebb88d3ba07e1819a557ae8f3fa0030',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_assessable; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-3e30d5048f8f1ecf38ce6304',
  'REVIEW_BINDING': '9eb4683257ab9a3427056a04f97584570e125fc42c5ee58f5275a0cc9c74b16a',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-4594ff84106669beff2af8ee',
  'REVIEW_BINDING': 'f52c24dd211abd78b92cbed1fce9d6a26c4a2f40a7a079e97c6014d3f3d1dd77',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-474ef2d463ce8b0de5c9b3e0',
  'REVIEW_BINDING': '7c4b673e8b3f467914a9cd7b08c7575a90b9964a43c9a2bf39881aec6d5c093e',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_ZERO, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence. ACT_DOWN directly met and '
           'implied; parent omitted from display; comparison average undefined. Follow-up: ORDERCOUNT: '
           'supported_in_followup_window; TOTALORDERNETVALUE: supported_in_followup_window. No independent Phase '
           '6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-4959399e37af82663c980a3a',
  'REVIEW_BINDING': '68db4c6ed0cce29c09f1d6fd9391ce4895d7c110d5ae16edc2367539977045aa',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'supported_in_followup_window; TOTALORDERNETVALUE: supported_in_followup_window. No independent Phase '
           '6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-541d8baad905f0cbce56063d',
  'REVIEW_BINDING': 'd77e8c1833368de59380e0dade0d7a6fbb40ad5ccd5d268f4d7ace3b221eb183',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence. Monetary types indeterminate: reference orders '
           'below 6; activity assignment remains assessable. Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 '
           'reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-6042e72a491028228c430b40',
  'REVIEW_BINDING': 'a80bf39e5338d4548baa310cccfb683db04f25f134c016adc239897278a3cf6f',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-6060ff6137d72e382f566160',
  'REVIEW_BINDING': 'bcbda9cfb059d7af1b8d15dbe0e524199f8b300671aba4d129891a00b17082bc',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_ZERO; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence. ACT_DOWN directly met and implied; parent '
           'omitted from display; comparison average undefined. Follow-up: ORDERCOUNT: '
           'supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference '
           'labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-80b756fe71f6e92686b2f8b8',
  'REVIEW_BINDING': 'e5b9f663c8923a18f5df2b301304051723aeddbb46d44afb7fee44006eccde16',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence. Earlier ambiguous review '
           'retained; numerical matching does not resolve it. Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-8140783bba450a8ff72be266',
  'REVIEW_BINDING': 'c8ee81d41b62ea0b5f1c4b1ff7b8312da3163810f2a99a9c282c4a38d6dee7c7',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence. Monetary types indeterminate: reference orders '
           'below 6; activity assignment remains assessable. Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 '
           'reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-81e3dbfac9edba2b2a747cb5',
  'REVIEW_BINDING': '1ee63d9e3d641655be8ad46457b22c100f97ae87813bf1ac897aa24474701c08',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-8eb2bcefcd05d784de0a8cf2',
  'REVIEW_BINDING': '52aef2c01c44a84d941f78cef61cea6106d13bfddd69c8b46e9cf0fc1fb70241',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-98acfb04ad5433c86efc6945',
  'REVIEW_BINDING': 'c6fa1c2d2ce20058a2e5a5397863491f146dc1d7e0ad23a077d0c21e5bb2a970',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_DOWN; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-9fc56865ded13232640a9f1a',
  'REVIEW_BINDING': '2f5c37c929f3e062b69e0b93d8cd178edff8348a4a4dd2e1b7e6ece02bcc252e',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-a00de4e7b3b4d7a88d041cdc',
  'REVIEW_BINDING': 'c32efe7ecb586e7da52d979d35c0dfde1490f4b9c6f78762fa911cfc1dc4fd13',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_supported_in_followup_window. No '
           'independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-a3fee248846caa857d84ce73',
  'REVIEW_BINDING': '74295c40dc6e33234033151526ff525aec6ba3bdf69f2174c944773004ed65d0',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-b3ebd651eb70d12fa8528ae5',
  'REVIEW_BINDING': '23466e99ffaf6a50ad2d16ef0aaf8534e3e54049e0fa0051432e0d3fe215a826',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 '
           'reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-bd8df3ecfb40c707dcdce952',
  'REVIEW_BINDING': '6801d3e0ab0c99345f9f50a580720a472a820ad79a1a4d01b37db23a4a1b9c79',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'not_assessable; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-d60ec4ea37358eb665565174',
  'REVIEW_BINDING': '564222aff6be03616837b2eef867d2a03b957089d8cb31372dd743f5752196c0',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_DOWN; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-d9ddc3e8d69a7d3eb61586dc',
  'REVIEW_BINDING': 'c3b047dcab110cf92024a8da9de61fb4e7536ce4ceae8e5ceb005ec7f299da52',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN, VAL_DOWN; '
           'all five direct outcomes checked against the released codebook and retained comparison gates; '
           'numbers, units and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: '
           'supported_in_followup_window; TOTALORDERNETVALUE: supported_in_followup_window. No independent Phase '
           '6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-e09378b3e7f118fd91fe43dc',
  'REVIEW_BINDING': '06f3a359af3bab4f9371caf62fcd29ac046a142d5384265c820b667f017aa32a',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP, VAL_UP; all '
           'five direct outcomes checked against the released codebook and retained comparison gates; numbers, '
           'units and actual windows checked against exported evidence. B recorded-amount semantics explicitly '
           'unresolved. Follow-up: ORDERCOUNT: not_supported_in_followup_window; TOTALORDERNETVALUE: '
           'not_supported_in_followup_window. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-e0b11e26c5b681097589d178',
  'REVIEW_BINDING': '8dd514b797bb47d3d8bc7e9f79305e6678898ba76225cae7cedad4325fd0aaab',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-eb2e75fae1b8669398ae8b11',
  'REVIEW_BINDING': '8755f39ba088d0618e9708f160f6569f394f87195b9a70655f4292b17af90353',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence. Monetary types indeterminate: reference orders '
           'below 6; activity assignment remains assessable. Follow-up: ORDERCOUNT: '
           'not_supported_in_followup_window; TOTALORDERNETVALUE: not_assessable. No independent Phase 6 '
           'reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-ed31fb9d8cd886aec66a5f45',
  'REVIEW_BINDING': '80774d786e97d51effc35c3ea3de10f1fdb20130d48fcbb5e5d1daef3857ea05',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels ACT_DOWN; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_assessable. No independent Phase 6 reference labels or performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'},
 {'EVENT_ID': 'evt-ffd554535c1f03669a2ecb74',
  'REVIEW_BINDING': 'e02107d8edd855530d0e41b242b99bff2d1830e13e7e632b05854105b9238d8a',
  'STATUS': 'confirmed',
  'NOTES': 'Development consistency review of run 20261213T230335Z-57c7a339: displayed labels VAL_UP; all five '
           'direct outcomes checked against the released codebook and retained comparison gates; numbers, units '
           'and actual windows checked against exported evidence.  Follow-up: ORDERCOUNT: not_assessable; '
           'TOTALORDERNETVALUE: not_supported_in_followup_window. No independent Phase 6 reference labels or '
           'performance claim.',
  'REVIEWER': 'Researcher (user); AI-assisted review confirmed on 2026-12-14'}]  # EVENT_ID, REVIEW_BINDING, STATUS, NOTES, REVIEWER
RESEARCHER_REVIEW_CONFIRMED = True
FINAL_REVIEW_BINDING = '56d68c65a145a91f7d5611eb7fa198cd33ac23738a6fc1072a12cccb1dc77a6b'
RESEARCHER_SUMMARIES = {'codebook_conformity': 'All 150 development type outcomes agree with a separate direct reading of the five '
                        'released RULE_JSON definitions and retained comparison gates. The 87 selected '
                        'comparisons preserve the accepted support, strict variability and magnitude rules; no '
                        'taxonomy or numerical calibration changed. This establishes development conformance, not '
                        'independent classification performance.',
 'event_accounting_and_combinations': 'All 30 input events have five outcomes, one assignment record, three core '
                                      'evidence rows and one description. There are 26 completely and four '
                                      'partially assessable events; all four partial cases retain indeterminate '
                                      'monetary outcomes. Both ACT_ZERO cases directly satisfy ACT_DOWN, store '
                                      'its implication separately and suppress only the redundant display parent. '
                                      'No conflicting assignment was observed. Full assignment coverage follows '
                                      'the detected-event input scope and is not accuracy evidence.',
 'trace_faithfulness': 'All 2382 evaluated exported conditions agree with their explicit operands and operators; '
                       '48 conditions are explicitly not evaluated. Independently reconstructed support, '
                       'variability and magnitude gates agree with the stored comparisons. All 60 automatic Phase '
                       '4 development probes reconcile. These checks do not turn development probes into '
                       'independent ground truth.',
 'description_correctness_and_completeness': 'All 30 rendered descriptions were examined. The 44 qualifying '
                                             'dimension statements preserve values, units, actual six-month '
                                             'windows, directions and valid percentages; all 90 evidence rows '
                                             'retain three core measures and their actual sources. Anchor '
                                             'averages use total/count and remain undefined for zero orders. '
                                             'Single-dimension texts state the other dimension status, five '
                                             'combined cases flag different windows, both zero cases preserve the '
                                             'undefined average, and consequential B and earlier ambiguous-review '
                                             'restrictions remain visible. Minor grammar and repeated limitations '
                                             'could be polished, but no material factual correction was '
                                             'identified. Readability and usefulness are not established.',
 'restrictions_and_provenance': 'The authored notebook fingerprint, all 271 recorded input hashes, 79 '
                                'reusable-artifact hashes and 85 published manifest entries match the saved run. '
                                'Customer identifiers in reviewed evidence and the selected monthly context map '
                                'to development in the original reservation. Twelve already-selected customer '
                                'histories support additional monthly aggregate checks for 33 comparisons. No '
                                'held-out behavioural history was inspected. Randomized monetary examples, '
                                'dependent measures, EUR-only empirical support, unknown B semantics and bounded '
                                'follow-up remain limitations. Texts make data/rule claims and no causal customer '
                                'interpretation.',
 'method_freeze_and_phase6_readiness': 'The saved technical checks, typed round trips and 41 invented contract '
                                       'tests passed. On 2026-12-14 the researcher explicitly confirmed the '
                                       'documented review of all 30 development events and the six scientific '
                                       'assessments, including the retained limitations, as the basis for the '
                                       'primary method freeze and Phase 6 release. Classification rules, '
                                       'description policy, upstream inputs and the operational method hash are '
                                       'unchanged. This confirmation is now bound to the accepted event notes, '
                                       'truthful reviewer attribution and these summaries. A new manual notebook '
                                       'execution must independently satisfy the existing technical, provenance, '
                                       'current-review and final-binding gates before publishing completion and '
                                       'release. No independent final evaluation has occurred; B-exclusion '
                                       'sensitivity remains Phase 6 work.'}


# ## 4 Execution
#
# ### 4.1 Definition-only libraries
#
# These cells contain imports/functions only, making them reusable in invented tests and in Phase 6 without running analytical orchestration. Upstream helpers are loaded from fingerprint-verified Phase 4 library cells only. Classification accepts independently supplied reference-event evidence with the same schema; it does not rerun detection or construct reference labels.
#
# The rule structure is applicability → analytical evidence → conjunction of membership/status/direction/gates → optional zero condition. Missing required rows or inconsistent flags are technical failures and raise exceptions. Analytical unavailability produces `indeterminate`. For inherited magnitude, record the absolute-and-relative or absolute-only branch. Decisions use recorded precision; display rounding never enters a condition.

# In[2]:


import ast

import csv

import hashlib

import itertools

import json

import shutil

import uuid

from decimal import Decimal, localcontext, ROUND_HALF_UP

from pathlib import Path

from tempfile import TemporaryDirectory

import pandas as pd

import pyarrow as pa

import pyarrow.parquet as pq

def plain(value):
    """Strict JSON material for NEW Phase 5 identities; legacy hashing is separate."""
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if value is None or pd.isna(value):
        return None
    if isinstance(value, Decimal):
        if not value.is_finite():
            raise ValueError('Nonfinite numerical evidence')
        return str(value)
    if isinstance(value, (pd.Timestamp, Path)):
        return str(value)
    if hasattr(value, 'item'):
        return value.item()
    return value

def digest(value):
    return hashlib.sha256(json.dumps(plain(value), sort_keys=True, ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()

def load_definitions(path, tag):
    """Load imports/functions only. Callers verify the source fingerprint first."""
    path = Path(path)
    if path.is_symlink() or any(p.is_symlink() for p in path.parents):
        raise ValueError('Symlink source is unsupported')
    notebook = json.loads(path.read_text(encoding='utf-8'))
    namespace = {}; found = False
    for cell in notebook['cells']:
        if tag in cell.get('metadata', {}).get('tags', []):
            found = True
            tree = ast.parse(''.join(cell['source']))
            if any(not isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)) for node in tree.body):
                raise ValueError('Library must contain imports/functions only')
            exec(compile(tree, path.name, 'exec'), namespace)
    if not found:
        raise ValueError('Required definition-only library is absent')
    return namespace

def legacy_codebook_hash(book, specification, version, helpers):
    """Reproduce the RELEASED Phase 4 hash, not a new null-normalised hash.

    Its authored all-null CALIBRATION_TASK column was object/None. Other
    string nulls used pandas string/NaN. Only this known representation is
    restored; current artifact byte hashes must independently match first.
    """
    restored = book.copy()
    if restored.CALIBRATION_TASK.notna().any():
        raise ValueError('Unexpected deferred calibration in the released core')
    restored['CALIBRATION_TASK'] = pd.Series([None] * len(book), index=book.index, dtype=object)
    return helpers['codebook_fingerprint'](restored, specification, version)

def frame_records(frame):
    return plain(frame.astype(object).where(frame.notna(), None).to_dict('records'))

def check_keys(frame, columns, name):
    if not set(columns).issubset(frame) or frame[columns].isna().any().any() or frame.duplicated(columns).any():
        raise ValueError('Missing/duplicate required keys: ' + name)

def number(value):
    if isinstance(value, Decimal) and not value.is_finite():
        raise ValueError('Nonfinite numerical evidence')
    if value is None or pd.isna(value):
        return None
    if hasattr(value, 'item'):
        value = value.item()
    if isinstance(value, float):
        if not value.is_integer():
            raise ValueError('Floating-point numerical evidence is unsupported')
        value = int(value)  # nullable integer Parquet/pandas representation only
    result = Decimal(value)
    if not result.is_finite():
        raise ValueError('Nonfinite numerical evidence')
    return result

def validate_event_contract(evidence, book, specification, helpers):
    helpers['validate_codebook'](book)
    if set(book.TYPE_ID) != {'ACT_UP', 'ACT_DOWN', 'ACT_ZERO', 'VAL_UP', 'VAL_DOWN'}:
        raise ValueError('Incomplete released type set')
    events, features, comparisons, links = (evidence[n] for n in ('events', 'feature_evidence', 'comparisons', 'event_links'))
    for frame, keys, name in [(events, ['EVENT_ID'], 'events'), (features, ['EVENT_ID', 'METRIC'], 'features'),
                              (comparisons, ['DETECTION_ID'], 'comparisons'), (links, ['EVENT_ID', 'DETECTION_ID'], 'links')]:
        check_keys(frame, keys, name)
    if links.DETECTION_ID.duplicated().any():
        raise ValueError('A comparison belongs to more than one event')
    if not set(links.EVENT_ID).issubset(events.EVENT_ID) or not set(links.DETECTION_ID).issubset(comparisons.DETECTION_ID):
        raise ValueError('Broken event membership')
    expected = {(e, m) for e in events.EVENT_ID for m in ['ORDERCOUNT', 'TOTALORDERNETVALUE', 'AVGORDERNETVALUE']}
    if set(zip(features.EVENT_ID, features.METRIC)) != expected:
        raise ValueError('Required feature grid is incomplete')
    source_map = comparisons.set_index('DETECTION_ID'); event_map = events.set_index('EVENT_ID')
    members = set(zip(links.EVENT_ID, links.DETECTION_ID))
    for row in events.itertuples():
        if row.CONFIG_ID != specification['config_id']:
            raise ValueError('Unexpected event configuration')
        if not isinstance(row.CUSTOMER_ID, str) or not row.CUSTOMER_ID:
            raise ValueError('Customer identifiers must be nonempty strings')
        if row.ANCHOR_DETECTION_ID not in source_map.index:
            raise ValueError('Event anchor source is absent')
        anchor=source_map.loc[row.ANCHOR_DETECTION_ID]
        if not all(getattr(row,k)==anchor[k] for k in ['CUSTOMER_ID','TRANSACTIONCURRENCY','CONFIG_ID','REFERENCE_START','BOUNDARY','COMPARISON_END']):
            raise ValueError('Event anchor identity/windows differ from source')
    for link in links.itertuples():
        source, event = source_map.loc[link.DETECTION_ID], event_map.loc[link.EVENT_ID]
        if source.STATUS != 'detected' or not all(source[k] == event[k] for k in ['CUSTOMER_ID', 'TRANSACTIONCURRENCY', 'CONFIG_ID']):
            raise ValueError('Unqualified/foreign event membership')
    for feature in features.to_dict('records'):
        if feature['DETECTION_ID'] not in source_map.index:
            raise ValueError('Missing feature source comparison')
        source, event = source_map.loc[feature['DETECTION_ID']], event_map.loc[feature['EVENT_ID']]
        for field in ['EVIDENCE_MET','VARIABILITY_MET','MAGNITUDE_MET']:
            if type(plain(source[field])) is not bool:
                raise TypeError('Comparison gates must be explicit non-null booleans')
        decimal_fields=['REFERENCE_TOTAL','COMPARISON_TOTAL','REFERENCE_AVERAGE','COMPARISON_AVERAGE','REFERENCE_MEAN','COMPARISON_MEAN',
            'REFERENCE_AAD','REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR','ABSOLUTE_THRESHOLD','RELATIVE_THRESHOLD','VARIABILITY_MULTIPLIER']
        for field in decimal_fields:
            value=source[field]
            if isinstance(value,Decimal) and not value.is_finite():
                raise ValueError('Nonfinite numerical comparison evidence')
            if pd.notna(value) and not isinstance(value,Decimal):
                raise TypeError('Comparison measurements require exact Decimal values')
        for field in ['REFERENCE_ORDERS','COMPARISON_ORDERS','REFERENCE_MONTHS','COMPARISON_MONTHS','REFERENCE_ACTIVE_MONTHS']:
            value = number(source[field])
            if value is not None and (value < 0 or value != value.to_integral_value()):
                raise ValueError('Order/month counts must be nonnegative integers')
        if number(source.REFERENCE_ACTIVE_MONTHS) is not None and (source.REFERENCE_ACTIVE_MONTHS>6 or (pd.notna(source.REFERENCE_ORDERS) and source.REFERENCE_ACTIVE_MONTHS>source.REFERENCE_ORDERS)):
            raise ValueError('Reference activity cannot exceed months or orders')
        with localcontext() as context:
            context.prec=50
            for prefix in ['REFERENCE','COMPARISON']:
                count,total,average_value=[number(source[prefix+'_'+suffix]) for suffix in ['ORDERS','TOTAL','AVERAGE']]
                expected_average=total/count if count is not None and count>0 and total is not None else None
                if average_value!=expected_average:
                    raise ValueError('Source average contradicts total/count or zero-order policy')
        if not all(feature[k] == source[k] == event[k] for k in ['CUSTOMER_ID', 'TRANSACTIONCURRENCY']):
            raise ValueError('Foreign feature evidence')
        if source.CONFIG_ID != event.CONFIG_ID:
            raise ValueError('Foreign comparison configuration')
        average = feature['METRIC'] == 'AVGORDERNETVALUE'
        if source.METRIC != ('ORDERCOUNT' if average else feature['METRIC']):
            raise ValueError('Wrong source metric')
        for key in ['REFERENCE_START', 'BOUNDARY', 'COMPARISON_END']:
            if feature[key] != source[key]:
                raise ValueError('Feature dates differ from comparison')
        start, boundary, end = [pd.Timestamp(source[k]) for k in ['REFERENCE_START', 'BOUNDARY', 'COMPARISON_END']]
        if start.day != 1 or start + pd.DateOffset(months=6) != boundary or boundary + pd.DateOffset(months=6) != end:
            raise ValueError('Expected complete adjacent six-month windows')
        for key, source_key in [('REFERENCE_VALUE', 'REFERENCE_AVERAGE' if average else 'REFERENCE_MEAN'),
                                ('COMPARISON_VALUE', 'COMPARISON_AVERAGE' if average else 'COMPARISON_MEAN')]:
            if number(feature[key]) != number(source[source_key]):
                raise ValueError('Feature values differ from comparison')
        expected_unit=feature['TRANSACTIONCURRENCY']+'/order' if average else source.UNIT
        if feature['UNIT']!=expected_unit:
            raise ValueError('Feature unit differs from measurement role')
        for field in ['B_ORDERS','QUALITY_RESTRICTION']:
            if plain(feature[field])!=plain(source[field]):
                raise ValueError('Feature quality differs from comparison')
        if feature['TRANSACTIONCURRENCY'] in specification['configuration']['money_absolute']:
            with localcontext() as context:
                context.prec=50
                before,after=number(feature['REFERENCE_VALUE']),number(feature['COMPARISON_VALUE'])
                expected_change=after-before if before is not None and after is not None else None
                cfg=specification['configuration'];currency=feature['TRANSACTIONCURRENCY']
                floor=number(cfg['average_relative_floor'][currency] if average else cfg['relative_floor']['ORDERCOUNT' if feature['METRIC']=='ORDERCOUNT' else currency])
                expected_ratio=expected_change/before if expected_change is not None and before>0 and before>=floor else None
                if number(feature['ABSOLUTE_CHANGE'])!=expected_change or number(feature['RELATIVE_CHANGE'])!=expected_ratio:
                    raise ValueError('Feature change/ratio contradicts its own window measurements')
                expected_ratio_status='defined' if expected_ratio is not None else 'unavailable_or_small_nonpositive_reference'
                if feature['RELATIVE_STATUS']!=expected_ratio_status:
                    raise ValueError('Feature relative availability status differs from evidence')
        if feature['FOLLOWUP_STATUS'] in ['supported_in_followup_window','not_supported_in_followup_window']:
            if average or (feature['EVENT_ID'],feature['DETECTION_ID']) not in members or feature['FOLLOWUP_MONTHS']!=3 or pd.isna(feature['FOLLOWUP_VALUE']):
                raise ValueError('Follow-up claim lacks complete qualifying-member evidence')
            if feature['FOLLOWUP_START']!=source.COMPARISON_END or feature['FOLLOWUP_END']!=source.COMPARISON_END+pd.DateOffset(months=3):
                raise ValueError('Follow-up windows must be complete and disjoint')
        if average:
            if feature['ANCHOR_STATUS'] != 'descriptive_only' or not all(feature[k]==event[k] for k in ['REFERENCE_START','BOUNDARY','COMPARISON_END']):
                raise ValueError('Average must retain descriptive anchor evidence')
        else:
            allowed = {'detected', 'detected_other_event', 'no_detection', 'unassessable'}
            status = feature['ANCHOR_STATUS']
            if status not in allowed or (status == 'detected' and (feature['EVENT_ID'], feature['DETECTION_ID']) not in members):
                raise ValueError('Invalid feature membership/status')
            expected_status = 'detected' if status == 'detected_other_event' else status
            if source.STATUS != expected_status:
                raise ValueError('Feature/comparison status mismatch')
    return True


# In[3]:


def comparison_conditions(source, config):
    """Reconstruct inherited gates from verified comparison aggregates.

    This verifies selected evidence, not a new detector or window search.
    Exact cross multiplication is the Phase 3 boundary policy.
    """
    h = int(config['window_months']); money = source.METRIC == 'TOTALORDERNETVALUE'
    currency = source.TRANSACTIONCURRENCY
    threshold = number(config['money_absolute'][currency] if money else config['count_absolute'])
    floor = number(config['relative_floor'][currency if money else 'ORDERCOUNT'])
    relative = number(config['relative']); multiplier = number(config['variability_multiplier'])
    conditions = []
    def add(key, left, operator, right, result, group='evidence', branch='all'):
        conditions.append(dict(CONDITION_ID=key, LEFT_VALUE=json.dumps(plain(left)), OPERATOR=operator,
            RIGHT_VALUE=json.dumps(plain(right)), CONDITION_RESULT='not_evaluated' if result is None else 'true' if result else 'false',
            GROUP_ID=group, BRANCH=branch))
    add('reference_months', source.REFERENCE_MONTHS, '==', h, source.REFERENCE_MONTHS == h)
    add('comparison_months', source.COMPARISON_MONTHS, '==', h, source.COMPARISON_MONTHS == h)
    orders = number(source.REFERENCE_ORDERS); active = number(source.REFERENCE_ACTIVE_MONTHS)
    minimum = config['reference_orders_money' if money else 'reference_orders_count']
    add('reference_orders', orders, '>=', minimum, None if orders is None else orders >= minimum)
    add('reference_active_months', active, '>=', config['reference_active_months'], None if active is None else active >= config['reference_active_months'])
    add('complete_required_evidence', source.EVIDENCE_MET, '==', True, bool(source.EVIDENCE_MET))
    if source.EVIDENCE_MET and (orders is None or orders < minimum or active is None or active < config['reference_active_months'] or source.REFERENCE_MONTHS != h or source.COMPARISON_MONTHS != h):
        raise ValueError('Evidence gate contradicts required reference/window support')
    x = number(source.REFERENCE_TOTAL if money else source.REFERENCE_ORDERS)
    y = number(source.COMPARISON_TOTAL if money else source.COMPARISON_ORDERS)
    numerator = number(source.REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR)
    aad=number(source.REFERENCE_AAD)
    if (numerator is not None and numerator<0) or (aad is not None and aad<0):
        raise ValueError('Absolute deviations cannot be negative')
    if numerator is not None:
        with localcontext() as context:
            context.prec=50
            if aad!=numerator/(h*h):
                raise ValueError('AAD differs from retained deviation numerator')
    available = x is not None and y is not None and numerator is not None
    if available:
        with localcontext() as context:
            context.prec = 50
            if number(source.REFERENCE_MEAN) != x/h or number(source.COMPARISON_MEAN) != y/h:
                raise ValueError('Recorded monthly means contradict window totals')
        with localcontext() as context:
            context.prec = 50  # inherited Phase 3 comparison arithmetic
            difference = y-x
            variability = abs(difference)*h > multiplier*numerator
            absolute = abs(difference) >= threshold*h
            use_relative = x > 0 and x >= floor*h
            relative_met = abs(difference) >= relative*x if use_relative else True
            add('variability', abs(difference)*h, '>', multiplier*numerator, variability, 'qualification')
            add('absolute_magnitude', abs(difference), '>=', threshold*h, absolute, 'magnitude')
            add('relative_applicability', x, '>0 AND >=', floor*h, use_relative, 'relative_branch')
            add('relative_magnitude', abs(difference), '>=', relative*x, relative_met if use_relative else None,
                'magnitude', 'absolute_and_relative' if use_relative else 'absolute_only')
            if bool(source.VARIABILITY_MET) != variability or bool(source.MAGNITUDE_MET) != (absolute and relative_met):
                raise ValueError('Recorded gates contradict exact comparison evidence')
            expected_direction = 'increase' if difference > 0 else 'decrease' if difference < 0 else 'unchanged'
            if source.DIRECTION != expected_direction:
                raise ValueError('Recorded direction contradicts measurements')
    elif bool(source.EVIDENCE_MET):
        raise ValueError('Assessable comparison lacks required numerical evidence')
    else:
        add('variability', None, '>', None, None, 'qualification')
        add('absolute_magnitude', None, '>=', threshold*h, None, 'magnitude')
        add('relative_magnitude', None, '>=', None, None, 'magnitude')
    for key, expected in [('ABSOLUTE_THRESHOLD', threshold), ('RELATIVE_THRESHOLD', relative), ('VARIABILITY_MULTIPLIER', multiplier)]:
        if number(source[key]) != expected:
            raise ValueError('Comparison parameters differ from specification')
    expected_status = 'unassessable' if not source.EVIDENCE_MET else 'detected' if source.VARIABILITY_MET and source.MAGNITUDE_MET else 'no_detection'
    if source.STATUS != expected_status:
        raise ValueError('Comparison status contradicts gates')
    return conditions

def reconcile_labels(outcomes, relationships):
    rows = []
    for event_id, group in outcomes.groupby('EVENT_ID', sort=True):
        matched = set(group.loc[group.OUTCOME.eq('criteria_met'), 'TYPE_ID'])
        implied = set(); conflicts = []
        for relation in relationships.itertuples():
            if relation.RELATION == 'exclusive' and {relation.TYPE_A, relation.TYPE_B}.issubset(matched):
                conflicts.append(relation.TYPE_A+'/'+relation.TYPE_B)
        if 'ACT_ZERO' in matched:
            implied.add('ACT_DOWN')
            if 'ACT_DOWN' not in matched:
                conflicts.append('subtype_without_direct_parent_match')
        logical = matched | implied; display = logical.copy()
        if 'ACT_ZERO' in display:
            display.discard('ACT_DOWN')
        any_indeterminate = group.OUTCOME.eq('indeterminate').any()
        applicable = group.loc[~group.OUTCOME.eq('not_applicable')]
        assessable = applicable.OUTCOME.isin(['criteria_met', 'criteria_not_met']).any()
        scope = 'outside_scope' if applicable.empty else 'partial' if any_indeterminate and assessable else 'none' if any_indeterminate else 'complete'
        rows.append(dict(EVENT_ID=event_id, PROCESSING_STATUS='conflict' if conflicts else 'ok',
            ASSIGNMENT_STATUS='withheld_conflict' if conflicts else 'assigned' if logical else 'unassigned',
            ASSESSABILITY=scope, DIRECT_LABELS=';'.join(sorted(matched)) or None,
            IMPLIED_LABELS=';'.join(sorted(implied)) or None, LOGICAL_LABELS=';'.join(sorted(logical)) or None,
            DISPLAY_LABELS=None if conflicts else ';'.join(sorted(display)) or None,
            CONFLICT=bool(conflicts), CONFLICT_REASON=';'.join(conflicts) or None))
    return pd.DataFrame(rows, columns=['EVENT_ID','PROCESSING_STATUS','ASSIGNMENT_STATUS','ASSESSABILITY',
        'DIRECT_LABELS','IMPLIED_LABELS','LOGICAL_LABELS','DISPLAY_LABELS','CONFLICT','CONFLICT_REASON'])

def classify_events(evidence, book, specification, helpers):
    """Also accepts independent reference-event evidence; never runs a detector.

    The calling loader enforces the declared evidence partition. A technical
    contract failure raises, withholding publication; it is never a nonmatch.
    """
    validate_event_contract(evidence, book, specification, helpers)
    outcomes = []; traces = []
    features = evidence['feature_evidence'].set_index(['EVENT_ID', 'METRIC'])
    comparisons = evidence['comparisons'].set_index('DETECTION_ID', drop=False)
    members = set(zip(evidence['event_links'].EVENT_ID, evidence['event_links'].DETECTION_ID))
    for event in evidence['events'].sort_values('EVENT_ID').itertuples():
        for type_row in book.sort_values('TYPE_ID').to_dict('records'):
            rule = json.loads(type_row['RULE_JSON']); feature = features.loc[(event.EVENT_ID, rule['metric'])]
            source = comparisons.loc[feature.DETECTION_ID]
            trace_id = 'trace-' + digest([event.EVENT_ID, type_row['TYPE_ID'], feature.DETECTION_ID, rule])[:24]
            applicable = event.TRANSACTIONCURRENCY in type_row['CURRENCIES'].split(';')
            member = (event.EVENT_ID, feature.DETECTION_ID) in members
            conditions = [dict(CONDITION_ID='currency_scope', LEFT_VALUE=json.dumps(event.TRANSACTIONCURRENCY), OPERATOR='in',
                RIGHT_VALUE=json.dumps(type_row['CURRENCIES'].split(';')), CONDITION_RESULT='true' if applicable else 'false', GROUP_ID='applicability', BRANCH='all')]
            reason = None
            if not applicable:
                outcome, reason = 'not_applicable', 'currency_outside_definition'
            else:
                conditions += comparison_conditions(source, specification['configuration'])
                usable = source.EVIDENCE_MET and pd.notna(feature.REFERENCE_VALUE) and pd.notna(feature.COMPARISON_VALUE)
                if not usable:
                    outcome, reason = 'indeterminate', 'required_evidence_unavailable: ' + str(source.REASON)
                else:
                    checks = [('event_member', member, True), ('comparison_status', source.STATUS, rule['comparison_status']),
                              ('direction', source.DIRECTION, rule['direction']), ('evidence_met', bool(source.EVIDENCE_MET), True),
                              ('variability_met', bool(source.VARIABILITY_MET), True), ('magnitude_met', bool(source.MAGNITUDE_MET), True)]
                    if 'comparison_orders_eq' in rule:
                        if pd.isna(source.COMPARISON_ORDERS):
                            raise ValueError('Assessable count comparison lacks its order count')
                        checks.append(('comparison_orders_eq', int(source.COMPARISON_ORDERS), rule['comparison_orders_eq']))
                    matched = all(left == right for _, left, right in checks)
                    outcome = 'criteria_met' if matched else 'criteria_not_met'
                    failed = [key for key, left, right in checks if left != right]
                    reason = 'documented_conditions_met' if matched else ';'.join(failed) + '; no_stability_claim'
                    for key, left, right in checks:
                        conditions.append(dict(CONDITION_ID=key, LEFT_VALUE=json.dumps(plain(left)), OPERATOR='==', RIGHT_VALUE=json.dumps(plain(right)),
                            CONDITION_RESULT='true' if left == right else 'false', GROUP_ID='assignment_all', BRANCH='all'))
            if outcome in ['indeterminate','not_applicable']:
                skipped=[('event_member',member,True),('comparison_status',source.STATUS,rule['comparison_status']),
                    ('direction',source.DIRECTION,rule['direction']),('evidence_met',source.EVIDENCE_MET,True),
                    ('variability_met',source.VARIABILITY_MET,True),('magnitude_met',source.MAGNITUDE_MET,True)]
                if 'comparison_orders_eq' in rule:
                    skipped.append(('comparison_orders_eq',source.COMPARISON_ORDERS,rule['comparison_orders_eq']))
                for key,left,right in skipped:
                    conditions.append(dict(CONDITION_ID=key,LEFT_VALUE=json.dumps(plain(left)),OPERATOR='==',RIGHT_VALUE=json.dumps(plain(right)),
                        CONDITION_RESULT='not_evaluated',GROUP_ID='assignment_all',BRANCH='blocked_by_applicability_or_evidence'))
            for index, condition in enumerate(conditions):
                traces.append(dict(EVENT_ID=event.EVENT_ID, TYPE_ID=type_row['TYPE_ID'], TRACE_ID=trace_id,
                    DETECTION_ID=feature.DETECTION_ID, CONDITION_ORDER=str(index), **condition))
            outcomes.append(dict(EVENT_ID=event.EVENT_ID, TYPE_ID=type_row['TYPE_ID'], TRACE_ID=trace_id,
                DETECTION_ID=feature.DETECTION_ID, OUTCOME=outcome, REASON=reason, DIRECT_MATCH=outcome=='criteria_met',
                CUSTOMER_ID=event.CUSTOMER_ID, TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY, METRIC=rule['metric'], UNIT=feature.UNIT,
                REFERENCE_START=feature.REFERENCE_START, BOUNDARY=feature.BOUNDARY, COMPARISON_END=feature.COMPARISON_END,
                REFERENCE_VALUE=feature.REFERENCE_VALUE, COMPARISON_VALUE=feature.COMPARISON_VALUE,
                QUALITY_RESTRICTION=feature.QUALITY_RESTRICTION, FOLLOWUP_STATUS=feature.FOLLOWUP_STATUS,
                EMPIRICAL_SCOPE='GBP_not_established' if event.TRANSACTIONCURRENCY=='GBP' else 'EUR_example_only' if event.TRANSACTIONCURRENCY=='EUR' else 'outside_defined_currency_scope'))
    outcome_columns = ['EVENT_ID','TYPE_ID','TRACE_ID','DETECTION_ID','OUTCOME','REASON','DIRECT_MATCH','CUSTOMER_ID','TRANSACTIONCURRENCY',
        'METRIC','UNIT','REFERENCE_START','BOUNDARY','COMPARISON_END','REFERENCE_VALUE','COMPARISON_VALUE','QUALITY_RESTRICTION','FOLLOWUP_STATUS','EMPIRICAL_SCOPE']
    condition_columns = ['EVENT_ID','TYPE_ID','TRACE_ID','DETECTION_ID','CONDITION_ORDER','CONDITION_ID','LEFT_VALUE','OPERATOR','RIGHT_VALUE','CONDITION_RESULT','GROUP_ID','BRANCH']
    outcomes = pd.DataFrame(outcomes, columns=outcome_columns)
    return dict(type_outcomes=outcomes, rule_conditions=pd.DataFrame(traces, columns=condition_columns),
                assignments=reconcile_labels(outcomes, helpers['type_relationships'](book)))


# In[4]:


def description_policy():
    return dict(version='phase5-description-v0.1.0', language='en', rate_places=2, money_places=2,
        percent_places=1, rounding='ROUND_HALF_UP', label_space='all_five_logical_types',
        parent_display='suppress_ACT_DOWN_when_ACT_ZERO',
        scope='customer_currency_event', average_role='anchor_descriptive_only',
        content='context;qualifying_dimensions;other_dimension_status;rationale;consequential_limits',
        unsupported_interpretations='No motives, causal explanations, churn, revenue, business attributes or future behaviour',
        relative_policy='Use inherited RELATIVE_STATUS=defined only; no new floor',
        evaluation_unit='short_text_required_items_separate_from_linked_evidence',
        evidence_unit='all_three_core_measures_with_actual_windows')

def format_number(value, places):
    value = number(value)
    if value is None:
        return 'unavailable'
    with localcontext() as context:
        context.prec = max(100, len(value.as_tuple().digits)+abs(value.adjusted())+places+5)
        rounded = value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
        if rounded == 0:
            rounded = abs(rounded)
        return format(rounded, f'.{places}f')

def window_text(start, end):
    return pd.Timestamp(start).strftime('%B %Y') + ' to ' + (pd.Timestamp(end)-pd.DateOffset(months=1)).strftime('%B %Y')

def describe_events(results, evidence, versions, policy):
    components = []; records = []; evidence_rows = []; descriptions = []
    comparisons = evidence['comparisons'].set_index('DETECTION_ID', drop=False)
    for assignment in results['assignments'].sort_values('EVENT_ID').itertuples():
        event = evidence['events'].set_index('EVENT_ID').loc[assignment.EVENT_ID]
        features = evidence['feature_evidence'].loc[evidence['feature_evidence'].EVENT_ID.eq(assignment.EVENT_ID)].set_index('METRIC', drop=False)
        outcomes = results['type_outcomes'].loc[results['type_outcomes'].EVENT_ID.eq(assignment.EVENT_ID)]
        description_id = 'desc-' + digest([assignment.EVENT_ID, versions, policy])[:24]
        start_index = len(components)
        def append(kind, text, facts, refs, trace_ids=None):
            component_id = 'component-' + digest([description_id, kind, facts, refs])[:24]
            components.append(dict(DESCRIPTION_ID=description_id, EVENT_ID=assignment.EVENT_ID, COMPONENT_ID=component_id,
                COMPONENT_ORDER=str(len(components)-start_index), KIND=kind, TEXT=text,
                FACTS_JSON=json.dumps(plain(facts), sort_keys=True), SOURCE_REFS_JSON=json.dumps(refs),
                TRACE_IDS=';'.join(sorted(trace_ids or [])) or None, REQUIRED_ITEM=kind,
                PROVENANCE='measurement_or_executed_rule; no_customer_causal_interpretation'))
        labels = assignment.DISPLAY_LABELS
        append('context', f"Event {assignment.EVENT_ID} concerns customer {event.CUSTOMER_ID}'s {event.TRANSACTIONCURRENCY} orders. "
            f"Its anchor comparison is {window_text(event.REFERENCE_START,event.BOUNDARY)} versus {window_text(event.BOUNDARY,event.COMPARISON_END)}.",
            dict(customer=event.CUSTOMER_ID, currency=event.TRANSACTIONCURRENCY), [f'events:{assignment.EVENT_ID}'])
        if assignment.CONFLICT:
            append('conflict', 'Conflicting criteria results prevent an accepted type assignment and behavioural description.',
                dict(reason=assignment.CONFLICT_REASON), [f'assignments:{assignment.EVENT_ID}'])
        else:
            append('labels', f'Assigned types: {labels.replace(";", ", ")}.' if labels else
                'No taxonomy type is assigned. This does not establish unchanged purchasing behaviour.',
                dict(display_labels=labels, logical_labels=assignment.LOGICAL_LABELS), [f'assignments:{assignment.EVENT_ID}'])
        qualifying_windows = []
        for metric in ['ORDERCOUNT', 'TOTALORDERNETVALUE', 'AVGORDERNETVALUE']:
            feature = features.loc[metric]; source = comparisons.loc[feature.DETECTION_ID]
            relevant = outcomes.loc[outcomes.METRIC.eq(metric)]
            trace_ids = relevant.TRACE_ID.tolist()
            ref = f'feature_evidence:{assignment.EVENT_ID}:{metric}'
            source_ref = f'comparisons:{feature.DETECTION_ID}'
            row = dict(EVENT_ID=assignment.EVENT_ID, DESCRIPTION_ID=description_id, METRIC=metric,
                DETECTION_ID=feature.DETECTION_ID, CUSTOMER_ID=event.CUSTOMER_ID, TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY,
                UNIT=feature.UNIT, REFERENCE_START=feature.REFERENCE_START, BOUNDARY=feature.BOUNDARY, COMPARISON_END=feature.COMPARISON_END,
                REFERENCE_VALUE=feature.REFERENCE_VALUE, COMPARISON_VALUE=feature.COMPARISON_VALUE,
                ABSOLUTE_CHANGE=feature.ABSOLUTE_CHANGE, RELATIVE_CHANGE=feature.RELATIVE_CHANGE,
                RELATIVE_STATUS=feature.RELATIVE_STATUS, REFERENCE_ORDERS=source.REFERENCE_ORDERS,
                COMPARISON_ORDERS=source.COMPARISON_ORDERS, REFERENCE_TOTAL=source.REFERENCE_TOTAL,
                COMPARISON_TOTAL=source.COMPARISON_TOTAL, EVIDENCE_ROLE='anchor_descriptive' if metric=='AVGORDERNETVALUE' else
                    'assignment_driving' if relevant.OUTCOME.eq('criteria_met').any() else 'nonqualifying_or_unassessable',
                ANCHOR_STATUS=feature.ANCHOR_STATUS, FOLLOWUP_STATUS=feature.FOLLOWUP_STATUS,
                FOLLOWUP_START=feature.FOLLOWUP_START,FOLLOWUP_END=feature.FOLLOWUP_END,FOLLOWUP_VALUE=feature.FOLLOWUP_VALUE,
                FOLLOWUP_MONTHS=feature.FOLLOWUP_MONTHS,FOLLOWUP_REASON=feature.FOLLOWUP_REASON,
                FOLLOWUP_B_ORDERS=feature.FOLLOWUP_B_ORDERS,FOLLOWUP_QUALITY_RESTRICTION=feature.FOLLOWUP_QUALITY_RESTRICTION,
                QUALITY_RESTRICTION=feature.QUALITY_RESTRICTION, SOURCE_REFS_JSON=json.dumps([ref,source_ref]))
            evidence_rows.append(row)
            if assignment.CONFLICT:
                continue
            if metric == 'AVGORDERNETVALUE':
                if number(source.COMPARISON_ORDERS) == 0:
                    append('undefined_average', 'Average order value is undefined in the zero-order anchor comparison window.',
                        dict(comparison_orders=source.COMPARISON_ORDERS, average=feature.COMPARISON_VALUE), [ref,source_ref])
                continue
            met = relevant.loc[relevant.OUTCOME.eq('criteria_met')]
            dimension = 'Ordering activity' if metric=='ORDERCOUNT' else 'Recorded net order value per month'
            if not met.empty:
                qualifying_windows.append((feature.REFERENCE_START,feature.BOUNDARY,feature.COMPARISON_END))
                before_period = window_text(feature.REFERENCE_START, feature.BOUNDARY)
                after_period = window_text(feature.BOUNDARY, feature.COMPARISON_END)
                direction = 'increased' if number(feature.ABSOLUTE_CHANGE)>0 else 'decreased'
                ratio = ''
                if feature.RELATIVE_STATUS == 'defined' and pd.notna(feature.RELATIVE_CHANGE):
                    ratio = ' (' + format_number(number(feature.RELATIVE_CHANGE)*100,policy['percent_places']) + '%)'
                if metric == 'ORDERCOUNT':
                    before_count, after_count = int(source.REFERENCE_ORDERS), int(source.COMPARISON_ORDERS)
                    before_unit='order' if before_count==1 else 'orders';after_unit='order' if after_count==1 else 'orders'
                    phrase = (f'{dimension} {direction} from {before_count} {before_unit} in {before_period} to {after_count} {after_unit} in {after_period}, '
                        f"equivalent to {format_number(feature.REFERENCE_VALUE,policy['rate_places'])} and {format_number(feature.COMPARISON_VALUE,policy['rate_places'])} orders per month"
                        f" (change: {format_number(feature.ABSOLUTE_CHANGE,policy['rate_places'])} orders per month){ratio}.")
                else:
                    phrase = (f'{dimension} {direction} from {event.TRANSACTIONCURRENCY} {format_number(feature.REFERENCE_VALUE,policy["money_places"])} '
                        f'in {before_period} to {event.TRANSACTIONCURRENCY} {format_number(feature.COMPARISON_VALUE,policy["money_places"])} in {after_period}'
                        f' (change: {event.TRANSACTIONCURRENCY} {format_number(feature.ABSOLUTE_CHANGE,policy["money_places"])} per month){ratio}.')
                append('observed_'+metric, phrase, row, [ref,source_ref], met.TRACE_ID.tolist())
                if metric=='TOTALORDERNETVALUE' and source.COMPARISON_ORDERS==1:
                    append('single_order_value', 'The monetary comparison window contains only one eligible order; its total is based on that order.',
                        dict(comparison_orders=source.COMPARISON_ORDERS,comparison_total=source.COMPARISON_TOTAL),[source_ref])
                specific = set(met.TYPE_ID)
                if 'ACT_ZERO' in specific:
                    rationale = 'The qualifying activity decrease and exactly zero eligible orders in the complete six-month comparison window meet ACT_ZERO.'
                else:
                    rationale = ('The '+('increase' if direction=='increased' else 'decrease')+
                        ' meets the evidence requirements, strictly exceeds the reference variability threshold, and satisfies the applicable magnitude criteria.')
                append('rationale_'+metric, rationale, dict(types=sorted(specific), outcome='criteria_met'),
                    [f'type_outcomes:{assignment.EVENT_ID}:{t}' for t in sorted(specific)], met.TRACE_ID.tolist())
            elif relevant.OUTCOME.eq('indeterminate').any():
                minimum_rows=results['rule_conditions'].loc[results['rule_conditions'].TRACE_ID.isin(trace_ids)&results['rule_conditions'].CONDITION_ID.eq('reference_orders')]
                minimum=int(json.loads(minimum_rows.iloc[0].RIGHT_VALUE)) if len(minimum_rows) else None
                reason = str(source.REASON)
                text = f'{dimension} types are indeterminate because the required comparison evidence is insufficient or unavailable.'
                if 'insufficient_reference_orders' in reason and pd.notna(source.REFERENCE_ORDERS) and minimum is not None:
                    text += f' The reference window contains {int(source.REFERENCE_ORDERS)} orders; {minimum} are required.'
                append('indeterminate_'+metric, text, dict(reason=reason, reference_orders=source.REFERENCE_ORDERS), [ref,source_ref], trace_ids)
            elif relevant.OUTCOME.eq('not_applicable').all():
                append('not_applicable_'+metric, f'{dimension} types are outside the codebook currency scope.',
                    dict(outcomes='not_applicable'), [ref], trace_ids)
            else:
                failed = []
                if not source.VARIABILITY_MET:failed.append('variability')
                if not source.MAGNITUDE_MET:failed.append('magnitude')
                if feature.ANCHOR_STATUS=='detected_other_event':failed.append('event membership')
                suffix = ' The ' + ' and '.join(failed) + ' condition is not met.' if failed else ''
                append('nonmatch_'+metric, f'No {"activity" if metric=="ORDERCOUNT" else "value"}-change type is assigned for this event.'+
                    suffix+' This does not establish an unchanged dimension.', dict(status=feature.ANCHOR_STATUS, failed=failed), [ref,source_ref], trace_ids)
            if not met.empty:
                status = feature.FOLLOWUP_STATUS
                if status == 'supported_in_followup_window':
                    append('followup_'+metric, 'A separate disjoint follow-up comparison supports the contrast; this does not establish uninterrupted persistence.',
                        dict(status=status,start=feature.FOLLOWUP_START,end=feature.FOLLOWUP_END,value=feature.FOLLOWUP_VALUE), [ref])
                elif status == 'not_supported_in_followup_window':
                    append('followup_'+metric, 'The separate follow-up comparison does not support the contrast; persistence is not established.',
                        dict(status=status,start=feature.FOLLOWUP_START,end=feature.FOLLOWUP_END), [ref])
                else:
                    append('followup_'+metric, 'Follow-up evidence is insufficient or unavailable; persistence is not established.',
                        dict(status=status,reason=feature.FOLLOWUP_REASON), [ref])
                if pd.notna(feature.FOLLOWUP_B_ORDERS) and feature.FOLLOWUP_B_ORDERS>0:
                    append('followup_b_'+metric,'The follow-up evidence includes B-status orders with unknown recorded-amount semantics.',
                        dict(b_orders=feature.FOLLOWUP_B_ORDERS),[ref+':FOLLOWUP_B_ORDERS'])
                if pd.notna(feature.FOLLOWUP_QUALITY_RESTRICTION) and str(feature.FOLLOWUP_QUALITY_RESTRICTION) not in ['','None']:
                    append('followup_quality_'+metric,'Recorded follow-up restriction: '+str(feature.FOLLOWUP_QUALITY_RESTRICTION)+'.',
                        dict(restriction=feature.FOLLOWUP_QUALITY_RESTRICTION),[ref+':FOLLOWUP_QUALITY_RESTRICTION'])
        if len(set(qualifying_windows)) > 1:
            append('different_windows', 'The metric-specific comparison windows differ; a common onset is not established.',
                dict(windows=qualifying_windows), [f'feature_evidence:{assignment.EVENT_ID}'])
        if features.B_ORDERS.fillna(0).gt(0).any():
            append('b_semantics', 'The comparison evidence includes B-status orders; the exact meaning of their recorded amounts remains unknown.',
                dict(b_counts=features.B_ORDERS.to_dict()), [f'feature_evidence:{assignment.EVENT_ID}:B_ORDERS'])
        restrictions = sorted({str(v) for v in features.QUALITY_RESTRICTION.dropna() if str(v).strip() and str(v)!='None'})
        if restrictions:
            append('quality', 'Recorded comparison restrictions: '+'; '.join(restrictions)+'.', dict(restrictions=restrictions), [f'feature_evidence:{assignment.EVENT_ID}:QUALITY_RESTRICTION'])
        if str(event.REVIEW_STATUS) in ['ambiguous','insufficient_evidence']:
            append('upstream_review', 'The earlier event review retains the status '+str(event.REVIEW_STATUS)+'; numerical matches do not resolve it.',
                dict(status=event.REVIEW_STATUS), [f'events:{assignment.EVENT_ID}:REVIEW_STATUS'])
        cases=evidence.get('cases',pd.DataFrame())
        if {'EVENT_ID','CASE_ID','REVIEW_STATUS'}.issubset(cases):
            for case in cases.loc[cases.EVENT_ID.eq(assignment.EVENT_ID)].to_dict('records'):
                if case['REVIEW_STATUS'] in ['ambiguous','insufficient_evidence','suspected_artifact']:
                    append('upstream_case_review_'+str(case['CASE_ID']),
                        'The earlier case review retains the status '+str(case['REVIEW_STATUS'])+'; numerical matches do not resolve its evidence limitations.',
                        dict(case_id=case['CASE_ID'],status=case['REVIEW_STATUS'],notes=case.get('REVIEW_NOTES')),
                        [f'cases:{case["CASE_ID"]}:REVIEW_STATUS',f'cases:{case["CASE_ID"]}:REVIEW_NOTES'])
        if event.TRANSACTIONCURRENCY=='GBP':
            append('gbp_scope', 'Empirical support for GBP applicability is not established.',dict(scope='GBP_not_established'),['codebook:EMPIRICAL_SUPPORT_SCOPE'])
        local = components[start_index:]
        text = ' '.join(c['TEXT'] for c in local)
        records.append(dict(DESCRIPTION_ID=description_id,EVENT_ID=assignment.EVENT_ID,CUSTOMER_ID=event.CUSTOMER_ID,
            TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY,EVIDENCE_PARTITION=versions.get('evidence_partition','development'),EVENT_ANCHOR=event.ANCHOR_DETECTION_ID,
            LOGICAL_LABELS=assignment.LOGICAL_LABELS,DISPLAY_LABELS=assignment.DISPLAY_LABELS,ASSESSABILITY=assignment.ASSESSABILITY,
            VERSIONS_JSON=json.dumps(plain(versions),sort_keys=True),POLICY_HASH=digest(policy),TEMPLATE_VERSION=policy['version'],
            OMITTED_ITEMS_JSON=json.dumps({'average_in_short_text':'available in mandatory evidence table; anchor descriptive only',
                'causes_and_customer_attributes':'unsupported; excluded by scope'})))
        descriptions.append(dict(DESCRIPTION_ID=description_id,EVENT_ID=assignment.EVENT_ID,TEXT=text,TEXT_SHA256=hashlib.sha256(text.encode()).hexdigest()))
    return dict(description_records=pd.DataFrame(records,columns=['DESCRIPTION_ID','EVENT_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','EVIDENCE_PARTITION',
            'EVENT_ANCHOR','LOGICAL_LABELS','DISPLAY_LABELS','ASSESSABILITY','VERSIONS_JSON','POLICY_HASH','TEMPLATE_VERSION','OMITTED_ITEMS_JSON']),
        description_components=pd.DataFrame(components,columns=['DESCRIPTION_ID','EVENT_ID','COMPONENT_ID','COMPONENT_ORDER','KIND','TEXT','FACTS_JSON',
            'SOURCE_REFS_JSON','TRACE_IDS','REQUIRED_ITEM','PROVENANCE']),
        description_evidence=pd.DataFrame(evidence_rows,columns=['EVENT_ID','DESCRIPTION_ID','METRIC','DETECTION_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','UNIT',
            'REFERENCE_START','BOUNDARY','COMPARISON_END','REFERENCE_VALUE','COMPARISON_VALUE','ABSOLUTE_CHANGE','RELATIVE_CHANGE','RELATIVE_STATUS',
            'REFERENCE_ORDERS','COMPARISON_ORDERS','REFERENCE_TOTAL','COMPARISON_TOTAL','EVIDENCE_ROLE','ANCHOR_STATUS','FOLLOWUP_STATUS',
            'FOLLOWUP_START','FOLLOWUP_END','FOLLOWUP_VALUE','FOLLOWUP_MONTHS','FOLLOWUP_REASON','FOLLOWUP_B_ORDERS','FOLLOWUP_QUALITY_RESTRICTION',
            'QUALITY_RESTRICTION','SOURCE_REFS_JSON']),
        descriptions=pd.DataFrame(descriptions,columns=['DESCRIPTION_ID','EVENT_ID','TEXT','TEXT_SHA256']))


# In[5]:


def validate_descriptions(bundle):
    """Mechanical consistency only; independent factual/content review is still required."""
    for row in bundle['descriptions'].itertuples():
        items = bundle['description_components'].loc[bundle['description_components'].DESCRIPTION_ID.eq(row.DESCRIPTION_ID)]
        if items.empty or ' '.join(items.TEXT) != row.TEXT or hashlib.sha256(row.TEXT.encode()).hexdigest()!=row.TEXT_SHA256:
            raise ValueError('Rendered text differs from structured components')
        if not items.SOURCE_REFS_JSON.map(lambda value: bool(json.loads(value))).all():
            raise ValueError('Description component lacks evidence')
        if '{' in row.TEXT or '}' in row.TEXT:
            raise ValueError('Unreplaced template placeholder')
    if set(bundle['descriptions'].EVENT_ID) != set(bundle['description_records'].EVENT_ID):
        raise ValueError('Description event accounting mismatch')
    return True


# In[6]:


def safe_reference(root, relative):
    relative = Path(relative)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Invalid relative artifact reference')
    path = Path(root)/relative
    if any(p.is_symlink() for p in (path,*path.parents)):
        raise ValueError('Symlink artifact is unsupported')
    return path

def authored_fingerprint(path):
    notebook = json.loads(Path(path).read_text(encoding='utf-8'))
    material = [dict(cell_type=c['cell_type'],source=''.join(c['source'])) for c in notebook['cells']]
    return hashlib.sha256(json.dumps(material,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def library_fingerprint(path, tag):
    notebook=json.loads(Path(path).read_text(encoding='utf-8'))
    material=[''.join(c['source']) for c in notebook['cells'] if tag in c.get('metadata',{}).get('tags',[])]
    if not material:
        raise ValueError('Definition-only source missing')
    return hashlib.sha256(json.dumps(material,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()

def operational_fingerprint(path):
    """Bind every authored operational cell; only review-input values are excluded.

    Review entries/summary prose are independently bound by the final assessment.
    Exclusion is limited to simple assignments to the four documented inputs.
    """
    notebook=json.loads(Path(path).read_text(encoding='utf-8'));material=[]
    review_inputs={'EVENT_REVIEWS','RESEARCHER_SUMMARIES','RESEARCHER_REVIEW_CONFIRMED','FINAL_REVIEW_BINDING'}
    for cell in notebook['cells']:
        source=''.join(cell['source'])
        if cell['cell_type']=='code':
            tree=ast.parse(source)
            tree.body=[node for node in tree.body if not (isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in review_inputs)]
            source=ast.dump(tree,include_attributes=False)
        material.append(dict(cell_type=cell['cell_type'],source=source))
    return digest(material)

def load_phase5_inputs(data_dir, output_dir, expected):
    """Full metadata/provenance checks precede behavioural loading.

    Uses the Phase 4 development-only Phase 3 loader. No notebook analytical
    cell, detector, evaluation history, archive or generator is executed.
    """
    from config.publication_integrity import source_identity_matches, reviewed_digest
    data_dir,output_dir=Path(data_dir),Path(output_dir);root=data_dir.parent.parent
    current=output_dir/'phase4/current';reusable=data_dir/'processed/phase4_taxonomy/current'
    record_path=current/'run_record.json'
    safe_reference(root,record_path.relative_to(root))
    record=json.loads(record_path.read_text())
    for key in ['run_id','phase3_run_id','codebook_version','codebook_hash']:
        if record.get(key)!=expected[key]:
            raise ValueError('Unexpected Phase 4 '+key)
    if not all(record.get(k) is True for k in ['review_confirmed','final_review_supported','technical_verified','roundtrip_verified','phase_complete','released_for_phase5']):
        raise ValueError('Phase 4 release is not current')
    if record.get('final_evaluation_released') is not False or record.get('calibration_tasks')!=[]:
        raise ValueError('Unexpected evaluation/calibration contract')
    source=safe_reference(root,record['source_notebook'])
    if not source_identity_matches(root, source, 'authored', authored_fingerprint(source), record['source_notebook_sha256']) or not source_identity_matches(root, source, 'library', library_fingerprint(source,'phase4-library'), record['library_hash']):
        raise ValueError('Phase 4 source/library fingerprint changed')
    helpers=load_definitions(source,'phase4-library')
    helpers['verify_manifest'](current)
    for key in ['input_files','reusable_artifacts']:
        for entry in record[key]:safe_reference(root,entry['FILE'])
        helpers['verify_fingerprints'](root,record[key])
    names=['codebook','parameters','relationships','cases','case_probes','combinations','type_examples',
           'analyst_case_reviews','decisions','revisions','iterations','review_history','scope_restrictions']
    required={str((reusable/(name+suffix)).relative_to(root)) for name in names for suffix in ['.csv','.parquet','.schema.json']}
    required|={str((reusable/name).relative_to(root)) for name in ['run_reference.json','phase5_handoff.md','type_codebook.md','taxonomy_overview.md']}
    if len(record['reusable_artifacts'])!=len(required) or {e['FILE'] for e in record['reusable_artifacts']}!=required:
        raise ValueError('Unexpected reusable taxonomy artifact set')
    reference=json.loads((reusable/'run_reference.json').read_text())
    for key in ['run_id','phase3_run_id','codebook_version','codebook_hash','released_for_phase5','final_evaluation_released','codebook_status']:
        if reference.get(key)!=record.get(key):raise ValueError('Taxonomy reference mismatch')
    taxonomy={name:helpers['read_typed'](reusable/name) for name in names}
    specification=record['detection_specification']
    if reviewed_digest(root, 'phase4.codebook', legacy_codebook_hash(taxonomy['codebook'],specification,record['codebook_version'],helpers))!=record['codebook_hash']:
        raise ValueError('Reloaded taxonomy differs from released codebook hash')
    for name,value in [('parameters',helpers['parameter_table'](specification)),('relationships',helpers['type_relationships'](taxonomy['codebook']))]:
        if frame_records(taxonomy[name])!=frame_records(value):raise ValueError('Taxonomy '+name+' differs from definitions')
    cases=taxonomy['cases'];history=taxonomy['review_history']
    reviewed,_=helpers['reconcile_reviews'](cases.drop(columns=['PHASE4_REVIEW_STATUS','PHASE4_REVIEW_NOTES']),frame_records(history))
    binding=helpers['assessment_binding'](cases,record['codebook_hash'],record['library_hash'],taxonomy['revisions'])
    if binding!=record['assessment_binding'] or not reviewed.PHASE4_REVIEW_STATUS.eq('confirmed').all():
        raise ValueError('Taxonomy case review binding is stale')
    if not helpers['final_review_supported'](record['final_review_summaries'],record['assessment_binding'],binding,taxonomy['revisions'],record['codebook_version']):
        raise ValueError('Taxonomy final review is unsupported')
    upstream=helpers['load_phase4_inputs'](data_dir,output_dir,expected['phase3_run_id'])
    if upstream['specification']!=specification:
        raise ValueError('Phase 3 specification changed')
    # Explicitly retain the same development-only boundary before every downstream analysis.
    helpers['require_development'](upstream['tables'],upstream['manifest'])
    inputs=list(record['input_files'])+list(record['reusable_artifacts'])
    inputs.append(dict(FILE=str(source.relative_to(root)),SHA256=helpers['sha256_file'](source)))
    inputs.append(dict(FILE=str(record_path.relative_to(root)),SHA256=helpers['sha256_file'](record_path)))
    for entry in helpers['verify_manifest'](current):
        inputs.append(dict(FILE=str((current/entry['FILE']).relative_to(root)),SHA256=entry['SHA256']))
    unique={entry['FILE']:entry['SHA256'] for entry in inputs}
    if any(unique[e['FILE']]!=e['SHA256'] for e in inputs):raise ValueError('Conflicting input fingerprints')
    return dict(helpers=helpers,evidence=upstream['tables'],manifest=upstream['manifest'],taxonomy=taxonomy,
        specification=specification,phase4_record=record,input_files=[dict(FILE=k,SHA256=v) for k,v in sorted(unique.items())],
        root=root,start=upstream['start'],end=upstream['end'])

def phase5_schema(frame, helpers):
    schema=helpers['schema_for'](frame)
    booleans={'DIRECT_MATCH','REQUIRED','RELEASED','VERIFIED'}
    return pa.schema([pa.field(f.name,pa.bool_()) if f.name in booleans else f for f in schema])

def review_topics():
    return ['codebook_conformity','event_accounting_and_combinations','trace_faithfulness',
            'description_correctness_and_completeness','restrictions_and_provenance','method_freeze_and_phase6_readiness']

def review_state(results, descriptions, method, reviews, summaries, confirmed, technical_ok, final_binding=None):
    check_keys(results['assignments'],['EVENT_ID'],'assignments')
    supplied=pd.DataFrame(reviews,columns=['EVENT_ID','REVIEW_BINDING','STATUS','NOTES','REVIEWER'])
    if not supplied.empty:
        check_keys(supplied,['EVENT_ID','REVIEW_BINDING'],'Phase 5 reviews')
        if supplied.isna().any().any() or not supplied.STATUS.isin(['confirmed','needs_revision']).all() or not supplied.NOTES.str.strip().ne('').all() or not supplied.REVIEWER.str.strip().ne('').all():
            raise ValueError('Invalid researcher review')
    rows=[]
    for event_id in results['assignments'].EVENT_ID:
        payload={k:frame_records(v.loc[v.EVENT_ID.eq(event_id)]) for k,v in {**results,**descriptions}.items()}
        binding=digest(dict(event=payload,method=method))
        match=supplied.loc[supplied.EVENT_ID.eq(event_id)&supplied.REVIEW_BINDING.eq(binding)]
        status=match.iloc[0].STATUS if len(match) else 'stale' if supplied.EVENT_ID.eq(event_id).any() else 'pending'
        rows.append(dict(EVENT_ID=event_id,REVIEW_BINDING=binding,STATUS=status,
            NOTES=match.iloc[0].NOTES if len(match) else None,REVIEWER=match.iloc[0].REVIEWER if len(match) else None))
    table=pd.DataFrame(rows,columns=['EVENT_ID','REVIEW_BINDING','STATUS','NOTES','REVIEWER'])
    assessment_binding=final_binding_current(method,table,summaries)
    substantive=set(summaries)==set(review_topics()) and all(isinstance(v,str) and bool(v.strip()) for v in summaries.values())
    reviewed=not table.empty and table.STATUS.eq('confirmed').all()
    complete=bool(confirmed and final_binding==assessment_binding and substantive and reviewed and technical_ok and not results['assignments'].CONFLICT.any())
    return dict(reviews=table,review_history=supplied,assessment_binding=assessment_binding,
        phase_complete=complete,released_for_phase6=complete,method_status='frozen' if complete else 'pending_researcher_review')

def final_binding_current(method, table, summaries):
    return digest(dict(method=method,reviews=frame_records(table),scientific_summaries=summaries))


# In[7]:


def compare_phase4_probes(outcomes, probes):
    historical=probes.loc[probes.EVENT_ID.notna(),['CASE_ID','EVENT_ID','TYPE_ID','OUTCOME']].rename(columns={'OUTCOME':'PHASE4_OUTCOME'})
    joined=historical.merge(outcomes[['EVENT_ID','TYPE_ID','OUTCOME','TRACE_ID']],on=['EVENT_ID','TYPE_ID'],how='left',validate='one_to_one')
    joined['PASSED']=joined.PHASE4_OUTCOME.eq(joined.OUTCOME)
    joined['INTERPRETATION']='Development consistency comparison, not independent ground truth; investigate every difference'
    return joined

def run_contract_tests(root, source_notebook):
    """Only invented-fixture Phase 5 tests; no analytical orchestration/generators."""
    import importlib
    import io
    import sys
    import unittest
    tests=Path(root)/'setup/tests'
    original=list(sys.path);sys.path.insert(0,str(tests))
    module=None;previous=None
    try:
        module=importlib.import_module('test_phase5_contracts');previous=module.NOTEBOOK
        module.NOTEBOOK=Path(source_notebook)
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(module.Phase5Contracts)
        log=io.StringIO();result=unittest.TextTestRunner(stream=log,verbosity=1).run(suite)
        return pd.DataFrame([dict(CHECK='invented_phase5_contract_suite',PASSED=result.wasSuccessful(),COUNT=result.testsRun,
            INTERPRETATION='Invented fixtures only; not empirical phase completion',DETAILS=log.getvalue())])
    finally:
        if module is not None and previous is not None:module.NOTEBOOK=previous
        sys.path[:]=original

def plot_assignment_summary(results):
    import matplotlib.pyplot as plt
    figure,axes=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    outcomes=results['type_outcomes']
    if not outcomes.empty:
        counts=pd.crosstab(outcomes.TYPE_ID,outcomes.OUTCOME).reindex(columns=['criteria_met','criteria_not_met','indeterminate','not_applicable'],fill_value=0)
        counts.plot.bar(stacked=True,ax=axes[0]);axes[0].set_ylabel('Event-type outcomes');axes[0].set_xlabel('Type')
        axes[0].legend(fontsize=7)
        results['assignments'].ASSIGNMENT_STATUS.value_counts().plot.bar(ax=axes[1]);axes[1].set_ylabel('Events')
    else:
        for axis in axes:axis.text(.5,.5,'No input events',ha='center',transform=axis.transAxes)
    axes[0].set_title('All criteria outcomes, including parent types');axes[1].set_title('Processing coverage, not accuracy')
    return figure

def verify_results(results, evidence, descriptions, book, specification, helpers, policy, versions):
    """Developer consistency checks, NOT independent accuracy or text evaluation."""
    expected=classify_events(evidence,book,specification,helpers)
    rebuilt=describe_events(expected,evidence,versions,policy)
    validate_descriptions(descriptions)
    rows=[]
    for name,frame in {**expected,**rebuilt}.items():
        actual={**results,**descriptions}[name]
        rows.append(dict(CHECK=name+'_deterministic_reproduction',PASSED=frame_records(frame)==frame_records(actual),
            INTERPRETATION='Implementation consistency only; independent expectations are covered by invented tests and later review'))
    rows.append(dict(CHECK='all_events_five_types_three_descriptors',PASSED=(
        len(results['type_outcomes'])==5*len(evidence['events']) and len(descriptions['description_evidence'])==3*len(evidence['events'])
        and set(results['assignments'].EVENT_ID)==set(evidence['events'].EVENT_ID)),INTERPRETATION='Complete processing, not classification accuracy'))
    return pd.DataFrame(rows)

def phase5_report(tables, record):
    assignments=tables['assignments'];descriptions=tables['descriptions']
    prefix=record['report_prefix']
    text='# Phase 5 classification and explanation report\n\n'
    text+=f"Run `{record['run_id']}`; taxonomy `{record['codebook_version']}`. Development only.\n\n"
    text+=f"Events: {len(assignments)}; type outcomes: {len(tables['type_outcomes'])}; descriptions: {len(descriptions)}.\n\n"
    text+='These are automatic results, not independent evaluation labels or accuracy estimates.\n\n'
    text+='## Researcher assessment\n\n'
    for topic,value in record['review_summaries'].items():text+=f'**{topic}:** {value or "Pending researcher assessment."}\n\n'
    text+='## Evidence and reviews\n\n'
    for name in sorted(tables):text+=f'[{name}]({prefix}tables/{name}.csv): {len(tables[name])} rows\n\n'
    text+='## Event descriptions\n\n'
    for row in descriptions.itertuples():
        text+=f'### {row.EVENT_ID}\n\n{row.TEXT}\n\n'
        text+=f'[Structured facts and windows]({prefix}tables/description_evidence.csv); [claim sources]({prefix}tables/description_components.csv); [rule traces]({prefix}tables/rule_conditions.csv).\n\n'
    text+='## Interpretation boundaries\n\nRecorded ordering at the focal wholesaler only. No causal customer interpretation, churn, realised revenue, future behaviour, exact onset or uninterrupted persistence is established. Monetary example values are randomized. B amount semantics remain unknown; empirical GBP support is unestablished. Reserved evaluation evidence remains untouched.\n'
    return text

def publish_phase5(data_dir, output_dir, tables, record, helpers, source_notebook, figures=None):
    """CSV-first schema-bound staging and rollback, reusing verified Phase 4 IO."""
    root=Path(data_dir).parent.parent;output_dir=Path(output_dir)
    parent=output_dir/'phase5';helpers['reject_symlink_path'](parent);parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(prefix='.phase5-run-',dir=parent) as temporary:
        stage=Path(temporary);current=stage/'current';reuse=stage/'reusable';current.mkdir();reuse.mkdir()
        trips=[]
        for name,frame in tables.items():
            clean=frame.copy().replace({'':None})
            trips.append(helpers['export_typed'](clean,current/'tables'/name,phase5_schema(clean,helpers)))
        trip_table=pd.DataFrame(trips)
        helpers['export_typed'](trip_table,current/'tables/roundtrip_validation',phase5_schema(trip_table,helpers))
        published={**record,'roundtrip_verified':True}
        if authored_fingerprint(source_notebook)!=record['source_notebook_sha256']:
            raise ValueError('Phase 5 source changed; restart and rerun')
        helpers['verify_fingerprints'](root,record['input_files'])
        if figures:
            for name,figure in figures.items():
                target=current/'figures'/f'{name}.png';target.parent.mkdir(exist_ok=True)
                figure.savefig(target,dpi=150,bbox_inches='tight')
        for name in tables:
            for suffix in ['.csv','.parquet','.schema.json']:
                shutil.copy2(current/'tables'/(name+suffix),reuse/(name+suffix))
        handoff=dict(run_id=record['run_id'],method=record['method'],method_hash=record['method_hash'],
            source_notebook=record['source_notebook'],source_notebook_sha256=record['source_notebook_sha256'],
            library_hash=record['library_hash'],phase_complete=record['phase_complete'],released_for_phase6=record['released_for_phase6'],
            assessment_binding=record['assessment_binding'],method_status=record['method_status'],
            interface='classify_events(evidence, book, specification, helpers); describe_events(results, evidence, versions, policy)',
            reference_event_contract='Same event/feature/comparison/link schema; independent provenance and reference labels remain separate; no detector execution required',
            evaluation_status='not_independently_evaluated',b_exclusion_sensitivity='reserved_for_phase6')
        for folder in [current,reuse]:(folder/'phase6_handoff.json').write_text(json.dumps(plain(handoff),indent=2,allow_nan=False)+'\n')
        (current/'phase5_report.md').write_text(phase5_report(tables,published),encoding='utf-8')
        published['reusable_artifacts']=[dict(FILE=str((Path(data_dir)/'processed/phase5_classification/current'/p.name).relative_to(root)),BYTES=p.stat().st_size,SHA256=helpers['sha256_file'](p)) for p in sorted(reuse.iterdir())]
        (current/'run_record.json').write_text(json.dumps(plain(published),indent=2,allow_nan=False)+'\n')
        manifest=pd.DataFrame([dict(FILE=p.relative_to(current).as_posix(),KIND=p.suffix.lstrip('.'),BYTES=p.stat().st_size,SHA256=helpers['sha256_file'](p)) for p in sorted(current.rglob('*')) if p.is_file()])
        helpers['export_typed'](manifest,current/'artifacts/artifact_manifest',helpers['schema_for'](manifest))
        helpers['verify_manifest'](current)
        helpers['publish_targets']([(reuse,Path(data_dir)/'processed/phase5_classification/current'),(current,parent/'current')])
    return parent/'current',published


# ### 4.2 Verify released inputs and classify the full development register
#
# Numeric gates are reconstructed from the retained comparison aggregates, with Phase 3's exact cross-multiplied boundary policy. This is an integrity check of already selected evidence, not recalibration or repeated event discovery. All input events must have five criteria outcomes and three linked core descriptors.

# In[8]:


from datetime import datetime, timezone
from importlib.metadata import version
from IPython.display import display, Markdown

RUN_ID = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex[:8]
SOURCE_FINGERPRINT = authored_fingerprint(SOURCE_NOTEBOOK)
LIBRARY_HASH = library_fingerprint(SOURCE_NOTEBOOK, 'phase5-library')
inputs = load_phase5_inputs(CONFIG.data_dir, CONFIG.output_dir, EXPECTED)
helpers = inputs['helpers']; evidence = inputs['evidence']; taxonomy = inputs['taxonomy']
book = taxonomy['codebook']; specification = inputs['specification']; POLICY = description_policy()
for test_name in ['test_phase5_contracts.py','test_phase4_contracts.py','test_phase3_contracts.py']:
    path = inputs['root'] / 'setup/tests' / test_name
    inputs['input_files'].append(dict(FILE=str(path.relative_to(inputs['root'])),SHA256=helpers['sha256_file'](path)))
VERSIONS = dict(codebook=EXPECTED['codebook_hash'], detection=specification['config_id'],
    evidence_partition='development',
    input_binding=digest(inputs['input_files']), implementation=IMPLEMENTATION_VERSION, description_policy=digest(POLICY))
METHOD = dict(version=IMPLEMENTATION_VERSION, library_hash=LIBRARY_HASH, inputs=inputs['input_files'],
    operational_source_hash=operational_fingerprint(SOURCE_NOTEBOOK),
    codebook_version=EXPECTED['codebook_version'], codebook_hash=EXPECTED['codebook_hash'],
    detection_specification=specification, description_policy=POLICY,
    observation_start=str(inputs['start'].date()), observation_end_exclusive=str(inputs['end'].date()),
    labels='all_five_logical_types; direct_and_implied_separate; subtype_display_suppression',
    relative_and_boundary_policy='Inherited unchanged; exact cross multiplication; no new calibration',
    evaluation_reservation='Original customer-level split; all currencies together; held-out data unavailable for development')
METHOD_HASH = digest(METHOD)
results = classify_events(evidence, book, specification, helpers)
descriptions = describe_events(results, evidence, VERSIONS, POLICY)
probe_comparison = compare_phase4_probes(results['type_outcomes'], taxonomy['case_probes'])
display(Markdown(f"Verified taxonomy `{EXPECTED['codebook_version']}`. Development events: **{len(evidence['events'])}**; type outcomes: **{len(results['type_outcomes'])}**. No reserved histories were analysed."))
display(results['assignments'].head(PREVIEW_ROWS))
display(results['type_outcomes'].groupby(['TYPE_ID','OUTCOME']).size().rename('EVENT_COUNT').reset_index())


# ### 4.3 Description components and selected displays
#
# Content selection precedes realisation. Context, measurements, labels, executed rationale and consequential limitations have explicit source references. Mandatory evidence tables retain all three core measures and their actual windows. Average order value is anchor-descriptive; do not combine differently dated count/value evidence into one arithmetic identity.
#
# Rates use two decimals, money two and percentages one by default. Exact decision operands remain in traces. Relative values are emitted only under the inherited validity status. Zero orders imply an undefined average, never a zero average. General randomized-example/nominal-currency restrictions apply to the run; concrete B/quality/follow-up restrictions remain event-specific.
#
# Each event is currency-specific. Concurrent labels do not establish a common onset, and a separate follow-up contrast does not establish uninterrupted persistence. The compact text and the linked tables are distinct review objects; source links do not automatically count as required information communicated in the text.

# In[9]:


display(descriptions['description_records'].head(PREVIEW_ROWS))
display(descriptions['description_evidence'].head(PREVIEW_ROWS))
for row in descriptions['descriptions'].head(4).itertuples():
    display(Markdown(f'**{row.EVENT_ID}**\n\n{row.TEXT}'))
FIGURES = {'assignment_summary': plot_assignment_summary(results)}
display(FIGURES['assignment_summary'])
import matplotlib.pyplot as plt
plt.close(FIGURES['assignment_summary'])

# Optional selected development history plots reuse the accepted Phase 4 display.
if len(CONTEXT_EVENT_IDS) > 4 or not set(CONTEXT_EVENT_IDS).issubset(set(evidence['events'].EVENT_ID)):
    raise ValueError('Select at most four existing development events for context')
if CONTEXT_EVENT_IDS:
    context_cases = evidence['events'].loc[evidence['events'].EVENT_ID.isin(CONTEXT_EVENT_IDS)].copy()
    context_cases['CASE_ID'] = context_cases.EVENT_ID
    profiles, orders, quality = helpers['load_selected_context'](CONFIG.data_dir, context_cases, inputs['manifest'])
    for case in context_cases.itertuples():
        figure = helpers['plot_case_context'](case, profiles, evidence['feature_evidence'], inputs['start'], inputs['end'])
        FIGURES[case.EVENT_ID] = figure; display(figure); plt.close(figure)


# ## 5 Validation of results
#
# Three distinct levels are retained: independently specified invented-fixture expectations, mechanical consistency/reproduction checks and researcher examination of development evidence. None is independent Phase 6 performance evaluation. Phase 4 probes are a development reconciliation aid, not ground truth. Every difference must be investigated before release; thresholds must not be changed merely to reproduce those probes.
#
# The contract suite uses invented records and temporary trees only, including typed round trips and publication failure checks. It does not execute analytical notebooks, documentation generation, raw-mirror export or archive creation. Disabling it withholds technical sign-off.
#
# Mechanical reconstruction checks do not prove factual correctness or completeness by themselves. Review Description Components and their exact source fields independently, including whether each required item was actually communicated.

# In[10]:


validation = verify_results(results, evidence, descriptions, book, specification, helpers, POLICY, VERSIONS)
if RUN_INVENTED_TESTS:
    contract_results = run_contract_tests(inputs['root'], SOURCE_NOTEBOOK)
else:
    contract_results = pd.DataFrame([dict(CHECK='invented_phase5_contract_suite',PASSED=False,COUNT=0,
        INTERPRETATION='Not performed; release withheld',DETAILS='RUN_INVENTED_TESTS=False')])
TECHNICAL_OK = bool(validation.PASSED.all() and contract_results.PASSED.all() and probe_comparison.PASSED.all())
display(validation); display(contract_results[['CHECK','PASSED','COUNT']]); display(probe_comparison)
if not TECHNICAL_OK:
    display(Markdown('**Technical/reconciliation checks require investigation; no Phase 6 release is possible.**'))


# ## 6 Findings and decisions
#
# ### 6.1 Adopted decisions and remaining empirical work
#
# The researcher approved the five-label logical space, direct parent checks, compact subtype display and compact descriptions with mandatory linked evidence on 2026-12-13. Existing type meanings, thresholds and upstream evidence remain unchanged.
#
# **Implementation corrections before the first analytical run:** reference-event tests found and corrected the monetary-anchor/average-source distinction, unverified feature changes/units, invalid AAD evidence, missing case-review and follow-up restrictions, and incomplete operational/final-review bindings. These are technical conformance corrections within implementation v0.1.0; no Phase 5 analytical results existed to invalidate and no scientific type meaning or parameter changed. Material later changes require a documented version increment, affected-event/description review and new execution.
#
# The classification contribution is an explicit, faithful application of the released taxonomy, including hierarchy, combinations, withheld decisions and traceability. The four directional types largely inherit detection qualification; high development agreement is not an independent performance result. The description contribution is controlled content selection and evidence-linked communication of measurements, reasons and restrictions, not a new account of customer psychology.
#
# No numerical calibration remains. EUR-only empirical support, randomized monetary trends, unknown B semantics, sparse reference evidence, detector reachability limits, limited follow-up and monthly temporal resolution remain restrictions. Keep the separately reported Phase 6 B-exclusion sensitivity.
#
# ### 6.2 Required researcher review
#
# Review every event's assignments and short description; inspect detailed evidence for zero-order, combined, partly assessable, ambiguous and differing-window cases. Verify quantities and units, actual periods, magnitude branches, omitted information and consequential limitations. Check that the nonqualifying dimension is not described as stable. Check each ACT_ZERO parent relation and that unavailable averages remain undefined.
#
# Enter only your own assessments below via Section 3 configuration. Prior Phase 3/4 reviews do not confirm these new results. Automatic output is immutable within the run; corrections are documented as new method versions/results, not overrides. No description or review establishes user comprehensibility or utility.

# In[11]:


review = review_state(results, descriptions, METHOD, EVENT_REVIEWS, RESEARCHER_SUMMARIES,
    RESEARCHER_REVIEW_CONFIRMED, TECHNICAL_OK, FINAL_REVIEW_BINDING)
review_summary = pd.DataFrame([dict(TOPIC=k,ASSESSMENT=v or None,REVIEWED=bool(review['phase_complete'])) for k,v in RESEARCHER_SUMMARIES.items()])
display(review['reviews']); display(review_summary)
display(Markdown(f"**Method hash:** `{METHOD_HASH}`\n\n**Current final review binding:** `{review['assessment_binding']}`\n\nMethod status: **{review['method_status']}**. Independent evaluation: **not performed**."))
print('EVENT_REVIEWS template (fill notes and reviewer after examining each event):')
print(json.dumps(frame_records(review['reviews']), indent=2))


# ## 7 Exports and report
#
# Publish reusable assignment/trace/description/review tables to `CONFIG.data_dir / processed/phase5_classification/current/` and the report, tables and figures to `CONFIG.output_dir / phase5/current/`. Export CSV first with explicit schemas, convert to Parquet, reload and verify before replacing either complete folder. Publication reuses staged replacement/rollback; it does not claim filesystem-wide atomicity.
#
# The report contains every event description and links the facts, rule conditions and review tables. The JSON handoff binds source/library, method/configuration, upstream provenance and release state. A pending handoff is inspectable but does not permit held-out processing. Both library and all operational/Markdown source content enter the method binding; only the four review-input assignments are excluded there. Their actual review records, authorship, notes and scientific summaries enter the separate final assessment binding.
#
# No archive, docsite or raw-Python mirror is created. Source Phase 1–4 artifacts are retained unchanged. A source change while running stops publication; restart the kernel and Run All after edits.

# In[12]:


checks = [
    ('shared_notebook_and_versioned_inputs',True),
    ('retained_types_consistent_and_no_deferred_calibration',TECHNICAL_OK and inputs['phase4_record']['calibration_tasks']==[]),
    ('multiple_nonmatch_and_insufficient_outcomes_explicit',TECHNICAL_OK),
    ('all_input_events_accounted_for',set(results['assignments'].EVENT_ID)==set(evidence['events'].EVENT_ID)),
    ('descriptions_trace_actual_evidence',TECHNICAL_OK),
    ('meaningful_technical_verification',TECHNICAL_OK),
    ('reproducible_method_fixed_and_researcher_confirmed',review['phase_complete'])]
completion = pd.DataFrame([dict(CRITERION=k,SUPPORTED=bool(v),REVIEWED_AND_SUPPORTED=bool(v and review['phase_complete']),
    RESTRICTION='Development verification only; independent evaluation remains Phase 6 work') for k,v in checks])
source_ids = set(evidence['feature_evidence'].DETECTION_ID) | set(evidence['event_links'].DETECTION_ID)
TABLES = dict(**results, **descriptions, validation_results=validation, invented_contract_results=contract_results,
    probe_reconciliation=probe_comparison, review_template=review['reviews'], review_history=review['review_history'],
    researcher_review=review_summary, completion_checklist=completion,
    codebook=book, parameters=taxonomy['parameters'], relationships=taxonomy['relationships'], scope_restrictions=taxonomy['scope_restrictions'],
    source_events=evidence['events'], source_features=evidence['feature_evidence'], source_event_links=evidence['event_links'],
    source_comparisons=evidence['comparisons'].loc[evidence['comparisons'].DETECTION_ID.isin(source_ids)].copy(),
    phase3_cases=evidence['cases'], phase3_review_history=evidence['phase3_review_history'],
    phase4_cases=taxonomy['cases'], phase4_review_history=taxonomy['review_history'])
record = dict(run_id=RUN_ID,executed_at_utc=datetime.now(timezone.utc).isoformat(),
    source_notebook=str(SOURCE_NOTEBOOK.relative_to(inputs['root'])),source_notebook_sha256=SOURCE_FINGERPRINT,
    source_fingerprint_scope='Ordered authored Markdown/code cells, outputs/counters excluded',library_hash=LIBRARY_HASH,
    phase3_run_id=EXPECTED['phase3_run_id'],phase4_run_id=EXPECTED['run_id'],
    codebook_version=EXPECTED['codebook_version'],codebook_hash=EXPECTED['codebook_hash'],
    input_files=inputs['input_files'],method=METHOD,method_hash=METHOD_HASH,
    assessment_binding=review['assessment_binding'],method_status=review['method_status'],
    review_confirmed=RESEARCHER_REVIEW_CONFIRMED,review_summaries=RESEARCHER_SUMMARIES,
    technical_verified=TECHNICAL_OK,phase_complete=review['phase_complete'],released_for_phase6=review['released_for_phase6'],
    final_evaluation_performed=False,evidence_scope='development only; example data; reserved customer histories untouched',
    report_prefix=str((CONFIG.output_dir/'phase5/current').relative_to(inputs['root']))+'/',
    packages={name:version(name) for name in ['pandas','pyarrow','matplotlib','ipykernel']})
report_directory, published = publish_phase5(CONFIG.data_dir, CONFIG.output_dir, TABLES, record, helpers, SOURCE_NOTEBOOK, FIGURES)
display(Markdown(f"[Full report]({record['report_prefix']}phase5_report.md) | [Event review table]({record['report_prefix']}tables/review_template.csv) | [Rule conditions]({record['report_prefix']}tables/rule_conditions.csv)"))


# ## 8 Completion and handoff
#
# Phase completion requires current binding-specific event reviews, all six substantive summaries, the exact final review binding, successful technical/reconciliation checks and verified staged exports. Publication of provisional results is allowed; it does not grant Phase 6 release.
#
# **Manual sequence:** reload from disk and reconcile unsaved edits → restart kernel → Run All → inspect Sections 5–6 and the full report → enter binding-specific event reviews and substantive summaries while confirmation remains False → restart and Run All to obtain their current final assessment binding → copy that binding and set confirmation True → restart and Run All → verify all completion/export flags. Editing review notes, authorship or summaries changes the final binding; editing operational code/configuration changes the method and affected event bindings. Do not copy an older binding merely to bypass this check.
#
# The frozen method includes preparation/input references and reservation, observation and measure definitions, detection settings and consolidation, the released codebook/parameters, assignment code, label/status semantics, content/rounding/templates, evidence schemas, test sources and verification. Phase 6 reuses definition-only functions and the typed handoff; reference labels and required-description items are established independently before corresponding automatic outputs are revealed. Controlled detection, taxonomy applicability, assignment and descriptions remain separate evaluations. Later sensitivity or further development must preserve the primary frozen results and document exposure/version consequences.
#
# This notebook does not perform evaluation or end the collaboration session. Archives, documentation and mirrors remain researcher-managed.

# In[13]:


display(completion)
display(Markdown(f"Phase 5 complete: **{published['phase_complete']}**. Method status: **{published['method_status']}**. Released for Phase 6: **{published['released_for_phase6']}**. Independently evaluated: **False**."))
