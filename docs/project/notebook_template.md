<div align="center">

# Notebook template

A shared structure for the six [FUUCCE phase](docs/framework/fuucce_framework.md) notebooks, supporting consistent documentation, reproducible execution and traceable analytical decisions.

</div>

## Table of Contents

- [Overview](#overview)
- [Notebook structure](#notebook-structure)
- [Shared implementation conventions](#shared-implementation-conventions)
  - [Inputs, configuration and evidence boundaries](#inputs-configuration-and-evidence-boundaries)
  - [Readable notebook output and figures](#readable-notebook-output-and-figures)
  - [Artifacts, reusable data and snapshots](#artifacts-reusable-data-and-snapshots)
  - [Validation, interpretation and researcher review](#validation-interpretation-and-researcher-review)
- [Completion and manual execution checklist](#completion-and-manual-execution-checklist)
- [Configuration import](#configuration-import)

---

## Overview

This document defines the common structure for the project's Jupyter notebooks, with one notebook dedicated to each [FUUCCE phase](docs/framework/fuucce_framework.md). Each notebook records its purpose, inputs, configuration, analytical steps, validation results and findings, followed by exports and the handoff to subsequent work.

The template provides a consistent organisational structure without prescribing identical analyses. Phase-specific tasks, required outputs and completion criteria remain defined by the [FUUCCE framework](docs/framework/fuucce_framework.md). The conventions below capture reusable implementation lessons from the completed [Phase 1 notebook](src/notebooks/001_F_phase_notebook.ipynb). They do not prescribe Phase 1's eligibility rules, comparison windows, figure count or findings for later phases. Methodological explanations and interpretations belong in Markdown cells, while executable analysis and checks belong in code cells.

---

## Notebook structure

Use the following headings as the starting point for each phase notebook. Replace the placeholders with the phase number and name, and expand the sections with appropriate Markdown and code cells. The bullet points describe the expected content and should be replaced with concrete explanations, procedures and findings.

Keep the main section order consistent and add subsections where needed. If an item does not apply, briefly explain why. Present validation checks and relevant findings alongside the analytical steps where useful. The dedicated sections consolidate their outcomes.

**Notebook structure:**
```markdown
# Phase <No.> - <Phase Name>

## 1 Purpose and context

- Purpose of the phase.
- Relevant research questions.
- Expected results.
- Reference to the framework and applicable backlog tasks.
- State that the source notebook applies the thesis procedure to example data in the documented ERP schema; findings refer to the dataset loaded for that run.

## 2 Inputs and prerequisites

- Required data.
- Results from previous phases.
- Data version, observation period and preparation status.
- Required Parquet inputs, expected schemas/keys and external preparation commands.
- Role as evidence for development or evaluation, including the existing reservation.
- Known prerequisites, supplied confirmations and unresolved restrictions.

## 3 Configuration

- Data profile.
- Paths.
- Relevant parameters.
- If applicable, random seed.
- Explicit analytical policies, evidence settings and researcher review summaries.
- A separate researcher confirmation flag, initially False for a new assessment.

## 4 Execution

- Phase-specific analysis steps with brief methodological justifications.
- Register full output tables and figures independently of their inline display.
- Distinguish blocked or unavailable results from valid zero/no-change outcomes.

## 5 Validation of results

- Data and plausibility checks.
- Computational and methodological consistency.
- Failed or unperformed checks, consequences and next actions.
- Invented-fixture checks separate from reconciliation of the current data.

## 6 Findings and decisions

- Key results.
- Interpretation.
- Decisions made.
- Limitations and consequential open issues with specific next actions.
- Generate numerical summaries from the current tables; explain decisions in Markdown.

## 7 Exports and report

- Complete tables, figures, supporting artifacts and their intended reuse.
- Link to the exported report, without rendering the full report again.
- Run record, integrity inventory and a concise export confirmation.
- Repository-relative filesystem paths and explicit snapshot instructions.

## 8 Completion and handoff

- A visible checklist derived from this phase's framework criteria.
- Overall completion status supported by execution evidence and researcher review.
- Open issues.
- Specific inputs required for the next phase.
```

## Shared implementation conventions

### Inputs, configuration and evidence boundaries

- Keep the eight-section order. Write explanatory Markdown around executable steps; keep reusable helpers separate from cells that load data, analyse it or publish files. Helper definitions must not read datasets or create directories.
- Use example data in public source notebooks and state that scope in Section 1. Keep preparation details in the [data description](docs/project/data_description.md). A user-managed private copy deliberately selects the separate configuration and kernel; avoid automatic profile switching.
- Load reusable inputs from Parquet. Section 2 must identify required files, row meanings, keys, relevant types and preceding phase outputs. Explain any external conversion command before the first load. The [CSV converter](setup/csv_to_parquet.py) requires a stage; use `--update` when refreshing existing Parquet. Conversion success does not replace schema and value checks.
- Preserve identifiers/codes as strings, leading zeros, date meaning and monetary precision. Parse documented source formats explicitly; a cast cannot restore precision already lost during conversion. Keep nullable counts and measurements explicitly typed even in empty/all-null exports.
- Put consequential parameters, policies and evidence declarations in Section 3. Distinguish confirmed facts, assumptions and unresolved questions. Use declared observation bounds and coverage; do not infer them from purchase extrema or replace unavailable quantities with zero.
- Later phases load and validate the existing evidence reservation before behavioural exploration or tuning. Do not create a fresh partition or search for a favourable seed. Keep all currencies of a customer together, respect prior exposure and record justified boundary changes explicitly. Development and tuning use development evidence; reserved evidence is used for final evaluation only after the method is fixed. A general export switch must not disable required evidence protection.

### Readable notebook output and figures

Keep the notebook useful for reading and review while exporting complete supporting evidence:

| Keep visible in the notebook | Keep complete in exports |
| --- | --- |
| Key counts, concise summaries and clearly labelled table previews | Full detail tables, field inventories and source/version references |
| Purposeful phase-specific figures | Saved figures with explanatory titles/captions |
| Findings, decisions, restrictions and consequential warnings | Supporting evidence tables and detailed validation results |
| Validation summary, completion checklist and review status | Full phase report, run record and integrity manifest |

- Use bounded previews for long detail tables; eight rows is the project's current default. Label the number shown and the full row count. Never truncate the in-memory table used for calculations or exports to obtain a short display. Previews do not replace inspection of full evidence where interpretation requires it.
- Show the full report only as an exported Markdown file linked from Sections 7 and 8. Avoid repeating its contents, long technical inventories or the same review narrative several times inline. Keep blockers and the full completion checklist visible regardless of preview limits.
- Choose figures to answer the phase's questions rather than copying Phase 1's four figures. Label the population/evidence role, period, units, currency and relevant denominators. Distinguish recorded inventory, analytical eligibility and complete/assessable measures.
- Set time-series axes to the declared observation bounds, including single-point and empty-complete-series panels. Use visible point markers for isolated observations. Explain absent complete series and distinguish no eligible records from no recorded records; gaps or missing values must not silently look like zero activity or no change.
- Display each figure once and close explicitly displayed figures to prevent automatic duplicate rendering. Retain the figure object until its export is complete. Restrict monetary float conversion to visualisation, preserving exact values for calculations and verification.
- Use ordinary hyphens in prose separators, titles and output messages. En-dashes may be used for numeric ranges; do not use em-dashes.

### Artifacts, reusable data and snapshots

Use the following structure for each phase's analysis exports, with the phase number substituted deliberately:

```plaintext
CONFIG.output_dir / phase<N>/
├── current/
│   ├── tables/
│   ├── figures/
│   ├── artifacts/
│   ├── phase<N>_report.md
│   └── run_record.json
└── archive/
```

- `tables/` contains full analysis/result tables with CSV, Parquet and schema sidecars where applicable. These are not automatically the canonical inputs to the next phase. Section 7 must identify which outputs are descriptive evidence and which are approved for downstream reuse.
- Reusable interim/processed datasets belong under `CONFIG.data_dir` in the stage specified by the [data description](docs/project/data_description.md). Preserve original inputs and avoid writing definitive datasets belonging to a later phase. State the expected path/schema in the handoff.
- `figures/` contains the phase's saved graphics. `artifacts/` contains supporting files and an integrity manifest with relative file names, byte counts and hashes. Include payload tables, schema sidecars, figures, report and run record; exclude the manifest's own files to avoid self-referential hashes.
- Generate the report and displayed numerical findings from the same current tables. The report links evidence, decisions, validation, restrictions and completion. The run record identifies the run/time, input hashes, relevant specification/code versions, software, parameters, evidence reference and review/completion states. State what any source fingerprint covers.
- Keep absolute paths internal for file access. Displayed and serialized paths in messages, errors, reports and run records are relative to the repository root, without a workstation prefix. All local Markdown link and image destinations also use repository-root-based paths, for example `outputs/exports/phase<N>/current/phase<N>_report.md`, including links inside notebooks and exported reports. Avoid `../`, `tables/` or `figures/` as document-relative destinations. Encode link paths when needed; the documentation converter resolves the repository convention for generated HTML.
- Stage and verify the whole new `current/` before replacing the old directory, with rollback if publication fails. Replacing the complete directory removes obsolete files and avoids mixing runs. A successfully generated report for a blocked assessment may be published only with its incomplete status and blockers explicit; failed writes must retain the preceding current.
- Routine runs replace `current/`; timestamps belong in the run record rather than a new directory per run. `archive/` is one deliberately preserved snapshot, never an automatic fallback. Existing archives require explicit overwrite, and snapshots must be hash-verified. A report copied to archive must reference its archived tables/figures through root-based links, with its manifest hashes updated. Analysis payloads and evidence assignments remain unchanged; report/manifest bytes may differ from current. Local overwrite does not prune Git/LFS history.
- Persistent evidence assignments are reused and validated, rather than overwritten on each run. Keep their required files and reuse rules explicit. Do not recreate a reservation merely because the analysis outputs are being refreshed.
- The current [snapshot helper](setup/archive_snapshot.py) supports `phase1-outputs`, `phase1-evidence`, `phase2-outputs` and `phase2-quality`. Phase 2 quality snapshots preserve its linked `processed/phase2_quality/current/` tables; the canonical interim orders and processed monthly profiles are not included. Output snapshots rebase the relevant phase report links and reconcile manifest checksums; canonical dataset links remain unchanged. If later phases need manual snapshot targets, extend its explicit target mapping and invented-fixture tests before documenting new commands. Do not assume a generic phase target already exists.

### Validation, interpretation and researcher review

- Separate deterministic software checks using invented fixtures from checks against the current data. Cover meaningful edge cases: empty/all-null inputs, unknown coverage, no eligible records, sparse histories, isolated valid points and export failures. Validate exported schemas, leading zeros, dates, precision, nulls and CSV/Parquet equality after reloading.
- Enforce applicable keys, join cardinalities, population boundaries and reconciliation of counts/totals. Keep currencies separate for money and recompute aggregate averages from totals/counts. Record unperformed checks and withheld results explicitly, without presenting them as passing validations.
- Use concise validation summaries inline and complete details in exports. A passing software test does not establish empirical suitability, methodological validity or phase completion. Automated execution uses invented fixtures; repository analysis runs remain user-managed.
- Section 6 must contain substantive findings and justified decisions before sign-off. For each consequential decision, record evidence, rationale, adopted/provisional/unresolved status, expected effects and the next action. Dynamic numerical summaries avoid stale copied counts, but do not replace researcher interpretation.
- For a new phase assessment, prepare phase-specific review summaries and set `RESEARCHER_REVIEW_CONFIRMED = False`. Set it True only after review. Do not reset an existing confirmation merely for a rerun; material changes to inputs, methods or conclusions require renewed review and a recorded reason.
- Build the completion checklist from that phase's framework criteria, linking each row to evidence and any restriction. Completion requires supported criteria and researcher confirmation. A flag cannot override failed prerequisites. Distinguish an acceptable documented limitation from a blocker to the current phase and from a prerequisite for the next phase.
- Tests must configure review states themselves rather than assert that the source notebook remains unreviewed. Check both the unreviewed and confirmed outcomes using invented inputs; never change the researcher's actual source setting to satisfy a test.

## Completion and manual execution checklist

Before handing a new or revised phase notebook to the researcher:

- Confirm the authoritative source notebook, eight sections and required phase outputs. Edit only `src/notebooks/`; user-generated Python mirrors remain read-only. Reuse verified helper behaviour without copying phase-specific decisions indiscriminately.
- Validate notebook schema and code syntax without running analysis inputs. Run relevant invented-fixture checks and verify edge-case figures, round trips, replacement/rollback and evidence reuse where changed. Report what these checks establish and what still needs manual execution.
- Check paths, dash style, captions, missing-versus-zero semantics and report links. If source changes invalidate saved outputs, clear them and state that existing exports still describe the preceding run. Never label stale outputs as results of the new source.

The researcher then follows this sequence:

1. Reload the source from disk, reconciling any unsaved editor changes rather than overwriting newer edits. Prepare the required Parquet inputs with the documented commands.
2. Restart the kernel and Run All from the first cell to avoid stale state. Verify execution order and inspect Sections 5 and 6, full evidence where needed, and the handoff/checklist in Section 8.
3. For an unreviewed assessment, correct the summaries if needed, set `RESEARCHER_REVIEW_CONFIRMED = True`, then restart and Run All again. Merely editing the variable does not update the report or checklist.
4. Check every completion criterion and the overall status, inspect warnings/open issues, and confirm complete exports. Only then deliberately refresh any supported archive snapshots.
5. Update the backlog from the verified run. Keep unresolved next-phase prerequisites explicit and distinguish optional refinements from mandatory completion tasks.

A documentation-only change to this shared template does not by itself require rerunning a completed phase. Existing run records continue to identify the specification version actually used.

## Configuration import

Place the following code in the configuration section before loading data or writing outputs. It locates the project's source directory and makes the configuration package importable when the kernel's working directory is the repository root or one of its subdirectories.

Use the example configuration in public source notebooks. In a user-managed private production copy, change the configuration import to `from config.production import CONFIG` and the config check to `folder / "src" / "config" / "production.py"`. Use `CONFIG.data_dir` and `CONFIG.output_dir` consistently for subsequent file operations.

**Import of the configuration:**
```python
# CONFIG roots derive from the repository location, not the kernel's working directory.
from pathlib import Path
import sys

# Find src starting from the working directory and its ancestor directories.
cwd = Path.cwd()

# In a user-managed private copy, select "production.py" instead of "example.py".
for folder in (cwd, *cwd.parents):
    if (folder / "src" / "config" / "example.py").is_file():
        src_path = folder / "src"
        break
else:
    raise FileNotFoundError("src/config/example.py was not found from the working directory or its parents.")

if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Load configuration. In a user-managed private copy, select config.production instead of config.example.
from config.example import CONFIG

# Use this root for portable display/record paths; retain CONFIG paths for file access.
repository_root = CONFIG.data_dir.parent.parent
```
