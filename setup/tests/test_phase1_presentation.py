"""Check Phase 1 gap semantics and figure presentation using invented records."""

import json
from pathlib import Path
import tempfile
import unittest


NOTEBOOK = Path(__file__).resolve().parents[2] / "src/notebooks/001_F_phase_notebook.ipynb"
GAP = "LONGEST_COVERED_ZERO_ELIGIBLE_ORDER_GAP_MONTHS"


class Phase1PresentationTests(unittest.TestCase):
    def setUp(self):
        self.notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        self.ns = {}
        for cell in self.notebook["cells"]:
            if set(cell.get("metadata", {}).get("tags", [])) & {"phase1-library", "phase1-tests"}:
                exec("".join(cell["source"]), self.ns)
        self.ns["display"] = lambda *items: None
        self.addCleanup(self.ns["plt"].close, "all")
        self.pd = self.ns["pd"]
        prepared = self.ns["prepare_sources"](self.ns["synthetic_sources"](), "%Y-%m-%d", ".")
        self.orders = self.ns["assess_orders"](prepared["orders"], {})
        self.start, self.end = self.pd.Timestamp("2024-01-01"), self.pd.Timestamp("2026-01-01")

    def profiles(self, covered):
        coverage = dict.fromkeys(self.pd.date_range(self.start, self.end, freq="MS", inclusive="left").strftime("%Y-%m-%d"), "covered") if covered else {}
        return self.ns["monthly_profiles"](self.orders, self.start, self.end, coverage)

    def test_unassessable_gaps_are_null_integer_and_roundtrip_without_becoming_zero(self):
        profiles = self.profiles(False)
        histories = self.ns["history_assessment"](profiles, self.orders)
        self.assertTrue(histories[GAP].isna().all())
        self.assertEqual(str(histories[GAP].dtype), "Int64")
        with tempfile.TemporaryDirectory() as temporary:
            stem = Path(temporary) / "histories"
            self.ns["export_table"](histories, stem)
            restored = self.pd.read_parquet(stem.with_suffix(".parquet"))
            self.assertTrue(restored[GAP].isna().all())
            self.assertTrue(self.ns["pa"].types.is_integer(self.ns["pq"].read_schema(stem.with_suffix(".parquet")).field(GAP).type))
        group = profiles[profiles.CUSTOMER_ID.eq("0001") & profiles.TRANSACTIONCURRENCY.eq("EUR")].copy()
        for index in (group.index[0], group.index[2]):
            group.loc[index, "ORDERCOUNT"] = 0
            group.loc[index, "COVERAGE"] = "covered"
        result = self.ns["history_assessment"](group, self.orders)
        self.assertEqual(result[GAP].iloc[0], 1)
        group["ORDERCOUNT"] = 1
        self.assertEqual(self.ns["history_assessment"](group, self.orders)[GAP].iloc[0], 0)

    def plot(self, covered):
        profiles = self.profiles(covered)
        self.ns.update(BEHAVIOUR_READY=True, profiles=profiles, development_orders=self.orders,
                       start=self.start, end=self.end, MAX_SELECTED_CUSTOMERS=6, FIGURES={},
                       TABLES={"history_assessment": self.ns["history_assessment"](profiles, self.orders),
                               "monthly_overall": self.ns["aggregate_profiles"](profiles, ["PERIODSTART", "TRANSACTIONCURRENCY"])})
        exec("".join(self.notebook["cells"][15]["source"]), self.ns)
        import matplotlib.dates as mdates
        for name in ("monthly_development_measures", "selected_development_counts"):
            for axis in self.ns["FIGURES"][name].axes:
                self.assertAlmostEqual(axis.get_xlim()[0], mdates.date2num(self.start))
                self.assertAlmostEqual(axis.get_xlim()[1], mdates.date2num(self.end))
        return self.ns["FIGURES"]

    def test_single_points_keep_study_bounds_and_zero_eligible_cases_explain_recorded_orders(self):
        figures = self.plot(True)
        gbp_average = next(axis for axis in figures["monthly_development_measures"].axes if "AVGORDERNETVALUE (GBP)" in axis.get_title())
        line = gbp_average.lines[0]
        self.assertEqual(sum(self.pd.notna(line.get_ydata())), 1)
        self.assertNotIn(line.get_marker(), (None, "None", ""))
        annotations = " ".join(text.get_text() for axis in figures["selected_development_counts"].axes for text in axis.texts)
        self.assertIn("excluded", annotations.lower())
        self.assertIn("recorded", annotations.lower())
        self.assertIn("not absence", annotations.lower())

    def test_unavailable_complete_series_are_labelled_and_no_em_dashes_are_used(self):
        figures = self.plot(False)
        annotations = " ".join(text.get_text() for figure in figures.values() for axis in figure.axes for text in axis.texts)
        self.assertIn("Complete measure unavailable", annotations)
        self.assertIn("Complete count unavailable", annotations)
        for cell in self.notebook["cells"]:
            self.assertNotIn(chr(0x2014), "".join(cell["source"]))
