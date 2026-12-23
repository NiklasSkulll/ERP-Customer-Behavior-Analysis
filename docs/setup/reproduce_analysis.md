<div align="center">

# Reproduce the analysis

This guide explains how to inspect the retained evidence, recalculate a phase using its approved inputs, and begin a new reviewed analysis. It supplements the frozen notebooks without changing their scientific specifications or accepted results.

</div>

## Table of Contents

- [Choose the reproduction target](#choose-the-reproduction-target)
- [Prepare an isolated checkout](#prepare-an-isolated-checkout)
- [Preserve the approved input chain](#preserve-the-approved-input-chain)
- [Inspect retained publications](#inspect-retained-publications)
- [Recalculate one phase](#recalculate-one-phase)
- [Phase 6 modes and approvals](#phase-6-modes-and-approvals)
- [Compare the results](#compare-the-results)
- [Begin a new reviewed analysis](#begin-a-new-reviewed-analysis)
- [Historical limits and frozen documentation](#historical-limits-and-frozen-documentation)
- [Verification and release checks](#verification-and-release-checks)

---

## Choose the reproduction target

| Target | Procedure | Meaning of success |
| --- | --- | --- |
| Inspect the published evidence | Read the retained reports, tables, run records, reviews and manifests without executing notebooks. | The cited files exist, their integrity checks agree, and conclusions can be traced to the recorded evidence. |
| Recalculate a phase against approved inputs | Run that phase in a separate checkout while keeping its original predecessors intact. | The relevant scientific values, decisions and descriptions agree under the documented comparison rules. New publication metadata are expected. |
| Reconstruct a particular historical execution | Recover its source, configuration, inputs, software and review state before attempting execution. | The recovered identities match the historical record. Availability is limited as explained below. |
| Conduct a new analysis or independent review | Establish a new provenance chain and perform the affected reviews. | The new findings and approvals are recorded separately from the retained study. |

The current publication edition includes an explicitly authorized wording revision. Read [publication editorial integrity](docs/project/publication_editorial_integrity.md) and retain its pinned map and verification module. Physical manifests identify the current bytes; historical source, input and review identities remain distinct. The exact adapters allow the listed editorial representations to satisfy historical checks. They do not authorize further edits. A new final-stage execution still requires inspection and confirmation of its newly calculated final binding.

The six notebooks form a pinned publication chain. A new upstream execution creates a new run ID and changes downstream provenance even when numerical results agree. Running notebooks 1 through 6 consecutively with the committed expectations is therefore not a recipe for recreating the accepted chain. Use a separate untouched checkout for each phase-specific replay.

## Prepare an isolated checkout

Use the release tag or full commit identified with the publication. Replace `RELEASE_TAG` below with that actual tag; the example does not assert that a release or DOI already exists. Keep the original evidence checkout separate.

```bash
git clone --branch RELEASE_TAG https://github.com/NiklasSkulll/ERP-Customer-Behavior-Analysis.git erp-reproduction
cd erp-reproduction
git rev-parse HEAD
git lfs version
git lfs pull --include="data/data-example/**,outputs/exports/**" --exclude=""
uv sync --locked
```

For a full commit instead of a tag, clone into the separate directory, check out that commit there, and retrieve its LFS objects before setup. Record the full commit, Python version, uv version, operating system and intended phase/mode in your reproduction notes. A downloaded source archive needs the same actual data files; a Git LFS pointer is not a dataset. The [LFS guide](docs/setup/git_lfs_setup_handling.md) covers retrieval problems and access limits.

Use the checked-out `pyproject.toml` and `uv.lock` together. The project selects Python 3.12; Phase 1 and Phase 2 records identify Python 3.12.3 for their accepted runs. See [fixed-revision environment setup](docs/setup/manage_uv_environment.md#reproduce-a-fixed-revision) for the distinction between the selected minor version and a historical interpreter. Do not update dependencies during a replay.

Launch Jupyter from this reproduction checkout:

```bash
PYTHONPATH="$PWD/src" uv run --locked jupyter lab
```

Select its `.venv/bin/python`, open a source notebook under `src/notebooks/`, and use the explicit example configuration. Mirrors under `src/raw-notebooks/` are navigation copies, not execution entry points. The published analysis uses the fixed example data; production data are unnecessary.

Do not run `create_example_dataset.py` to prepare a replay of the published study. It uses `SystemRandom`, does not export its mappings and does not provide a seed for reconstructing the same randomized identifiers and amounts. Retrieve the versioned example CSV/Parquet files instead. The thesis also scopes reproducibility to those fixed inputs.

## Preserve the approved input chain

The following IDs identify the accepted publications in this release's evidence chain. A notebook's own rerun will have a new ID; its committed downstream consumers still expect the original predecessor shown here.

| Phase notebook | Accepted publication | Required predecessors |
| --- | --- | --- |
| [1: Familiarise](src/notebooks/001_F_phase_notebook.ipynb) | `20261208T224414Z-318f2659` | Fixed raw example files and the original evidence reservation; see the Phase 1 source-identity limit below. |
| [2: Prepare](src/notebooks/002_U_phase_notebook.ipynb) | `20261209T185626Z-c75173e1` | The accepted Phase 1 publication, raw inputs and reservation. |
| [3: Detect](src/notebooks/003_U_phase_notebook.ipynb) | `20261210T135943Z-19a2b465` | The accepted Phase 2 publication, canonical orders/profiles, linked quality and original reservation. |
| [4: Construct](src/notebooks/004_C_phase_notebook.ipynb) | `20261213T143844Z-5a568dd5` | The accepted Phase 3 publication/reusable evidence and its verified predecessor chain. |
| [5: Classify](src/notebooks/005_C_phase_notebook.ipynb) | `20261213T232713Z-34aa53f6` | The accepted Phase 4 publication/taxonomy, Phase 3 evidence and verified source/review identities. |
| [6: Evaluate](src/notebooks/006_E_phase_notebook.ipynb) | `20261219T150311260403Z-b43049f4` | The frozen Phase 5 handoff, all verified predecessors, original review bundles, protocol, compatibility records and retained benchmark. |

Keep the complete checkout together. The important preservation groups are:

- The four raw example tables under [raw inputs](data/data-example/raw/), including the actual Parquet inputs.
- [Phase 1 evidence](data/data-example/interim/phase1_evidence/current/) and the Phase 1 output publication. Preserve the existing customer assignment across all currencies; do not delete it to obtain a new split.
- Canonical `data/data-example/interim/001_order_header_data` and `data/data-example/processed/001_customer_monthly_profiles`, each with `.csv`, `.parquet` and `.schema.json` companions, plus [Phase 2 quality](data/data-example/processed/phase2_quality/current/).
- Phase 1 through Phase 5 `outputs/exports/phaseN/current/` publications and the reusable [Phase 3 evidence](data/data-example/processed/phase3_evidence/current/), [Phase 4 taxonomy](data/data-example/processed/phase4_taxonomy/current/) and [Phase 5 classification](data/data-example/processed/phase5_classification/current/) directories.
- All [Phase 6 runs](outputs/exports/phase6/runs/), the original [review bundles](data/data-example/processed/phase6_evaluation/reviews/), the [protocol](docs/project/2026-12-14-phase6-protocol.json), historical repair records and [active compatibility record](docs/project/phase6-source-compatibility.json).
- Source notebooks, configuration and bound test files. Phase 5 includes `test_phase3_contracts.py`, `test_phase4_contracts.py` and `test_phase5_contracts.py` in its input fingerprints. The [project plan](docs/project/bachelor_thesis_project_plan.md), [framework](docs/framework/fuucce_framework.md), [data description](docs/project/data_description.md) and [notebook template](docs/project/notebook_template.md) are also fingerprinted inputs.

Phase 2 report/quality snapshots exclude its canonical order/profile files. An archived output report has rebased links and a corresponding changed manifest; it is not a byte-identical substitute for the original `current/` publication expected by a downstream loader. Restore a consistent revision through Git/LFS rather than mixing files from different runs. The general CSV converter must not overwrite Phase 2's schema-verified canonical Parquet files with inferred types.

## Inspect retained publications

Start with each phase's `run_record.json`, report and `artifacts/artifact_manifest.csv`. Use the [Phase 6 index](outputs/exports/phase6/README.md) to select a historical stage. Its `current/` copy identifies the latest publication, not every stage of evaluation.

Some historical Phase 6 report inventories link to `outputs/exports/phase6/current/`. For those reports' own published files, resolve that prefix against the report's `outputs/exports/phase6/runs/<run_id>/` directory. For example, the retained [benchmark table directory](outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/tables/) contains its `profiles.csv`, although the later final `current/` does not. Keep explicit references to other runs unchanged. Older moved references are explained by the [editorial path map](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) and the compatibility record's `path_relocations`.

The following read-only check verifies Phase 6 manifest payloads without executing notebook cells or reading tables into an analysis. Run it from the repository root after retrieving LFS contents:

```bash
.venv/bin/python -B - <<'PY'
import csv
import hashlib
from pathlib import Path

base = Path("outputs/exports/phase6")
publications = [base / "current", *sorted((base / "runs").iterdir())]
for publication in publications:
    manifest = publication / "artifacts/artifact_manifest.csv"
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter=";"))
    for row in rows:
        relative = Path(row["FILE"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Invalid manifest path")
        path = publication / relative
        if any(part.is_symlink() for part in (path, *path.parents)):
            raise ValueError("Symlink publication path")
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if path.stat().st_size != int(row["BYTES"]) or digest != row["SHA256"]:
            raise ValueError(f"Manifest mismatch: {path}")
    print(publication.name, len(rows), "payload entries verified")
PY
```

This checks bytes against the retained manifest; it does not regenerate results, establish scientific validity or replace source/review binding checks. Read CSV files with the documented semicolon separator and retain identifiers as strings. Use schema sidecars for exact types and decimal representations.

## Recalculate one phase

1. Prepare a separate checkout for the selected phase. Leave its accepted predecessors and their `current/`/reusable pairs unchanged. Check their run IDs against the table above and inspect the notebook's prerequisites and configuration before execution.
2. Record the target outputs and comparison criteria. Preserve the original publications outside the execution checkout. Ordinary runs replace the selected phase's `current/`; Phase 2 also replaces its canonical datasets. Phase 6 retains a new run directory and replaces its own `current/`.
3. Use the source notebook's existing accepted configuration and reviews for a replay of those judgments. Save only deliberate configuration changes, restart the project kernel and execute from the first cell. Do not format or rewrite bound source cells. Review-input reuse is not a new independent assessment.
4. Inspect the validation, findings, export and completion sections, including warnings and full supporting evidence. If a source, run, protocol, evidence or review binding is rejected, stop and recover the matching input/source state. Do not suppress guards or replace recorded hashes to force agreement.
5. Compare the scientific outputs with the original target as described below. Keep the new publication and reproduction notes separate. To replay a different phase, start from another untouched checkout with its original predecessors, rather than continuing through newly generated upstream runs.

For Phase 4, keep the original Phase 3 inputs. For Phase 5, keep the original Phase 4 publication and taxonomy; rerunning Phase 4 first would change the expected predecessor. For Phase 6, retain the original Phase 1–5 chain and use the mode instructions below. Phase 1 reruns exercise the current source against fixed inputs; exact recovery of its recorded historical notebook bytes is not demonstrated.

## Phase 6 modes and approvals

**Inspect the saved configuration before Run All.** The committed `p6-03` configuration cell saves `MODE='final'` and `FINAL_RESEARCHER_CONFIRMED=True`. Its nearby Markdown describes readiness as a default, but opening the notebook does not reset those saved values. Running it unchanged attempts a final-stage publication.

For a provenance-only starting point in the disposable checkout, set `MODE='readiness'`, save, restart and Run All. This checks the frozen chain before reserved behavioural loading, but still publishes a readiness run and replaces Phase 6 `current/`. Mode and documented runtime inputs are excluded from the implementation identity; arbitrary source or Markdown changes are not.

| Purpose | Mode / explicit inputs | Behaviour |
| --- | --- | --- |
| Provenance preflight | `readiness` | Verify prerequisites without loading reserved behaviour. |
| Prepare blind histories | `blind` | Publish selected profiles/quality and locate the initial history form. |
| Seal reviewed histories | `seal_history`, truthful `REVIEWER` | Seal completed history judgments; obtain `HISTORY_RECEIPT_APPROVAL`. |
| Prepare/review reference evidence | `reference`, then `seal_reference` | Require the history approval; review primitive measurements, labels, taxonomy and required items before disclosure. Obtain `REFERENCE_RECEIPT_APPROVAL`. |
| Disclose automatic results | `disclose`, then `seal_items` | Require reference approval; complete operational required items before exposing text. Obtain `ITEMS_RECEIPT_APPROVAL`. |
| Review descriptions/workflow | `review`, then `seal_description` | Require item approval; complete factual claims, completeness and workflow assessments. Obtain `DESCRIPTION_RECEIPT_APPROVAL`. |
| Recalculate the controlled benchmark | `benchmark` and `RUN_FINAL_BENCHMARK=True` | Run 27 configurations with 200 realisations each; this does not complete the held-out review stages. |
| Replay final calculations and publication | `final`, four approvals, accepted `FINAL_ASSESSMENTS`, exact `FINAL_ASSESSMENT_BINDING` and explicit confirmation | Reuse a verified matching benchmark; run final workflow/sensitivity calculations and assess publication completion. Keep `RUN_FINAL_BENCHMARK=False` when benchmark recomputation is not intended. |
| Optional supplements | `pilot`, `diagnose`, `adjudicate` | Separate pilot seeds or disclosed supplementary work; these do not replace the original primary references. |

For recalculation of the accepted final assessment, retain its existing review bundles and approvals. Do not revisit blind/sealing modes merely to reuse already accepted reviews. Each mode is a separate saved, restarted execution; the table is a dependency map, not an instruction to rerun every stage for every reproduction.

The protocol separates fixture seed `61001`, pilot `61002`, final `61003` and sampling `61004`. Fixture/pilot benchmark roles use two realisations per configuration; the final benchmark role uses 200. A final-stage publication normally consumes the retained controlled benchmark, so the sequence of final publications is not a sequence of independent benchmark replications.

The following exported receipts identify the active approvals. Read the full `receipt_hash` field, not a shortened display or the actor field, and match it to the saved configuration and sealed forms:

| Configuration input | Retained receipt |
| --- | --- |
| `HISTORY_RECEIPT_APPROVAL` | [History receipt](outputs/exports/phase6/runs/20261218T131520445101Z-3c978877/history_receipt) |
| `REFERENCE_RECEIPT_APPROVAL` | [Reference receipt](outputs/exports/phase6/runs/20261218T223047333482Z-79a708bf/reference_receipt) |
| `ITEMS_RECEIPT_APPROVAL` | [Required-item receipt](outputs/exports/phase6/runs/20261218T224518118529Z-6ce1d78f/items_receipt) |
| `DESCRIPTION_RECEIPT_APPROVAL` | [Description/workflow receipt](outputs/exports/phase6/runs/20261218T231248306055Z-ef0c700b/description_receipt) |

Editable forms and their seals are under `data/data-example/processed/phase6_evaluation/reviews/`. Stage `review_location` payloads identify exact form paths. A seal identifies the originally reviewed form under `sealed/<receipt_hash>/`. The publication edition has explicitly mapped editorial representations of some forms; both copies must match their exact authorized bytes. Further changes invalidate reuse. The [researcher execution and review instructions](src/notebooks/006_E_phase_notebook.ipynb#researcher-execution-and-review) specify the required fields and stage gates.

`FINAL_ASSESSMENT_BINDING` is a separate assessment identity, not one of these receipt hashes. For a changed assessment, inspect the unconfirmed final draft first and follow the notebook's binding/confirmation sequence. For a replay, reused researcher judgments and confirmation must be described as retained inputs, not as the new operator's independent review.

The actual `implementation_hash` and reconstructed `evidence_implementation_hash` have different roles. The active editorial map pins the current permitted representation for reuse of the original evidence; actual publication identity still follows the saved implementation. Retain the protocol, all repair records, relocation maps and reviews together. Historical IDs embedded in repair records can describe earlier representations; obtain active approvals from the receipts above. Do not update the compatibility record or its pins to accommodate unrelated source edits.

## Compare the results

Choose the comparison before execution and record any difference. Keep original identifiers and evidence keys when comparing a phase against unchanged predecessors.

| Output | Expected comparison |
| --- | --- |
| Prepared data and quality | Match row membership, keys, schemas, exact counts/decimal values, missingness and eligibility/coverage restrictions. |
| Detection and taxonomy | Match comparison windows, evidence, criteria, events/memberships, type definitions and assignments under the same frozen inputs/settings. |
| Descriptions | Match structured evidence and rendered text under the same policy; distinguish an incorrect fact from missing required content. |
| Controlled evaluation | Match scenario/repetition/seed roles, TP/FP/FN counts, exclusions, undefined ratios and scenario-specific metrics; retain the protocol's separate sensitivities. |
| Review-based evaluation | Match accepted reference sets, claims, required items, judgments, denominators and resulting scores. Reusing the judgments supplies no new independent labels. |
| Publication metadata | Expect new run IDs/timestamps and variable test runtime text. Record these differences separately from scientific differences. |

Do not require every report, manifest, Parquet byte stream or full publication directory to be byte-identical after a new execution. Byte-preserving an accepted publication means retaining its original files. Conversely, do not discard all ID differences as cosmetic: a new upstream run ID changes detector configuration/event identities and review bindings. Such a run starts a different lineage and needs its own reconciliation.

## Begin a new reviewed analysis

Use a separate analysis checkout and retain the accepted study as historical evidence. Establish input versions, coverage, eligibility and evidence partition before exploration; preserve the rule that all currencies of a customer share one role. Declare new exposure honestly: an already disclosed history cannot become a fresh blind evaluation merely by copying forms or changing a seed.

Changing upstream inputs or run expectations requires updating the dependent configuration deliberately and reviewing the affected evidence. In Phase 3, the Phase 2 run ID enters `data_version`, configuration and event identities; reconcile case reviews with the newly identified evidence. Phase 4 requires its case reviews and scientific summaries. Phase 5 requires event reviews, summaries and the final binding sequence described in its Section 8. Phase 6 requires its staged forms, receipts and final assessment. A confirmation flag does not replace these reviews.

For genuinely independent review, obtain new judgments under the declared disclosure conditions. Preserve original reviewers, notes, approvals and corrections as original evidence; do not relabel them as the new review. A changed scientific method is further development with its own evaluation claims.

## Historical limits and frozen documentation

The documentation audit on 2026-12-23 identified the following limits and reading notes. They are recorded here because changing frozen source prose or specifications would affect existing fingerprints.

| Location | Reading note |
| --- | --- |
| Phase 1 run record | Its source hash covers the entire notebook file, including outputs/counters. Neither the current file nor the two versions found in its available Git path history matches the recorded bytes. This check does not establish a scientific-code regression, but exact historical saved-file recovery is not demonstrated. |
| Phase 2 historical review prose | Earlier review run IDs remain part of the approval history. The accepted publication consumed by Phase 3 is `20261209T185626Z-c75173e1`, as shown in the run records. |
| Phase 5 introductory status | The frozen introduction still says execution/review is pending. The accepted run record and release fields establish its completed development status. Statements in producer handoffs about evaluation still being future work are correct for those handoffs' historical time. |
| Phase 6 configuration and relocation prose | The saved mode is final; readiness is not automatically selected. The later publication `20261219T150311260403Z-b43049f4` already published the relocated source identity referred to as a future action in frozen prose. |
| Phase 6 historical source snapshots | The 17 records have distinct full `source_authored_hash` values. The available Git path history contained one committed notebook version, matching the latest publication. Earlier complete authored states were not found by that check. Runtime input changes also affect this full hash; the pinned repair reconstruction addresses a narrower implementation identity. Full historical source/configuration recovery cannot be assumed from hashes alone. |
| Shared notebook template, snapshot section | The helper supports Phase 1–5 targets listed in README, beyond the four Phase 1/2 targets in the older template text. It provides no Phase 6 target. |
| Shared template, documentation-only edits | Retaining a completed result does not require rerunning it because prose changes. Executing a frozen downstream loader requires the fingerprinted bytes or their exact, explicitly authorized representation in the publication editorial map. Further edits need separate review; the map is not a general exception. |

Historical replay needs more than a run ID: recover the source/configuration, software, predecessor bytes, review state and applicable corrections for that execution. A digest identifies a state; it does not supply missing bytes. Mark unavailable states explicitly rather than manufacturing a matching hash or asserting that current code reproduces an old defect. The original disclosure's incorrect exact-match score remains historical evidence; use the corrected later assessment for the current conclusion.

## Verification and release checks

The 2026-12-23 read-only audit found the 17 Phase 6 run manifests plus `current/` consistent across 1,478 payload entries. Phase 4's 115 and Phase 5's 271 current input references existed and matched their stored hashes; their source/library identities also matched. These are integrity observations, not an independent rerun of the six analytical notebooks.

A fresh environment with the reduced lockfile passed the existing invented-fixture software suite during release cleanup. That verifies software checks in that environment, not full analytical reproduction. A complete isolated phase replay and its scientific output comparison remain to be recorded before claiming independently demonstrated execution reproducibility.

Before publishing a DOI, verify that the distributed download actually contains all required LFS contents, sources, canonical datasets, predecessor publications, review bundles and retained Phase 6 runs. The [release guide](docs/setup/release_and_doi.md) documents `setup/verify_release_archive.py`, which compares ZIP/TAR file contents with a local release tag or commit without extraction. Scientific manifests provide a separate evidence check. Record the release commit and environment; do not assume that a website or source archive contains the full payload. Build the documentation with `--github-ref v1.0.0` to pin external repository links and images to this release; omitting the option retains the development default `main`. Remote LFS availability and completeness of a future DOI download were not established by this local audit.
