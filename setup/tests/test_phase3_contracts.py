"""Phase 3 contracts: definition-only helpers and entirely invented fixtures.

No analytical notebook cell, repository dataset, exporter or docsite build runs.
"""

import ast
from decimal import Decimal as D
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import pandas as pd


NOTEBOOK = Path(__file__).resolve().parents[2] / "src/notebooks/003_U_phase_notebook.ipynb"
# Definition-only helpers use the same explicit config import root as notebooks.
sys.path.insert(0, str(NOTEBOOK.parents[1]))


def load_helpers():
    text = NOTEBOOK.read_text(encoding="utf-8")
    notebook = json.loads(text) if text else {"cells": []}
    namespace = {}
    for cell in notebook["cells"]:
        if "phase3-library" not in cell.get("metadata", {}).get("tags", []):
            continue
        tree = ast.parse("".join(cell["source"]))
        # Refuse accidental execution orchestration in a library cell.
        for node in tree.body:
            if not isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)):
                raise AssertionError("Library cells must contain imports and definitions only")
        exec(compile(tree, str(NOTEBOOK), "exec"), namespace)
    return namespace


def invented_profiles(counts=None, currency="EUR", customer="0001"):
    counts = [2] * 12 + [8] * 12 if counts is None else counts
    rows = []
    for month, count in zip(pd.date_range("2024-01-01", periods=len(counts), freq="MS"), counts):
        total = D(count) * D("10.25")
        rows.append(dict(CUSTOMER_ID=customer, PERIODSTART=month, TRANSACTIONCURRENCY=currency,
                         INDUSTRY=None, INDUSTRY_TEXT=None, ORDERCOUNT=count,
                         TOTALORDERNETVALUE=total,
                         AVGORDERNETVALUE=total / count if count else None))
    return pd.DataFrame(rows)


def invented_quality(profiles):
    quality = profiles[["CUSTOMER_ID", "PERIODSTART", "TRANSACTIONCURRENCY"]].copy()
    quality["COVERAGE"] = "covered"
    quality["COUNT_ASSESSABLE"] = True
    quality["MONEY_ASSESSABLE"] = True
    quality["B_ORDERCOUNT"] = 0
    quality["B_RECORDED_TOTAL"] = D("0")
    quality["UNRESOLVED_ORDERCOUNT"] = 0
    quality["MISSING_AMOUNT_ORDERS"] = 0
    quality["OBSERVED_ELIGIBLE_TOTAL"] = profiles.TOTALORDERNETVALUE
    quality["RESTRICTION"] = "None"
    return quality


def invented_manifest():
    return pd.DataFrame({"CUSTOMER_ID": ["0001", "0002"],
                         "ROLE": ["development", "evaluation"]})


class _Phase3Fixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ns = load_helpers()

    def setUp(self):
        self.assertIn("default_detection_config", self.ns, "Phase 3 helpers are not implemented")
        self.cfg = self.ns["default_detection_config"]()
        self.start, self.end = pd.Timestamp("2024-01-01"), pd.Timestamp("2026-01-01")

    def development(self, profiles=None, quality=None, manifest=None):
        profiles = invented_profiles() if profiles is None else profiles
        quality = invented_quality(profiles) if quality is None else quality
        return self.ns["prepare_development"](
            profiles, quality, invented_manifest() if manifest is None else manifest,
            self.start, self.end)

    def comparisons(self, profiles=None, cfg=None, quality=None):
        return self.ns["compare_history"](self.development(profiles, quality), cfg or self.cfg)


class Phase3Contracts(_Phase3Fixture):
    def test_stronger_simultaneous_money_direction_wins_over_earlier_opposition(self):
        rows = []
        for month, metric, delta in [(12, "ORDERCOUNT", D(5)), (10, "TOTALORDERNETVALUE", D(-200)),
                                      (12, "TOTALORDERNETVALUE", D(500))]:
            boundary = pd.Timestamp(f"2024-{month:02d}-01")
            rows.append(dict(DETECTION_ID=str(len(rows)), CUSTOMER_ID="0001", TRANSACTIONCURRENCY="EUR",
                METRIC=metric, ABSOLUTE_CHANGE=delta, DIRECTION="increase" if delta > 0 else "decrease",
                STATUS="detected", BOUNDARY=boundary, REFERENCE_START=boundary-pd.DateOffset(months=6),
                COMPARISON_END=boundary+pd.DateOffset(months=6)))
        events, links = self.ns["consolidate"](pd.DataFrame(rows), self.cfg)
        first = events.iloc[0]
        self.assertIn("TOTALORDERNETVALUE:increase", first.DIRECTIONS)
        self.assertIn("opposing", first.CONSOLIDATION_LIMITATION)
        self.assertEqual(len(links), 3)

    def test_feature_evidence_identifies_its_actual_supporting_comparison(self):
        result = self.ns["detect_changes"](self.development(), self.cfg)
        features = result["feature_evidence"]
        self.assertIn("DETECTION_ID", features)
        for row in features[features.METRIC.ne("AVGORDERNETVALUE")].itertuples():
            comparison = result["comparisons"].loc[result["comparisons"].DETECTION_ID.eq(row.DETECTION_ID)].iloc[0]
            self.assertEqual(row.BOUNDARY, comparison.BOUNDARY)
            self.assertEqual(row.COMPARISON_VALUE, comparison.COMPARISON_MEAN)

    def test_constant_history_has_thirteen_assessable_non_detections_per_input(self):
        rows = self.comparisons(invented_profiles([2] * 24))
        for metric in ("ORDERCOUNT", "TOTALORDERNETVALUE"):
            group = rows[rows.METRIC.eq(metric)]
            self.assertEqual(len(group), 13)
            self.assertEqual(set(group.STATUS), {"no_detection"})
            self.assertTrue(all(x == 0 for x in group.REFERENCE_AAD))

    def test_aad_uses_reference_only_and_threshold_operators_are_explicit(self):
        cfg = self.cfg.copy()
        cfg["count_absolute"] = D("2")
        cfg["relative"] = D("0.2")
        cfg["variability_multiplier"] = D("1.5")
        profiles = invented_profiles([8, 10, 12, 8, 10, 12] + [12] * 18)
        first = self.comparisons(profiles, cfg).query("METRIC == 'ORDERCOUNT'").iloc[0]
        self.assertEqual(first.REFERENCE_MEAN, D(10))
        self.assertAlmostEqual(float(first.REFERENCE_AAD), 4 / 3)
        self.assertFalse(first.VARIABILITY_MET)  # Difference 2 equals 1.5 * 4/3.
        self.assertTrue(first.MAGNITUDE_MET)  # Absolute and relative equality accepted.

    def test_repeating_reference_mean_cannot_flip_exact_variability_boundary(self):
        cfg = self.cfg.copy()
        cfg["variability_multiplier"] = D(3)
        first = self.comparisons(invented_profiles([1, 2, 2, 1, 2, 2] + [3]*18), cfg).iloc[0]
        # Mean 5/3, AAD 4/9, difference 4/3: equality must fail strict exceedance.
        self.assertFalse(first.VARIABILITY_MET)

    def test_count_or_money_can_trigger_without_independent_corroboration(self):
        count = self.comparisons()
        self.assertIn("detected", set(count.query("METRIC == 'ORDERCOUNT'").STATUS))
        profiles = invented_profiles([2] * 24)
        profiles.loc[12:, "TOTALORDERNETVALUE"] = D("2000")
        profiles.loc[12:, "AVGORDERNETVALUE"] = D("1000")
        money = self.comparisons(profiles)
        self.assertEqual(set(money.query("METRIC == 'ORDERCOUNT'").STATUS), {"no_detection"})
        self.assertIn("detected", set(money.query("METRIC == 'TOTALORDERNETVALUE'").STATUS))

    def test_magnitude_and_ordinary_variability_can_each_prevent_detection(self):
        cfg = self.cfg.copy()
        cfg["count_absolute"] = D("10")
        self.assertNotIn("detected", set(self.comparisons(cfg=cfg).query("METRIC == 'ORDERCOUNT'").STATUS))
        noisy = invented_profiles([2, 8, 2, 8, 2, 8] * 4)
        self.assertNotIn("detected", set(self.comparisons(noisy).STATUS))

    def test_money_missingness_preserves_count_assessability(self):
        p = invented_profiles()
        q = invented_quality(p)
        p.loc[5, ["TOTALORDERNETVALUE", "AVGORDERNETVALUE"]] = None
        q.loc[5, "MONEY_ASSESSABLE"] = False
        q.loc[5, "B_ORDERCOUNT"] = 1
        q.loc[5, "B_RECORDED_TOTAL"] = None
        rows = self.comparisons(p, quality=q)
        first = rows[rows.BOUNDARY.eq(pd.Timestamp("2024-07-01"))]
        self.assertEqual(first.query("METRIC == 'TOTALORDERNETVALUE'").STATUS.iloc[0], "unassessable")
        self.assertNotEqual(first.query("METRIC == 'ORDERCOUNT'").STATUS.iloc[0], "unassessable")
        self.assertTrue(first.B_RECORDED_TOTAL.isna().all())

    def test_unknown_eligibility_invalidates_complete_windows(self):
        p = invented_profiles()
        q = invented_quality(p)
        q.loc[5, ["COUNT_ASSESSABLE", "MONEY_ASSESSABLE"]] = False
        q.loc[5, "UNRESOLVED_ORDERCOUNT"] = 1
        p.loc[5, ["ORDERCOUNT", "TOTALORDERNETVALUE", "AVGORDERNETVALUE"]] = None
        rows = self.comparisons(p, quality=q)
        self.assertEqual(set(rows[rows.BOUNDARY.eq(pd.Timestamp("2024-07-01"))].STATUS), {"unassessable"})

    def test_unknown_coverage_remains_unassessable_instead_of_zero(self):
        profiles = invented_profiles()
        quality = invented_quality(profiles)
        quality.loc[5,"COVERAGE"] = "unknown"
        quality.loc[5,["COUNT_ASSESSABLE","MONEY_ASSESSABLE"]] = False
        profiles.loc[5,["ORDERCOUNT","TOTALORDERNETVALUE","AVGORDERNETVALUE"]] = None
        rows = self.comparisons(profiles,quality=quality)
        self.assertEqual(set(rows[rows.BOUNDARY.eq(pd.Timestamp("2024-07-01"))].STATUS),{"unassessable"})

    def test_sparse_and_zero_reference_are_not_claimed_to_establish_normal_behaviour(self):
        for counts in ([0] * 6 + [4] * 18, [0, 0, 1, 0, 0, 0] + [4] * 18):
            first = self.comparisons(invented_profiles(counts)).iloc[0]
            self.assertEqual(first.STATUS, "unassessable")
            self.assertIn("reference", first.REASON)

    def test_cessation_does_not_require_a_later_order_and_average_is_undefined(self):
        rows = self.comparisons(invented_profiles([4] * 6 + [0] * 18))
        first = rows.iloc[0]
        self.assertEqual(first.STATUS, "detected")
        self.assertIsNone(first.COMPARISON_AVERAGE)
        self.assertEqual(first.COMPARISON_TOTAL, D(0))

    def test_missing_month_is_rejected_instead_of_sliding_over_the_gap(self):
        p = invented_profiles().drop(index=4)
        with self.assertRaisesRegex(ValueError, "grid|months"):
            self.development(p)

    def test_roles_quality_keys_and_average_formulas_are_enforced(self):
        p = invented_profiles()
        for bad in (pd.concat([invented_quality(p), invented_quality(p).iloc[:1]]),
                    invented_quality(p).iloc[:-1]):
            with self.assertRaises(ValueError):
                self.development(p, bad)
        p.loc[0, "AVGORDERNETVALUE"] = D("999")
        with self.assertRaisesRegex(ValueError, "average|formula"):
            self.development(p)
        with self.assertRaises(ValueError):
            self.development(manifest=pd.DataFrame({"CUSTOMER_ID": ["0001", "0001"], "ROLE": ["development", "evaluation"]}))

    def test_evaluation_behaviour_is_filtered_and_detector_refuses_it(self):
        p = pd.concat([invented_profiles(), invented_profiles(customer="0002")], ignore_index=True)
        dev = self.development(p)
        self.assertEqual(set(dev.CUSTOMER_ID), {"0001"})
        dev["ROLE"] = "evaluation"
        with self.assertRaisesRegex(ValueError, "development"):
            self.ns["compare_history"](dev, self.cfg)

    def test_currencies_are_separate_and_ids_are_deterministic(self):
        p = pd.concat([invented_profiles(), invented_profiles(currency="GBP")], ignore_index=True)
        first = self.ns["detect_changes"](self.development(p), self.cfg)
        second = self.ns["detect_changes"](self.development(p.sample(frac=1, random_state=8)), self.cfg)
        self.assertEqual(set(first["events"].TRANSACTIONCURRENCY), {"EUR", "GBP"})
        self.assertEqual(set(first["events"].EVENT_ID), set(second["events"].EVENT_ID))
        self.assertTrue(set(first["event_links"].DETECTION_ID).issubset(set(first["comparisons"].DETECTION_ID)))

    def test_cross_currency_event_link_corruption_is_detected(self):
        profiles = pd.concat([invented_profiles(),invented_profiles(currency="GBP")],ignore_index=True)
        result = self.ns["detect_changes"](self.development(profiles),self.cfg)
        euro = result["events"].loc[result["events"].TRANSACTIONCURRENCY.eq("EUR"),"EVENT_ID"].iloc[0]
        gbp = result["events"].loc[result["events"].TRANSACTIONCURRENCY.eq("GBP"),"EVENT_ID"].iloc[0]
        index = result["event_links"].index[result["event_links"].EVENT_ID.eq(euro)][0]
        result["event_links"].loc[index,"EVENT_ID"] = gbp
        with self.assertRaisesRegex(ValueError,"scope|currency|anchor"):
            self.ns["validate_results"](result)

    def test_consolidation_has_bounded_span_and_preserves_every_detection(self):
        result = self.ns["detect_changes"](self.development(), self.cfg)
        events, links = result["events"], result["event_links"]
        self.assertGreater(len(events), 0)
        self.assertEqual(len(events),1,"One isolated step must not become repeated events solely through rolling windows")
        self.assertEqual(len(links), len(result["comparisons"].query("STATUS == 'detected'")))
        self.assertTrue(links.DETECTION_ID.is_unique)
        for event in events.itertuples():
            span = (event.LAST_BOUNDARY.year - event.FIRST_BOUNDARY.year) * 12 + event.LAST_BOUNDARY.month - event.FIRST_BOUNDARY.month
            self.assertLessEqual(span, 2 * self.cfg["merge_radius"])

    def test_reverse_changes_stay_separate_and_end_followup_is_unavailable(self):
        result = self.ns["detect_changes"](self.development(invented_profiles([2] * 8 + [10] * 8 + [2] * 8)), self.cfg)
        self.assertGreaterEqual(len(result["events"]), 2)
        self.assertIn("not_assessable", set(result["feature_evidence"].FOLLOWUP_STATUS))

    def test_opposite_followup_direction_does_not_establish_continuation(self):
        result = self.ns["detect_changes"](self.development(invented_profiles([2]*6+[8]*6+[0]*12)),self.cfg)
        features = result["feature_evidence"]
        count_features = features.loc[features.METRIC.eq("ORDERCOUNT")].dropna(subset=["COMPARISON_VALUE","REFERENCE_VALUE"])
        increasing = count_features.loc[count_features.COMPARISON_VALUE.gt(count_features.REFERENCE_VALUE)]
        self.assertFalse(increasing.empty)
        self.assertEqual(set(increasing.FOLLOWUP_STATUS),{"not_supported_in_followup_window"})

    def test_empty_results_keep_schemas_and_case_collection_contains_non_detections(self):
        result = self.ns["detect_changes"](self.development(invented_profiles([2] * 24)), self.cfg)
        self.assertTrue(result["events"].empty)
        self.assertIn("EVENT_ID", result["events"])
        cases = self.ns["select_cases"](result, self.development(invented_profiles([2] * 24)), 8, 2)
        self.assertIn("no_automatic_detection", set(cases.SELECTION_REASON))

    def test_case_selection_explicitly_covers_quality_and_large_order_candidates(self):
        profiles = invented_profiles()
        profiles.loc[12,"TOTALORDERNETVALUE"] = D("50000")
        profiles.loc[12,"AVGORDERNETVALUE"] = D("6250")
        quality = invented_quality(profiles)
        quality.loc[12,"B_ORDERCOUNT"] = 1
        quality.loc[12,"B_RECORDED_TOTAL"] = D("49928.25")
        development = self.development(profiles,quality)
        result = self.ns["detect_changes"](development,self.cfg)
        records = []
        for row in profiles.itertuples():
            for number in range(int(row.ORDERCOUNT)):
                largest = row.PERIODSTART == pd.Timestamp("2025-01-01") and number == 0
                records.append(dict(SALESORDER=f"000{len(records)}",SOLDTOPARTY="0001",SALESORDERDATE=row.PERIODSTART,
                    TRANSACTIONCURRENCY="EUR",TOTALNETAMOUNT=D("49928.25") if largest else D("10.25"),
                    ELIGIBILITY="eligible",IS_B=largest))
        orders = pd.DataFrame(records)
        cases = self.ns["select_cases"](result,development,8,2,orders)
        self.assertTrue(cases.SELECTION_REASON.str.contains("B_contribution").any())
        self.assertTrue(cases.SELECTION_REASON.str.contains("concentrated_order_values").any())
        self.assertLessEqual(cases.CUSTOMER_ID.value_counts().max(),2)

    def test_followup_marker_only_describes_qualifying_event_dimensions(self):
        development = self.development()
        result = self.ns["detect_changes"](development, self.cfg)
        features = result["feature_evidence"]
        self.assertTrue(features.loc[features.METRIC.eq("ORDERCOUNT"), "ANCHOR_STATUS"].eq("detected").all())
        self.assertTrue(features.loc[features.METRIC.eq("ORDERCOUNT"), "FOLLOWUP_STATUS"].eq("supported_in_followup_window").all())
        self.assertTrue(features.loc[features.METRIC.eq("TOTALORDERNETVALUE"), "ANCHOR_STATUS"].eq("no_detection").all())
        cases = self.ns["select_cases"](result, development, 12, 2)
        self.assertFalse(cases.SELECTION_REASON.str.contains("limited_followup").any())
        features.loc[features.METRIC.eq("ORDERCOUNT"), "FOLLOWUP_STATUS"] = "not_assessable"
        cases = self.ns["select_cases"](result, development, 12, 2)
        self.assertTrue(cases.SELECTION_REASON.str.contains("limited_followup").all())

    def test_context_detection_from_another_event_cannot_supply_qualified_feature(self):
        development = self.development()
        comparisons = self.comparisons()
        comparisons["STATUS"] = "no_detection"
        first, later = pd.Timestamp("2024-07-01"), pd.Timestamp("2024-11-01")
        for boundary, metric, delta in [(first,"ORDERCOUNT",D(10)),
                                        (first,"TOTALORDERNETVALUE",D(-10)),
                                        (later,"TOTALORDERNETVALUE",D(20))]:
            mask = comparisons.BOUNDARY.eq(boundary) & comparisons.METRIC.eq(metric)
            comparisons.loc[mask,"STATUS"] = "detected"
            comparisons.loc[mask,"ABSOLUTE_CHANGE"] = delta
            comparisons.loc[mask,"DIRECTION"] = "increase" if delta>0 else "decrease"
        events, links = self.ns["consolidate"](comparisons, self.cfg)
        features = self.ns["feature_evidence"](events, comparisons, development, self.cfg, links)
        event = events.loc[events.METRICS.eq("TOTALORDERNETVALUE")].iloc[0]
        context = features.loc[features.EVENT_ID.eq(event.EVENT_ID) & features.METRIC.eq("ORDERCOUNT")].iloc[0]
        self.assertEqual(context.ANCHOR_STATUS, "detected_other_event")
        self.assertEqual(context.FOLLOWUP_STATUS, "not_assessable")

    def test_confirmed_report_has_handoff_instead_of_outstanding_review_prompt(self):
        development = self.development()
        result = self.ns["detect_changes"](development, self.cfg)
        result["processing_summary"] = self.ns["processing_summary"](result, development)
        result["cases"] = self.ns["select_cases"](result, development, 12, 2)
        result["cases"]["REVIEW_STATUS"] = "reviewed"
        result["cases"]["REVIEW_NOTES"] = "Invented reviewed evidence"
        result["validation_results"] = pd.DataFrame({"CHECK":["Invented check"],"PASSED":[True]})
        record = dict(run_id="invented",phase2_run_id="invented-preparation",parameter_status="calibrated",
            review_confirmed=True,researcher_review=dict.fromkeys(
                ["design","calibration","event_review","taxonomy_readiness"],"Invented accepted review"),
            figure_names=[],reusable_directory="data/data-example/processed/phase3_evidence/current")
        report = self.ns["phase3_report"](result,record,self.cfg,Path("/invented/outputs/exports"),Path("/invented"))
        self.assertNotIn("## Next manual review", report)
        self.assertIn("## Review status and next phase", report)
        result["cases"]["REVIEW_STATUS"] = "unreviewed"
        report = self.ns["phase3_report"](result,record,self.cfg,Path("/invented/outputs/exports"),Path("/invented"))
        self.assertIn("## Review required", report)

    def test_case_capacity_cannot_be_consumed_before_non_detections_and_money_cases(self):
        # Many distinct automatic review reasons must not crowd out required broad groups.
        histories = [invented_profiles(customer=f"invented-{i:02d}") for i in range(16)]
        histories += [invented_profiles([2]*24,customer="invented-stable"),
                      invented_profiles([0]*24,customer="invented-sparse")]
        development = pd.concat(histories,ignore_index=True)
        quality = invented_quality(development)
        manifest = pd.DataFrame({"CUSTOMER_ID":development.CUSTOMER_ID.unique(),"ROLE":"development"})
        development = self.development(development,quality,manifest)
        comparisons, events, links, features = [], [], [], []
        for i in range(16):
            customer=f"invented-{i:02d}"
            currency="EUR"
            metric="TOTALORDERNETVALUE" if i==15 else "ORDERCOUNT;TOTALORDERNETVALUE"
            event_id=f"invented-event-{i:02d}"
            events.append(dict(EVENT_ID=event_id,CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,
                BOUNDARY=pd.Timestamp("2025-01-01"),METRICS=metric,DIRECTIONS=f"ORDERCOUNT:increase;review-context-{i:02d}",
                CONSOLIDATION_LIMITATION="Bounded grouping"))
            for name in metric.split(";"):
                identifier=f"{event_id}-{name}"
                comparisons.append(dict(DETECTION_ID=identifier,CONFIG_ID="invented-config",CUSTOMER_ID=customer,
                    TRANSACTIONCURRENCY=currency,STATUS="detected",RELATIVE_CHANGE=D(2),METRIC=name))
                links.append(dict(EVENT_ID=event_id,DETECTION_ID=identifier))
                features.append(dict(EVENT_ID=event_id,METRIC=name,ANCHOR_STATUS="detected",FOLLOWUP_STATUS="not_assessable"))
        for customer,status in [("invented-stable","no_detection"),("invented-sparse","unassessable")]:
            comparisons.append(dict(DETECTION_ID=customer,CONFIG_ID="invented-config",CUSTOMER_ID=customer,
                TRANSACTIONCURRENCY="EUR",STATUS=status,RELATIVE_CHANGE=None,METRIC="ORDERCOUNT"))
        result={"events":pd.DataFrame(events),"comparisons":pd.DataFrame(comparisons),
                "event_links":pd.DataFrame(links),"feature_evidence":pd.DataFrame(features)}
        cases = self.ns["select_cases"](result,development,12,2)
        self.assertIn("invented-stable",set(cases.CUSTOMER_ID))
        self.assertIn("invented-sparse",set(cases.CUSTOMER_ID))
        self.assertIn("invented-15",set(cases.CUSTOMER_ID))
        self.assertEqual(len(cases),12)

    def test_negative_and_small_money_references_have_no_misleading_percent(self):
        p = invented_profiles([2] * 24)
        p["TOTALORDERNETVALUE"] = D("-20")
        p["AVGORDERNETVALUE"] = D("-10")
        rows = self.comparisons(p)
        money = rows.query("METRIC == 'TOTALORDERNETVALUE'").iloc[0]
        self.assertIsNone(money.RELATIVE_CHANGE)
        self.assertEqual(money.RELATIVE_STATUS, "nonpositive_reference")

    def test_schema_bound_export_preserves_empty_null_decimal_and_leading_zero(self):
        import pyarrow as pa
        import pyarrow.parquet as pq
        frame = pd.DataFrame({"CUSTOMER_ID": ["0001"], "VALUE": [D("0.1234567890123456789")], "OPTIONAL": [None]})
        schema = pa.schema([("CUSTOMER_ID", pa.string()), ("VALUE", pa.decimal256(40, 19)), ("OPTIONAL", pa.int64())])
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary) / "fixture"
            self.ns["export_typed"](frame, stem, schema)
            restored = pq.read_table(stem.with_suffix(".parquet"))
            self.assertEqual(restored.to_pylist()[0], frame.iloc[0].to_dict())
            self.ns["export_typed"](frame.iloc[:0], stem, schema)
            self.assertEqual(pq.read_table(stem.with_suffix(".parquet")).schema, schema)


class Phase3PublicationContracts(_Phase3Fixture):
    def test_publication_handles_unassessable_windows_and_truncated_followup_together(self):
        profiles = invented_profiles([2]*8+[10]*8+[2]*8)
        quality = invented_quality(profiles)
        profiles.loc[0,["ORDERCOUNT","TOTALORDERNETVALUE","AVGORDERNETVALUE"]] = None
        quality.loc[0,["COUNT_ASSESSABLE","MONEY_ASSESSABLE"]] = False
        quality.loc[0,"UNRESOLVED_ORDERCOUNT"] = 1
        development = self.development(profiles,quality)
        result = self.ns["detect_changes"](development,self.cfg)
        self.assertTrue(result["comparisons"].REFERENCE_ORDERS.isna().any())
        self.assertTrue(result["comparisons"].REFERENCE_ORDERS.notna().any())
        self.assertTrue(result["feature_evidence"].FOLLOWUP_B_ORDERS.isna().any())
        self.assertTrue(result["feature_evidence"].FOLLOWUP_B_ORDERS.notna().any())
        result["cases"] = self.ns["select_cases"](result,development,8,2)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data, output = root/"data/data-example",root/"outputs/exports"
            data.mkdir(parents=True); output.mkdir(parents=True)
            record = dict(run_id="invented-mixed-availability",source_notebook_sha256="invented",input_files=[],
                          review_confirmed=False,parameter_status="provisional",researcher_review={})
            current, published = self.ns["publish_phase3"](data,output,result,{},record,"# Invented mixed evidence\n",self.cfg)
            self.assertTrue(published["roundtrip_verified"])
            restored = self.ns["read_typed"](current/"tables/comparisons")
            self.assertEqual(restored.REFERENCE_ORDERS.isna().tolist(),result["comparisons"].REFERENCE_ORDERS.isna().tolist())
            features = self.ns["read_typed"](current/"tables/feature_evidence")
            self.assertEqual(features.FOLLOWUP_B_ORDERS.isna().tolist(),result["feature_evidence"].FOLLOWUP_B_ORDERS.isna().tolist())

    def test_nullable_integer_columns_write_integer_csv_text_and_reload_exactly(self):
        import pyarrow as pa
        import pyarrow.parquet as pq
        # Pandas promotes Python int/None rows to float; Arrow still expects int64.
        frame = pd.DataFrame({"CUSTOMER_ID":["0001","0002","0003"],
                              "REFERENCE_ORDERS":[6,None,0], "FOLLOWUP_B_ORDERS":[None,1,None]})
        original = frame.copy(deep=True)
        schema = self.ns["schema_for"](frame)
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary)/"invented-nullable-counts"
            self.ns["export_typed"](frame,stem,schema)
            with stem.with_suffix(".csv").open(newline="") as stream:
                import csv
                rows = list(csv.DictReader(stream,delimiter=";"))
            self.assertEqual([row["REFERENCE_ORDERS"] for row in rows],["6","","0"])
            self.assertEqual([row["FOLLOWUP_B_ORDERS"] for row in rows],["","1",""])
            restored = pq.read_table(stem.with_suffix(".parquet"))
            self.assertTrue(pa.types.is_int64(restored.schema.field("REFERENCE_ORDERS").type))
            self.assertEqual(restored.column("REFERENCE_ORDERS").to_pylist(),[6,None,0])
            self.assertEqual(restored.column("FOLLOWUP_B_ORDERS").to_pylist(),[None,1,None])
            pd.testing.assert_frame_equal(frame,original)
            for subset in (frame.iloc[:0], frame.iloc[[1]][["CUSTOMER_ID","REFERENCE_ORDERS"]]):
                subset_schema = self.ns["schema_for"](subset)
                self.ns["export_typed"](subset,stem,subset_schema)
                self.assertEqual(pq.read_table(stem.with_suffix(".parquet")).num_rows,len(subset))

    def test_integer_export_rejects_fractional_counts_without_rounding(self):
        frame = pd.DataFrame({"REFERENCE_ORDERS":[6.5,None]})
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary)/"invented-fractional-counts"
            with self.assertRaises((ValueError,TypeError)):
                self.ns["export_typed"](frame,stem,self.ns["schema_for"](frame))

    def test_wide_decimal_range_is_stored_losslessly_with_explicit_logical_type(self):
        import pyarrow as pa
        import pyarrow.parquet as pq
        values = [D("12345.6789"), D("1.2345678901234567890123456789012345678901234567890E-60"),
                  D("0E-100"), None]
        frame = pd.DataFrame({"CUSTOMER_ID":["0001","0002","0003","0004"],"RELATIVE_CHANGE":values})
        schema = self.ns["schema_for"](frame)
        self.assertTrue(pa.types.is_string(schema.field("RELATIVE_CHANGE").type))
        self.assertEqual(schema.field("RELATIVE_CHANGE").metadata[b"logical_type"],b"decimal-text")
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary)/"invented-wide-decimals"
            self.ns["export_typed"](frame,stem,schema)
            restored = self.ns["read_typed"](stem)
            for expected, actual in zip(values,restored.RELATIVE_CHANGE,strict=True):
                if expected is None:
                    self.assertTrue(pd.isna(actual))
                else:
                    self.assertIsInstance(actual,D)
                    self.assertEqual(actual.as_tuple(),expected.as_tuple())
            raw = pq.read_table(stem.with_suffix(".parquet"))
            self.assertEqual(raw.column("RELATIVE_CHANGE").to_pylist(),[str(v) if v is not None else None for v in values])
            sidecar = json.loads(stem.with_suffix(".schema.json").read_text())
            self.assertEqual(sidecar[1]["metadata"]["logical_type"],"decimal-text")
            tampered = sidecar.copy()
            tampered[1] = {k:v for k,v in tampered[1].items() if k!="metadata"}
            stem.with_suffix(".schema.json").write_text(json.dumps(tampered))
            with self.assertRaisesRegex(ValueError,"schema"):
                self.ns["read_typed"](stem)

    def test_empty_event_bundle_publishes_all_typed_evidence_tables(self):
        import pyarrow.parquet as pq
        development = self.development(invented_profiles([2]*24))
        result = self.ns["detect_changes"](development,self.cfg)
        result["cases"] = self.ns["select_cases"](result,development,8,2)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data, output = root/"data/data-example",root/"outputs/exports"
            data.mkdir(parents=True); output.mkdir(parents=True)
            record = dict(run_id="invented-empty",source_notebook_sha256="invented",input_files=[],
                          review_confirmed=False,parameter_status="provisional",researcher_review={})
            current,_ = self.ns["publish_phase3"](data,output,result,{},record,"# Invented empty\n",self.cfg)
            for name in ("events","event_links","feature_evidence"):
                self.assertEqual(pq.read_table(current/f"tables/{name}.parquet").num_rows,0)
            self.assertTrue(pq.read_schema(current/"tables/feature_evidence.parquet").field("REFERENCE_VALUE").type.scale>=1)

    def test_complete_report_bundle_exports_quality_context_pilots_and_decisions(self):
        ns = self.ns
        development = self.development()
        result = ns["detect_changes"](development, self.cfg)
        result["cases"] = ns["select_cases"](result,development,8,2)
        orders = pd.DataFrame([dict(SALESORDER="0001",SOLDTOPARTY="0001",SALESORDERDATE=pd.Timestamp("2025-01-01"),
            TRANSACTIONCURRENCY="EUR",TOTALNETAMOUNT=D("10.25"),ELIGIBILITY="eligible",IS_B=False)])
        result["selected_development_profiles"], result["selected_development_orders"], result["selected_customer_activity_context"] = ns["review_context"](result["cases"],development,orders)
        result["processing_summary"] = ns["processing_summary"](result,development)
        result["pilot_summary"] = ns["pilot_cases"](self.cfg)
        self.assertEqual(len(result["pilot_summary"]),9)
        result["calibration_summary"],result["calibration_events"] = ns["calibration_checks"](development,self.cfg)
        self.assertEqual(result["calibration_summary"].VARIANT.nunique(),4)
        result["validation_results"] = ns["technical_checks"]()
        self.assertTrue(result["validation_results"].PASSED.all())
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data, output = root/"data/data-example",root/"outputs/exports"
            data.mkdir(parents=True); output.mkdir(parents=True)
            record = dict(run_id="invented",phase2_run_id="invented-preparation",parameter_status="provisional",
                researcher_review=dict.fromkeys(["design","calibration","event_review","taxonomy_readiness"],""),
                input_files=[],review_confirmed=False,source_notebook_sha256="invented",figure_names=[],
                reusable_directory="data/data-example/processed/phase3_evidence/current")
            report=ns["phase3_report"](result,record,self.cfg,output,root)
            current,_ = ns["publish_phase3"](data,output,result,{},record,report,self.cfg)
            self.assertIn("Pending researcher review",(current/"phase3_report.md").read_text())
            self.assertNotIn(str(root),(current/"phase3_report.md").read_text())

    def test_read_only_handoff_loads_only_development_and_stops_on_tampering(self):
        """Build a complete invented predecessor; never run either phase notebook."""
        ns = self.ns
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data, output = root/"data/data-example", root/"outputs/exports"
            data.mkdir(parents=True)
            phase1, phase2 = output/"phase1/current", output/"phase2/current"
            phase1.mkdir(parents=True); phase2.mkdir(parents=True)
            evidence = data/"interim/phase1_evidence/current"
            source = root/"src/notebooks/002_U_phase_notebook.ipynb"
            source.parent.mkdir(parents=True)
            source.write_text(json.dumps({"cells": [{"cell_type":"markdown", "source":["Invented source"]}]}))
            manifest = invented_manifest().assign(ASSIGNMENT_SHA256=["invented-a","invented-b"], PRIOR_EXPOSURE_RECORDED=False)
            evidence_record = dict(assignment_rule="invented", seed=42, input_hashes={"invented":"abc"})
            for stem in (evidence/"evidence_manifest", phase1/"tables/evidence_manifest"):
                ns["export_typed"](manifest, stem, ns["schema_for"](manifest))
            (evidence/"evidence_record.json").write_text(json.dumps(evidence_record))
            (phase1/"run_record.json").write_text(json.dumps(dict(run_id="invented-phase1", evidence_record=evidence_record)))
            profiles = pd.concat([invented_profiles(),invented_profiles(customer="0002")],ignore_index=True)
            quality = invented_quality(profiles)
            order_rows, eligibility_rows = [], []
            for row in profiles.itertuples():
                for number in range(int(row.ORDERCOUNT)):
                    order_id = f"000{len(order_rows)}"
                    order_rows.append(dict(SALESORDER=order_id,SOLDTOPARTY=row.CUSTOMER_ID,
                        SALESORDERDATE=row.PERIODSTART,TRANSACTIONCURRENCY="EUR",TOTALNETAMOUNT=D("10.25")))
                    eligibility_rows.append(dict(SALESORDER=order_id,CUSTOMER_ID=row.CUSTOMER_ID,
                        ROLE="development" if row.CUSTOMER_ID=="0001" else "evaluation",
                        ELIGIBILITY="eligible",IS_B=False))
            artifacts = [(profiles,data/"processed/001_customer_monthly_profiles"),
                (quality,data/"processed/phase2_quality/current/monthly_quality"),
                (pd.DataFrame(order_rows),data/"interim/001_order_header_data"),
                (pd.DataFrame(eligibility_rows),data/"processed/phase2_quality/current/order_eligibility")]
            fingerprints = []
            for frame, stem in artifacts:
                ns["export_typed"](frame,stem,ns["schema_for"](frame))
                for suffix in (".csv",".parquet",".schema.json"):
                    file=stem.with_suffix(suffix)
                    fingerprints.append(dict(FILE=file.relative_to(root).as_posix(),SHA256=ns["sha256_file"](file)))
            record = dict(run_id="invented-phase2",phase_complete=True,review_confirmed=True,roundtrip_verified=True,
                policy_version="phase2-recorded-nonfully-rejected-v1",primary_rejection_statuses=["A","B"],
                observation_start="2024-01-01",observation_end_exclusive="2026-01-01",
                coverage=dict.fromkeys(pd.date_range(self.start,self.end,freq="MS",inclusive="left").strftime("%Y-%m-%d"),"covered"),
                reusable_artifacts=fingerprints,phase1_run_id="invented-phase1",
                phase1_run_record_sha256=ns["sha256_file"](phase1/"run_record.json"),
                evidence_file_sha256={f.name:ns["sha256_file"](f) for f in evidence.iterdir()},
                evidence_record=evidence_record,source_notebook=source.relative_to(root).as_posix(),
                source_notebook_sha256=ns["source_fingerprint"](source),specification_sha256={})
            (phase2/"run_record.json").write_text(json.dumps(record))
            payload = pd.DataFrame([dict(FILE="run_record.json",BYTES=(phase2/"run_record.json").stat().st_size,
                SHA256=ns["sha256_file"](phase2/"run_record.json"))])
            ns["export_typed"](payload,phase2/"artifacts/artifact_manifest",ns["schema_for"](payload))
            before = {p:p.read_bytes() for folder in (data,output) for p in folder.rglob("*") if p.is_file()}
            loaded = ns["load_phase2_inputs"](data,output,"invented-phase2")
            self.assertEqual(set(loaded["development"].CUSTOMER_ID),{"0001"})
            self.assertEqual(set(loaded["orders"].SOLDTOPARTY),{"0001"})
            self.assertTrue(all(path.read_bytes()==content for path,content in before.items()))
            with self.assertRaises(ValueError):
                ns["load_phase2_inputs"](data,output,"different-run")
            (data/"processed/001_customer_monthly_profiles.csv").write_text("changed")
            with self.assertRaisesRegex(ValueError,"fingerprint"):
                ns["load_phase2_inputs"](data,output,"invented-phase2")

    def test_processing_summary_counts_pairs_separately_from_metrics(self):
        result = self.ns["detect_changes"](self.development(), self.cfg)
        summary = self.ns["processing_summary"](result, self.development())
        counts = dict(zip(summary.ITEM, summary.COUNT))
        self.assertEqual(counts["window_pairs"], 13)
        self.assertEqual(counts["metric_comparisons"], 26)
        self.assertEqual(counts["detected_pairs"] + counts["fully_assessable_no_detection_pairs"] +
                         counts["partially_assessable_no_detection_pairs"] + counts["unassessable_pairs"], 13)

    def test_single_large_order_is_retained_and_flagged_for_case_review(self):
        result = self.ns["detect_changes"](self.development(), self.cfg)
        cases = self.ns["select_cases"](result, self.development(), 8, 2)
        orders = pd.DataFrame([dict(SALESORDER="00001", SOLDTOPARTY="0001", SALESORDERDATE=pd.Timestamp("2025-01-02"),
                                    TRANSACTIONCURRENCY="EUR", TOTALNETAMOUNT=D("50000"), ELIGIBILITY="eligible", IS_B=True)])
        evidence = self.ns["order_review_evidence"](cases, result["events"], orders)
        self.assertEqual(evidence.LARGEST_ABSOLUTE_AMOUNT_SHARE.iloc[0], D(1))
        self.assertEqual(evidence.B_ORDERS.iloc[0], 1)
        self.assertIn("review", evidence.REVIEW_NOTE.iloc[0].lower())

    def test_current_publication_has_manifest_and_does_not_confirm_research(self):
        import pyarrow.parquet as pq
        result = self.ns["detect_changes"](self.development(), self.cfg)
        result["cases"] = self.ns["select_cases"](result, self.development(), 8, 2)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for name in ("data/data-example", "outputs/exports"):
                (root/name).mkdir(parents=True)
            record = dict(run_id="invented", source_notebook_sha256="invented", input_files=[],
                          review_confirmed=False, parameter_status="provisional", researcher_review={})
            current, published = self.ns["publish_phase3"](root/"data/data-example", root/"outputs/exports",
                result, {}, record, "# Invented report\n", self.cfg)
            self.assertFalse(published["phase_complete"])
            self.assertTrue(published["roundtrip_verified"])
            manifest = pq.read_table(current/"artifacts/artifact_manifest.parquet").to_pylist()
            for entry in manifest:
                self.assertEqual(self.ns["sha256_file"](current/entry["FILE"]), entry["SHA256"])
            reusable = root/"data/data-example/processed/phase3_evidence/current"
            self.assertTrue((reusable/"events.parquet").is_file())
            self.assertTrue((reusable/"run_reference.json").is_file())
            self.assertEqual(pq.read_table(current/"tables/completion_checklist.parquet").num_rows, 6)
            self.assertNotIn("nan", (current/"tables/events.csv").read_text())

    def test_publication_failure_restores_both_previous_directories(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sources, targets = [], []
            for i in range(2):
                source, target = root/f"source{i}", root/f"target{i}"
                source.mkdir(); target.mkdir()
                (source/"value").write_text("new")
                (target/"value").write_text("old")
                sources.append(source); targets.append(target)
            original = Path.replace
            def failing(path, target):
                if path.name.startswith(".phase3-stage-") and Path(target) == targets[1]:
                    raise OSError("invented replacement failure")
                return original(path, target)
            with patch.object(Path, "replace", failing):
                with self.assertRaises(OSError):
                    self.ns["publish_targets"](list(zip(sources, targets)))
            self.assertEqual([(t/"value").read_text() for t in targets], ["old", "old"])

    def test_symlink_inputs_and_changed_fingerprints_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            file = root/"input.txt"
            file.write_text("invented")
            link = root/"link"
            link.symlink_to(file)
            with self.assertRaises(ValueError):
                self.ns["reject_symlink_path"](link)
            fingerprints = [dict(FILE="input.txt", SHA256=self.ns["sha256_file"](file))]
            self.ns["verify_fingerprints"](root, fingerprints)
            file.write_text("changed")
            with self.assertRaises(ValueError):
                self.ns["verify_fingerprints"](root, fingerprints)

    def test_completion_requires_calibration_case_review_and_all_criteria(self):
        record = dict(review_confirmed=True, parameter_status="provisional", researcher_review={"design":"reviewed"})
        checks = pd.DataFrame({"CHECK":["invented"], "PASSED":[True]})
        cases = pd.DataFrame({"REVIEW_STATUS":["reviewed"], "REVIEW_NOTES":["Invented independent case review"]})
        completion = self.ns["completion_phase3"](record, checks, cases, True)
        self.assertFalse(completion.REVIEWED_AND_SUPPORTED.all())
        record.update(parameter_status="calibrated", researcher_review=dict.fromkeys(
            ["design", "calibration", "event_review", "taxonomy_readiness"], "Invented reviewed evidence"))
        self.assertTrue(self.ns["completion_phase3"](record, checks, cases, True).REVIEWED_AND_SUPPORTED.all())

    def test_changed_selection_keeps_old_reviews_and_requires_review_of_new_cases(self):
        self.assertIn("reconcile_case_reviews", self.ns,
                      "Changed case selection needs explicit reconciliation rather than an abort")
        cases = pd.DataFrame({"CASE_ID":["invented-retained","invented-new"],
            "REVIEW_STATUS":["unreviewed","unreviewed"],"REVIEW_NOTES":["",""],
            "MANUAL_OBSERVATION":["",""]})
        reviews = {
            "invented-retained":dict(status="ambiguous",notes="Invented ambiguity",manual_observation="Invented note"),
            "invented-retired":dict(status="reviewed",notes="Invented historical review")}
        updated, ledger = self.ns["reconcile_case_reviews"](cases, reviews)
        updated = updated.set_index("CASE_ID")
        self.assertEqual(updated.loc["invented-retained","REVIEW_STATUS"],"ambiguous")
        self.assertEqual(updated.loc["invented-retained","MANUAL_OBSERVATION"],"Invented note")
        self.assertEqual(updated.loc["invented-new","REVIEW_STATUS"],"unreviewed")
        self.assertEqual(updated.loc["invented-new","REVIEW_NOTES"],"")
        evidence = ledger.set_index("CASE_ID")
        self.assertEqual(evidence.loc["invented-retired","SELECTION_STATUS"],"not_selected")
        self.assertEqual(evidence.loc["invented-retired","REVIEW_NOTES"],"Invented historical review")
        self.assertEqual(evidence.loc["invented-new","SELECTION_STATUS"],"selected_unreviewed")
        self.assertTrue(cases.REVIEW_STATUS.eq("unreviewed").all(),"Input selection must remain unchanged")
        record = dict(review_confirmed=True,parameter_status="calibrated",researcher_review=dict.fromkeys(
            ["design","calibration","event_review","taxonomy_readiness"],"Invented accepted review"))
        checks = pd.DataFrame({"CHECK":["Invented check"],"PASSED":[True]})
        completion = self.ns["completion_phase3"](record,checks,updated.reset_index(),True)
        self.assertFalse(completion.REVIEWED_AND_SUPPORTED.all())
        reviews["invented-new"] = dict(status="reviewed",notes="Invented new case inspection")
        updated, ledger = self.ns["reconcile_case_reviews"](cases,reviews)
        self.assertTrue(self.ns["completion_phase3"](record,checks,updated,True).REVIEWED_AND_SUPPORTED.all())
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary)/"case_review_reconciliation"
            # Publication consistently represents empty review text as null in both formats.
            clean = ledger.replace({"":None})
            self.ns["export_typed"](clean,stem,self.ns["schema_for"](clean))
            reloaded = self.ns["read_typed"](stem)
            self.assertEqual(len(reloaded),3)
            self.assertIn("not_selected",set(reloaded.SELECTION_STATUS))

    def test_reconciliation_rejects_false_review_status_or_missing_notes(self):
        self.assertIn("reconcile_case_reviews", self.ns)
        cases = pd.DataFrame({"CASE_ID":["invented-new"],"REVIEW_STATUS":["unreviewed"],
            "REVIEW_NOTES":[""],"MANUAL_OBSERVATION":[""]})
        for status,notes in [("automatic_accept","Invented"),("reviewed","")]:
            with self.subTest(status=status,notes=notes), self.assertRaises(ValueError):
                self.ns["reconcile_case_reviews"](cases,{"invented-new":dict(status=status,notes=notes)})

    def test_plot_marks_missing_values_and_windows_without_extending_observation(self):
        import matplotlib.dates as mdates
        result = self.ns["detect_changes"](self.development(), self.cfg)
        case = self.ns["select_cases"](result, self.development(), 8, 2).iloc[0]
        figure = self.ns["plot_case"](case, self.development(), result["events"], self.start, self.end)
        self.addCleanup(self.ns["plt"].close, figure)
        for axis in figure.axes:
            self.assertEqual(axis.get_xlim(), (mdates.date2num(self.start), mdates.date2num(self.end)))
            self.assertTrue(axis.lines[0].get_marker())


if __name__ == "__main__":
    unittest.main()
