"""Export invented notebooks only in isolated temporary repository trees."""

import ast
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import nbformat


SCRIPT = Path(__file__).resolve().parents[1] / "notebook_to_raw_python.py"


class NotebookMirrorTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "setup").mkdir()
        self.script = self.root / "setup/notebook_to_raw_python.py"
        shutil.copyfile(SCRIPT, self.script)
        self.notebooks = self.root / "src/notebooks"
        self.notebooks.mkdir(parents=True)

    def write_notebook(self, code):
        notebook = nbformat.v4.new_notebook(cells=[
            nbformat.v4.new_markdown_cell(
                "# Invented report\n\nMarkdown hard break.  \nNext line.\n\t \nEnd.",
                id="intro",
            ),
            nbformat.v4.new_code_cell(code, id="code"),
        ])
        path = self.notebooks / "fixture.ipynb"
        path.write_text(nbformat.writes(notebook), encoding="utf-8")
        return path

    def export(self, *args):
        result = subprocess.run(
            [sys.executable, "-B", str(self.script), *args],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return (self.root / "src/raw-notebooks/fixture_mirror.py").read_text(encoding="utf-8")

    def test_generated_comments_and_file_ending_have_no_whitespace_errors(self):
        source = 'raise RuntimeError("Export must not execute this cell")'
        notebook = self.write_notebook(source)
        original = notebook.read_bytes()
        for args in [("--file", "fixture.ipynb"), ("--all-files",)]:
            with self.subTest(args=args):
                mirror = self.export(*args)
                self.assertIn(source, mirror)
                self.assertIn("#\n", mirror)
                self.assertFalse(any(line.endswith((" ", "\t")) for line in mirror.splitlines()))
                self.assertTrue(mirror.endswith("\n"))
                self.assertFalse(mirror.endswith("\n\n"))
                self.assertEqual(notebook.read_bytes(), original)

    def test_multiline_strings_keep_significant_trailing_whitespace(self):
        source = (
            'payload = """first  \n# \nlast\t \n"""\n'
            'message = f"""item {2}  \n# \n"""\n'
        )
        notebook = self.write_notebook(source)
        original = notebook.read_bytes()
        mirror = self.export("--file", "fixture.ipynb")
        self.assertEqual(
            ast.dump(ast.parse(mirror), include_attributes=False),
            ast.dump(ast.parse(source), include_attributes=False),
        )
        self.assertEqual(notebook.read_bytes(), original)
