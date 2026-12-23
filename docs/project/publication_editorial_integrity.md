# Publication edition and frozen evidence identities

The published analysis uses ERP-faithful example data further transformed with
[setup/create_example_dataset.py](setup/create_example_dataset.py). Identifier
replacement and monetary randomization describe operations on those example
inputs. Randomized monetary patterns do not establish economic patterns outside
the examples. Independently invented software fixtures and controlled evaluation
scenarios remain separate evidence sources.

The researcher authorized a publication wording revision on 2026-12-23. This is
an editorial edition of existing evidence, not another analytical execution or
another scientific review. All seventeen Phase 6 run directories are retained.
Run identifiers, execution timestamps, reviewer attribution, scientific judgments,
thresholds, event membership, claim text and spans, and numerical results retain
their original meaning. Some explanatory notes and limitations have new wording.

## Two identities

Physical artifact manifests describe the bytes in this edition. The separately
pinned [editorial map](docs/project/2026-12-23-publication-editorial-map.json)
records previous and current file hashes, affected text fields, source identities
and explicitly named reviewed values. It does not reproduce superseded wording.
The map uses the working tree at commit
`2bb8dc7c2e52ecb39f432069212092758fd8a55b` as its baseline, including the then
uncommitted glossary and README terminology edits.

Historical run records, seals and review bindings identify the evidence that was
originally executed or reviewed. They are not relabelled as fresh confirmations.
A historical checksum can therefore differ from the physical checksum of its
publication representation. Only an exact path and its authorized current bytes,
or an explicitly named exact source/value identity, can bridge that difference.
An unlisted edit cannot inherit the historical identity. The map and its pin in
[publication_integrity.py](src/config/publication_integrity.py) are versioned
verification inputs and must be retained together. The map also pins the
verification module's AST template, excluding only the record-pin constant to
avoid a self-reference. Historical `CSV_SHA256`/`PARQUET_SHA256` values in
round-trip tables retain their original export identities; the current pairs
were checked again separately for exact values, schemas and null positions.

Source fingerprint functions and ordinary SHA-256 functions still compute actual
identities. Historical loaders use separate adapters. New publications continue
to record actual implementation and protocol hashes. Phase 6 uses a distinct,
pinned evidence implementation identity and reviewed protocol identity solely to
reuse the existing staged review collection and benchmark. Its fourteen documented
transient configuration/review assignments remain outside the implementation
fingerprint. The earlier repair records are retained as historical documentation;
the editorial map is now the active exact-source compatibility authority.

## Reproduction and review

Follow the [reproduction guide](docs/setup/reproduce_analysis.md). Existing sealed
forms and publication manifests can be verified without rerunning the analysis.
The receipt's `forms_sha256` retains the originally reviewed identity; the map
supplies the exact physical identity of an edited form. Current and sealed copies
must both satisfy that check. The map does not authorize changing a review
decision, event, claim, required item or numerical value.

A newly executed final stage calculates a new final assessment binding from its
actual implementation, protocol, tables and assessments. The existing final
confirmation is historical: inspect the new draft and explicitly confirm its new
binding before treating that new execution as released. No benchmark or staged
review was rerun for this editorial edition.

The website and notebook mirrors are generated separately by the researcher after
the source cleanup. Regenerate and check them before publication. The Git history
is retained; this revision applies to the current publication tree.

## Verification of this edition

The comparison against the saved pre-edit working tree checked all 2,998 tracked
public files. The 75 website/mirror files were left byte-identical for separate
researcher regeneration. Among the remaining files, 2,691 were unchanged and 232
have exact entries in the editorial map. The four newly introduced files are the
map, this explanation, the verification module and its invented-fixture tests.

All 28 retained publication manifests verified 2,398 payload entries, including
1,478 across the seventeen Phase 6 runs and `current`. All 75 edited tabular
CSV/Parquet pairs retained exact values, schemas and null positions across their
two formats; the 51 non-manifest pairs changed explanatory string cells only.
All Phase 6 run records remained byte-identical, and `current` matched the latest
run. Six historical review seals, the frozen Phase 5 development loader and the
Phase 6 predecessor checks verified through the scoped adapters. Source checks
found 171 unchanged function ASTs, five wording-only functions and nine
historical-verification adapters; other scientific/global code and stored
notebook outputs were preserved. All 251 software tests passed using invented
behavioral inputs. These checks do not constitute an independent empirical rerun
or additional scientific review.
