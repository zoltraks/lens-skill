"""End-to-end tests for the reference pipeline in `assets/history-pipeline/`."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import SCRIPTS

PIPELINE = SCRIPTS.parent / "assets" / "history-pipeline"
STAGES = ("extract_git.py", "extract_docs.py", "build_history.py")


def git(repo: Path, *args: str) -> None:
    env = dict(os.environ, GIT_AUTHOR_NAME="Example Author", GIT_AUTHOR_EMAIL="a@example.com",
               GIT_COMMITTER_NAME="Example Author", GIT_COMMITTER_EMAIL="a@example.com")
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


def commit(repo: Path, files: dict[str, str], message: str, date: str) -> None:
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message, "--date", date)


def make_repo(root: Path) -> Path:
    """A service whose version starts in a sub-package and later moves to the root manifest."""
    repo = root / "service"
    repo.mkdir()
    git(repo, "init", "-q")
    commit(repo, {"server/package.json": json.dumps({"version": "1.0.0", "dependencies":
                                                     {"left-pad": "1.0.0"}}),
                  "server/src/app.ts": "export const a = 1;\n",
                  "README.md": "# Service\n\nAn example service.\n"},
           "feat: initial service", "2025-01-01T10:00:00")
    commit(repo, {"server/src/app.ts": "export const a = 2;\n",
                  "docs/change/1.0.0/change-a.md": "# Change A\n\n**Type:** Fix\n\n## Summary\n\n"
                                                   "Fixes the first value.\n"},
           "fix: correct the value", "2025-01-05T10:00:00")
    commit(repo, {"server/package.json": json.dumps({"version": "1.1.0", "dependencies":
                                                     {"left-pad": "1.1.0"}})},
           "chore(release): bump the version to 1.1.0", "2025-01-10T10:00:00")
    commit(repo, {"package.json": json.dumps({"version": "1.2.0", "author": "Example Author",
                                                     "license": "MIT"}),
                  "server/src/app.test.ts": "test('a', () => {});\n"},
           "chore(release): move the version to the root and bump to 1.2.0",
           "2025-02-01T10:00:00")
    commit(repo, {"server/src/app.ts": "export const a = 3;\n",
                  "docs/plan/1.2.0/plan-b.md": "# Plan B\n\nThe rollout completed.\n",
                  "docs/implementation/1.2.0/implementation-plan-b.md":
                      "# Implementation Plan B\n\nOutcome landed.\n",
                  "docs/milestones/first-freeze.md": "# Milestone API Freeze Complete\n\n"
                                                   "## Summary\n\nThe objective is complete.\n",
                  "docs/review/review-a.md": "# Review A\n\n**Verdict:** Pass\n\n"
                                           "| Subject Version | 1.2.0 |\n",
                  "LOG.md": "# Changes\n\n## Version 1.2.0\n\n"
                                  "- **Next value**: rollout completed.\n"},
           "feat: next value", "2025-02-05T10:00:00")
    git(repo, "tag", "v1.2.0")
    return repo


def run_pipeline(root: Path, repo: Path, name: str, **config) -> dict:
    workspace = root / name
    scripts = workspace / "gathering" / "scripts"
    scripts.mkdir(parents=True)
    for script in ("common.py", *STAGES):
        shutil.copy(PIPELINE / script, scripts / script)
    (workspace / "gathering" / "config.json").write_text(
        json.dumps({"repo": str(repo), "ref": "HEAD", "prior": "gathering/out/none.json",
                    "categories": [{"id": c, "label": c, "color": "#94a3b8",
                                    "order": 140 if c == "implementation" else n * 10}
                                   for n, c in enumerate(["release", "feature", "fix", "chore",
                                                          "change", "merge", "dependency",
                                                          "plan", "docs", "test",
                                                          "implementation"])],
                    **config}), encoding="utf-8")
    for stage in STAGES:
        result = subprocess.run([sys.executable, stage], cwd=scripts, capture_output=True,
                                text=True, timeout=120)
        if result.returncode:
            raise AssertionError(result.stderr)
    return json.loads((workspace / "out" / "history.json").read_text(encoding="utf-8"))


class HistoryPipelineTests(unittest.TestCase):
    def test_full_run_follows_a_moving_version_manifest(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            data = run_pipeline(root, make_repo(root), "full")
            self.assertEqual([v["version"] for v in data["versions"]], ["1.0.0", "1.1.0", "1.2.0"])
            self.assertEqual(data["versions"][-1]["kind"], "developing")
            self.assertEqual(data["project"]["authors"], ["Example Author"])
            self.assertEqual(data["project"]["license"], "MIT")
            first = data["versions"][0]
            self.assertTrue(data["versions"][1]["summary"].startswith("1 commit over 0 days, "))
            aspects = first["metrics"]["aspects"]
            self.assertEqual(aspects["testability"]["summary"],
                             "test/source ratio 0.0, no test files, no cases")
            self.assertIn("no god files", aspects["maintainability"]["summary"])
            self.assertEqual(aspects["problems"]["summary"], "no findings, 1 fix commit")
            self.assertEqual(data["versions"][1]["metrics"]["aspects"]["problems"]["summary"],
                             "no findings, no fix commits")
            refs = [e.get("ref") for v in data["versions"] for e in v["events"]]
            self.assertIn("docs/change/1.0.0/change-a.md", refs)
            change = next(e for e in data["versions"][0]["events"]
                          if e.get("ref") == "docs/change/1.0.0/change-a.md")
            self.assertEqual(change["type"], "fix")
            milestones = [e for v in data["versions"] for e in v["events"]
                          if e["type"] == "milestone"]
            self.assertTrue(any(e["title"] == "Release v1.2.0" and
                                e["milestone"]["basis"] == ["tag"] for e in milestones))
            self.assertTrue(any(e["title"] == "Milestone API Freeze Complete" and
                                e["milestone"]["state"] == "reached" for e in milestones))
            self.assertTrue(any(e["title"] == "Review milestone: Review A" and
                                e["milestone"]["kind"] == "review" for e in milestones))
            self.assertFalse(any(e["title"].startswith("Objective milestone:") for e in milestones))
            entry = next(c for c in data["categories"] if c["id"] == "milestone")
            self.assertEqual((entry["color"], entry["order"]), ("#fab005", 100))
            detail = data["versions"][-1]["categoryDetail"]["milestone"]
            self.assertEqual(detail["events"], len([e for e in data["versions"][-1]["events"]
                                                    if e["type"] == "milestone"]))
            self.assertIn("release", detail["facts"]["kinds"])
            log_items = data["versions"][-1]["log_items"]
            sources = {item["source"] for item in log_items}
            self.assertIn("changelog", sources)
            self.assertIn("commit", sources)
            self.assertIn("implementation", sources)
            self.assertTrue(all(item.get("sha") or item.get("ref") for item in log_items))
            self.assertNotIn("changelog_items", data["versions"][-1])
            log_detail = data["versions"][-1]["categoryDetail"]["log"]
            self.assertEqual(log_detail["facts"]["items"], len(log_items))
            self.assertIn("commit", log_detail["facts"]["sources"])
            self.assertNotIn("events", log_detail)
            validate = subprocess.run([sys.executable, str(SCRIPTS / "validate-history.py"),
                                       str(root / "full" / "out" / "history.json")],
                                      capture_output=True, text=True)
            self.assertEqual(validate.returncode, 0, validate.stdout + validate.stderr)

    def test_broad_inference_promotes_completion_records(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            data = run_pipeline(root, make_repo(root), "broad", milestone_inference="broad")
            milestones = [e for v in data["versions"] for e in v["events"]
                          if e["type"] == "milestone"]
            objective = next(e for e in milestones if e["title"] == "Objective milestone: Plan B")
            self.assertEqual(objective["milestone"]["kind"], "objective")
            self.assertEqual(objective["milestone"]["confidence"], "medium")
            implementation = next(e for e in milestones
                                  if e["title"] == "Objective milestone: Implementation Plan B")
            self.assertEqual(implementation["milestone"]["kind"], "objective")
            self.assertEqual(implementation["milestone"]["state"], "reached")

    def test_off_inference_preserves_only_explicit_milestones(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            data = run_pipeline(root, make_repo(root), "off", milestone_inference="off")
            milestones = [e for v in data["versions"] for e in v["events"]
                          if e["type"] == "milestone"]
            self.assertEqual([e["title"] for e in milestones], ["Milestone API Freeze Complete"])

    def test_configured_boundaries_close_explicit_version_eras(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            repo = make_repo(root)
            shas = subprocess.check_output(
                ["git", "-C", str(repo), "log", "--reverse", "--format=%H"],
                text=True).split()
            boundaries = [{"version": "2.0.0", "sha": shas[0]},
                          {"version": "2.1.0", "sha": shas[2]},
                          {"version": "2.2.0", "sha": shas[3]}]
            data = run_pipeline(root, repo, "configured", version_boundaries=boundaries)
            self.assertEqual([v["version"] for v in data["versions"]],
                             ["2.0.0", "2.1.0", "2.2.0", "current"])
            self.assertEqual([v["commit_span"] for v in data["versions"]],
                             [[0, 0], [1, 2], [3, 3], [4, 4]])
            self.assertEqual([v["kind"] for v in data["versions"]],
                             ["release", "release", "release", "developing"])
            validate = subprocess.run([sys.executable, str(SCRIPTS / "validate-history.py"),
                                       str(root / "configured" / "out" / "history.json")],
                                      capture_output=True, text=True)
            self.assertEqual(validate.returncode, 0, validate.stdout + validate.stderr)

    def test_open_version_overrides_the_current_label(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            repo = make_repo(root)
            shas = subprocess.check_output(
                ["git", "-C", str(repo), "log", "--reverse", "--format=%H"],
                text=True).split()
            data = run_pipeline(root, repo, "override",
                                version_boundaries=[{"version": "2.0.0", "sha": shas[0]},
                                                    {"version": "2.1.0", "sha": shas[2]}],
                                open_version="next")
            self.assertEqual([v["version"] for v in data["versions"]],
                             ["2.0.0", "2.1.0", "next"])
            self.assertEqual(data["versions"][-1]["kind"], "developing")

    def test_a_head_on_the_last_boundary_has_no_open_era(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            repo = make_repo(root)
            shas = subprocess.check_output(
                ["git", "-C", str(repo), "log", "--reverse", "--format=%H"],
                text=True).split()
            data = run_pipeline(root, repo, "tagged-head",
                                version_boundaries=[{"version": "2.0.0", "sha": shas[0]},
                                                    {"version": "2.1.0", "sha": shas[-1]}])
            self.assertEqual([v["version"] for v in data["versions"]], ["2.0.0", "2.1.0"])
            self.assertEqual([v["kind"] for v in data["versions"]], ["release", "release"])

    def test_from_version_output_splices_onto_the_prior_dataset(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            repo = make_repo(root)
            prior = run_pipeline(root, repo, "prior")
            prior["view"] = {"layout": "islands", "theme": "dark", "palette": "green"}
            (root / "prior.json").write_text(json.dumps(prior), encoding="utf-8")
            tail = run_pipeline(root, repo, "tail", from_version="1.2.0")
            self.assertEqual([v["version"] for v in tail["versions"]], ["1.2.0"])
            merged = subprocess.run(
                [sys.executable, str(SCRIPTS / "continue-history.py"), "merge", "--prior",
                 str(root / "prior.json"), "--update", str(root / "tail" / "out" / "history.json"),
                 "--out", str(root / "continued.json")], capture_output=True, text=True)
            self.assertEqual(merged.returncode, 0, merged.stderr)
            data = json.loads((root / "continued.json").read_text(encoding="utf-8"))
            self.assertEqual([v["version"] for v in data["versions"]], ["1.0.0", "1.1.0", "1.2.0"])
            self.assertEqual(data["view"]["palette"], "green")


if __name__ == "__main__":
    unittest.main()
