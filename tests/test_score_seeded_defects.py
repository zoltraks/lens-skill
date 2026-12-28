"""Contract tests for scripts/score-seeded-defects.py."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tests import ROOT, load_script

MANIFEST = ROOT / "evals" / "fixtures" / "seeded-defects" / "manifest.json"


def sidecar(findings):
    return {"schema": "lens-findings/1", "findings": findings}


def finding(fid, status="Open", path=None, line=None, end_line=None):
    row = {"id": fid, "status": status}
    if path is not None:
        row["locator"] = {"path": path, "line": line}
        if end_line is not None:
            row["locator"]["end_line"] = end_line
    return row


class TestScoreSeededDefects(unittest.TestCase):
    def setUp(self):
        self.scorer = load_script("score-seeded-defects.py")
        self.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_manifest_defects_have_valid_locators(self):
        for defect in self.manifest["defects"]:
            self.assertIsInstance(defect.get("line"), int)
            self.assertGreater(defect["line"], 0)
            end = defect.get("end_line", defect["line"])
            self.assertGreaterEqual(end, defect["line"])
            self.assertIsInstance(defect.get("path"), str)
            self.assertTrue(defect["path"])

    def test_full_match_is_perfect_recall_and_precision(self):
        defects = self.manifest["defects"]
        findings = [
            finding("FND-001", path=d["path"], line=d["line"], end_line=d.get("end_line", d["line"]))
            for d in defects[:4]
        ]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, defects)
        self.assertEqual(result["true_positives"], 4)
        self.assertEqual(result["false_positives"], 0)
        self.assertEqual(result["false_negatives"], len(defects) - 4)
        self.assertEqual(result["recall"], 4 / len(defects))
        self.assertEqual(result["precision"], 1.0)

    def test_path_overlap_matches_on_any_shared_line(self):
        defect = dict(self.manifest["defects"][0])
        findings = [
            # Ends at the defect's first line - one shared line.
            finding("FND-001", path=defect["path"], line=defect["line"] - 1, end_line=defect["line"]),
            # Starts at the defect's last line - one shared line.
            finding("FND-002", path=defect["path"], line=defect.get("end_line", defect["line"]), end_line=defect.get("end_line", defect["line"]) + 1),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, [defect])
        self.assertEqual(result["true_positives"], 1)
        self.assertEqual(result["false_positives"], 1)

    def test_path_mismatch_is_false_positive(self):
        defects = self.manifest["defects"]
        findings = [finding("FND-001", path="other/file.js", line=1)]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, defects)
        self.assertEqual(result["true_positives"], 0)
        self.assertEqual(result["false_positives"], 1)
        self.assertEqual(result["false_negatives"], len(defects))

    def test_null_locator_is_false_positive(self):
        defects = self.manifest["defects"]
        findings = [finding("FND-001")]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, defects)
        self.assertEqual(result["true_positives"], 0)
        self.assertEqual(result["false_positives"], 1)

    def test_rejected_rows_are_excluded(self):
        defects = self.manifest["defects"]
        findings = [
            finding("FND-001", status="Rejected", path=defects[0]["path"], line=defects[0]["line"]),
            finding("FND-002", status="Open", path=defects[1]["path"], line=defects[1]["line"]),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, defects)
        self.assertEqual(result["true_positives"], 1)
        self.assertEqual(result["false_positives"], 0)
        self.assertEqual(result["scored_findings"], 1)

    def test_duplicate_detection_is_one_true_positive_one_false_positive(self):
        defect = dict(self.manifest["defects"][0])
        findings = [
            finding("FND-001", path=defect["path"], line=defect["line"]),
            finding("FND-002", path=defect["path"], line=defect["line"]),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, [defect])
        self.assertEqual(result["true_positives"], 1)
        self.assertEqual(result["false_positives"], 1)
        self.assertEqual(result["false_negatives"], 0)

    def test_leading_subject_prefix_normalizes(self):
        defect = dict(self.manifest["defects"][0])
        findings = [finding("FND-001", path="subject/" + defect["path"], line=defect["line"])]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score(findings, [defect])
        self.assertEqual(result["true_positives"], 1)
        self.assertEqual(result["false_positives"], 0)

    def test_empty_sidecar_is_all_false_negatives(self):
        defects = self.manifest["defects"]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar([])), encoding="utf-8")
            code = self.scorer.main([str(target), "--manifest", str(MANIFEST)])
        self.assertEqual(code, 0)
        result = self.scorer.score([], defects)
        self.assertEqual(result["true_positives"], 0)
        self.assertEqual(result["false_positives"], 0)
        self.assertEqual(result["false_negatives"], len(defects))
        self.assertEqual(result["recall"], 0.0)
        self.assertEqual(result["precision"], 0.0)

    def test_usage_errors_exit_nonzero(self):
        self.assertEqual(self.scorer.main(["nonexistent.json", "--manifest", str(MANIFEST)]), 1)
        self.assertEqual(self.scorer.main([str(MANIFEST), "--manifest", str(MANIFEST)]), 1)

    def test_json_emits_measurement(self):
        defects = self.manifest["defects"]
        findings = [finding("FND-001", path=defects[0]["path"], line=defects[0]["line"])]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "HUNT-1.0-findings.json"
            target.write_text(json.dumps(sidecar(findings)), encoding="utf-8")
            self.assertEqual(
                self.scorer.main([str(target), "--manifest", str(MANIFEST), "--json"]),
                0,
            )
        # main returns the exit code; capture stdout via re-run is not supported,
        # so instead verify score() shape directly.
        result = self.scorer.score(findings, defects)
        for key in ("true_positives", "false_positives", "false_negatives", "recall", "precision"):
            self.assertIn(key, result)
        self.assertIsInstance(result["recall"], float)
        self.assertIsInstance(result["precision"], float)


if __name__ == "__main__":
    unittest.main()
