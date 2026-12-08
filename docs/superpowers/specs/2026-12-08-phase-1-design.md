# Phase 1 notebook design

Implement the current FUUCCE Phase 1 in `src/notebooks/001_F_phase_notebook.ipynb`, following the eight-section notebook template and P1.01–P1.18. The plan, framework and data description define the requirements. The user deleted the legacy notebook and mirror; preserve those deletions and never regenerate mirrors.

## Approach

A self-contained notebook is appropriate because Phase 1 is exploratory research and the repository requires one source notebook per phase. Extracting a new analysis package would spread the deliverable across unnecessary files. Reusing the deleted implementation would reintroduce the superseded schema. Use the existing pandas, PyArrow and Matplotlib dependencies and explicit example configuration.

## Behaviour and boundaries

- Load the four documented Parquet sources; inspect schema, missing representations, IDs, item duplicates, header consistency, keys, joins, dates, codes and amounts. Preserve identifiers and decimal precision; fail rather than reconstruct identifiers already converted to numbers.
- Raw CSV conversion is a prerequisite performed externally using `setup/csv_to_parquet.py --folder raw`, following the framework. The notebook reads raw inputs only from Parquet; it has no raw CSV conversion path. Validate identifier and monetary representation after conversion; inferred types can lose source information.
- Separate reliable order representation, provisional eligibility and measure assessability. Never conceal conflicting headers or ambiguous lookup assignments. Missing industry/text does not exclude orders.
- Persist deterministic customer-level evidence assignments before behavioural exploration; all currencies stay together. Record prior exposure explicitly. Keep held-out histories out of behavioural tables and graphics.
- Require declared 24-month bounds and verified provisional ERP policy before behavioural exploration. Coverage is supplied from extraction evidence and never inferred from purchases. Unknown/incomplete months and unresolved records cannot become complete zeros.
- Build provisional development-only monthly customer/currency views, overall/industry summaries, comparison-support assessments and selected ordinary/difficult histories. Retain recorded, eligible, excluded and unresolved counts. Propagate missing amounts; recompute averages from totals/counts.
- Produce all six required assessment outputs, actionable preparation recommendations, run/input references, figures and a report. Export CSV then schema-controlled Parquet and verify the round trip. These are Phase 1 assessment artifacts, not definitive Phase 2 datasets.
- Default missing domain inputs produce a useful structural report and explicit blockers. Completion requires actual execution and researcher interpretation; do not invent findings or mark empirical backlog tasks complete from implementation alone.

## Verification

Embed invented-fixture checks for conflicting headers, missing keys, leading zeros, currencies, amount precision/missingness, eligibility, partition stability, coverage/zeros and comparison support. Validate notebook JSON/schema and syntax. Exercise the workflow only in an isolated temporary repository containing wholly invented sources, including empty and blocked runs and verified exports. Run existing data-free utility tests. Leave the delivered notebook unexecuted for the user's manual run.

## Implementation choices

Work in the requested checkout on its existing Phase 1 branch, preserving staged state. No dependency changes, setup/bootstrap, production access, repository dataset execution, mirror writes, commits or pushes. Missing extraction facts and ERP approvals are user inputs at execution time, not facts an agent can infer from public schemas. Public example files are not treated as proven synthetic.
