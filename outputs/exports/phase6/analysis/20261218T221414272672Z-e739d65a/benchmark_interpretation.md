# Phase 6: Interpretation of the saved controlled benchmark

Source: `outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/`. Interpretation of the run executed and reviewed by the researcher; no analytical rerun.

## Scope and verification

27 predefined configurations × 200 realisations = 5,400 histories of 24 months each. 4,600 reference events, 3,743 detected events; 140,400 core-measure window comparisons. No logged processing errors. All ten saved CSV/Parquet/schema triplets and both publication manifests are valid. All ten code cells of the saved notebook were executed without a saved exception.

The follow-up verification confirms measure consistency, matching balances, denominators and recall Monte Carlo standard errors. For all 16,200 history/tolerance combinations, maximum matching cardinality with minimum total interval distance was independently recalculated from the saved reference and event rows. This checks the evaluation; it does not generate new empirical evidence. Details: `verification.json`.

## Results at the primary tolerance of ±2 months

| Scenario | Group | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S01 | no_change | 0 | 108 | 0 | 0.000 | NA | 0.000 |
| S02 | no_change | 0 | 129 | 0 | 0.000 | NA | 0.000 |
| S03 | no_change | 0 | 6 | 0 | 0.000 | NA | 0.000 |
| S04 | no_change | 0 | 85 | 0 | 0.000 | NA | 0.000 |
| S05 | weak | 53 | 61 | 147 | 0.465 | 0.265 | 0.338 |
| S06 | abrupt | 132 | 51 | 68 | 0.721 | 0.660 | 0.689 |
| S07 | weak | 43 | 68 | 157 | 0.387 | 0.215 | 0.277 |
| S08 | abrupt | 70 | 61 | 130 | 0.534 | 0.350 | 0.423 |
| S09 | abrupt | 151 | 20 | 49 | 0.883 | 0.755 | 0.814 |
| S10 | weak | 59 | 68 | 141 | 0.465 | 0.295 | 0.361 |
| S11 | abrupt | 122 | 61 | 78 | 0.667 | 0.610 | 0.637 |
| S12 | weak | 39 | 60 | 161 | 0.394 | 0.195 | 0.261 |
| S13 | abrupt | 47 | 69 | 153 | 0.405 | 0.235 | 0.297 |
| S14 | abrupt | 146 | 54 | 54 | 0.730 | 0.730 | 0.730 |
| S15 | abrupt | 45 | 68 | 155 | 0.398 | 0.225 | 0.288 |
| S16 | abrupt | 145 | 59 | 55 | 0.711 | 0.725 | 0.718 |
| S17 | abrupt | 134 | 84 | 66 | 0.615 | 0.670 | 0.641 |
| S18 | sparse | 6 | 12 | 194 | 0.333 | 0.030 | 0.055 |
| S19 | outlier_stress | 0 | 138 | 0 | 0.000 | NA | 0.000 |
| S20 | temporary | 96 | 58 | 304 | 0.623 | 0.240 | 0.347 |
| S21 | gradual | 167 | 35 | 33 | 0.827 | 0.835 | 0.831 |
| S22 | nearby | 226 | 37 | 174 | 0.859 | 0.565 | 0.682 |
| S23 | edge | 0 | 105 | 200 | 0.000 | 0.000 | 0.000 |
| S24 | edge | 0 | 144 | 200 | 0.000 | 0.000 | 0.000 |
| S25 | missingness | 125 | 60 | 75 | 0.676 | 0.625 | 0.649 |
| S26 | missingness | 0 | 5 | 200 | 0.000 | 0.000 | 0.000 |
| S27 | seasonal_stress | 0 | 231 | 0 | 0.000 | NA | 0.000 |

Each table row is based on 200 realisations. Scenario-specific recall Monte Carlo standard errors and additional denominators remain in the original `summary`. They describe simulation uncertainty under the respective generator, not uncertainty about customers in a population.

The results depend strongly on the scenario. For the abrupt configurations, recall ranges from 0.225 to 0.755; weak changes achieve 0.195 to 0.295. Sparse activity achieves only 0.030. This run therefore does not establish generally reliable detection.

S21 (gradual) achieves recall of 0.835 and precision of 0.827. Its reference is a transition interval spanning six months; the tolerance applies in addition to the interval. This is a different temporal reference problem from a single abruptly specified change month and does not establish general superiority for gradual changes. S20, with two boundaries of a short temporary change, achieves recall of 0.240; S22, with two nearby changes, achieves 0.565. Overlapping windows, short states and consolidation limit separate detection.

S23/S24 achieve no match at ±2 months. The specified changes lie outside the range of fully observable adjacent 6+6-month windows. They are explicitly designated edge cases; the zero values must not be interpreted as general failure for fully observable changes. S25, with missing monetary values, achieves recall of 0.625; S26, with unknown coverage, achieves 0.000. Missing evidence and absence of detection remain distinct.

## Controls, stress cases and assessability

The ordinary stationary controls S01–S04 together generate 328 alarms in 1,600 observed history-years, or 0.205 alarms per history-year. Per configuration: S01 0.2700; S02 0.3225; S03 0.0150; S04 0.2125. Multiple alarms per history are possible; these are not proportions of affected customers.

The low alarm level of the sparse null control S03 alone does not establish good specificity: its assessability is limited. The additionally saved normalisation by assessable boundary months is an exposure normalisation; these overlapping windows are not independent trials.

Single-order stress S19 generates 138 alarms in 400 history-years (0.345/year), seasonal stress S27 generates 231 (0.5775/year). These separately planned stress cases must not be pooled with ordinary null controls. Their reference describes no lasting structural change; an alarm may nevertheless concern a real temporary profile deviation. False-alarm statements are relative to the respective predefined scenario objective.

## Tolerance sensitivity

| Tolerance | TP | FP | FN |
| --- | ---: | ---: | ---: |
| ±1 month | 1409 | 2334 | 3191 |
| ±2 months | 1806 | 1937 | 2794 |
| ±3 months | 2180 | 1563 | 2420 |

These totals serve only to account for the specified scenario mix, not as a universal performance measure. The 3,743 detected and 4,600 reference events remain unchanged across all tolerances. The sensitivity analysis changes only the matching for evaluation. For the 1,806 primary matches, the mean absolute distance to the reference interval is 0.772 months and the mean signed distance is −0.012 months. Both values are conditional on matched events; missed references do not enter as zero deviation.

## Scope and remaining Phase 6 work

The benchmark evaluates frozen detection and consolidation on controlled profiles. On its own, it tests neither the substantive validity of all five taxonomy types nor automatic type assignment or the quality of generated descriptions. The three measures remain mathematically dependent. The controlled EUR scenarios do not replace empirical evaluation of GBP or production data. No threshold is optimised retrospectively and no arbitrary passing threshold is introduced.

| Backlog / Framework | Verified status | Remaining |
| --- | --- | --- |
| P6.01–P6.04 / 6.3.1 | Protocol, frozen chain, sampling, matching and review rules available | Retain decisions and evidence roles |
| P6.05–P6.09 / 6.3.2 | Final controlled run and scenario-specific evaluation available | Incorporate findings into the final assessment of the research questions |
| P6.10–P6.14 / 6.3.3–6.3.4 | Twelve blind histories reviewed by a human and sealed; one reference event, C2 draft available | Output primitive measurements in reference mode, have C2 reviewed by a human and sealed |
| P6.15–P6.16 / 6.3.4 | Scoring logic implemented | Disclose and compare automatic assignments only after C2 approval |
| P6.17–P6.19 / 6.3.5 | Claim/item rules implemented | Define additional required content before viewing texts; review actual texts |
| P6.20–P6.23 / 6.3.6 | Tolerance sensitivity evaluated | Check complete workflow, uncertainty chains and B-exclusion sensitivity |
| P6.24–P6.27 / 6.3.7–6.5 | Controlled findings available | Answer MAIN/SQ1–SQ4, review final report and completion criteria, obtain final human confirmation |

The existing BACKLOG status “not yet implemented” does not reflect the current state of work. This mapping documents the verified substantive status without ticking completion checkboxes before the remaining reviews. Phase 6 remains incomplete. A single determinate reference case with an empty positive type set cannot establish performance for positive type assignments; this reference limitation must also be retained at completion.
