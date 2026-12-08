"""Verify portable Phase 1 paths with invented inputs in temporary checkouts."""

import json
import re
from urllib.parse import unquote
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest


NOTEBOOK = Path(__file__).resolve().parents[2] / "src/notebooks/001_F_phase_notebook.ipynb"


class Phase1PathTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))

    def definitions(self):
        namespace = {}
        for cell in self.notebook["cells"]:
            if set(cell.get("metadata", {}).get("tags", [])) & {"phase1-library", "phase1-tests"}:
                exec("".join(cell["source"]), namespace)
        return namespace

    def test_paths_and_caught_errors_do_not_include_checkout_location(self):
        ns = self.definitions()
        for prefix in ("/invented/workstation/checkout", "/another/person/checkout"):
            root = Path(prefix)
            target = root / "outputs/exports/phase1/current"
            self.assertEqual(ns["repository_path"](target, root), "outputs/exports/phase1/current")
            error = FileNotFoundError(f"Missing {root}/data/missing.parquet")
            self.assertEqual(ns["repository_error"](error, root), "Missing data/missing.parquet")
            with self.assertRaises(ValueError):
                ns["repository_path"](root / ".." / "outside", root)

    def test_invented_run_exports_relative_paths_and_keeps_working_report_link(self):
        ns = self.definitions()
        with tempfile.TemporaryDirectory(prefix="invented-checkout-") as temporary:
            root = Path(temporary)
            ns.update(CONFIG=SimpleNamespace(data_dir=root / "data/data-example", output_dir=root / "outputs/exports"),
                      src_path=root / "src")
            source = ns["src_path"] / "notebooks" / NOTEBOOK.name
            source.parent.mkdir(parents=True)
            source.write_text(json.dumps(self.notebook), encoding="utf-8")
            raw = ns["CONFIG"].data_dir / "raw"
            raw.mkdir(parents=True)
            for name, table in ns["synthetic_sources"]().items():
                table.to_parquet(raw / f"{ns['SOURCE_SPEC'][name][0]}.parquet", index=False)
            shown = []
            for index, cell in enumerate(self.notebook["cells"]):
                if cell["cell_type"] != "code" or index == 3:
                    continue
                ns["display"] = lambda *items: shown.extend(
                    item.data for item in items if isinstance(item, ns["Markdown"]))
                exec("".join(cell["source"]), ns)
                if index == 4:
                    ns.update(DATE_FORMAT="%Y-%m-%d", EVALUATION_FRACTION=.5,
                              OBSERVATION_START="2024-01-01", OBSERVATION_END="2026-01-01",
                              OBSERVATION_WINDOW_BASIS="Invented fixture interval", MONTH_COVERAGE={},
                              PRIOR_EXPOSURE="Invented structural-only exposure", RESEARCHER_REVIEW_CONFIRMED=False)
                    ns["EXTRACTION"]["coverage_evidence"] = None
            current = ns["artifact_directory"]
            report = (current / "phase1_report.md").read_text(encoding="utf-8")
            record = json.loads((current / "run_record.json").read_text(encoding="utf-8"))
            self.assertEqual(record["evidence_manifest_directory"], "data/data-example/interim/phase1_evidence/current")
            for text in [report, json.dumps(record), *shown]:
                self.assertNotIn(str(root), text)
            self.assertIn("Output directory: `outputs/exports/phase1/current`", "\n".join(shown))
            self.assertEqual((root / unquote(ns["report_link"])).resolve(), current / "phase1_report.md")
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', report):
                self.assertTrue(target.startswith("outputs/exports/phase1/current/"), target)
                self.assertTrue((root / unquote(target)).is_file(), target)
            self.assertTrue(ns["BEHAVIOUR_READY"])
            inventory = ns["pd"].read_parquet(current / "artifacts/artifact_manifest.parquet")
            for entry in inventory.itertuples():
                self.assertEqual(ns["sha256_file"](current / entry.FILE), entry.SHA256)
