# Type codebook

Version: `phase4-taxonomy-v0.1.0`. Hash: `2aa01a352014663131c20331870d8aa0512198979c5a82f16c48e3deb14be152`.

Status: released_for_phase5. Definitions are researcher-approved starting candidates until the current development review is complete.

Assignment uses verified event-member comparisons. Phase 3 evidence, strict AAD exceedance and inclusive magnitude gates are inherited unchanged. A missing relative value for a small/nonpositive reference is not zero; the adopted absolute-only branch remains authoritative.

Four outcomes: criteria_met; criteria_not_met (assessable definition not satisfied, not stability); indeterminate (required evidence unavailable); not_applicable (outside the defined scope or no automatic event for this probe).

Numeric matches do not override event-level quality or review concerns. No additional persistence, average-change or intensity threshold is introduced.

## ACT_UP - Increase in ordering activity

A qualifying increase in eligible orders per month in the documented customer-currency comparison.

**Boundary:** Does not establish shorter intervals, increased quantities, or permanent customer growth.

**Required evidence:** Verified Phase 3 membership and comparison gates; no additional follow-up requirement. Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates.

**Conditions (conjunction):** `{"comparison_status": "detected", "direction": "increase", "evidence_met": true, "magnitude_met": true, "metric": "ORDERCOUNT", "require_event_member": true, "variability_met": true}`.

**Units:** orders/month. **Currency applicability:** EUR;GBP. EUR example data only; GBP adequacy not established.

**Parent:** none. **Parameters:** cfg-d972b36f895c22072b3c9a0c.

**Rationale:** Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim. **Sources:** Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4. **Decisions:** D01;D02;D04;D05;D06.

**Limits:** Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits.

## ACT_DOWN - Decrease in ordering activity

A qualifying decrease in eligible orders per month, including a possible decline to zero.

**Boundary:** A reduced ordering rate is not verified churn or a prediction.

**Required evidence:** Verified Phase 3 membership and comparison gates; no additional follow-up requirement. Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates.

**Conditions (conjunction):** `{"comparison_status": "detected", "direction": "decrease", "evidence_met": true, "magnitude_met": true, "metric": "ORDERCOUNT", "require_event_member": true, "variability_met": true}`.

**Units:** orders/month. **Currency applicability:** EUR;GBP. EUR example data only; GBP adequacy not established.

**Parent:** none. **Parameters:** cfg-d972b36f895c22072b3c9a0c.

**Rationale:** Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim. **Sources:** Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4. **Decisions:** D01;D02;D04;D05;D06.

**Limits:** Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits.

## VAL_UP - Increase in recorded net order value level

A qualifying increase in recorded eligible net order value per month within one currency.

**Boundary:** Not realised revenue, profitability, price, quantity, or monetary trends outside the transformed examples.

**Required evidence:** Verified Phase 3 membership and comparison gates; no additional follow-up requirement. Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates.

**Conditions (conjunction):** `{"comparison_status": "detected", "direction": "increase", "evidence_met": true, "magnitude_met": true, "metric": "TOTALORDERNETVALUE", "require_event_member": true, "variability_met": true}`.

**Units:** transaction_currency/month. **Currency applicability:** EUR;GBP. EUR example data only; GBP adequacy not established.

**Parent:** none. **Parameters:** cfg-d972b36f895c22072b3c9a0c.

**Rationale:** Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim. **Sources:** Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4. **Decisions:** D01;D02;D04;D05;D06.

**Limits:** Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits.

## VAL_DOWN - Decrease in recorded net order value level

A qualifying decrease in recorded eligible net order value per month within one currency.

**Boundary:** Not realised revenue, profitability, customer motive, or a confirmed loss to competitors.

**Required evidence:** Verified Phase 3 membership and comparison gates; no additional follow-up requirement. Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates.

**Conditions (conjunction):** `{"comparison_status": "detected", "direction": "decrease", "evidence_met": true, "magnitude_met": true, "metric": "TOTALORDERNETVALUE", "require_event_member": true, "variability_met": true}`.

**Units:** transaction_currency/month. **Currency applicability:** EUR;GBP. EUR example data only; GBP adequacy not established.

**Parent:** none. **Parameters:** cfg-d972b36f895c22072b3c9a0c.

**Rationale:** Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim. **Sources:** Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4. **Decisions:** D01;D02;D04;D05;D06.

**Limits:** Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits.

## ACT_ZERO - Ordering activity absent in the comparison window

A qualifying ordering-activity decrease ending in exactly zero eligible orders throughout its complete comparison window.

**Boundary:** A subtype of ACT_DOWN; neither a precise cessation date, proven interruption with resumption, nor verified churn.

**Required evidence:** Verified Phase 3 membership and comparison gates; no additional follow-up requirement. Strongest qualifying comparison linked to this event, retaining its actual 6+6 complete-month dates.

**Conditions (conjunction):** `{"comparison_orders_eq": 0, "comparison_status": "detected", "direction": "decrease", "evidence_met": true, "magnitude_met": true, "metric": "ORDERCOUNT", "require_event_member": true, "variability_met": true}`.

**Units:** orders/month. **Currency applicability:** EUR;GBP. EUR example data only; GBP adequacy not established.

**Parent:** ACT_DOWN. **Parameters:** cfg-d972b36f895c22072b3c9a0c.

**Rationale:** Ordering rate and recorded monetary level answer different descriptive questions; no independent confirmation claim. **Sources:** Nickerson2013TaxonomyDevelopment;Kundisch2022TaxonomyDesigners;project_plan;FUUCCE4. **Decisions:** D01;D02;D03.

**Limits:** Randomized example amounts; B semantics unknown; dependent measures; monthly resolution; detector reachability limits.

## Relationships and examples

Opposite directions in the same dimension are exclusive for a defined comparison. Cross-dimension labels are compatible at event scope, including conceptually possible opposite directions that are not established in the current register.

ACT_ZERO entails ACT_DOWN; display the specific subtype once. VAL_DOWN does not follow automatically from ACT_ZERO because it retains its own qualification requirement.

See the accompanying relationships, parameters and type_examples tables for explicit pairs, boundary operators and case-linked provisional examples/counterexamples with review status. These records are development evidence, not independent evaluation labels.

Literature: Nickerson et al. (2013), https://doi.org/10.1057/ejis.2012.26; Kundisch et al. (2022), https://doi.org/10.1007/s12599-021-00723-x. Type meanings and rules are project-specific decisions, not externally validated ERP categories.
