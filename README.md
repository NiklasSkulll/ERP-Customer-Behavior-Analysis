<div align="center">

# ERP-Customer-Behavior-Analysis

[![Python](https://img.shields.io/badge/Python-3.12-%231D9FD7?style=flat&logo=python&logoColor=%231D9FD7&labelColor=%2330363D)](pyproject.toml)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-%23F37626?style=flat&logo=jupyter&logoColor=%23F37626&labelColor=%2330363D)](src/notebooks/)
[![uv](https://img.shields.io/badge/uv-Environment%20Manager-%23DE5FE9?style=flat&logo=uv&logoColor=%23DE5FE9&labelColor=%2330363D)](uv.lock)
[![AI Disclosure](https://img.shields.io/badge/AI-Tool%20Disclosure-%236E7681?style=flat&labelColor=%2330363D)](AI_TOOL_DISCLOSURE.md)

Detection, typology and explainable description of purchasing changes in B2B wholesale customers using ERP time series data.

**Open documentation website:** [ERP-Customer-Behavior-Analysis (github-pages)](https://niklasskulll.github.io/ERP-Customer-Behavior-Analysis/docsite/)

</div>

## Table of Contents

- [Overview](#overview)
- [Project status](#project-status)
- [Methodology](#methodology)
- [Reproducing the analysis](#reproducing-the-analysis)
- [Getting started](#getting-started)
- [Automated checks](#automated-checks)
- [Documentation](#documentation)
- [Project structure](#project-structure)
- [Data conventions](#data-conventions)
- [Data handling](#data-handling)
- [AI assistance](#ai-assistance)
- [License](#license)

---

## Overview

This bachelor's thesis project investigates how changes in customer purchasing behaviour can be detected, classified into interpretable types, and explained using enterprise resource planning (ERP) order structures in a B2B wholesale setting. The published analysis uses ERP-faithful example data further transformed with [setup/create_example_dataset.py](setup/create_example_dataset.py).

The investigation covers a 24-month observation window and uses sales order header information. The three core measures are order count (`ORDERCOUNT`), total net order value (`TOTALORDERNETVALUE`), and average net order value (`AVGORDERNETVALUE`). Customer industry provides context for grouped summaries. Product, assortment, quantity, price-condition, and discount analyses are outside the selected scope. Recorded net order values are not automatically interpreted as realised revenue.

The analytical basis comprises an enriched table with one row per order and monthly profiles keyed by `CUSTOMER_ID`, `PERIODSTART`, and `TRANSACTIONCURRENCY`. Monetary comparisons keep EUR and GBP separate. Monthly profiles can support comparison windows spanning several months. The three stored measures are mathematically related and do not provide independent confirmation of a change.

The intended result is a traceable description of **what changed, when it changed, and which observations support the assigned change type**. The focus is retrospective analysis of purchases observed with the wholesaler. Churn prediction, causal explanations, profitability analysis, production integration, and real-time monitoring are outside the core investigation.

Start with the [bachelor's thesis project plan](docs/project/bachelor_thesis_project_plan.md), the source of truth for research objectives, scope, core measures, and evaluation strategy. The [FUUCCE framework](docs/framework/fuucce_framework.md) operationalises that plan, and the [data description](docs/project/data_description.md) defines the raw, interim, and processed schemas, mappings, and interpretation rules. The [notebook template](docs/project/notebook_template.md) provides the shared structure for the six phase notebooks. These documents are written in English, with German thesis-title and research-question translations in the plan.

---

## Project status

**All six FUUCCE phases are implemented, manually executed and researcher-confirmed for the documented example-data scope.** The [Phase 1 notebook](src/notebooks/001_F_phase_notebook.ipynb) records data suitability, provisional eligibility and the reserved evaluation evidence. The [Phase 2 notebook](src/notebooks/002_U_phase_notebook.ipynb) produces the enriched order table, monthly customer-currency profiles and linked quality records under the adopted A/B recorded-value policy. The reviewed Phase 1 reference run is `20261208T224414Z-318f2659`; the [backlog](BACKLOG.md) identifies the latest confirmed phase runs. The [Phase 3 notebook](src/notebooks/003_U_phase_notebook.ipynb) detects and characterises change candidates, retains linked comparison evidence and supplies the reviewed case collection for taxonomy development. The [Phase 4 notebook](src/notebooks/004_C_phase_notebook.ipynb) constructs the researcher-confirmed taxonomy `phase4-taxonomy-v0.1.0`, released for Phase 5 in run `20261213T143844Z-5a568dd5`. The [Phase 5 notebook](src/notebooks/005_C_phase_notebook.ipynb) applies the released rules to all 30 development events, retains per-type traces and produces evidence-linked descriptions. Its confirmed run `20261213T232713Z-34aa53f6` fixes the primary method and releases the [handoff for Phase 6](data/data-example/processed/phase5_classification/current/phase6_handoff.json); its current/archive results have been verified against the same completed run. Current/archive reports retain the exact versions and decisions used by each run.

Phase 2 includes partially rejected B orders using stored header amounts with explicit unknown-amount-semantics limitations; unknown rejection/processing eligibility restricts complete affected monthly measures. The extraction timestamp remains unknown. These accepted restrictions are not claimed to be ERP clarifications. Phase 5 assignment/descriptions are complete for development evidence; Phase 6 has separately evaluated the frozen method using controlled scenarios and reserved example histories, with explicit limitations on independent positive-reference coverage. The released taxonomy distinguishes ordering-activity increases/decreases (`ACT_UP`, `ACT_DOWN`), recorded net order value increases/decreases (`VAL_UP`, `VAL_DOWN`) and the zero-order subtype (`ACT_ZERO`). Fourteen development-case assessments support the documented definitions and restrictions; they are not independent evaluation labels. Empirical taxonomy support is EUR-only, actual per-metric windows remain explicit and average order value remains descriptive. Example identifiers and monetary amounts are randomized; monetary rankings and trends are not preserved, so the findings do not establish purchasing behaviour outside the transformed examples.

The [Phase 6 notebook](src/notebooks/006_E_phase_notebook.ipynb) and current confirmed publication `20261219T150311260403Z-b43049f4` complete the evaluation: 27 controlled configurations × 200 realisations, twelve held-out customers, sealed taxonomy/assignment/description reviews, B-exclusion and matching-tolerance sensitivities, and evidence-based answers to the main question and all four sub-questions. This publication follows completion run `20261219T000713462439Z-b43049f4` and records the relocated source identity with unchanged scientific results. The exact final release, seven completion criteria, run record and [final handoff](outputs/exports/phase6/current/phase6_handoff.json) agree. See the [final report](outputs/exports/phase6/current/phase6_report.md), [evidence index](outputs/exports/phase6/README.md) and [backlog](BACKLOG.md#phase-6---evaluate-and-discuss-findings).

**Evaluation findings remain bounded:** detection varies substantially by scenario. The sole independently formed isolated reference has no positive type labels; exact match 1/1 therefore does not establish positive-type accuracy or broad taxonomy validity. Five descriptions have 89/89 correct assessed factual claims but only 19/35 fully communicated required text items and 14/20 evidence items. Researcher review of AI-assisted preparation is documented; there is no external independent second human review or user study establishing usefulness. Randomised monetary values, EUR-only empirical support, unknown B semantics and dependent measures/windows remain explicit limits.

**Next step:** Use the confirmed research-question assessment and its negative/inconclusive results for thesis reporting. No mandatory analytical phase remains; additional reviewers, user studies or scenarios are optional separately scoped work. Retain all seventeen staged runs, original review/receipt bundles and pinned source/protocol/repair records; current is the replaceable latest copy.

The [publication editorial integrity note](docs/project/publication_editorial_integrity.md) explains the wording edition, exact mapping to historical review identities and requirements for a new final-stage confirmation.

Python dependencies and Jupyter tools are declared in [pyproject.toml](pyproject.toml) and resolved in [uv.lock](uv.lock). The [contributor setup script](setup/initial_setup.sh) prepares the local environment, Git hooks, and Git LFS. Separate example and production configurations are available in [src/config](src/config/).

---

## Methodology

**The [FUUCCE framework](docs/framework/fuucce_framework.md) implements the project plan through six phases:**

| **Phase** | **Purpose** |
| --------- | ----------- |
| **1. Familiarise and assess** | Examine source structure, observation coverage, order eligibility, customer histories, and feasibility of the three core measures. Establish development and evaluation boundaries. |
| **2. Use data and prepare profiles** | Construct the enriched order-level table and monthly customer-currency profiles, keeping technical validity, analytical eligibility, and measure assessability distinct. |
| **3. Uncover and characterise changes** | Compare reference and subsequent periods and retain change candidates with their supporting evidence. |
| **4. Construct the taxonomy** | Develop distinguishable change types and document their assignment criteria using development cases. |
| **5. Classify and explain** | Apply the criteria automatically and generate evidence-based descriptions, including ambiguity and insufficient evidence. |
| **6. Evaluate and discuss** | Assess detection, taxonomy applicability, assignment quality, and description correctness and completeness. |

Time-window-based comparison of monthly customer profiles is the implemented main detection approach, using adjacent six-month windows. A qualifying change must exceed usual variability, reach a justified minimum magnitude, and have sufficient supporting evidence. This operational definition does not itself imply statistical significance. Exploration proceeds from the data inventory and overall monthly summaries to industry summaries, customer histories, and individual events. An aggregate change is not a prerequisite for examining a customer.

Taxonomy development is researcher-led and data-informed. Documented rules classify change events, allowing compatible labels and explicit ambiguous or unassigned outcomes. Standardised descriptions explain the observed differences and assignment evidence. One notebook per phase follows the [shared template](docs/project/notebook_template.md), recording purpose, inputs, configuration, execution, validation, findings, exports and report, and completion and handoff.

Development is iterative, while final evaluation uses controlled cases and held-out customer histories from the transformed ERP-faithful example dataset. Preparation rules, detection settings, taxonomy criteria, and description rules are fixed before final evaluation. Selected sensitivity analyses are reported separately. Description evaluation addresses factual correctness, completeness, and traceability. Without a user study, it does not establish comprehensibility or usefulness for sales staff. Optional refinements, such as ordering-gap descriptions, a second detection method, or expert feedback, follow completion of the core workflow and evaluation.

## Reproducing the analysis

Start with the [reproduction guide](docs/setup/reproduce_analysis.md) before executing a notebook. It identifies the approved inputs and run dependencies, explains Phase 6 modes and review approvals, and separates inspecting retained evidence, recalculating a phase, reconstructing a historical execution and conducting a new analysis.

Each rerun creates new publication metadata, and later notebooks pin specific predecessor runs. Recalculate a selected phase in an isolated checkout with its original predecessors; running all six consecutively does not preserve the accepted lineage. Phase 6 is saved in `final` mode, so Run All is not a readiness-only check. Retain all seventeen historical runs and original reviews.

The guide also records historical source-recovery limits and frozen-document reading notes. Integrity and invented-fixture checks are available; an independent complete analytical replay remains to be recorded. The [release guide](docs/setup/release_and_doi.md) explains how to pin website links and verify the actual GitHub/DOI download, including all LFS payloads, against the release commit.

## Getting started

Read the [project plan](docs/project/bachelor_thesis_project_plan.md) first, followed by the [framework](docs/framework/fuucce_framework.md) and [data description](docs/project/data_description.md) for the workflow and dataset contracts. Use the [notebook template](docs/project/notebook_template.md) when creating or aligning phase notebooks. Documentation can be read without installing Python dependencies.

**After cloning, run the setup script from the repository root:**
```bash
bash setup/initial_setup.sh
```

The script supports Linux, with automatic system-package installation on Ubuntu/Debian, including WSL. Git and an existing clone are required. Python and uv can be installed during setup. Native Windows and macOS setup are not automated by this script.

**Recommended setup:**
- Detects installed tools and offers to install missing Git LFS, uv, and Python.
- Makes the existing Git hooks executable and activates them locally with `git config --local core.hooksPath .githooks`.
- Configures Git LFS locally and downloads files for the checked-out revision, subject to existing LFS download filters.
- Creates or synchronizes `.venv` from the lockfile, including Jupyter and development tools.

The project selects **Python 3.12** through [.python-version](.python-version) and requires **uv 0.13.1 or newer** through `pyproject.toml`. Setup uses `uv sync --locked`. It does not update dependency versions. It can be rerun after an interrupted setup.

**Optional setup commands:**
```bash
bash setup/initial_setup.sh --check     # Inspect setup without changing it
bash setup/initial_setup.sh --yes       # Approve recommended setup and missing-tool installations
bash setup/initial_setup.sh --no-color # Disable colored messages
```

`--check` returns exit code `1` if setup is incomplete. `--yes` stops if conflicting custom Git hooks need approval. See `bash setup/initial_setup.sh --help` for details.

**Start Jupyter from the repository root:**
```bash
PYTHONPATH="$PWD/src" uv run --locked jupyter lab
```

This makes `src/config` importable as `config` from either notebook directory. Select the project interpreter at `.venv/bin/python`. For notebooks run through an editor instead, use the same interpreter and the configuration setup cell in the [notebook template](docs/project/notebook_template.md#notebook-structure), which locates `src` from the working directory and its ancestors. Alternatively, ensure the kernel's `PYTHONPATH` includes the repository's absolute `src` path.

After pulling dependency changes, run `uv sync --locked` again. See the [environment guide](docs/setup/manage_uv_environment.md) for dependency management and activation. Example and production notebook usage is described under [Data handling](#data-handling).

**Utility help commands** use only the Python standard library and do not process data or generate files. Run them from the repository root:

```bash
.venv/bin/python setup/csv_to_parquet.py --help
.venv/bin/python setup/notebook_to_raw_python.py --help
.venv/bin/python setup/create_documentation_site.py --help
.venv/bin/python setup/create_example_dataset.py --help
```

| **Utility**                                              | **Purpose**                                                                                                                                 | **Execution dependency** |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ |
| [CSV to Parquet](setup/csv_to_parquet.py) | Convert immediate CSV files in a selected `raw`, `interim`, or `processed` folder to compressed Parquet files. | `duckdb` |
| [Notebook export](setup/notebook_to_raw_python.py)       | Export saved source notebooks as Python mirrors without executing cells. See the [conversion guide](docs/setup/create_raw_python_files.md). | `nbconvert`              |
| [Documentation site](setup/create_documentation_site.py) | Generate a local HTML documentation site at `docs/docsite/index.html`.                                                                      | `markdown`               |
| [Release archive verification](setup/verify_release_archive.py) | Compare a downloaded ZIP/TAR with a local release tag or commit, requiring actual LFS contents and matching file hashes. | Standard library and Git |
| [Example data preparation](setup/create_example_dataset.py) | Prepare the four example CSV tables; see the data description for the preparation workflow. | Standard library |

The CSV converter requires `--folder raw`, `--folder interim`, or `--folder processed`. It reads that folder under `data/data-example/` by default and `--prd` selects the same folder under `data/data-prd/`. It scans only immediate CSV files and writes ZSTD-compressed Parquet files beside them, retaining the CSV originals. Existing Parquet files are skipped unless `--update` is supplied. A missing or empty folder produces an error.

Raw conversion preserves every field as text in Parquet, including identifiers, dates and monetary representations. This protects leading zeros and exact amount text for explicit parsing in the phase notebook. Interim and processed conversion retain type inference; verify their resulting schema and missing values before reuse. When refreshing raw files created by the earlier inferred-type converter, run with `--folder raw --update`.

**Phase 2 exception:** Its notebook exports and converts prepared CSV files using explicit schemas, then verifies Parquet reloads. No external interim/processed conversion is needed. Do not overwrite its canonical order/profile Parquet files with the general converter's type inference.

```bash
uv run --locked python setup/csv_to_parquet.py --folder raw
```

For user-run production conversion, add `--prd` to the corresponding command. Folder selection is required for both environments and commands without `--folder` no longer convert files directly in the data root.

**Example dataset preparation:** [create_example_dataset.py](setup/create_example_dataset.py) reads the four documented raw tables from an explicit input directory and writes four CSV files into a new or empty output directory. Inputs must already match the documented column sets and the selected CSV and decimal separators.

**For customer master data split across nine files, use:**
```bash
uv run --locked python -B setup/create_example_dataset.py \
  --input-dir /path/to/prepared-input \
  --output-dir /path/to/new-output \
  --customer-master-parts 9
```

`--customer-master-parts N` requires exactly `002_customer_master_data_01.csv` through `002_customer_master_data_NN.csv`, using at least two digits for the suffix. These selected files replace the unnumbered customer input. Other customer files are ignored. The order and two lookup inputs keep their documented filenames. All selected customer files are streamed into one output named `002_customer_master_data.csv`.

Reference filtering is always active, for both single-file and split customer inputs. Omit `--customer-master-parts` to read the unnumbered customer input.

| **Output table** | **Rows retained** |
| ---------------- | ----------------- |
| Orders | All input order rows, including empty fields and unmatched references. |
| Customer master | Nonempty `CUSTOMER` keys referenced by `SOLDTOPARTY` anywhere in the input orders. |
| Order-reason mapping | Nonempty `SDDOCUMENTREASON` keys referenced by the input orders. |
| Industry mapping | Nonempty `INDUSTRY` keys referenced by the retained customer rows. |

Shared identifiers receive the same randomized replacement across tables. Empty fields remain empty, including missing order customer IDs, amounts, customer industries, and lookup descriptions. Literal strings such as `NULL`, `NaN`, or `None` are not automatically treated as missing and nonempty amounts must still be valid finite decimals. Empty keys never match. Missing customer or lookup records do not remove the referencing order or customer, and no replacement records are invented. The selection does not apply analytical order-eligibility rules or require recent purchases.

Conflicting industry assignments or descriptions for retained keys cause an error. Identical duplicate rows remain and must be checked before analytical joins. Structurally malformed CSV, invalid nonempty amounts, and conflicting repeated order headers still cause validation errors. All selected inputs are validated and checked for changes between passes, including discarded customer and lookup rows.

The utility streams CSV rows but holds distinct order headers, identifiers, and amounts in memory. Memory use still grows with their counts. It randomizes IDs and amounts while preserving dates, statuses, currencies, and descriptions. The [data description](docs/project/data_description.md) documents example-data preparation. Use independently constructed scenarios for controlled evaluation.

**Phase 1 outputs and manual snapshots:** The notebook replaces `outputs/exports/phase1/current/` after a complete export. This folder contains `tables/`, `figures/`, `artifacts/`, `phase1_report.md` and `run_record.json`. Tables and their schema sidecars remain together; `artifacts/artifact_manifest.*` inventories the payload files, excluding the manifest itself. A completed assessment with analytical blockers is also saved, with those blockers recorded explicitly. Interrupted exports preserve the preceding current folder. Output snapshots rebase repository-root report links from `current/` to `archive/` and reconcile the report checksum in the artifact manifest. Tables, figures and evidence content remain unchanged; report/manifest files may differ between current and archive.

Evidence assignments persist separately in `data/data-example/interim/phase1_evidence/current/`. Reruns validate and reuse them; changed inputs or split settings require an explicit boundary review. On first use, compatible legacy reservations are copied into current without deleting the original folders. Later phases must preserve these assignments.

Save one manual snapshot of either current folder:

```bash
uv run --locked python setup/archive_snapshot.py --target phase1-outputs
uv run --locked python setup/archive_snapshot.py --target phase1-evidence
```

Each command copies the complete `current/` into its sibling `archive/`. Add `--overwrite` to replace an existing archive, and `--prd` for user-run production paths. Missing/empty current folders and symlinks are rejected; copies are verified before replacement. The script leaves current unchanged. Archive replacement limits working-tree size; Git/LFS may retain committed historical versions. Old timestamp output folders are not removed automatically.

**Phase 2 snapshots:** Save the report outputs and linked preparation-quality evidence with:

```bash
uv run --locked python setup/archive_snapshot.py --target phase2-outputs
uv run --locked python setup/archive_snapshot.py --target phase2-quality
```

These targets copy `outputs/exports/phase2/current/` and `data/data-example/processed/phase2_quality/current/` to their respective sibling `archive/` folders. Phase 2 output report links to its own tables and figures are rebased and manifest checksums reconciled. The same `--overwrite` and `--prd` options apply. The canonical order and monthly-profile datasets are not copied by these targets; their links and run-record fingerprints remain references to the original paths. Phase 2 reuses the Phase 1 evidence reservation, so there is no separate Phase 2 assignment target.

**Phase 3 snapshots:** Save the reviewed report bundle and reusable detection evidence together:

```bash
.venv/bin/python -B setup/archive_snapshot.py --target phase3-outputs
.venv/bin/python -B setup/archive_snapshot.py --target phase3-evidence
```

These targets copy `outputs/exports/phase3/current/` and `data/data-example/processed/phase3_evidence/current/` into their sibling `archive/` folders. Output report links/manifests are rebased; reusable evidence remains an exact copy. The same deliberate `--overwrite` and user-managed `--prd` options apply.

**Phase 4 snapshots:** Save the confirmed report bundle and reusable taxonomy together:

```bash
.venv/bin/python -B setup/archive_snapshot.py --target phase4-outputs
.venv/bin/python -B setup/archive_snapshot.py --target phase4-taxonomy
```

These targets copy `outputs/exports/phase4/current/` and `data/data-example/processed/phase4_taxonomy/current/` into their sibling `archive/` folders. Output report links/manifests are rebased; reusable taxonomy files remain exact copies. The same deliberate `--overwrite` and user-managed `--prd` options apply. The verified completion run has both archives. Phase 5 consumes the [released handoff](outputs/exports/phase4/current/phase5_handoff.md), including exact schemas, relationships, review provenance and scope restrictions; no new numerical calibration is deferred.

**Phase 5 snapshots:** Save the confirmed report bundle and reusable classification/explanation handoff together:

```bash
.venv/bin/python -B setup/archive_snapshot.py --target phase5-outputs
.venv/bin/python -B setup/archive_snapshot.py --target phase5-classification
```

These targets copy `outputs/exports/phase5/current/` and `data/data-example/processed/phase5_classification/current/` into their sibling `archive/` folders. Output report links and manifest checksums are rebased; assignment, rule, description, review and handoff payloads remain unchanged. The classification snapshot is an exact copy, including its schemas and frozen Phase 6 handoff. Run both commands for the same verified current run. Existing archives require deliberate `--overwrite`; `--prd` remains a user-managed option. Snapshot creation does not perform evaluation. Both Phase 5 archives have been created and verified: 85 output payload entries per manifest and 79 identical reusable files. Reports and manifests intentionally differ only for archived report links/checksums.

## Automated checks

The [CI workflow](.github/workflows/ci.yml) runs on pull requests targeting `main`, pushes to `main`, and manual dispatch. It uses Python 3.12 and the committed uv lockfile, checks Python/notebook-cell and Bash syntax, and runs the tests in [setup/tests](setup/tests/).

**Run the tests locally from the repository root after synchronizing the environment:**

```bash
uv sync --locked
.venv/bin/python -B -m unittest discover -s setup/tests -v
```

The tests cover dataset randomization, CSV-to-Parquet conversion, manual snapshots, Phase 1 publication/evidence preservation, Phase 2 preparation, Phase 3 detection, Phase 4 taxonomy/review, Phase 5 classification/description and Phase 6 evaluation contracts, publication editorial identity checks, documentation generation, dependency imports, and notebook HTML/Python exports. They use invented records and temporary directories or in-memory notebooks. Phase 1 execution checks run only against invented temporary inputs; no checks use repository datasets or regenerate repository mirrors. Documentation builds run only in isolated fixture trees. These checks verify software behavior, not empirical phase completion or methodological validity.

## Documentation

| **Resource**                                                                                 | **Contents**                                                                            |
| -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [Project plan](docs/project/bachelor_thesis_project_plan.md) | Source of truth for objectives, research questions, header-based scope, eligibility principles, core measures, and evaluation strategy. |
| [FUUCCE framework](docs/framework/fuucce_framework.md) | Six-phase workflow with procedures, inputs, outputs, and completion criteria. |
| [Data description](docs/project/data_description.md) | Two main raw ERP datasets, two lookup datasets, their relationships, and the order-level interim and monthly customer-currency target schemas. |
| [Notebook template](docs/project/notebook_template.md) | Shared eight-section structure and configuration setup for one notebook per FUUCCE phase. |
| [Glossary](GLOSSARY.md) | Preferred English and German terminology for the method, implementation and evaluation. |
| [Literature overview](docs/literature/literature_overview.md)                                | Paper summaries and their relevance to the research question.                           |
| [Bibliography](docs/literature/bibliography.md) · [BibTeX](docs/literature/bibliography.bib) | References used throughout the project.                                                 |
| [Environment setup](docs/setup/manage_uv_environment.md)                                     | Dependency management and environment activation with uv.                               |
| [Reproduction guide](docs/setup/reproduce_analysis.md) | Approved input/run chain, isolated phase replay, Phase 6 approvals, output comparisons and historical limits. |
| [Release and DOI guide](docs/setup/release_and_doi.md) | Version 1.0.0 metadata, release-pinned website generation, squash-merge/tag order and verification of downloaded archives. |
| [Publication editorial integrity](docs/project/publication_editorial_integrity.md) | Exact publication-edition mappings to retained historical evidence identities and review requirements for new executions. |
| [Contributor setup script](setup/initial_setup.sh)                                          | Interactive installation, local Git hooks, LFS retrieval, and environment setup.        |
| [Notebook configurations](src/config/)                                                       | Explicit example and production data and output paths.                                 |
| [Notebook mirror workflow](docs/setup/create_raw_python_files.md)                            | Exporting notebooks for read-only code navigation.                                      |
| [Git LFS setup](docs/setup/git_lfs_setup_handling.md)                                        | Tracking and handling large files.                                                      |
| [MCP Serena setup](docs/setup/mcp_serena_setup.md)                                           | Optional AI-assisted project navigation and client configuration.                       |
| [Prompt records](docs/prompts/)                                                               | Available literature-research prompt records.                                          |

## Project structure

**The main documentation and source locations are:**
```text
ERP-Customer-Behavior-Analysis/
├── docs/
│   ├── .bachelor-thesis/             # Bachelor thesis LaTeX sources (ignored)
│   ├── docsite/                      # Generated HTML documentation
│   ├── framework/                    # Six-phase FUUCCE methodology
│   │   └── fuucce_framework.md
│   ├── literature/                   # Literature summaries and references
│   │   └── .literature-source-files/ # Scientific papers and source files (ignored)
│   ├── project/                      # Thesis plan, schemas, and notebook template
│   │   ├── bachelor_thesis_project_plan.md # Source of truth for the investigation
│   │   ├── data_description.md        # Raw, interim, and processed dataset contracts
│   │   └── notebook_template.md       # Shared phase notebook structure and configuration
│   ├── prompts/                      # Research and development prompt records
│   └── setup/                        # Tooling and workflow guides
├── setup/                            # Contributor setup, conversion, and documentation utilities
│   └── initial_setup.sh              # Interactive setup after cloning
├── src/
│   ├── config/                       # Shared type and explicit example/production configurations
│   ├── notebooks/                    # Authoritative source notebooks
│   ├── .notebooks/                   # Private production notebook copies (ignored)
│   └── raw-notebooks/                # Generated Python mirrors for read-only navigation
├── data/
│   ├── data-example/                 # Example inputs and intermediate datasets
│   │   ├── raw/                      # Example extracts matching the data description
│   │   ├── interim/                  # Intermediate preparation datasets
│   │   └── processed/                # Prepared analytical datasets
│   └── data-prd/                     # Private production inputs and intermediate datasets (ignored)
├── outputs/
│   ├── exports/                      # Example figures, tables, and other artifacts
│   └── .exports/                     # Private production artifacts (ignored)
├── .githooks/                        # Production-file guard and Git LFS hooks
├── .github/                          # Pull request template and CI workflow
├── .python-version                   # Project Python version selection
├── pyproject.toml                    # Dependencies and minimum uv version
├── uv.lock                           # Resolved dependency versions
├── AI_TOOL_DISCLOSURE.md             # AI tool disclosure
└── README.md
```

## Data conventions

Use these conventions for prepared tables and public examples. Original ERP field names are documented in the [data description](docs/project/data_description.md).

The [framework's file workflow](docs/framework/fuucce_framework.md#data-formats-and-file-workflow) uses Parquet as the standard tabular input format. Export newly created or updated datasets as CSV, convert them to Parquet, and retain both formats. Verify schema and missing-value preservation, and refresh the Parquet version whenever its CSV changes. The CSV converter's folder selection is described under [Getting started](#getting-started).

| **Property**              | **Convention**                               | **Example**                              |
| ------------------------- | -------------------------------------------- | ---------------------------------------- |
| **CSV column separator**  | Semicolon for prepared outputs               | `;`                                      |
| **Encoding**              | UTF-8                                        | Supports accented characters and umlauts |
| **Column names**          | Uppercase; preserve ERP codes and documented derived names | `CUSTOMER_ID`, `TOTALORDERNETVALUE` |
| **Dates**                 | ISO calendar dates                           | `2026-03-01`                             |
| **Monetary values**       | Decimal point, no thousands separators        | `1234.50`                                |
| **Missing values**        | Empty CSV fields                             | Preserve missingness when reloading      |
| **Identifiers and codes** | Load as strings, preserving leading zeros     | `000123`                                 |

Preserve raw extracts in their original format and verify their actual import settings. For prepared profiles, count distinct eligible orders and retain each order's header amount once. An eligible order with a missing amount still contributes to the count, but its affected total and average remain missing. Broader monetary aggregates also remain missing when a required contributing total is unavailable. Recompute aggregate averages from complete totals and counts.

Record zero count and total only where observation coverage supports zero eligible activity; leave the average missing for zero-order periods. Missing coverage is not inactivity. Keep monetary summaries within a currency and retain customers with missing industry assignments. Detailed eligibility, calculation, and validation rules remain in the project plan and data description.

## Data handling

Public source notebooks use example data. The two configurations in `src/config` expose the same properties, so notebook analysis code can use a single `CONFIG` object:

| **Configuration** | **Import** | **`CONFIG.data_dir`** | **`CONFIG.output_dir`** | **`CONFIG.is_production`** |
| ----------------- | ---------- | --------------------- | ---------------------- | -------------------------- |
| Example | `from config.example import CONFIG` | `data/data-example/` | `outputs/exports/` | `False` |
| Production | `from config.production import CONFIG` | `data/data-prd/` | `outputs/.exports/` | `True` |

Paths resolve from the repository root, independently of the notebook's working directory. Configuration imports do not read data or create directories. Neither configuration selects a profile through environment variables or machine detection.

**Workflow across development and production PCs:**
1. Develop the source notebook in `src/notebooks/` with `from config.example import CONFIG` and example inputs.
2. Pull the source notebook on the production PC and copy it into the ignored `src/.notebooks/` directory.
3. Select `from config.production import CONFIG` in the private copy. When using the template's path-discovery cell, also change its configuration-file check to `production.py`. In Phase 2, explicitly set `SOURCE_NOTEBOOK` to the saved private notebook being executed so its fingerprint identifies that copy. Use a separate kernel for production work.
4. Read datasets through `CONFIG.data_dir` and save intermediate datasets there or generated artifacts under `CONFIG.output_dir`. Create any required output subdirectories explicitly.

**For example, downstream code can load the same prepared artifacts through either configuration:**
```python
orders = pd.read_parquet(CONFIG.data_dir / "interim/001_order_header_data.parquet")
monthly_profiles = pd.read_parquet(
    CONFIG.data_dir / "processed/001_customer_monthly_profiles.parquet"
)
monthly_quality = pd.read_parquet(
    CONFIG.data_dir / "processed/phase2_quality/current/monthly_quality.parquet"
)
```

This snippet assumes `pandas` is imported as `pd` and Phase 2 has generated the schema-verified artifacts. Its monthly quality companion and the original evidence reservation remain required for downstream interpretation and evidence selection. To regenerate canonical data, rerun Phase 2's schema-bound export/reload workflow rather than applying the general converter to these prepared files. Both configurations are version-controlled and contain generic paths; production data and results stay in the ignored directories. The repository does not use an `.env` file for this switch.

**Private production notebooks, datasets, and derived exports are excluded through [.gitignore](.gitignore):**
- `src/.notebooks/`
- `data/data-prd/`
- `outputs/.exports/`

The [pre-commit hook](.githooks/pre-commit) checks Git's index for these paths and blocks a commit if any are tracked. The contributor setup script activates this guard and the existing LFS hooks locally. The guard checks paths; it does not detect production results embedded in a public notebook. Keep production imports, saved outputs, and analysis results in private notebook copies.

Edit source notebooks in `src/notebooks/`. Python files in `src/raw-notebooks/` are generated mirrors for read-only inspection; the [mirror guide](docs/setup/create_raw_python_files.md) documents their generation.

## AI assistance

AI tools have supported literature research, framework development, repository tooling, all six phase notebooks, repository cleanup and thesis writing. The [AI tool disclosure](AI_TOOL_DISCLOSURE.md) records tools, purposes, context, verification, and responsibility. Reviewed project memories under [.serena/memories/](.serena/memories/) provide reusable technical guidance; they contain no private analysis data or local client settings. The [prompt records](docs/prompts/) preserve available literature-research prompts; their historical scope does not override the current project plan.

## License

No project license file is currently included.
