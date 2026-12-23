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
| [20261214T115412269435Z-311143fe](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/phase6_report.md) | `readiness` | Supplementary technical readiness evidence; no empirical results. |
| [20261214T115709244845Z-0e5fb09f](outputs/exports/phase6/runs/20261214T115709244845Z-0e5fb09f/phase6_report.md) | `blind` | Selection, complete blind profiles/quality and twelve charts as the basis for the initial inspection. Retain. |
| [20261214T125915744946Z-3c978877](outputs/exports/phase6/runs/20261214T125915744946Z-3c978877/phase6_report.md) | `seal_history` | Original sealing before technical Decimal correction; part of the documented transfer chain. Retain. |
| [20261218T123901888354Z-3c978877](outputs/exports/phase6/runs/20261218T123901888354Z-3c978877/phase6_report.md) | `seal_history` | Sealing after Decimal correction; part of the binding chain. Retain. |
| [20261218T131520445101Z-3c978877](outputs/exports/phase6/runs/20261218T131520445101Z-3c978877/phase6_report.md) | `seal_history` | Valid current history sealing after technical benchmark-input correction; human reviewer. Retain. |
| [20261218T221414272672Z-e739d65a](outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/phase6_report.md) | `benchmark` | Final controlled run: 27 × 200 realisations, no processing errors. Retain. |
| [20261218T222409646128Z-f8f9d689](outputs/exports/phase6/runs/20261218T222409646128Z-f8f9d689/phase6_report.md) | `reference` | Primitive measurements before disclosure of automatic types and texts; C2 draft substantively confirmed. Retain. |
| [20261218T223047333482Z-79a708bf](outputs/exports/phase6/runs/20261218T223047333482Z-79a708bf/phase6_report.md) | `seal_reference` | C2 reference sealed by the researcher: five type judgements, one taxonomy assessment and eleven required content items. Receipt checked. Retain. |
| [20261218T223721109069Z-a3849f29](outputs/exports/phase6/runs/20261218T223721109069Z-a3849f29/phase6_report.md) | `disclose` | Four automatic events for two customers; texts withheld. Historical exact-match metric incorrect; source correction documented. Retain. |
| [20261218T224518118529Z-6ce1d78f](outputs/exports/phase6/runs/20261218T224518118529Z-6ce1d78f/phase6_report.md) | `seal_items` | All 55 required content items sealed after comprehensive human review. Receipt checked. Retain. |
| [20261218T225909381091Z-df807bc2](outputs/exports/phase6/runs/20261218T225909381091Z-df807bc2/phase6_report.md) | `review` | Five descriptions; corrected reference comparison 1/1. Supplementary check: 89 claims, 55 content items; completeness limits documented. Retain. |
| [20261218T231248306055Z-ef0c700b](outputs/exports/phase6/runs/20261218T231248306055Z-ef0c700b/phase6_report.md) | `seal_description` | All 89 claim assessments, 55 item assessments and five workflow assessments sealed by a human; scientific judgments retained from the reviewed assessment; explanatory notes have a mapped publication representation. Receipt checked. Retain. |
| [20261218T233120525453Z-b43049f4](outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/phase6_report.md) | `final` | First unconfirmed completion draft: consolidated results and actual B-exclusion sensitivity. Both manifests and all 60 table triplets checked. Research question assessment still empty in this publication. Retain. |
| [20261218T234344125975Z-b43049f4](outputs/exports/phase6/runs/20261218T234344125975Z-b43049f4/phase6_report.md) | `final` | Completed MAIN/SQ1–SQ4 answers and seven final assessments published and comprehensively reviewed by a human. All seven criteria supported; final approval in the saved run still False. 59 scientific tables unchanged. Retain. |
| [20261218T234956626382Z-b43049f4](outputs/exports/phase6/runs/20261218T234956626382Z-b43049f4/phase6_report.md) | `final` | Final approval actually executed: binding confirmed and all seven review completion values True. Results unchanged. Technical status/documentation gaps analysed separately. Retain. |
| [20261219T000713462439Z-b43049f4](outputs/exports/phase6/runs/20261219T000713462439Z-b43049f4/phase6_report.md) | `final` | Confirmed completion after publication/report repair: phase_complete=True, seven confirmed criteria, complete report and manifest-bound handoff. Retain. |
| [20261219T150311260403Z-b43049f4](outputs/exports/phase6/runs/20261219T150311260403Z-b43049f4/phase6_report.md) | `final` | Current confirmed publication after documentation relocation; records the actual relocated source identity and retains the accepted scientific results. Retain. |

The 2026-12-23 publication wording edition preserves all run IDs and scientific decisions while changing selected explanatory text. [Publication editorial integrity](docs/project/publication_editorial_integrity.md) explains the exact historical-identity adapters and refreshed physical manifests. New executions still record actual identities and need their own final binding confirmation.

The current confirmed publication is `20261219T150311260403Z-b43049f4`; its run record and handoff identify the same completed release. The 2026-12-23 read-only manifest check covered all 17 runs plus current: 1,478 payload entries matched their recorded sizes and hashes. The earlier completion review documented the 60 current table triplets, four review seals and final assessment binding. The complete phase report and handoff link the required result groups. The [retention and cleanup analysis](outputs/exports/phase6/analysis/20261219T000713462439Z-b43049f4/retention_and_cleanup_review.md) covers the first sixteen runs; the seventeenth records the later source-relocation publication.

**Keep all 17 runs together.** They form an execution, review and correction chain, not 17 independent empirical replications. current is the replaceable current copy; analysis contains supplementary verification/interpretation evidence. Original reviews/seals and pinned source/repair records outside this export folder are also part of the evidence.

The reviewer corrections are stored directly in the affected runs. The former separate backup folder was removed at the user's request. The [correction record with unchanged content](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json) and [path relocation record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) are now stored directly in the first affected run. Historical bound assessment files retain their original evidence-path strings; the relocation record resolves them unambiguously. Those earlier path/attribution corrections retained the substantive tables, run records, review/assessment/approval payloads and seals byte-for-byte. The later publication wording edition changes selected explanatory text and physical manifests through the separately pinned editorial map. Affected editorial manifests were updated and all run/current manifests verified again. No run was deleted; no new notebook run is required.

## Reproduction and active dependencies

Follow the [reproduction guide](docs/setup/reproduce_analysis.md) for a fixed-revision checkout, complete input set, isolated phase execution, expected comparisons and historical source-recovery limits. The notebook is saved in `final` mode with confirmation True; its earlier readiness-default wording does not reset those values. Running all earlier phases first creates new predecessor identities and does not preserve the accepted Phase 6 prerequisites.

Keep the original Phase 1–5 `current/` publications, canonical data, reusable evidence and frozen sources together with the [Phase 5 handoff](data/data-example/processed/phase5_classification/current/phase6_handoff.json). The [protocol](docs/project/2026-12-14-phase6-protocol.json) fixes the method and seeds. The final mode normally reuses the [retained controlled benchmark](outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/phase6_report.md); `benchmark` with explicit `RUN_FINAL_BENCHMARK=True` is a separate recalculation.

The active approvals are the full `receipt_hash` fields in these exported receipts, matched to the original sealed forms under `data/data-example/processed/phase6_evaluation/reviews/`:

| Configuration input | Retained receipt |
| --- | --- |
| `HISTORY_RECEIPT_APPROVAL` | [History](outputs/exports/phase6/runs/20261218T131520445101Z-3c978877/history_receipt) |
| `REFERENCE_RECEIPT_APPROVAL` | [Reference](outputs/exports/phase6/runs/20261218T223047333482Z-79a708bf/reference_receipt) |
| `ITEMS_RECEIPT_APPROVAL` | [Required items](outputs/exports/phase6/runs/20261218T224518118529Z-6ce1d78f/items_receipt) |
| `DESCRIPTION_RECEIPT_APPROVAL` | [Descriptions/workflow](outputs/exports/phase6/runs/20261218T231248306055Z-ef0c700b/description_receipt) |

Reusing accepted judgments supports computational replay, not a new independent or blind review. The [active publication editorial map](docs/project/2026-12-23-publication-editorial-map.json) and [integrity explanation](docs/project/publication_editorial_integrity.md) distinguish reviewed evidence identities from actual publication bytes and implementation identities. Retain the [earlier compatibility record](docs/project/phase6-source-compatibility.json) and historical repair/path chain as well. IDs in earlier repair records can refer to an earlier representation; they are not replacements for the active approvals above. Preserve the records and guards.

## Reading historical file inventories

Some historical report inventories refer to their own tables, figures or handoff through `outputs/exports/phase6/current/`. Resolve those files within the report's own `runs/<run_id>/` directory. For example, use the [benchmark table directory](outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/tables/) for its `profiles.csv`, rather than the later final current directory. The 2026-12-23 audit found 402 such link occurrences in thirteen reports; 32 current targets were absent, while every corresponding own-run file existed. Keep explicit references to other runs unchanged.

The original disclosure run `20261218T223721109069Z-a3849f29` retains the historical exact-match scoring defect. The later review/final publications contain the corrected assessment. Historical reports, judgments and manifests remain original evidence; these reader instructions do not rewrite them. Older moved references are resolved by the editorial path map below and the compatibility record's `path_relocations`.

## Principle for later cleanup

Not every technically identical repetition must be retained permanently as separate research evidence. What is required is the reference/review states actually used, controlled results, disclosed automatic results, sensitivities and final analyses, including their sources and dependencies. Methodological changes, corrections and divergent or failed runs relevant to decisions also belong in the traceable history.
Before cleanup, run IDs in receipts, review provenance, correction records and final analyses must be checked. The current notebook explicitly searches for the controlled benchmark under `runs/`. Do not remove referenced run folders. No run was deleted during this cleanup.

## Editorial correction

- [Correction record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json)
- [Reviewer addendum to the original history seal](outputs/exports/phase6/runs/20261214T125915744946Z-3c978877/reviewer_attribution.json)
- [Current report](outputs/exports/phase6/current/phase6_report.md)

Historical technical receipts retain their original `actor` value so that their signatures and review gates remain valid. This value documents the configuration at that time and is not complete current evidence of all reviewers involved. The linked addenda explicitly record the human review.
