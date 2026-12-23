---
name: docs-audit
description: Thorough audit of all documentation in this repo - checks every claim against the current code, finds stale, wrong, contradictory, duplicated and missing docs, asks about anything the code cannot settle, then fixes the docs in place after approval. Keeps the repo's existing doc structure. Resumable. Use when asked to check whether the docs are up to date.
---

# Docs audit

Thorough by design: it may take long and use many tokens. Correctness over speed.

Ground rules for the whole audit:
- **Keep the repo's own structure.** Fix docs where they are. Do not reorganise folders, rename files or introduce a new docs layout. If you think a structural change would help, list it as a suggestion in the report, nothing more.
- **Read-only until approval.** Steps 0-5 change nothing in the repo except the checklist. Edit docs only in step 6, after I approved the plan.
- **Never commit, push, or run anything that deploys, deletes, installs or writes outside the repo.** Ask before running tests or builds.
- **Thesis or paper text** (e.g. LaTeX, `.docx` exports) that describes the code: include its claims about the implementation in the audit, but never edit those files; report findings for them only.
- **Never guess intent.** If the code cannot decide whether the doc or the code is right, ask.

## 0. Resume or start

- If `.docs-audit/` contains a checklist, resume it from the first unchecked item.
- Otherwise create `.docs-audit/<YYYY-MM-DD>.md` and add the line `.docs-audit/` to `.git/info/exclude` (local only, nothing committed; do not touch `.gitignore`).
- Update the checklist after every step, so the audit survives context compaction or a new session.

## 1. Inventory

List every documentation artifact: `README*`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING*`, `CHANGELOG*`, `docs/**`, other `*.md` / `*.rst` / `*.txt` docs outside dependency and build folders (`node_modules`, `.venv`, `target`, `dist`, `build`, ...), docstrings or doc comments only where docs reference them, and thesis/paper text as described above. Record each in the checklist with its path and size.

## 2. Extract claims

For each artifact, extract atomic claims into the checklist:
- commands (install, run, test, build)
- file and folder paths
- symbols (functions, classes, modules, config keys, env vars)
- parameters, defaults, versions
- behaviour and architecture statements
- decisions and their rationale
- status claims ("implemented", "TODO", "deprecated", "planned")

Note where each claim lives (file and line).

## 3. Verify against the current code

If you can run subagents, split the claims by doc area (about 30 claims each) and verify in parallel; otherwise verify them one area at a time. Rules:
- **Symbols and structure:** search the code (`rg`, reading the files); confirm the symbol exists and does what the doc says.
- **Paths:** check they exist.
- **Commands:** verify only with harmless forms (`--help`, `--version`, dry run, listing tests without running them). Check that scripts named in the docs exist (`package.json`, `Makefile`, `pyproject.toml`, ...).
- **Behaviour:** read the implementing code; quote the lines that confirm or refute the claim.
- **Classify** every claim, with evidence: `correct` | `stale` | `wrong` | `unclear` | `contradictory` (name the other claim's location) | `duplicated` | `unverifiable`.

Then find **missing** documentation: modules, entry points, CLI commands, config options and env vars that no doc mentions but that a user or contributor would need.

Record all results in the checklist.

## 4. Ask

Collect everything the code cannot settle:
- intent ("the docs say X, the code does Y: which one is intended?");
- contradictions between docs;
- `unverifiable` claims;
- planned-but-unimplemented features (keep, mark as planned, or remove?).

Ask in batches of related questions, numbered, multiple choice where possible, with your recommended option first. Record the answers in the checklist.

## 5. Plan the fixes

Propose, per file:
- which claims you correct (wrong -> right, with evidence);
- what you add for missing documentation, and where in the existing structure;
- which duplicates you remove and which copy stays (prefer one place per fact, linked from the others);
- separately: optional structure suggestions you will NOT carry out.

Wait for my approval. I may approve only parts.

## 6. Fix

- Make minimal, targeted edits in the approved files; keep each file's tone, language and formatting.
- Do not rewrite sections that were correct.
- Do not touch thesis/paper files.

## 7. Validate

- Every relative link and referenced path resolves.
- Every symbol mentioned exists.
- Every remaining claim is either verified or confirmed by me.

Re-run the checks on the edited files.

## 8. Report

Present:
- counts per classification;
- the list of corrections (wrong -> right, with evidence);
- findings in files you did not edit (thesis text, deferred items);
- open items I deferred;
- `git diff --stat` and a short summary per file.

Do not commit; I review and commit myself. Finally delete `.docs-audit/` and remove its line from `.git/info/exclude`.
