"""Encoding and line-ending regressions for the report-rewriting tools.

A report may hold non-ASCII text (Polish letters, star ratings) and either
line-ending sequence. Rewriting it must read and write UTF-8 regardless of
the platform's default encoding and keep the file's existing sequence.
"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def load_script(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_").removesuffix(".py"), SCRIPTS / name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReformatReportTests(unittest.TestCase):
    def test_non_ascii_crlf_report_survives_a_non_utf8_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.md"
            report.write_bytes("# Raport ★★★\r\n\r\nZażółć gęślą jaźń.\r\n".encode("utf-8"))
            env = {**os.environ, "PYTHONUTF8": "0", "PYTHONIOENCODING": "utf-8"}
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "reformat-report.py"), str(report)],
                capture_output=True, encoding="utf-8", errors="replace", env=env, timeout=60,
            )
            self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            data = report.read_bytes()
            self.assertNotIn(b"\n", data.replace(b"\r\n", b""), "a bare LF appeared in a CRLF report")
            self.assertIn("Zażółć", data.decode("utf-8"))


class SpliceTableTests(unittest.TestCase):
    def test_splice_keeps_lf_report_lf(self):
        tables = load_script("render-tables.py")
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.md"
            report.write_bytes(b"# Report\n\n## Scores\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\nTail.\n")
            changed = tables.splice_table(report, r"^## Scores", "| A | B |\n|---|---|\n| 3 | 4 |\n")
            self.assertTrue(changed)
            data = report.read_bytes()
            self.assertNotIn(b"\r\n", data)
            self.assertIn(b"| 3 | 4 |", data)


if __name__ == "__main__":
    unittest.main()
