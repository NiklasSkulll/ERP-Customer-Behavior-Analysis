<!-- MANUAL -->
<div align="center">

# AGENTS.md

This file provides guidance to AI coding agents when working with code in this repository.

**Instructions for AI agents working on this project:** Keep it brief and follow conventions. Follow the [Session Lifecycle](#session-lifecycle-always-read-this-first) section below.

</div>

## Session Lifecycle (ALWAYS read this first)

### Session Definition

**What is a session:** A session is a user-defined period of work that may span multiple prompts, tasks, implementations, reviews and corrections. A session ends ONLY when the user explicitly requests to end the session or create a handover. Completing a task, responding to a prompt, running tests, creating a commit or compacting the context does NOT constitute the end of a session. Never infer or automatically initiate a session handoff.

### Session Initialization

**Before each new session:** _First_, read this `AGENTS.md`. _Afterward_, read the latest entry in [HANDOVER.md](HANDOVER.md) in its entirety. _After that_, consult the relevant phase-based task checklists in [BACKLOG.md](BACKLOG.md) and relevant [MCP Serena memories](.serena/memories). Perform this initialization once per session, not once per prompt or task. Revisit these sources only when relevant or when their contents have changed.

Read only the introductory instructions and the latest handover entry, not the entire [HANDOVER.md](HANDOVER.md) file. Consult older entries or [HANDOVER_ARCHIVE.md](HANDOVER_ARCHIVE.md) only when specific historical information is required. Use targeted file reads or searches.

### Session Execution

**During the session:**
- Focus on the current task and its verification.
- Do not create individual handover entries after prompts, tasks, reviews or corrections.
- Do not perform routine backlog or Serena memory maintenance after individual tasks unless explicitly requested by the user.
- Retain relevant changes, decisions and their rationale, verification results, pitfalls and unresolved issues in the available session context for the final consolidated handover.
- All development and data protection rules remain applicable throughout the session.

> **Important notes for development:**
>- For notebook-related changes, _edit only_ the source notebooks in [src/notebooks/](src/notebooks/). Python files in [src/raw-notebooks/](src/raw-notebooks/) are _read-only mirrors_ of notebook code. Use them for navigation and inspection only. Never edit, overwrite, regenerate, delete or synchronize these mirror files. Their generation is handled separately by the user. If a mirror differs from its source notebook, treat the notebook as authoritative and report the mismatch.
>- Never inspect, load, search, execute against or modify production data located [src/.notebooks/](src/.notebooks/), [data/data-prd/](data/data-prd/) and [outputs/.exports/](outputs/.exports/). Do not copy production information into chat responses, code examples, documentation, handovers or Serena memories. If a task requires production access, stop and request a synthetic reproduction or data-free specification.

### Session Closure

**At the end of the session (ONLY when explicitly requested by the user):** The user should commit all relevant session changes before requesting a handover. Use an incremental, Git-based approach to minimize context and token consumption:
- **Identify the session scope:** Use the `Handover HEAD` recorded in the latest entry of [HANDOVER.md](HANDOVER.md) as the baseline and the current Git HEAD as the endpoint.
- **Review changes efficiently:** Inspect commit summaries, diff statistics and changed-file lists between the baseline and current HEAD first. Inspect individual diffs and source files only when necessary. Avoid full repository scans, full diffs and redundant context retrieval.
- **Check the working tree:** Identify relevant uncommitted changes and distinguish them from committed work and unrelated user changes.
- **Use session context selectively:** Supplement Git information with relevant decisions, rationale, verification results, findings and unresolved issues from the available session context. Do not reconstruct the entire conversation.
- **Handle invalid baselines:** If the previous `Handover HEAD` is missing, unavailable or not an ancestor of the current HEAD, report the issue and use a narrowly scoped, verified fallback. Never silently review the entire Git history.
- All inspection must respect the development and data protection rules above
- _First_, add exactly one consolidated entry at the top of [HANDOVER.md](HANDOVER.md), using the [Handover Entry Template](#handover-entry-template).
    - Cover the entire session, not just the latest task.
    - Summarize the final state rather than intermediate changes.
    - Preserve important decisions, their rationale and unresolved issues.
    - Record the current full commit hash as `Handover HEAD` for the next session.
    - Do not treat Git changes alone as evidence of successful verification or task completion.
    - Report missing context or unverifiable information instead of inventing details.
    - Apply the [Archiving Policy](HANDOVER.md#archiving-policy) if its entry threshold is reached.
- _Afterward_, update [BACKLOG.md](BACKLOG.md) to reflect the verified current task status.
- _Finally_, update relevant [MCP Serena memories](.serena/memories) only when durable, reusable project knowledge has changed. Avoid duplicating session history. Run onboarding only for initial setup or when a deliberate refresh is needed.
- After completing the handoff, consider the session closed. Do not start a new session automatically. Do not commit or push unless explicitly requested by the user.

<!-- END MANUAL -->

---

<!-- AUTO-MANAGED: project-description -->
## Overview

- This repository supports a bachelor's thesis on detecting, typing and explainably describing changes in B2B wholesale customers' purchasing behaviour using ERP order data. All six FUUCCE phases are implemented, manually executed and researcher-confirmed for example data; Phase 6 retains explicitly limited/inconclusive positive taxonomy and assignment evidence.
- The [project plan](docs/project/bachelor_thesis_project_plan.md) is the source of truth for objectives, scope, core measures and evaluation commitments. The [FUUCCE framework](docs/framework/fuucce_framework.md) operationalises it; the completed [data description](docs/project/data_description.md) defines the raw, interim and processed schemas, mappings and calculation rules.
- FUUCCE has six phases: Familiarise and assess → Use data and prepare profiles → Uncover and characterise changes → Construct the taxonomy → Classify and explain → Evaluate and discuss.
- The plan covers 24 months of sales-order header information. The core measures are `ORDERCOUNT`, `TOTALORDERNETVALUE` and `AVGORDERNETVALUE`; industry provides context. Product, assortment, quantity, price-condition and discount analyses are outside scope, as are profitability analysis, churn prediction and causal explanations.
- The analytical basis is an enriched table with one row per order and monthly profiles keyed by `CUSTOMER_ID`, `PERIODSTART` and `TRANSACTIONCURRENCY`. Keep EUR and GBP monetary histories separate. The three measures are mathematically dependent; they do not provide independent confirmation of a change.
- Time-window comparison of monthly profiles is the implemented main detection approach; the accepted detector uses adjacent six-month windows. Significance requires deviation from usual variability, justified magnitude and sufficient evidence, and does not by itself imply statistical significance.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: build-commands -->
## Build & Development Commands

Run commands from the repository root. Python is selected by [.python-version](.python-version) (3.12); [pyproject.toml](pyproject.toml) requires Python >=3.12 and uv >=0.13.1. Use the existing `.venv/bin/python` for checks to avoid incidental dependency installation.

| Command | Purpose |
| ------- | ------- |
| `bash setup/initial_setup.sh` | Contributor bootstrap: prepares tools, Git hooks, Git LFS and the environment; changes local configuration and may install/download dependencies. |
| `bash setup/initial_setup.sh --check` | Inspect setup status; exit code `1` means setup is incomplete. |
| `uv sync --locked` | Synchronize the environment with the committed lockfile. |
| `PYTHONPATH="$PWD/src" uv run --locked jupyter lab` | Launch Jupyter with `src/config` importable as `config`; use the project interpreter. |
| `.venv/bin/python -B setup/csv_to_parquet.py --help` | Inspect CSV converter usage without processing data. |
| `.venv/bin/python -B setup/notebook_to_raw_python.py --help` | Inspect exporter usage; mirror generation remains exclusively user-managed. |
| `.venv/bin/python -B setup/create_documentation_site.py --help` | Inspect documentation generator usage without building. |
| `.venv/bin/python -B setup/verify_release_archive.py --help` | Inspect ZIP/TAR verification usage without reading an archive or Git blobs. |
| `.venv/bin/python -B setup/create_example_dataset.py --help` | Inspect dataset randomization usage without reading inputs or writing copies. |
| `.venv/bin/python -B -m unittest discover -s setup/tests -v` | Run utility and dependency checks using invented fixtures, temporary trees and in-memory notebooks. |
| `bash -n setup/initial_setup.sh` | Check Bash syntax without running setup. |
| `uv --no-cache lock --check --offline` | Check lockfile consistency without resolving dependencies online. |
| `git diff --check` | Check changes for whitespace errors. |

The user-facing documentation build command is `uv run --locked python setup/create_documentation_site.py`. It replaces `docs/docsite/`; `--github-ref v1.0.0` pins external file, folder and image links for this release (default: `main`). **Agents must build in an isolated copy of allowed public Markdown sources or synthetic fixtures:** the current generator traverses the repository before filtering exclusions, so running it in the real checkout would traverse protected directories. [The release guide](docs/setup/release_and_doi.md) documents archive verification against a local Git ref; it reads committed blobs and streams ZIP/TAR members without extraction, network access or changes to scientific evidence.

[.github/workflows/ci.yml](.github/workflows/ci.yml) runs Python/notebook-cell and Bash syntax checks plus the tests in [setup/tests/](setup/tests/) on pull requests targeting `main`, pushes to `main` and manual dispatch. Notebook syntax checks transform IPython syntax before parsing, without executing cells. The tests cover dataset randomization, CSV conversion, snapshots, Phase 1–6 contracts, publication editorial identities, isolated docsite generation, dependency imports and in-memory notebook exports. No lint or type-check suite is configured. These software checks do not establish empirical phase completion or methodological validity. Do not execute analysis notebooks, convert repository datasets or run bootstrap as routine verification.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: architecture -->
## Architecture

- [docs/project/](docs/project/) contains the authoritative plan, data schema and shared eight-section [notebook template](docs/project/notebook_template.md); [docs/framework/](docs/framework/) contains the methodological workflow. Maintain one source notebook per phase. [README.md](README.md) is the project entry point.
- [docs/literature/](docs/literature/) contains research notes and bibliography; [docs/prompts/](docs/prompts/) records historical AI prompts. Preserve original prompt text when updating navigation or annotations.
- [setup/](setup/) contains the Bash bootstrap and standalone Python utilities for CSV conversion, dataset randomization, notebook export and documentation generation, with automated checks in `setup/tests/`. There is no installed application package or deployment service.
- [src/config/](src/config/) contains the frozen `AnalysisConfig` type and explicit example/production profiles. Paths derive from the repository location; imports perform no data reads or directory creation.
- [Phase 1](src/notebooks/001_F_phase_notebook.ipynb), [Phase 2](src/notebooks/002_U_phase_notebook.ipynb), [Phase 3](src/notebooks/003_U_phase_notebook.ipynb), [Phase 4](src/notebooks/004_C_phase_notebook.ipynb) and [Phase 5](src/notebooks/005_C_phase_notebook.ipynb) are implemented, manually executed and accepted for the analysis of example data. Phase 1 retains its provisional suitability policy; Phase 2 exports canonical orders/profiles and linked quality under the adopted A/B recorded-value policy. Phase 3 exports change candidates, linked feature evidence and a reviewed taxonomy-development collection. Current/archive run records identify the reviewed versions; BACKLOG records completion and retained limits. Phase 4 exports the researcher-confirmed five-type codebook, fourteen-case development review and versioned Phase 5 handoff. Phase 5 exports full-register assignments, explicit condition traces, structured/rendered evidence-based descriptions, researcher reviews and the frozen Phase 6 handoff. Current/archive results and reusable snapshots are verified. [Phase 6](src/notebooks/006_E_phase_notebook.ipynb) is also completed and researcher-confirmed: controlled detection, staged reserved-history/reference/text reviews, workflow/sensitivities and MAIN/SQ1–SQ4 answers are exported with a verified final handoff. A single negative reference does not establish positive-type accuracy, and factual correctness does not establish complete/useful descriptions. No mandatory analytical phase remains; BACKLOG records the final evidence limits. The user removed the legacy notebook and mirror; do not restore them. [src/raw-notebooks/](src/raw-notebooks/) remains reserved for user-generated, read-only mirrors.
- Example inputs and intermediate datasets belong under `data/data-example/` (`raw/`, `interim/`, `processed/`); example artifacts belong under `outputs/exports/`. Production roots remain subject to the restrictions above.
- [docs/docsite/](docs/docsite/) is generated output. Its generator and shared CSS live in [setup/create_documentation_site.py](setup/create_documentation_site.py); archived output reports for Phases 1–5 are excluded from generation. Local thesis sources in `docs/.bachelor-thesis/` and literature originals in `docs/literature/.literature-source-files/` are ignored and excluded from conversion.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: conventions -->
## Code Conventions

- Refer to the repository datasets as example data. Keep their preparation description in [data_description.md](docs/project/data_description.md); identify invented automated-test fixtures separately.
- Use the preferred English and German terms in [GLOSSARY.md](GLOSSARY.md). Preserve original ERP field names, source categorical values, publication titles and historical quotations.
- Follow existing utility structure: `argparse`, `pathlib`, paths rooted at `__file__`, `main() -> int`, and `raise SystemExit(main())`. Load third-party dependencies after argument parsing so `--help` remains data-free.
- Preserve temporary-file/build-directory writes and replacement behaviour; do not replace them with partial in-place output writes.
- Public notebooks explicitly import `from config.example import CONFIG`. Only user-managed private copies select production. Use `CONFIG.data_dir` and `CONFIG.output_dir`; avoid machine detection, environment-based profile switching and hard-coded absolute paths.
- Prepared CSV tables use UTF-8, semicolon separators, `YYYY-MM-DD` dates, decimal-point monetary values without thousands separators and empty fields for missing values. Preserve source precision and load identifiers/codes as strings, including leading zeros. Preserve actual raw extract formats.
- Preserve original ERP field names; descriptions use `_TEXT`. Derived names follow the data description: `CUSTOMER_ID`, `PERIODSTART`, `ORDERCOUNT`, `TOTALORDERNETVALUE`, `AVGORDERNETVALUE` and `TRANSACTIONCURRENCY`.
- Load tabular inputs from Parquet; export new or updated datasets to CSV, convert to Parquet, retain both and verify schema/missing-value preservation. Preserve original extracts.
- Keep Markdown source authoritative, preserve established title wrappers and tables of contents, and check link case and anchors. Update generator styling rather than editing generated HTML/CSS manually.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: patterns -->
## Detected Patterns

- Explicit configuration keeps the same analysis code usable on development and production PCs. Switching profiles is a deliberate import change in a private notebook copy, not an automatic fallback.
- Verify repeated-header consistency and lookup-key uniqueness before constructing the order table. Enrich with left joins, never match missing keys, and retain otherwise usable orders with missing customer/industry/text assignments.
- Keep technical representation, analytical eligibility and measure assessability distinct. Apply the researcher-adopted Phase 2 policy: otherwise eligible `OR` orders with rejection `A` or `B` enter all three measures using recorded header amounts; fully rejected `C` orders are excluded. B amount semantics remain unknown and must accompany later evidence. Unknown rejection/processing eligibility withholds complete affected monthly measures; it is not zero activity. Incomplete processing or unusual amounts alone do not justify exclusion.
- Use one eligible order population for all three measures. An eligible order with a missing amount remains counted but leaves its total and average unavailable; propagate missing required totals into broader monetary aggregates. Recompute aggregate averages from totals and counts. Covered zero-order periods have zero count/total and undefined average; unknown coverage is not zero activity.
- Assess suitability per comparison. Do not require orders every month/year, recent or later purchases, a known industry or an aggregate industry change. Keep no detection distinct from insufficient evidence.
- Candidate detection, taxonomy development, automatic assignment and explanation are separate steps. Preserve supporting observations and represent combined changes, ambiguity and insufficient evidence explicitly.
- The Phase 4 codebook is released for Phase 5: ACT_UP/ACT_DOWN and VAL_UP/VAL_DOWN with ACT_ZERO as the zero-order ACT_DOWN subtype. Preserve actual metric windows, four criteria outcomes and explicit evidence limits. Average value remains descriptive. Case/final reviews bind the collection, codebook, library and evidence; changed definitions or evidence invalidate affected confirmations. No new numerical calibration is deferred. Selected development probes are not independent evaluation labels.
- Phase 5 evaluates all five logical types, including direct ACT_DOWN even when ACT_ZERO matches; retain implied labels separately and suppress only the display parent. Its definition-only functions accept independently supplied reference-event evidence without rerunning detection. Descriptions use actual metric windows and linked three-measure evidence, explicitly report a nonqualifying/indeterminate other dimension and retain anchor-descriptive averages. Event/final review bindings cover operational source, evidence, accepted notes/authorship and summaries; only four review-input assignments are excluded from the operational source hash. Do not edit frozen authored sources, bound documents or tests as routine status maintenance.
- Development is iterative; reserve final-evaluation evidence before behavioural exploration or tuning, initially by customer with all currencies together. Fix preparation rules, measures, thresholds, taxonomy criteria and description rules before final evaluation, and report sensitivity analyses separately. Evaluate detection, taxonomy applicability, automatic assignment and descriptions separately using controlled cases and held-out histories.
- Phase 6 separates actual source identity from a strictly pinned historical evidence identity. The active publication-edition authority is the exact [editorial map](docs/project/2026-12-23-publication-editorial-map.json) together with [publication_integrity.py](src/config/publication_integrity.py); retain earlier repair records, original reviews, benchmark and staged runs. Only listed exact file/source/value mappings permit historical identity reuse; unapproved changes reject reuse. Authorized explanatory text changes can alter physical bytes while numerical results and scientific judgments remain unchanged; actual hashes are never normalized globally. Final release, seven distinct supported/reviewed criteria, run metadata, report and handoff must agree. A newly executed final stage needs confirmation of its new binding. Historical path references resolve through the direct run relocation record. See [the edition note](docs/project/publication_editorial_integrity.md) and Serena memories `publication_integrity_contracts` and `phase6_evaluation_contracts`.
- The documentation preprocessor handles centred Markdown wrappers and list separators. Link rewriting maps converted Markdown to HTML, preserves queries/fragments, and sends other local targets to the `--github-ref` GitHub ref (default `main`); folder links ending in `/` use the folder view. Release builds use `v1.0.0` consistently for files, folders and raw images.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: git-insights -->
## Git Insights

- Existing commits use Conventional Commit titles, for example `fix(docsite): ...` and `chore(docs): ...`. Keep changes focused and use the [pull request template](.github/pull_request_template.md) to explain motivation, results and validation.
- CSV and Parquet files use Git LFS through [.gitattributes](.gitattributes). Do not replace LFS pointers or download datasets merely to inspect repository structure.
- [.githooks/pre-commit](.githooks/pre-commit) rejects tracked/staged paths under the three production roots. It checks paths, not notebook contents; saved outputs can still expose production information in public files.
- The bootstrap activates repository-local hooks and existing LFS hooks. Do not reconfigure the user's Git setup as an incidental check.
- Inspect working-tree and staged changes before editing; preserve unrelated work and staged state. Keep `pyproject.toml` and `uv.lock` together when intentionally changing dependencies. Do not commit or push unless requested.
- Keep reviewed, reusable guidance in `.serena/memories/` suitable for version control. Review new and changed memories for private data, credentials, workstation paths and session history before staging. Serena caches, logs and `project.local.yml` remain ignored; Git ignore rules are not content checks.

<!-- END AUTO-MANAGED -->

---

<!-- AUTO-MANAGED: best-practices -->
## Best Practices

- Use focused source inspection and Serena navigation; confirm the active project before memory or symbol writes. Never use broad searches, indexing or traversal that enters protected production paths.
- Use example data for manual notebook work. Automated verification must require no data or use explicitly invented fixtures; never execute against protected production paths.
- For utility changes, use isolated temporary fixtures. For documentation changes, check links, anchors and generated output as relevant. Report checks actually run and their limitations.
- CSV conversion requires `--folder {raw,interim,processed}` and scans only immediate CSV files in the selected folder under the example root (`--prd` selects the production root for user-run conversion). Existing Parquet files are skipped unless `--update` is supplied; agents must verify conversion only in isolated synthetic fixtures.
- Raw CSV conversion preserves fields as strings, including original date and amount text; notebooks parse them explicitly with verified source formats. The general interim/processed converter retains type inference. Phase 2 instead converts exported CSV with explicit schemas and verifies Parquet reloads inside the notebook; do not overwrite its verified outputs with inferred conversion. Refresh old inferred raw Parquet with the user-run `--folder raw --update` command, never by silently casting lost precision in analysis.
- [setup/create_example_dataset.py](setup/create_example_dataset.py) prepares the four documented example tables. Reference filtering retains customers and lookups referenced by upstream records while preserving all orders. `--customer-master-parts N` explicitly selects numbered customer inputs. The example-data preparation workflow is documented in [data_description.md](docs/project/data_description.md).
- Known docsite limits: the converter assumes repository-root-relative links and its generated heading IDs differ from some GitHub-style anchors. Do not silently assume these cases work.
- Describe recorded net order values accurately; do not equate them with realised revenue. Descriptions explain observed changes and assignment evidence, not customer motives. Without a user study, factual correctness and traceability do not demonstrate user comprehensibility or usefulness.
- Keep durable technical guidance in Serena memories, session history in HANDOVER.md and task status in BACKLOG.md, subject to explicit user overrides. Do not copy historical claims into current guidance without verifying them against the plan and source files.

<!-- END AUTO-MANAGED -->

<!-- MANUAL -->
## Handover Entry Template

Copy and paste this template below for the next entry in [HANDOVER.md](HANDOVER.md).

**Handover writing rules:**
- Be concise, information-dense and non-redundant.
- Document the final outcome of the entire session.
- Prioritize decisions and their rationale over implementation details that are evident from code.
- Do not repeat information already documented in [BACKLOG.md](BACKLOG.md) or [MCP Serena memories](.serena/memories) unless essential for the next session.
- Reference files and backlog IDs instead of copying their contents.
- Omit irrelevant or empty sections.
- Record only verification results actually observed.

```markdown
## YYYY-MM-DD - <AI model name>: <Short Overview-Title>

### Session Summary
- 2–4 bullets summarizing the goal, outcome, and overall state of the session.

### Changes & Findings
- Implemented ...
- Refactored ...
- Commit `abc1234`: ...
- Investigated X and determined that ...
- Discovered that Y depends on ...

### End-Session Status
- Branch: `<branch-name>`
- Previous Handover HEAD: `<full-commit-hash>`
- Handover HEAD: `<full-commit-hash>`
- Push Status: ...
- Working Tree Status: ...
- Verification Status: ...
- Other relevant conditions: ...

### Next Step
- Specific, with reference to the backlog or code location.

### Important Decisions with Justification
- What was decided + WHY.
- The "why" is the most important part. The "what" can be read by the successor in the code.

### Gotchas and Pitfalls
- What had to be worked around?
- What else might come as a surprise?

### Modified and new Memories
- Serena / Auto-Memory, with a brief explanation of why it was saved.

### Open or Unresolved
- What's in the backlog, what remains a question mark, what was deliberately postponed.
```
<!-- END MANUAL -->
