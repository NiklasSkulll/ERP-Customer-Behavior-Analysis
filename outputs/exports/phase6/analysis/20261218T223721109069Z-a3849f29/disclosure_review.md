# Phase 6: Disclosure and required content before viewing texts

Reviewed user run: `20261218T223721109069Z-a3849f29`, stage `disclose`. The user reports execution and subsequent review. The supplementary AI check validates publication manifests, all 23 CSV/Parquet/schema triplets and both preceding review receipts. All ten code cells were executed without a saved exception. No generated descriptions are available.

## Disclosed results

Twelve selected customer histories yield four automatic events for two customers, with 20 type-specific decisions. The assignments are:

| Customer | Automatic boundary | Logical types | Relevant limitation |
| --- | --- | --- | --- |
| CU570555929181 | 2025-06-01 | ACT_UP; VAL_UP | Increases not supported in disjoint three-month follow-up |
| CU570555929181 | 2025-12-01 | VAL_DOWN | Activity decrease fails relative minimum magnitude; monetary decrease supported in limited follow-up period |
| CU987253511383 | 2025-07-01 | ACT_DOWN | Monetary decrease fails variability condition; no complete zero activity |
| CU987253511383 | 2025-09-01 | ACT_UP | Monetary types indeterminate because of only three rather than six reference orders; nearby opposing activity directions and unsupported continuation |

The boundaries are operational comparison anchors. Overlapping windows and multiple events for the same customer do not provide independent confirmations. A large numerical monetary difference with available values is insufficient for monetary typing when reference support is too weak. No assignment here is a causal explanation or churn statement.

The initial manual pause concerns a different customer. There is no automatic candidate there; at the manually selected 6+6 boundary, all five types are assessable and not met, and the automatic assignment remains empty. Observing a three-month pause must be distinguished from an entire order-free comparison window. The other histories do not constitute complete negative references; the four additional automatic events must therefore not all be counted as false positives. The labels now disclosed are not retrospectively independent reference labels.

## Open scoring defect

The published exact-match row is factually incorrect: `classification_cases` contains PREDICTED_LABELS=`None` as text and EXACT=False, although the actual automatic and manual positive type sets are both empty and no type decision is indeterminate. The cause is `str(None)` in `classification_scores`. This can be reproduced with invented data using five negative reference/system decisions: a missing label value `None` yields False, an empty string yields True.

For this single case, the set comparison yields 1/1 agreement. This is a follow-up check of the published row, not evidence of positive type accuracy. All five type-specific precision/recall values still have empty positive denominators and are NA. The original score of 0/1 must not be adopted as a valid finding. The original publication and seals were not overwritten; `exact_match_defect.json` records the defect, expected result and pending source-code correction. Item sealing neither fixes nor confirms this metric. Before final assessment, the defect and affected implementation/review bindings must be resolved traceably.

## Preparation of the next step

44 additional required content items were drafted with AI assistance from the disclosed measurements, conditions and codebook rules before generated texts were visible. They require correct context/currency, actual windows, before/after values and changes, type presentation, decisive reasons, status of the other dimension and relevant limitations; the evidence section additionally requires all three dependent core measures. All 55 items are required and receive credit only when fully and correctly conveyed. The eleven initial reference items are preserved unchanged. Sources are resolvable.

This content reference for text fidelity is not an independent positive type reference. The new items must be reviewed by the researcher before they seal them in `MODE = "seal_items"`. The exact form path is recorded in the unchanged publication under `review_location`. The notebook is prepared for this stage; no item receipt or subsequent text/completion evidence was generated. The user-led item seal is followed by separate approval to view texts and review atomic claims/items. The existing controlled benchmark is retained.

## Subsequent source correction

After the following user-led item seal, the evaluation defect identified here was corrected in the source code and tested with invented fixtures. The historical account above is retained; its statement “source-code correction pending” describes the status at that time. [Correction and preservation of evidence](outputs/exports/phase6/analysis/20261218T224518118529Z-6ce1d78f/scoring_correction.md) documents the new status. Recalculation with the repaired evaluator takes place exclusively in the next user run.
