# Phase 6: Run verification, retention and editorial cleanup

Review date: 2026-12-19 (Europe/Berlin). Latest user run: `20261219T000713462439Z-b43049f4`.

## Result of the completion check

The new completion run is valid: `run_record.phase_complete=True`, confirmed final binding and all seven actual review completion values True. The complete phase report and `phase6_handoff.json` are present and manifest-bound. All handoff artifact references exist. The saved notebook matches the actual executed source; all ten code cells were executed without a saved exception. The 59 scientific tables and accepted assessments are unchanged from the previously confirmed state. The final binding was independently recalculated; all four review receipts are valid. No analytical run was executed by the agent.

All 16 run directories and current were checked through their publication manifests before cleanup. After the requested direct editorial adjustments, all run/current manifests were checked again. Apart from the explicitly named report/attribution/manifest files and added editorial record, all existing files remain byte-identical. This includes tables, protocols, execution records, confirmed assessment payloads, approvals and receipt payloads.

## Must all runs be retained?

**Recommendation: retain the existing 16 run directories together.** They document different stages, reference bases, approvals and corrections. The four final states are not four independent empirical replications; they show actual sensitivity calculation, completed assessment, confirmation and final publication correction. Before this small metadata cleanup, the existing runs occupied approximately 133.25 MiB in total, of which approximately 123.14 MiB was the controlled benchmark.

Not every technical intermediate state is necessarily a separate piece of scientific performance evidence. The readiness check, for example, is technical provenance. What matters for retention here is the complete traceable actual work/correction chain; identical scientific tables alone do not mean the associated approvals and source versions are interchangeable. No run was therefore deleted.

The reference count in run_inventory.json is an aid for locating textual occurrences. Absence of a textual run-ID reference does not establish absence of a dependency: reviews and other bindings can reference hashes rather than run IDs.

| Run | Stage | Reason for retention |
| --- | --- | --- |
| `20261214T115412269435Z-311143fe` | `readiness` | Readiness check; also stores the shared editorial record. Historical technical evidence; not empirical performance evidence. |
| `20261214T115709244845Z-0e5fb09f` | `blind` | Blind selection, complete profiles/quality and charts as the original review basis. Primary initial reference basis. |
| `20261214T125915744946Z-3c978877` | `seal_history` | Original history seal before technical corrections. Part of the verifiable binding/correction chain. |
| `20261218T123901888354Z-3c978877` | `seal_history` | History seal after Decimal correction. Intermediate state of technical source binding. |
| `20261218T131520445101Z-3c978877` | `seal_history` | History sealing actually used subsequently, after input-type correction. Active review evidence; association also relies on hash references, not only run-ID text. |
| `20261218T221414272672Z-e739d65a` | `benchmark` | 27 × 200 controlled realisations including references, events and scores. Central controlled detection evidence; subsequent final runs take their summary from it. |
| `20261218T222409646128Z-f8f9d689` | `reference` | Primitive reference measurements before automatic label/text disclosure. Demonstrates the sequence and measurement basis of the isolated reference assessment. |
| `20261218T223047333482Z-79a708bf` | `seal_reference` | Sealed type/taxonomy/content reference. Unchanged initial review evidence. |
| `20261218T223721109069Z-a3849f29` | `disclose` | First disclosure of four automatic events; texts still hidden. Original state before exact-match correction remains documented as such. |
| `20261218T224518118529Z-6ce1d78f` | `seal_items` | Sealing of all 55 required content items before text review. Demonstrates content requirements separate from text disclosure. |
| `20261218T225909381091Z-df807bc2` | `review` | Description disclosure and corrected isolated exact-match comparison. Starting point for claim/item/workflow review. |
| `20261218T231248306055Z-ef0c700b` | `seal_description` | Sealed actual description review. Active review evidence for 89 claims, 55 item assessments and five workflow assessments. |
| `20261218T233120525453Z-b43049f4` | `final` | First final draft with actual B sensitivity and consolidated tables. First published sensitivity basis before formulation of the final answers. |
| `20261218T234344125975Z-b43049f4` | `final` | Completed research question and final assessments before technical final approval. Documents the assessment state published for review. |
| `20261218T234956626382Z-b43049f4` | `final` | Exact confirmed assessment before correction of status publication. Historical substantive completion with a documented metadata/presentation error. |
| `20261219T000713462439Z-b43049f4` | `final` | Current confirmed completion with corrected status, complete report and handoff. Authoritative final result state. |

## Roles of the folders

- **runs/** contains the retained actual execution states, including directly corrected reports. All 16 are retained.
- **current/** is the replaceable working copy of the latest confirmed run. It is not additional independent evidence for scientific long-term retention. It is, however, the current entry point used by the notebook and documentation and is retained.
- **analysis/** contains supplementary checks, interpretation and reports. These are not additional analytical executions. Evidence for matching, error corrections, reviews, sensitivities and final conclusions should be retained as well. Not every superseded preview is individually essential; no such material was deleted here.
- **Review forms and seals outside the export folder** under `data/data-example/processed/phase6_evaluation/reviews/` must also be retained. Run reports do not replace these original inputs and approvals.
- **Source/protocol/repair records** under `docs/superpowers/plans/` are part of source binding. In particular, pinned repair records must not be deleted as mere supporting notes.

## Direct editorial correction and removed folder

The reviewer corrections had already been present directly in the four affected run reports since 2026-12-18. The separate editorial_corrections folder contained old report/manifest backup copies and the shared record; it was not the only location of the correction.

At the user's explicit request, that folder has now been removed entirely. The identical shared [correction record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json) is stored directly in the first affected run. The four local reviewer_attribution.json files and reports now point to this direct location. The original backup copies of the incorrect text versions/manifests were removed; original checksums and the documented human review remain in the direct run records. There is no new separate backup folder.

A [path relocation record](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) documents the old and new record paths with an identical content checksum. Some already confirmed assessment files contain the original path as a historical evidence reference. They remain byte-identical so that no review/final binding changes; this historical reference can be resolved unambiguously through the relocation record. Visible report and current documentation references use the new location. This is a documented file reorganisation, not a change to substantive judgements or a new evaluation.

The integrity manifests of all editorially changed runs and the current copy were adjusted to the corrected reports/additions and then verified. Editorial correction does not backdate or silently rewrite values, uncertainty judgements, receipt actors or seals.

## Consequence

This cleanup requires **no renewed notebook run**. The last actual publication is complete and remains scientifically unchanged. The existing runs and their referenced original reviews/source bindings are retained together. New correction or relocation records are stored directly with the affected runs.
