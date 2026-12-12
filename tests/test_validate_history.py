"""Contract tests for the dataset validator in `scripts/validate-history.py`."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import SCRIPTS


def _dataset() -> dict:
    return {
        "schema": 2,
        "project": {"name": "example-service", "head": "abc123", "commits": 1,
                    "span": {"from": "2026-01-01", "to": "2026-01-02"},
                    "grouping": "version"},
        "categories": [
            {"id": "release", "label": "Releases", "color": "#c0c8d4", "order": -10},
            {"id": "fix", "label": "Fixes", "color": "#e64980", "order": 30},
            {"id": "changelog", "label": "Changelog", "color": "#69db7c", "order": 350},
        ],
        "versions": [
            {"version": "1.0.0", "kind": "release",
             "stats": {"loc": {"total": 10}},
             "metrics": {"days": 1},
             "events": [{"type": "fix", "title": "a fix", "date": "2026-01-01",
                         "sha": "abc123"}],
             "eventCounts": {"fix": 1},
             "changelog_items": [{"subject": "1.0.0", "text": "initial"}]},
        ],
    }


class TestValidateHistory(unittest.TestCase):
    def _run(self, data):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        f = Path(tmp.name) / "history.json"
        f.write_text(json.dumps(data), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "validate-history.py"), str(f)],
            capture_output=True, text=True)

    def test_clean_dataset_passes(self):
        result = self._run(_dataset())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK:", result.stdout)

    def _with_open_era(self, label="current", kind="developing"):
        data = _dataset()
        data["versions"].append({"version": label, "kind": kind,
                                 "stats": {"loc": {"total": 12}}, "metrics": {"days": 1},
                                 "events": [], "eventCounts": {}})
        return data

    def test_open_era_label_passes_on_the_last_developing_version(self):
        result = self._run(self._with_open_era())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_open_era_label_on_a_release_fails(self):
        result = self._run(self._with_open_era(kind="release"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("reserved for the open developing era", result.stdout)

    def test_open_era_label_before_another_version_fails(self):
        data = self._with_open_era()
        data["versions"].append({"version": "1.1.0", "kind": "release",
                                 "stats": {"loc": {"total": 13}}, "metrics": {"days": 1},
                                 "events": [], "eventCounts": {}})
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("must be the last version before planned records", result.stdout)

    def test_two_open_eras_fail(self):
        data = self._with_open_era()
        data["versions"].append(dict(data["versions"][-1]))
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("only one open era is allowed", result.stdout)

    def test_changelog_items_without_registry_entry_fail(self):
        data = _dataset()
        data["categories"] = [c for c in data["categories"] if c["id"] != "changelog"]
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("'changelog' is not in the registry", result.stdout)

    def test_eventcounts_key_outside_registry_fails(self):
        data = _dataset()
        data["versions"][0]["events"].append(
            {"type": "ghost", "title": "spooky", "date": "2026-01-01", "sha": "def"})
        data["versions"][0]["eventCounts"] = {"fix": 1, "ghost": 1}
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("eventCounts key 'ghost' not in registry", result.stdout)


    def test_milestone_event_requires_valid_detail(self):
        data = _dataset()
        data["categories"].append({"id": "milestone", "label": "Milestones", "color": "#fab005",
                                   "order": 100})
        event = {"type": "milestone", "title": "Release 1.0.0", "date": "2026-01-01",
                 "sha": "abc123",
                 "milestone": {"kind": "release", "state": "reached", "confidence": "high",
                               "basis": ["tag"], "version": "1.0.0"}}
        data["versions"][0]["events"].append(event)
        data["versions"][0]["eventCounts"] = {"fix": 1, "milestone": 1}
        result = self._run(data)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        del event["milestone"]["basis"]
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("bad milestone basis", result.stdout)

    def test_log_items_require_log_registry_and_valid_sources(self):
        data = _dataset()
        data["categories"].append({"id": "log", "label": "Log", "color": "#69db7c", "order": 360})
        data["versions"][0]["log_items"] = [
            {"subject": "Initial implementation", "source": "implementation",
             "ref": "docs/implementation/1.0.0/implementation-initial.md"}]
        result = self._run(data)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        broken = json.loads(json.dumps(data))
        broken["versions"][0]["log_items"][0]["source"] = "guess"
        result = self._run(broken)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bad source", result.stdout)
        broken = json.loads(json.dumps(data))
        broken["categories"] = [c for c in broken["categories"] if c["id"] != "log"]
        result = self._run(broken)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("'log' is not in the registry", result.stdout)

    def test_milestone_detail_is_type_scoped(self):
        data = _dataset()
        data["versions"][0]["events"][0]["milestone"] = {"kind": "release"}
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("milestone detail on non-milestone event type", result.stdout)

    def test_duplicate_order_fails(self):
        data = _dataset()
        data["categories"][1]["order"] = -10
        result = self._run(data)
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate order", result.stdout)


if __name__ == "__main__":
    unittest.main()
