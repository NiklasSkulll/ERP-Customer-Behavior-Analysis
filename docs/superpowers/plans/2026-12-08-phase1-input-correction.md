# Phase 1 input correction

The saved assessment remains blocked on numeric item identifiers. The documented converter also infers binary floating amounts, while the notebook requires preserved source monetary precision. Exact duplicate master rows then need explicit handling. Follow the existing Phase 1 design and preserve user data, original extracts, saved run directories and staged state. Do not execute the analysis notebook against repository data.

1. Add failing converter tests for raw string schemas, leading zeros, literal codes, exact amount text, missing values and direct acceptance by notebook preparation. Use the utility in isolated trees containing only invented records.
2. Make `--folder raw` preserve every field as text in Parquet, including dates and amount representations. Later stages retain existing inference behaviour. Preserve skip/update, source preservation, temporary writes and error cleanup.
3. Add failing notebook contracts for explicitly collapsed exact duplicate reference rows, preserved source tables and rejected conflicting assignments. Count exact duplicate item rows separately from repeated headers. Implement the policy in memory, report its effects, and retain every source extract unchanged.
4. Report missing configuration separately from input errors, avoiding misleading split errors when preparation has not succeeded. Keep all existing evidence/coverage/monetary safeguards. No domain facts are inferred or silently confirmed.
5. Verify the combined converter/notebook contract, embedded checks, isolated workflows, full setup test suite and notebook schema/syntax. Preserve saved outputs as historical run evidence and flag their stale status after source changes. Review changes, then update handover/backlog/memory and give the user `--folder raw --update` plus the remaining metadata prerequisites.

The user must supply the intended 24-month interval, extraction/coverage facts, prior exposure and ERP policy confirmation. Questions were sent while independent implementation proceeds. Answers may populate only the facts actually supplied.

## Execution record

- Completed: raw text conversion and integrated source acceptance; explicit full-source duplicate handling; observed-inventory aggregation/plots; evidence diagnostics; matching DD.MM.YYYY source parsing. No repository data conversion or analysis notebook execution.
- User confirmed structural-only prior exposure and provisional ERP rules. Extraction date/filters/coverage are not encoded in the source files and remain unknown. The window is a declared exploratory choice, not a coverage claim.
- Review fix: duplicate equality must include accepted extra source columns, not only projected required columns. Regression failed first, then passed after full-row comparison was retained before projection.
- Reviewed metadata restrictions may support a completed Phase 1 suitability assessment without inventing extraction facts; they still restrict complete comparisons and primary Phase 2 preparation. A focused isolated regression verified this distinction.
- Final verification: 30 embedded checks, 13 isolated workflows, all 51 setup tests, notebook schema/syntax and whitespace checks passed. Saved notebook outputs were cleared; existing reports and inputs were preserved.
- User handoff: regenerate old raw Parquet with `--folder raw --update`, then restart the kernel and run all cells. No additional confirmation is required for the implemented code.
