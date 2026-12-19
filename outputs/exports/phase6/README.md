# Phase 6: Outputs, evidence and reviewer attribution

AI-assisted draft followed by human review by the researcher.

The inspection was prepared with AI assistance and reviewed by the researcher. The correction documents both roles. Type/text/workflow reviews and the final assessment have now actually been executed and confirmed; their evidence limits remain documented.

## Directory structure

- `current/` is a replaceable working copy of the latest published run. It is not an additional independent body of evidence and contains only the selected stage at any given time.
- `runs/<run_id>/` retains the results of an execution stage with timestamp, source/method/protocol binding and verification manifest. Earlier stages thus remain available when `current/` is replaced.
- Review inputs and hash-bound seals are also stored under `data/data-example/processed/phase6_evaluation/reviews/`. They are not complete duplicates of the result reports.
- `analysis/<run_id>/` contains supplementary analyses and review notes for an identified run; original publications are not overwritten for this purpose.
- Editorial corrections and their records are stored directly in the affected `runs/` directories. The separate backup folder was removed at the user's explicit request; substantive values and seals remain unchanged.

## Runs to date and retention

| Run | Stage | Significance for the evidence |
| --- | --- | --- |
| `20261214T115412269435Z-311143fe` | `readiness` | Supplementary technical readiness evidence; no empirical results. |
| `20261214T115709244845Z-0e5fb09f` | `blind` | Selection, complete blind profiles/quality and twelve charts as the basis for the initial inspection. Retain. |
| `20261214T125915744946Z-3c978877` | `seal_history` | Original sealing before technical Decimal correction; part of the documented transfer chain. Retain. |
| `20261218T123901888354Z-3c978877` | `seal_history` | Sealing after Decimal correction; part of the binding chain. Retain. |
| `20261218T131520445101Z-3c978877` | `seal_history` | Valid current history sealing after technical benchmark-input correction; human reviewer. Retain. |
| `20261218T221414272672Z-e739d65a` | `benchmark` | Final controlled run: 27 × 200 realisations, no processing errors. Retain. |
| `20261218T222409646128Z-f8f9d689` | `reference` | Primitive measurements before disclosure of automatic types and texts; C2 draft substantively confirmed. Retain. |
| `20261218T223047333482Z-79a708bf` | `seal_reference` | C2 reference sealed by the researcher: five type judgements, one taxonomy assessment and eleven required content items. Receipt checked. Retain. |
| `20261218T223721109069Z-a3849f29` | `disclose` | Four automatic events for two customers; texts withheld. Historical exact-match metric incorrect; source correction documented. Retain. |
| `20261218T224518118529Z-6ce1d78f` | `seal_items` | All 55 required content items sealed after comprehensive human review. Receipt checked. Retain. |
| `20261218T225909381091Z-df807bc2` | `review` | Five descriptions; corrected reference comparison 1/1. Supplementary check: 89 claims, 55 content items; completeness limits documented. Retain. |
| `20261218T231248306055Z-ef0c700b` | `seal_description` | All 89 claim assessments, 55 item assessments and five workflow assessments sealed by a human; form files unchanged from the reviewed assessment. Receipt checked. Retain. |
| `20261218T233120525453Z-b43049f4` | `final` | First unconfirmed completion draft: consolidated results and actual B-exclusion sensitivity. Both manifests and all 60 table triplets checked. Research question assessment still empty in this publication. Retain. |
| `20261218T234344125975Z-b43049f4` | `final` | Completed MAIN/SQ1–SQ4 answers and seven final assessments published and comprehensively reviewed by a human. All seven criteria supported; final approval in the saved run still False. 59 scientific tables unchanged. Retain. |
| `20261218T234956626382Z-b43049f4` | `final` | Final approval actually executed: binding confirmed and all seven review completion values True. Results unchanged. Technical status/documentation gaps analysed separately. Retain. |
| `20261219T000713462439Z-b43049f4` | `final` | Authoritative confirmed completion: phase_complete=True, seven confirmed criteria, complete report and manifest-bound handoff. Scientific results unchanged. Retain. |

The current confirmed completion is `20261219T000713462439Z-b43049f4`. All 16 actual runs and current are manifest-checked, the 60 current table triplets are valid, all four review seals and the exactly recalculated final binding are confirmed. The complete phase report and handoff are present and link the required result groups. The [retention and cleanup analysis](outputs/exports/phase6/analysis/20261219T000713462439Z-b43049f4/retention_and_cleanup_review.md) explains each run and the roles of the other folders.

**Keep the existing 16 runs together.** They form a documented execution, review and correction chain and are not 16 independent empirical replications. current is the replaceable current copy; analysis contains supplementary verification/interpretation evidence. Original reviews/seals and pinned source/repair records outside this export folder are also part of the evidence.

The reviewer corrections are stored directly in the affected runs. The former separate backup folder was removed at the user's request. The [correction record with unchanged content](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json) and [path relocation record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) are now stored directly in the first affected run. Historical bound assessment files retain their original evidence-path strings; the relocation record resolves them unambiguously. Substantive tables, run records, review/assessment/approval payloads and seals remain byte-identical. Affected editorial manifests were updated and all run/current manifests verified again. No run was deleted; no new notebook run is required.

## Principle for later cleanup

Not every technically identical repetition must be retained permanently as separate research evidence. What is required is the reference/review states actually used, controlled results, disclosed automatic results, sensitivities and final analyses, including their sources and dependencies. Methodological changes, corrections and divergent or failed runs relevant to decisions also belong in the traceable history.
Before cleanup, run IDs in receipts, review provenance, correction records and final analyses must be checked. The current notebook explicitly searches for the controlled benchmark under `runs/`. Do not remove referenced run folders. No run was deleted during this cleanup.

## Editorial correction

- [Correction record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json)
- [Reviewer addendum to the original history seal](outputs/exports/phase6/runs/20261214T125915744946Z-3c978877/reviewer_attribution.json)
- [Current report](outputs/exports/phase6/current/phase6_report.md)

Historical technical receipts retain their original `actor` value so that their signatures and review gates remain valid. This value documents the configuration at that time and is not complete current evidence of all reviewers involved. The linked addenda explicitly record the human review.
