"""Check notebook publication using invented tables and temporary data roots."""

import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


NOTEBOOK = Path(__file__).resolve().parents[2] / "src/notebooks/001_F_phase_notebook.ipynb"


class Phase1SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        cls.definitions = {}
        for cell in cls.notebook["cells"]:
            if set(cell.get("metadata", {}).get("tags", [])) & {"phase1-library", "phase1-tests"}:
                exec(compile("".join(cell["source"]), str(NOTEBOOK), "exec"), cls.definitions)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.ns = self.definitions.copy()
        self.pd = self.ns["pd"]
        self.manifest = self.ns["reserve_evidence"](["invented-1", "invented-2"], 42, .5)
        self.record = {"seed": 42, "input_hashes": {"invented": "abc"}}

    def evidence(self, path, record=None):
        return self.ns["persist_evidence"](self.manifest, self.record if record is None else record, path)

    def contents(self, root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}

    def test_existing_evidence_is_preserved_and_changes_refused(self):
        current = self.root / "phase1_evidence/current"
        self.evidence(current)
        before = self.contents(current)
        self.evidence(current)
        self.assertEqual(self.contents(current), before)
        with self.assertRaises((ValueError, AssertionError)):
            self.evidence(current, {**self.record, "seed": 43})
        self.assertEqual(self.contents(current), before)

    def test_declared_months_have_user_confirmed_coverage(self):
        settings = {}
        exec("".join(self.notebook["cells"][4]["source"]), settings)
        expected = set(self.pd.date_range("2024-10-01", "2026-09-01", freq="MS").strftime("%Y-%m-%d"))
        self.assertEqual(set(settings["MONTH_COVERAGE"]), expected)
        self.assertEqual(set(settings["MONTH_COVERAGE"].values()), {"covered"})
        self.assertIn("user confirmed", settings["EXTRACTION"]["coverage_evidence"].lower())

    def test_legacy_evidence_is_copied_without_reassignment_or_deletion(self):
        parent = self.root / "phase1_evidence"
        legacy = parent / "abc123"
        self.evidence(legacy)
        before = self.contents(legacy)
        self.evidence(parent / "current")
        self.assertEqual(self.contents(parent / "current"), before)
        self.assertEqual(self.contents(legacy), before)

    def test_conflicting_legacy_evidence_prevents_new_current(self):
        parent = self.root / "phase1_evidence"
        self.evidence(parent / "abc123", {**self.record, "seed": 43})
        with self.assertRaises((ValueError, AssertionError)):
            self.evidence(parent / "current")
        self.assertFalse((parent / "current").exists())

    def publish(self, parent, tables=None, figures=None):
        return self.ns["publish_assessment"](
            {"sample": self.pd.DataFrame({"ID": ["0001"], "VALUE": [2]})} if tables is None else tables,
            figures or {}, {"run_id": "invented-run", "phase_complete": False},
            "# Invented report\n", parent,
        )

    def test_current_replacement_and_manifest_cover_all_payload_files(self):
        parent = self.root / "phase1"
        figure = self.ns["plt"].figure()
        self.addCleanup(self.ns["plt"].close, figure)
        current = self.publish(parent, figures={"example": figure})
        self.assertEqual(current, parent / "current")
        for folder in ["tables", "figures", "artifacts"]:
            self.assertTrue((current / folder).is_dir())
        manifest = self.pd.read_parquet(current / "artifacts/artifact_manifest.parquet")
        expected = set(self.contents(current)) - {
            "artifacts/artifact_manifest.csv", "artifacts/artifact_manifest.parquet",
            "artifacts/artifact_manifest.schema.json",
        }
        self.assertEqual(set(manifest.FILE), expected)
        for row in manifest.itertuples():
            data = (current / row.FILE).read_bytes()
            self.assertEqual(row.SHA256, hashlib.sha256(data).hexdigest())
            self.assertEqual(row.BYTES, len(data))
        archive = parent / "archive"
        archive.mkdir()
        (archive / "retained.txt").write_text("manual archive")
        (current / "obsolete.txt").write_text("stale")
        self.publish(parent, tables={"replacement": self.pd.DataFrame({"ID": ["0002"]})})
        self.assertFalse((current / "obsolete.txt").exists())
        self.assertFalse((current / "tables/sample.csv").exists())
        self.assertFalse((current / "figures/example.png").exists())
        self.assertTrue((current / "tables/replacement.csv").exists())
        self.assertEqual((archive / "retained.txt").read_text(), "manual archive")

    def test_failed_export_preserves_current(self):
        parent = self.root / "phase1"
        current = self.publish(parent)
        before = self.contents(current)

        class BrokenFigure:
            def savefig(self, *args, **kwargs):
                raise OSError("invented export failure")

        with self.assertRaises(OSError):
            self.publish(parent, figures={"broken": BrokenFigure()})
        self.assertEqual(self.contents(current), before)

    def test_failed_publication_restores_current(self):
        parent = self.root / "phase1"
        current = self.publish(parent)
        before = self.contents(current)
        replace = Path.replace

        def fail_stage(path, target):
            if path.name == "assessment":
                raise OSError("invented publication failure")
            return replace(path, target)

        with patch.object(Path, "replace", fail_stage):
            with self.assertRaises(OSError):
                self.publish(parent)
        self.assertEqual(self.contents(current), before)

    def test_synthetic_notebook_rerun_reuses_evidence_and_current(self):
        ns = self.ns
        ns["CONFIG"] = SimpleNamespace(data_dir=self.root / "data/data-example", output_dir=self.root / "outputs/exports")
        ns["src_path"] = self.root / "src"
        (ns["src_path"] / "notebooks").mkdir(parents=True)
        (ns["src_path"] / "notebooks" / NOTEBOOK.name).write_text(json.dumps(self.notebook))
        raw = ns["CONFIG"].data_dir / "raw"
        raw.mkdir(parents=True)
        for name, table in ns["synthetic_sources"]().items():
            table.to_parquet(raw / f"{ns['SOURCE_SPEC'][name][0]}.parquet", index=False)
        for rerun in range(2):
            for index, cell in enumerate(self.notebook["cells"]):
                if cell["cell_type"] != "code" or index == 3:
                    continue
                if index == 4:
                    exec("".join(cell["source"]), ns)
                    ns.update(DATE_FORMAT="%Y-%m-%d", EVALUATION_FRACTION=.5,
                              OBSERVATION_START="2024-01-01", OBSERVATION_END="2026-01-01",
                              OBSERVATION_WINDOW_BASIS="Invented fixture interval", MONTH_COVERAGE={},
                              PRIOR_EXPOSURE="Invented structural-only exposure",
                              RESEARCHER_REVIEW_CONFIRMED=False)
                    ns["EXTRACTION"] = {**ns["EXTRACTION"], "coverage_evidence": None}
                    continue
                exec("".join(cell["source"]), ns)
                ns["display"] = lambda *args, **kwargs: None
            self.assertTrue(ns["BEHAVIOUR_READY"])
            self.assertEqual(ns["artifact_directory"], ns["CONFIG"].output_dir / "phase1/current")
            self.assertEqual(ns["evidence_path"], ns["CONFIG"].data_dir / "interim/phase1_evidence/current")
            if rerun == 0:
                first = self.contents(ns["evidence_path"])
            else:
                self.assertEqual(self.contents(ns["evidence_path"]), first)
        self.assertEqual(sorted(p.name for p in (ns["CONFIG"].output_dir / "phase1").iterdir()), ["current"])
        # Prepared interpretation is not a recorded researcher sign-off.
        self.assertNotIn("extraction_date", ns["EXTRACTION"])
        self.assertIn("User reports", ns["EXTRACTION"]["filters"])
        self.assertEqual(ns["MONTH_COVERAGE"], {})
        self.assertTrue(all(value.strip() for value in ns["RESEARCHER_REVIEW"].values()))
        self.assertFalse(ns["RESEARCHER_REVIEW_CONFIRMED"])
        self.assertFalse(ns["phase_complete"])
        self.assertFalse(ns["TABLES"]["researcher_review"].REVIEWED.any())
        self.assertIn("Observed findings", ns["report_text"])
        self.assertNotIn("Extraction metadata missing: filters", ns["report_text"])
        self.assertNotIn("extraction_date", ns["report_text"])
        ns["RESEARCHER_REVIEW_CONFIRMED"] = True
        exec("".join(self.notebook["cells"][20]["source"]), ns)
        exec("".join(self.notebook["cells"][22]["source"]), ns)
        self.assertTrue(ns["phase_complete"])
        self.assertTrue(ns["TABLES"]["researcher_review"].REVIEWED.all())
        self.assertTrue(ns["profiles"].ORDERCOUNT.isna().all())
        # A separate, invented confirmation enables covered measures, not unknown statuses.
        ns["MONTH_COVERAGE"] = {m.strftime("%Y-%m-%d"): "covered"
                                for m in self.pd.date_range("2024-01-01", "2025-12-01", freq="MS")}
        ns["EXTRACTION"]["coverage_evidence"] = "Invented fixture confirms complete coverage"
        for index in [13, 15, 18, 20, 22]:
            exec("".join(self.notebook["cells"][index]["source"]), ns)
        profiles = ns["profiles"]
        known_status = profiles.UNRESOLVED_ORDERCOUNT.eq(0)
        self.assertTrue(profiles.COVERAGE.eq("covered").all())
        self.assertTrue(profiles.loc[known_status, "ORDERCOUNT"].notna().all())
        zero = known_status & profiles.ELIGIBLE_ORDERCOUNT.eq(0)
        self.assertTrue(zero.any())
        self.assertTrue(profiles.loc[zero, "ORDERCOUNT"].eq(0).all())
        self.assertTrue(profiles.loc[zero, "TOTALORDERNETVALUE"].eq(0).all())
        self.assertTrue(profiles.loc[zero, "AVGORDERNETVALUE"].isna().all())
        self.assertTrue(profiles.loc[~known_status, "ORDERCOUNT"].isna().all())
        self.assertNotIn("Some months lack complete coverage", ns["report_text"])


if __name__ == "__main__":
    unittest.main()
