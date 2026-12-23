"""Verify archives of an invented Git repository, without LFS or network access."""

import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
import warnings
import zipfile


SCRIPT = Path(__file__).resolve().parents[1] / "verify_release_archive.py"


class ReleaseArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        self.environment = dict(os.environ, GIT_CONFIG_NOSYSTEM="1",
                                GIT_CONFIG_GLOBAL=os.devnull)
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Invented Test Author")
        self.git("config", "user.email", "invented@example.invalid")
        self.payload = {"README.md": b"# Invented release\n",
                        "tables/example.csv": b"id;value\n1;2\n",
                        "docs/spaced name.md": "# Erfunden: ä\n".encode()}
        self.lfs_content = self.payload["tables/example.csv"]
        self.pointer = (
            "version https://git-lfs.github.com/spec/v1\n"
            f"oid sha256:{hashlib.sha256(self.lfs_content).hexdigest()}\n"
            f"size {len(self.lfs_content)}\n"
        ).encode()
        for name, content in self.payload.items():
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(self.pointer if name.endswith(".csv") else content)
        self.git("add", ".")
        self.git("commit", "-m", "Invented release")
        self.commit = self.git("rev-parse", "HEAD").stdout.strip()
        self.git("tag", "v1.0.0")
        (self.root / "setup").mkdir()
        self.script = self.root / "setup/verify_release_archive.py"
        if SCRIPT.exists():
            shutil.copyfile(SCRIPT, self.script)

    def git(self, *args):
        return subprocess.run(
            ["git", "-c", "core.hooksPath=/dev/null", "-C", str(self.root), *args],
            env=self.environment, capture_output=True, text=True, check=True,
        )

    def archive(self, changes=None, *, kind="zip", prefix="github-root/", directories=()):
        payload = dict(self.payload)
        for name, content in (changes or {}).items():
            if content is None:
                payload.pop(name)
            else:
                payload[name] = content
        p = Path(self.temp.name) / ("release.zip" if kind == "zip" else "release.tar.gz")
        if kind == "zip":
            with zipfile.ZipFile(p, "w") as archive:
                for name, content in payload.items():
                    archive.writestr(prefix + name, content)
                for name in directories:
                    archive.writestr(prefix + name + "/", b"")
        else:
            with tarfile.open(p, "w:gz") as archive:
                for name, content in payload.items():
                    info = tarfile.TarInfo(prefix + name)
                    info.size = len(content)
                    archive.addfile(info, io.BytesIO(content))
                for name in directories:
                    info = tarfile.TarInfo(prefix + name)
                    info.type = tarfile.DIRTYPE
                    archive.addfile(info)
        return p

    def verify(self, path, *, ref="v1.0.0"):
        return subprocess.run(
            [sys.executable, "-B", str(self.script), "--archive", str(path), "--ref", ref],
            cwd=self.root, env=self.environment, capture_output=True, text=True,
        )

    def test_zip_and_tar_match_committed_files_and_expanded_lfs(self):
        # A dirty working tree must not redefine the tagged release.
        (self.root / "README.md").write_text("Uncommitted change")
        for kind, prefix in (("zip", "github-root/"), ("tar", "")):
            with self.subTest(kind=kind):
                result = self.verify(self.archive(kind=kind, prefix=prefix))
                self.assertEqual(result.returncode, 0, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["commit"], self.commit)
                self.assertEqual(report["files_verified"], 3)
                self.assertEqual(report["lfs_files_verified"], 1)

    def test_missing_extra_and_corrupt_files_are_rejected(self):
        for changes in (
            {"README.md": None}, {"unexpected.txt": b"unexpected"},
            {"README.md": b"# Invented releasX\n"},
            {"tables/example.csv": b"id;value\n1;9\n"},
            {"tables/example.csv": self.lfs_content + b"extra"},
        ):
            with self.subTest(changes=list(changes)):
                result = self.verify(self.archive(changes))
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_lfs_pointer_download_is_reported_as_missing_payload(self):
        result = self.verify(self.archive({"tables/example.csv": self.pointer}))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("LFS pointer", result.stderr)
        self.assertIn("tables/example.csv", result.stderr)

    def test_unsafe_duplicate_and_protected_entries_are_rejected_without_extraction(self):
        for name in ("../outside.txt", "/absolute.txt", "C:/outside.txt",
                     "github-root/../outside.txt", "github-root/README.md",
                     "github-root/data/data-prd/invented.csv",
                     "github-root/.env", "github-root/.git/config"):
            with self.subTest(name=name):
                p = self.archive()
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", UserWarning)
                    with zipfile.ZipFile(p, "a") as archive:
                        archive.writestr(name, b"invented")
                result = self.verify(p)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertFalse((Path(self.temp.name) / "outside.txt").exists())

    def test_archive_symlinks_are_rejected(self):
        p = self.archive()
        with zipfile.ZipFile(p, "a") as archive:
            info = zipfile.ZipInfo("github-root/symlink")
            info.create_system = 3
            info.external_attr = 0o120777 << 16
            archive.writestr(info, "README.md")
        self.assertEqual(self.verify(p).returncode, 1)

        p = self.archive(kind="tar")
        # Rewrite the fixture tar with a link instead of extracting anything.
        with tarfile.open(p, "w:gz") as archive:
            info = tarfile.TarInfo("github-root/link")
            info.type = tarfile.SYMTYPE
            info.linkname = "README.md"
            archive.addfile(info)
        self.assertEqual(self.verify(p).returncode, 1)

    def test_file_directory_collisions_are_rejected(self):
        for kind in ("zip", "tar"):
            for name in ("README.md", "README.md/child"):
                with self.subTest(kind=kind, directory=name):
                    result = self.verify(self.archive(kind=kind, directories=[name]))
                    self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_unavailable_ref_and_non_archive_input_fail_cleanly(self):
        result = self.verify(self.archive(), ref="not-a-release")
        self.assertEqual(result.returncode, 1)
        p = Path(self.temp.name) / "not-an-archive"
        p.write_bytes(b"not an archive")
        result = self.verify(p)
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)

    def test_protected_git_paths_are_rejected_before_comparing_contents(self):
        p = self.root / "data/data-prd/invented.txt"
        p.parent.mkdir(parents=True)
        p.write_bytes(b"invented fixture")
        self.git("add", ".")
        self.git("commit", "-m", "Invented forbidden path")
        result = self.verify(self.archive(), ref="HEAD")
        self.assertEqual(result.returncode, 1)
        self.assertIn("protected", result.stderr.lower())


if __name__ == "__main__":
    unittest.main()
