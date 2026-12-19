# Phase 6: Content sealing and correction of the set comparison

The user-led run `20261218T224518118529Z-6ce1d78f` seals all 55 required content items. The publication, history, reference and item receipts, and the unchanged eleven initial items have been checked. The researcher explicitly clarifies that their reported review covers all content provided each time. The draft provenance saved before review is supplemented by subsequent human sealing; its original bytes are preserved.

## Defect and correction

The exact-match evaluator treated missing automatic type sets as text `None`, `nan` or `<NA>`. For a fully determinate empty reference set, this could incorrectly produce a non-match. Missing scalars are now normalised to empty sets. Indeterminate or failed automatic type decisions remain excluded from an exact match; an empty output for a positive reference remains incorrect. Normalisation of the unassigned count handles the same scalar forms without inappropriate type conversion.

The defect was reproduced with invented data before correction and demonstrated by failing regression tests. The repaired tests check missing scalars, indeterminate outputs and missed positive references. The original disclosure run, including the incorrect metric, is preserved historically. Only the next run executed by the researcher publishes the recalculated metric. For the fully negative reference case observed so far, 1/1 agreement is expected from the set comparison; positive type accuracy remains unestablished.

## Preservation of valid evidence

The source change receives an actual new `implementation_hash`. A separate, tightly bound evidence identity permits retention of the previous reviews and controlled benchmark. To achieve this, a check reconstructs the complete old notebook source: it reverses only the declared change to the set comparison and the two necessary call sites, and removes its own check definition, which is also AST-bound. The reconstructed complete source hash must exactly match the previous implementation hash. The correction record and the three permitted repaired functions are also bound. Any further code or Markdown change, including to the check definition, prevents reuse.

This demonstrates that detection, generator, seeding, reference measurements, type assignment, descriptions, thresholds, selection rules and other gates remain unchanged. No previous receipt, review judgment or historical result value was rewritten. Benchmark verification continues to cover the manifest, protocol and method. Its old source hash is accepted only through this exact compatibility proof. New publications and final confirmation continue to bind the actual new source hash.

This is a correction to the evaluator documented after result disclosure, not a new independent assessment or retrospective calibration of the taxonomy. The agent did not execute the Phase 6 notebook or reserved analytical functions. The test data are invented fixtures.

## Continuation

The notebook is set to `MODE = "review"` and the valid item receipt. The researcher reloads it, restarts the kernel, executes Run All and saves. Actual texts, claims, completeness and workflow are then reviewed. The long controlled benchmark and the three existing seals need not be repeated provided the narrow source compatibility remains unchanged. Phase 6 remains open pending text/workflow review, B sensitivity, assessment of the research questions and final confirmation.
