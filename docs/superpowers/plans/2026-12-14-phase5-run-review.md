# Phase 5 saved-run review — 2026-12-14

## Scope and conclusion

Reviewed user-executed run `20261213T230335Z-57c7a339` of [the Phase 5 source notebook](src/notebooks/005_C_phase_notebook.ipynb), its [report](outputs/exports/phase5/current/phase5_report.md), figure and all classification/description evidence tables. The authored source fingerprint matches the recorded run. No analytical notebook, generator or archive operation was executed during this review.

No material codebook mismatch, numerical/textual inconsistency or unsupported customer interpretation was identified in the reviewed development results. No code, taxonomy, threshold, template or method-version change is warranted by these results. Existing run artifacts remain unchanged. This is AI-assisted development verification, not an independent reference-label evaluation, researcher confirmation or user study.

## Observed results

| Item | Result |
| --- | --- |
| Input events / customers | 30 / 27 |
| Type outcomes | 150: 46 met, 96 not met, 8 indeterminate, 0 not applicable |
| Complete / partial assessability | 26 / 4 |
| Assigned / conflicting events | 30 / 0 |
| ACT_ZERO | 2; ACT_DOWN directly met and implication retained in both |
| Displayed dimension assignments | 44; redundant parents suppressed |
| Descriptions / evidence rows / components | 30 / 90 / 230 |
| Rule conditions | 2,430: 2,382 evaluated, 48 explicitly not evaluated |
| Earlier automatic Phase 4 probes | 60 reconciled, no differences |
| Invented contract tests in the saved run | 41 passed |
| Phase status | Pending researcher review; completion and Phase 6 release False |

All events receive a label because the input register already consists of detected candidates and the taxonomy inherits their qualifying criteria. This is expected processing coverage. It establishes neither sensitivity to all behavioural changes nor classification accuracy. No not-applicable, unassigned or conflict case occurred here; their software handling is covered by invented tests, without empirical evidence for those branches in this run.

## Checks beyond the notebook success indicators

A separate read-only audit used CSV evidence and Decimal arithmetic rather than calling Phase 5's classifier or description generator. All checks passed:

- Verified 271 input hashes, 79 reusable-artifact hashes and 85 published artifact hashes/sizes, the authored source fingerprint, sequential execution counts and absence of saved execution errors.
- Checked development membership against the original Phase 1 reservation before examining selected context; did not load reserved behavioural histories.
- Reconstructed all 150 expected criteria outcomes from the released codebook and retained event membership/comparison evidence. Recalculated support for 87 comparisons and qualifying numerical gates for the 83 with adequate evidence.
- Verified all 2,382 evaluated trace results against their recorded operands/operators. The remaining 48 conditions are explicitly not evaluated in the eight indeterminate monetary outcomes.
- Compared all 90 description-evidence rows with their source feature rows and retained comparison aggregates; checked 60 anchor-average values using total/count, preserving undefined zero-order averages.
- Checked every qualifying dimension statement: 44 actual window pairs, 132 displayed rates/amounts/changes, 44 percentages, 44 order-count mentions and 22 monetary currency labels. Checked all 30 component joins and text hashes. Read all 30 full texts for claims beyond the linked measurements and rules.
- For the 12 customers already present in the Phase 3 selected-development monthly context, checked 33 comparisons against 66 saved six-month windows, including order totals, recorded monetary totals, active reference months and exact variability numerators. This selected-context check is not an all-customer rederivation from raw orders.
- Inspected the exported figure: it reports criteria outcomes and assignment coverage, with an explicit distinction from accuracy.

The independently written arithmetic checks remain development consistency checks against the same source evidence. They are not independently annotated scientific reference labels. Saved round-trip/test success was inspected; the analytical run was not repeated by the agent.

## Scientific assessment and retained limits

The descriptions state recorded ordering rates, recorded net order values, actual windows and criteria outcomes. They do not infer motives, competitor migration, realised revenue, profitability, causal mechanisms, churn or future behaviour. No new customer-level interpretation requiring an external scientific source was introduced. The methodological literature motivates the architecture; it does not validate an interpretation of an individual customer.

Four events have too few reference orders for monetary classification (4 or 5 versus the required 6); their eight monetary outcomes remain indeterminate, and their texts explain that limitation. Activity criteria remain separately assessable. A nonqualifying dimension is not described as stable. Neither support nor lack of support in a disjoint follow-up window establishes uninterrupted persistence or its absence.

Five combined events use different count/value windows and say so explicitly; their measures must not be combined into one arithmetic identity. The two ACT_ZERO cases describe zero eligible orders in the full comparison window, without claiming verified churn or a precise cessation date. The B-affected event retains unknown recorded-amount semantics. The earlier ambiguous case retains that status despite numerical matches.

The count/total/average dependence, overlapping comparisons, repeated customers, randomized monetary example values and missing empirical GBP support continue to limit generalisation. Apparent one-cent differences when subtracting displayed monetary endpoints can arise from independently rounding exact endpoints and exact differences; rounded display values do not enter decisions. Minor language issues (for example, plural conditions and repeated ambiguity/follow-up wording) are cosmetic and do not justify invalidating the current run. Understandability and practical usefulness have not been tested.

## Event-by-event review notes

The displayed label set is shown below. The full linked evidence and descriptions remain authoritative. Every row is an AI-assisted review finding awaiting researcher assessment.

| Event | Display labels | Assessability | Additional point for researcher review |
| --- | --- | --- | --- |
| `evt-0fe24b73c99f39393c97bb5b` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-1507f6ede82d018e845db591` | ACT_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-1711052391e1561206e268e5` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-2c3bfcdee401ee25e6c29ab9` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-303159adc3a7ee86c31c6f3e` | ACT_UP | partial | Monetary types indeterminate: reference orders below 6; activity assignment remains assessable. |
| `evt-3679afdcff050b96e378ab01` | ACT_DOWN, VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-3e30d5048f8f1ecf38ce6304` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-4594ff84106669beff2af8ee` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-474ef2d463ce8b0de5c9b3e0` | ACT_ZERO, VAL_DOWN | complete | ACT_DOWN directly met and implied; parent omitted from display; comparison average undefined. |
| `evt-4959399e37af82663c980a3a` | ACT_DOWN, VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-541d8baad905f0cbce56063d` | ACT_UP | partial | Monetary types indeterminate: reference orders below 6; activity assignment remains assessable. |
| `evt-6042e72a491028228c430b40` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-6060ff6137d72e382f566160` | ACT_ZERO | complete | ACT_DOWN directly met and implied; parent omitted from display; comparison average undefined. |
| `evt-80b756fe71f6e92686b2f8b8` | ACT_DOWN, VAL_DOWN | complete | Earlier ambiguous review retained; numerical matching does not resolve it. |
| `evt-8140783bba450a8ff72be266` | ACT_DOWN | partial | Monetary types indeterminate: reference orders below 6; activity assignment remains assessable. |
| `evt-81e3dbfac9edba2b2a747cb5` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-8eb2bcefcd05d784de0a8cf2` | ACT_DOWN, VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-98acfb04ad5433c86efc6945` | VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-9fc56865ded13232640a9f1a` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-a00de4e7b3b4d7a88d041cdc` | ACT_UP, VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-a3fee248846caa857d84ce73` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-b3ebd651eb70d12fa8528ae5` | ACT_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-bd8df3ecfb40c707dcdce952` | ACT_DOWN, VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-d60ec4ea37358eb665565174` | VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-d9ddc3e8d69a7d3eb61586dc` | ACT_DOWN, VAL_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-e09378b3e7f118fd91fe43dc` | ACT_UP, VAL_UP | complete | B recorded-amount semantics explicitly unresolved. |
| `evt-e0b11e26c5b681097589d178` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-eb2e75fae1b8669398ae8b11` | ACT_UP | partial | Monetary types indeterminate: reference orders below 6; activity assignment remains assessable. |
| `evt-ed31fb9d8cd886aec66a5f45` | ACT_DOWN | complete | No additional case-specific restriction beyond the linked evidence and run limits. |
| `evt-ffd554535c1f03669a2ecb74` | VAL_UP | complete | No additional case-specific restriction beyond the linked evidence and run limits. |

## Concrete next step

[Review proposals](docs/superpowers/plans/2026-12-14-phase5-review-proposals.json) contain all 30 current event bindings, substantive proposed notes and six proposed scientific summaries. All event statuses remain `pending`, reviewers remain unset, confirmation is False and the final binding is absent. The file is a proposal, not an input consumed by the notebook or a modification of current evidence.

The researcher should examine these findings and confirm or amend their substance. Only following explicit confirmation should the accepted reviews/summaries be entered into the notebook with truthful reviewer attribution. The notebook then needs the documented review-binding sequence: Run All with confirmation False to calculate the binding for the accepted notes/summaries, then enter that exact binding and confirmation and Run All again. Verify completion/release, typed round trips and unchanged method inputs. Merely running the first analysis did not provide the explicit scientific confirmation required by the original task.

No Phase 6 histories should be processed before that release. No session handover, backlog/memory maintenance, staging, commit or push was performed.

## Researcher confirmation addendum — 2026-12-14

The researcher explicitly confirmed the above review and requested incorporation into the notebook. The historical proposal and original published run remain unchanged. All 30 proposed event notes are now entered as confirmed reviews with attribution to the user and explicit AI-assisted preparation, together with the six accepted assessments. The readiness summary records the confirmation and the required final execution accurately. A metadata-only calculation reproduced the old final assessment binding before calculating the new binding for the accepted notes/summaries; no analytical notebook code was executed.

The operational method hash remains `2e39debd546d5759b192d5c99e4bc9ef5b9fdab840963564a7debbb622bfa5ef`. The final assessment binding configured for the next run is `56d68c65a145a91f7d5611eb7fa198cd33ac23738a6fc1072a12cccb1dc77a6b`. No rule, template, numerical parameter, input or implementation version changed. Authored Markdown is retained to preserve the reviewed operational fingerprint; its initial pending-status paragraph documents the initial implementation state, while Sections 6–8 compute the authoritative run status. The configuration comments and notebook confirmation metadata identify the present confirmed-review state. All old saved code outputs/counters were cleared to avoid pairing the new confirmation with provisional execution results.

The [confirmation receipt](docs/superpowers/plans/2026-12-14-phase5-confirmation.json) records the accepted run/method and the remaining publication step. Backlog P5.01–P5.16 are supported by the reviewed implementation and results. P5.17/P5.18 await the final user-executed run and verification of its exports. No further scientific information or approval is required for that run. It must still pass the original provenance, technical, event-review and assessment-binding gates; confirmation cannot override a failure. The original task explicitly reserves analytical execution to the researcher.

Final configuration verification after incorporation: all 41 Phase 5 invented-fixture contracts passed; notebook schema and all code-cell syntax passed; the four review inputs are the only semantic source changes, the operational fingerprint is unchanged, and the final assessment binding was independently reproduced. All 271 recorded upstream/test input hashes and 79 existing reusable-artifact hashes remain unchanged. No old saved code output or execution counter remains in the edited notebook.

## Final published-run verification — 2026-12-14

The researcher executed and saved final run `20261213T232713Z-34aa53f6`. All thirteen code cells have sequential execution counts and no saved errors. All 30 event reviews, six scientific assessments and seven completion criteria are confirmed/supported. Technical verification, round-trip verification, `phase_complete` and `released_for_phase6` are True; `method_status` is `frozen`. Independent evaluation remains unperformed. The method hash and accepted assessment binding match the confirmation above.

Read-only reinspection verified the current authored fingerprint, 271 input hashes, 79 reusable-artifact references, all 85 published manifest entries and exact agreement of the two frozen handoffs. All 27 CSV/Parquet pairs preserve values and missingness; Decimal comparisons use exact numerical equality, allowing trailing scale padding introduced by a shared Parquet Decimal type. All prior arithmetic, trace and text checks passed again on this final run, including the selected monthly-context checks. The saved run passed 41 invented contracts and all 60 development-probe reconciliations. No analytical notebook was executed by the agent and no run artifact was patched.

P5.17/P5.18 are now supported by the verified final execution and exports. All mandatory Phase 5 work is complete for the documented example/development scope. Phase 6 must preserve the frozen primary method and independently establish its reference labels and description requirements. Optional P5.O1 refinements are not completion prerequisites. Both manual archives remain absent at this inspection; the snapshot helper now supports `phase5-outputs` and `phase5-classification`. Archive creation remains the researcher's action, not an automatic operation by the agent.

Snapshot extension verification: new Phase 5 cases first failed because the CLI targets were absent, then all eleven snapshot tests passed after registration. Invented fixtures cover both configured profiles, unchanged source payloads, archive report links, reconciled CSV/Parquet manifests, rejected corrupted inputs, explicit replacement and rollback. The broader permitted suite passed 189 tests with zero failures/errors; six documentation-generator tests and one notebook-export test were excluded under the session restrictions. CLI help, notebook/helper/test syntax, notebook schema and `git diff --check` also passed. No repository archive was created.
