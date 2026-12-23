# Phase 2 preparation contracts

The project plan defines policy; data description defines canonical schemas. Phase 1 is a historical provisional suitability assessment and must not be changed to reproduce Phase 2 eligibility.

## Population and interpretation
- Otherwise eligible OR orders with rejection A or B enter one common count/total/average population. Use stored TOTALNETAMOUNT once per order; exclude fully rejected C orders. B amount semantics remain unknown: never infer a rejected proportion or claim delivered/non-rejected/realised amounts. Preserve linked B contributions and the separately reported Phase 6 sensitivity excluding B from the whole common population.
- Missing/unknown rejection or processing eligibility remains unresolved and withholds complete affected monthly counts, totals and averages. An eligible missing amount remains counted but invalidates complete money. Propagate required missing contributions into aggregates and recompute averages from complete totals/counts.
- Coverage is declared independently of orders. Use recorded in-window customer-currency pairs over the justified full interval, including before first/after last purchase, without inventing currency pairs or customer tenure. Covered eligible-zero months have count/total zero and undefined average. Keep EUR/GBP money separate.

## Canonical artifacts and evidence
- Load interim/001_order_header_data.parquet and processed/001_customer_monthly_profiles.parquet with processed/phase2_quality/current/{order_eligibility,monthly_quality}.parquet. The linked quality tables carry restrictions absent from the eight-column profile schema.
- Load and validate interim/phase1_evidence/current; never resample or rewrite assignments. Bind it to the approved Phase 1 evidence record and integrity-verified manifest, validate inputs/membership, and retain every customer's currencies in one role. Fixed preparation may cover assigned customers, but exploration/tuning and case selection use development only until method freeze.
- Arrow Parquet may reload string fields as pandas object. Validate original IDs first, then explicitly normalise evidence text fields to string before joins; do not weaken key/schema checks or try to reconstruct lost leading zeros.

## Export and notebook conventions
- Phase 2 implements CSV-first conversion with explicit Arrow schemas, Parquet reload verification and preserved Decimal/null/string values. Do not overwrite canonical prepared outputs with the general interim/processed converter's type inference.
- Public notebooks import config.example. Private copies deliberately change config import/path check AND SOURCE_NOTEBOOK to identify the saved private source for fingerprinting. Fingerprint scope is ordered authored Markdown/code cells, excluding saved outputs/counters. Exact publication-edition compatibility is separate from actual fingerprint calculation; see `mem:publication_integrity_contracts`.
- Stage canonical data, quality and report artifacts before publication; rollback ordinary replacement failures. No filesystem-wide atomicity or multi-writer protection is claimed.
- Manual snapshot targets: phase2-outputs and phase2-quality, with explicit --overwrite for replacement; --prd is user-managed only. These snapshot current folders, not the canonical order/profile files. Rebase archived report assets and reconcile manifests; canonical links/fingerprints remain references to original paths.
- Selected order review exports may retain the full represented extract for selected development customers. Apply declared observation bounds when reconciling monthly profiles; distinguish full-extract issue summaries from in-window counts.

Do not execute analytical notebook cells during agent verification. Use extracted definition-only helpers and invented fixtures, and preserve the production-path boundary in AGENTS.md. Find current completion/run references in BACKLOG.md and HANDOVER.md; avoid duplicating them here.
