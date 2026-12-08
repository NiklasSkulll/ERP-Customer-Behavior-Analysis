# Additional Phase 1 assessment figures

**Goal:** Add the two user-approved descriptive figures to the existing notebook and exports.

**Design:** Customer activity uses distinct eligible orders per development customer with recorded in-window orders, combining currencies for counts only. Include excluded/unresolved-only customers with zero eligible orders; do not treat these as verified inactivity. A binned distribution and descending cumulative order-share panel show sparsity and concentration. Monthly eligibility uses observed eligible, excluded and unresolved counts, with an additional detail panel for the smaller excluded/unresolved groups. No monetary values are combined and no detection thresholds are introduced.

**Files:** Edit only the source notebook for analysis code. Reuse its FIGURES registry so PNGs, report links and file-manifest records follow existing publication. Add no dependencies or dataset transformations. Preserve current/archive artifacts until the user's manual run.

**Output names:** `development_customer_activity.png`, `monthly_development_eligibility.png` under `outputs/exports/phase1/current/figures/`.

**Execution:** Continue in the existing feature workspace containing the uncommitted authoritative notebook. Prior design was approved in chat; implement without another approval step. No commits or pushes.

- [x] Implement helpers and integrate figures/captions in section 4.4. Label observation window, population and coverage limitations; use descriptive bins rather than eligibility cutoffs.
- [x] Verify with invented sparse/concentrated/multi-currency and all-zero fixtures, inspect rendered figures, and run the existing synthetic notebook/export checks. No new permanent tests for this reversible presentation change.
- [x] Validate notebook schema/syntax, clear saved outputs and update HANDOVER, BACKLOG and relevant Serena conventions.

Verification: invented-fixture bin/count/concentration/reconciliation and zero/empty checks passed; both synthetic PNGs inspected; seven existing snapshot tests passed with repeated synthetic notebook execution; notebook schema/syntax and whitespace checks passed. Existing repository current/archive outputs remain untouched until the user reruns.
