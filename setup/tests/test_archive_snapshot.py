"""Exercise snapshot copies only in isolated trees with invented files."""

import csv
import hashlib
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "archive_snapshot.py"


class ArchiveSnapshotTests(unittest.TestCase):
    def test_phase4_snapshot_targets_use_isolated_example_trees(self):
        for target in ('phase4-outputs','phase4-taxonomy'):
            with self.subTest(target=target):
                parent=self.fixture(target)
                result=self.run_script('--target',target)
                self.assertEqual(result.returncode,0,result.stderr)
                self.assertEqual((parent/'archive/nested/table.csv').read_bytes(),b'ID;VALUE\n0001;2.50\n')

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "setup").mkdir()
        self.script = self.root / "setup/archive_snapshot.py"
        if SCRIPT.exists():
            shutil.copyfile(SCRIPT, self.script)

    def run_script(self, *args):
        return subprocess.run([sys.executable, "-B", str(self.script), *args],
                              cwd=self.root, capture_output=True, text=True)

    def fixture(self, target="phase1-outputs", prd=False):
        if target.endswith("-outputs"):
            phase = target.removesuffix("-outputs")
            parent = self.root / "outputs" / (".exports" if prd else "exports") / phase
        elif target == "phase1-evidence":
            parent = self.root / "data" / ("data-prd" if prd else "data-example") / "interim/phase1_evidence"
        elif target == "phase2-quality":
            parent = self.root / "data" / ("data-prd" if prd else "data-example") / "processed/phase2_quality"
        elif target in ("phase3-evidence", "phase4-taxonomy", "phase5-classification"):
            folder = {"phase3-evidence": "phase3_evidence", "phase4-taxonomy": "phase4_taxonomy",
                      "phase5-classification": "phase5_classification"}[target]
            parent = self.root / "data" / ("data-prd" if prd else "data-example") / f"processed/{folder}"
        else:
            raise ValueError(f"Unknown invented-fixture target: {target}")
        current = parent / "current"
        current.mkdir(parents=True)
        (current / "record.json").write_text('{"fixture":true}\n')
        (current / "nested").mkdir()
        (current / "nested/table.csv").write_bytes(b'ID;VALUE\n0001;2.50\n')
        return parent

    def load_module(self):
        spec = importlib.util.spec_from_file_location("snapshot_fixture", self.script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_archived_report_uses_its_own_root_links_and_valid_manifest(self):
        import pyarrow as pa
        import pyarrow.parquet as pq
        parent = self.fixture()
        current = parent / "current"
        prefix = "outputs/exports/phase1/current/"
        (current / "phase1_report.md").write_text(f"# Invented report\n[Table]({prefix}nested/table.csv)\n")
        rows = [dict(FILE=f.relative_to(current).as_posix(), KIND="fixture",
                     BYTES=f.stat().st_size, SHA256=hashlib.sha256(f.read_bytes()).hexdigest())
                for f in current.rglob("*") if f.is_file()]
        (current / "artifacts").mkdir()
        pq.write_table(pa.Table.from_pylist(rows), current / "artifacts/artifact_manifest.parquet")
        with (current / "artifacts/artifact_manifest.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter=";")
            writer.writeheader()
            writer.writerows(rows)
        (current / "artifacts/artifact_manifest.schema.json").write_text("[]")
        module = self.load_module()
        before = module.tree_signature(current)
        result = self.run_script("--target", "phase1-outputs")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(module.tree_signature(current), before)
        archive = parent / "archive"
        self.assertIn("outputs/exports/phase1/archive/nested/table.csv", (archive / "phase1_report.md").read_text())
        self.assertEqual((archive / "nested/table.csv").read_bytes(), (current / "nested/table.csv").read_bytes())
        manifest = pq.read_table(archive / "artifacts/artifact_manifest.parquet")
        with (archive / "artifacts/artifact_manifest.csv").open(newline="") as stream:
            csv_rows = list(csv.DictReader(stream, delimiter=";"))
        for entry, csv_entry in zip(manifest.to_pylist(), csv_rows, strict=True):
            self.assertEqual(hashlib.sha256((archive / entry["FILE"]).read_bytes()).hexdigest(), entry["SHA256"])
            self.assertEqual((archive / entry["FILE"]).stat().st_size, entry["BYTES"])
            self.assertEqual({key: str(value) for key, value in entry.items()}, csv_entry)

        before_archive = module.tree_signature(archive)
        report = current / "phase1_report.md"
        report.write_text(report.read_text() + "Changed without updating manifest.\n")
        failed = self.run_script("--target", "phase1-outputs", "--overwrite")
        self.assertNotEqual(failed.returncode, 0)
        self.assertEqual(module.tree_signature(archive), before_archive)

    def test_explicit_target_and_data_free_help(self):
        result = self.run_script("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        for args in [[], ["--target", "other"]]:
            self.assertNotEqual(self.run_script(*args).returncode, 0)
        self.assertFalse((self.root / "outputs").exists())
        self.assertFalse((self.root / "data").exists())

    def test_copy_all_targets_and_profiles_preserves_current(self):
        for target in ["phase1-outputs", "phase1-evidence", "phase2-outputs", "phase2-quality",
                       "phase3-outputs", "phase3-evidence", "phase5-outputs", "phase5-classification"]:
            for prd in [False, True]:
                with self.subTest(target=target, prd=prd):
                    parent = self.fixture(target, prd)
                    result = self.run_script("--target", target, *(["--prd"] if prd else []))
                    self.assertEqual(result.returncode, 0, result.stderr)
                    for file in ["record.json", "nested/table.csv"]:
                        self.assertEqual((parent / "current" / file).read_bytes(),
                                         (parent / "archive" / file).read_bytes())

    def test_later_phase_reports_rebase_assets_and_preserve_canonical_links(self):
        import pyarrow as pa
        import pyarrow.parquet as pq

        for phase, prd in [(phase, prd) for phase in (2, 3, 4, 5) for prd in (False, True)]:
            with self.subTest(phase=phase, prd=prd):
                parent = self.fixture(f"phase{phase}-outputs", prd)
                current = parent / "current"
                prefix = current.relative_to(self.root).as_posix() + "/"
                canonical = "data/data-example/processed/001_customer_monthly_profiles.parquet"
                report = current / f"phase{phase}_report.md"
                report.write_text(f"# Invented Phase {phase}\n[Table]({prefix}nested/table.csv)\n[Profiles]({canonical})\n")
                entries = [dict(FILE=f.relative_to(current).as_posix(), KIND="fixture",
                                BYTES=f.stat().st_size, SHA256=hashlib.sha256(f.read_bytes()).hexdigest())
                           for f in current.rglob("*") if f.is_file()]
                (current / "artifacts").mkdir()
                table = pa.Table.from_pylist(entries)
                pq.write_table(table, current / "artifacts/artifact_manifest.parquet")
                with (current / "artifacts/artifact_manifest.csv").open("w", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=table.column_names, delimiter=";")
                    writer.writeheader()
                    writer.writerows(entries)
                before = self.load_module().tree_signature(current)
                result = self.run_script("--target", f"phase{phase}-outputs", *(["--prd"] if prd else []))
                self.assertEqual(result.returncode, 0, result.stderr)
                archive = parent / "archive"
                archived_text = (archive / f"phase{phase}_report.md").read_text()
                self.assertIn(prefix.replace("/current/", "/archive/") + "nested/table.csv", archived_text)
                self.assertIn(canonical, archived_text)
                self.assertNotIn(prefix, archived_text)
                self.assertEqual(self.load_module().tree_signature(current), before)
                archived_entries = pq.read_table(archive / "artifacts/artifact_manifest.parquet").to_pylist()
                with (archive / "artifacts/artifact_manifest.csv").open(newline="") as stream:
                    csv_entries = list(csv.DictReader(stream, delimiter=";"))
                for entry, csv_entry in zip(archived_entries, csv_entries, strict=True):
                    payload = archive / entry["FILE"]
                    self.assertEqual(payload.stat().st_size, entry["BYTES"])
                    self.assertEqual(hashlib.sha256(payload.read_bytes()).hexdigest(), entry["SHA256"])
                    self.assertEqual({key: str(value) for key, value in entry.items()}, csv_entry)
                archive_before = self.load_module().tree_signature(archive)
                report.write_text(report.read_text() + "Invented unmanifested change\n")
                failed = self.run_script("--target", f"phase{phase}-outputs", "--overwrite", *(["--prd"] if prd else []))
                self.assertNotEqual(failed.returncode, 0)
                self.assertEqual(self.load_module().tree_signature(archive), archive_before)

    def test_existing_archive_requires_overwrite_and_replaces_whole_tree(self):
        parent = self.fixture()
        archive = parent / "archive"
        archive.mkdir()
        (archive / "old.txt").write_text("old snapshot")
        self.assertNotEqual(self.run_script("--target", "phase1-outputs").returncode, 0)
        self.assertEqual((archive / "old.txt").read_text(), "old snapshot")
        result = self.run_script("--target", "phase1-outputs", "--overwrite")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((archive / "old.txt").exists())
        self.assertTrue((archive / "nested/table.csv").exists())

    def test_missing_empty_and_symlinked_sources_are_rejected(self):
        self.assertNotEqual(self.run_script("--target", "phase1-outputs").returncode, 0)
        parent = self.fixture()
        shutil.rmtree(parent / "current")
        (parent / "current/empty").mkdir(parents=True)
        self.assertNotEqual(self.run_script("--target", "phase1-outputs").returncode, 0)
        outside = self.root / "outside.txt"
        outside.write_text("do not follow")
        (parent / "current/link").symlink_to(outside)
        self.assertNotEqual(self.run_script("--target", "phase1-outputs").returncode, 0)
        self.assertFalse((parent / "archive").exists())

    def test_symlinked_destination_and_ancestor_are_rejected(self):
        parent = self.fixture()
        elsewhere = self.root / "elsewhere"
        elsewhere.mkdir()
        (parent / "archive").symlink_to(elsewhere, target_is_directory=True)
        self.assertNotEqual(self.run_script("--target", "phase1-outputs", "--overwrite").returncode, 0)
        (parent / "archive").unlink()
        shutil.rmtree(parent)
        parent.symlink_to(elsewhere, target_is_directory=True)
        (elsewhere / "current").mkdir()
        (elsewhere / "current/file").write_text("x")
        self.assertNotEqual(self.run_script("--target", "phase1-outputs").returncode, 0)
        self.assertFalse((elsewhere / "archive").exists())

    def test_verification_failure_preserves_existing_archive(self):
        parent = self.fixture()
        (parent / "archive").mkdir()
        (parent / "archive/old.txt").write_text("preserved")
        module = self.load_module()
        original_copy = module.shutil.copytree

        def corrupt(source, destination, *args, **kwargs):
            result = original_copy(source, destination, *args, **kwargs)
            if Path(source) == parent / "current":
                (Path(destination) / "record.json").write_text("damaged")
            return result

        with patch.object(module.shutil, "copytree", side_effect=corrupt):
            with self.assertRaisesRegex(ValueError, "changed|verif|match"):
                module.archive_snapshot(parent, overwrite=True)
        self.assertEqual((parent / "archive/old.txt").read_text(), "preserved")

    def test_publish_failure_restores_previous_archive(self):
        parent = self.fixture()
        (parent / "archive").mkdir()
        (parent / "archive/old.txt").write_text("preserved")
        module = self.load_module()
        original_replace = Path.replace

        def fail_stage(path, target):
            if path.name == "snapshot":
                raise OSError("invented publication failure")
            return original_replace(path, target)

        with patch.object(Path, "replace", fail_stage):
            with self.assertRaises(OSError):
                module.archive_snapshot(parent, overwrite=True)
        self.assertEqual((parent / "archive/old.txt").read_text(), "preserved")

    def test_source_change_during_copy_preserves_existing_archive(self):
        parent = self.fixture()
        (parent / "archive").mkdir()
        (parent / "archive/old.txt").write_text("preserved")
        module = self.load_module()
        original_copy = module.shutil.copytree

        def mutate(source, destination, *args, **kwargs):
            result = original_copy(source, destination, *args, **kwargs)
            if Path(source) == parent / "current":
                (parent / "current/record.json").write_text("changed during copy")
            return result

        with patch.object(module.shutil, "copytree", side_effect=mutate):
            with self.assertRaisesRegex(ValueError, "changed"):
                module.archive_snapshot(parent, overwrite=True)
        self.assertEqual((parent / "archive/old.txt").read_text(), "preserved")


if __name__ == "__main__":
    unittest.main()
