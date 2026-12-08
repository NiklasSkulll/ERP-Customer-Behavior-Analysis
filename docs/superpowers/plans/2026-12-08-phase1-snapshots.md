# Phase 1 current outputs and manual snapshots

> Implement inline using superpowers:executing-plans. User approved the design in chat and requested implementation; no further approval is needed.

**Goal:** Replace routine Phase 1 exports in `current/`, preserve evidence assignments and offer one manually replaceable archive snapshot.

**Architecture:** Notebook-only analysis helpers stage complete output directories before publication. A standalone standard-library setup utility copies explicitly selected current directories into sibling archives. Evidence current is immutable to routine runs; compatible legacy reservations are copied on first use, leaving original folders untouched.

**Spec:** Approved chat design: outputs contain tables, figures, artifacts, report and run record; evidence contains flat manifest/record files; mandatory predefined target, example default, optional `--prd`, explicit `--overwrite` for existing archives.

## Constraints and decisions
- Work in the existing feature workspace: the authoritative notebook and prepared run are uncommitted; a new checkout would omit them. Preserve unrelated work, old runs, data and read-only mirrors. Do not commit or push.
- Execute only invented temporary fixtures; never access production roots. `--prd` routing tests use temporary invented directories.
- Never silently replace evidence assignments, including when inputs/settings change. Reject conflicting legacy reservations before creating current.
- Stage, verify and replace whole directories, restoring the previous destination on publication failure. Reject symlinks and special files in snapshots.
- Archive replacement bounds working-tree size; it does not prune Git/LFS history.

## Tasks
- [x] 1. Add failing utility tests for target/profile routing, copying, explicit overwrite, stale-file removal, missing/empty sources, symlinks, verification failure and rollback. Implement `setup/archive_snapshot.py`.
- [x] 2. Add failing notebook tests for stable current outputs, artifacts manifest, clean replacement/failure preservation and persistent evidence including compatible legacy migration/conflicts. Modify only source notebook cells; clear stale saved outputs.
- [x] 3. Run focused and full utility checks, notebook syntax/schema checks, synthetic notebook workflows and whitespace validation. Review implementation, document commands and close out HANDOVER, BACKLOG and Serena guidance.

## Review focus
- Existing archives survive rejected or failed copies and source mutations.
- Old output files disappear when a new current is published; prior current survives export failures.
- Evidence cannot be rerolled by changing the seed or inputs or by ignoring a legacy reservation.
- All manifest paths remain relative after copying to archive; self-manifest files are explicitly excluded.
- No script action follows symlinks into another target/profile.

## Progress
- Tasks 1–2 complete: eight utility checks and seven notebook checks pass, including two synthetic full notebook runs. Tests were observed failing before implementation. Notebook outputs cleared; old runs and reservations preserved.
- Independent review found no actionable correctness/data-loss issues. All 66 suite tests passed with BLAS/OMP threads limited to one. The initial run hit environment memory-allocation errors importing plotly/JupyterLab; their isolated checks then passed. The passing full suite emitted a non-fatal Matplotlib font callback memory warning. Notebook schema/syntax, data-free CLI help and whitespace checks passed. README and session/task records updated; no repository datasets or old artifacts changed.
