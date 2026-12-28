#!/usr/bin/env python3
"""Score a Lens findings sidecar against the seeded-defects fixture manifest.

Reads a lens-findings/1 sidecar and the seeded-defects fixture manifest,
matches exported findings to planted defects one-to-one, and reports
recall and precision for the hunt-style evaluation.

Usage:
    python3 scripts/score-seeded-defects.py path/to/HUNT-1.0-findings.json \
        --manifest evals/fixtures/seeded-defects/manifest.json [--json]

Exit 0 when scoring completes, 1 on input, parse, or usage errors.

Standard library only. Python 3.10+.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

SCHEMA = "lens-findings/1"
FIXTURE_SUBJECT_PREFIX = "subject/"


def line_range(locator: Optional[dict]) -> Optional[tuple[int, int]]:
    """Return the inclusive one-based line range of a locator, or None."""
    if not isinstance(locator, dict):
        return None
    start = locator.get("line")
    if not isinstance(start, int) or isinstance(start, bool) or start <= 0:
        return None
    end = locator.get("end_line")
    if not isinstance(end, int) or isinstance(end, bool):
        end = start
    if end < start:
        return None
    return start, end


def normalize_path(value: Optional[str]) -> Optional[str]:
    """Normalize a locator path to subject-relative form.

    A leading `subject/` prefix, when present, is stripped so both
    subject-relative and rooted locator paths compare against the manifest.
    """
    if not isinstance(value, str) or not value.strip():
        return None
    value = value.strip()
    if value.startswith(FIXTURE_SUBJECT_PREFIX):
        value = value[len(FIXTURE_SUBJECT_PREFIX):]
    return value or None


def overlaps(a: Optional[tuple[int, int]], b: Optional[tuple[int, int]]) -> bool:
    """True when two inclusive line ranges share at least one line."""
    if a is None or b is None:
        return False
    return max(a[0], b[0]) <= min(a[1], b[1])


def overlap_lines(a: Optional[tuple[int, int]], b: Optional[tuple[int, int]]) -> int:
    """Count the shared lines of two inclusive line ranges."""
    if a is None or b is None:
        return 0
    start = max(a[0], b[0])
    end = min(a[1], b[1])
    if start > end:
        return 0
    return end - start + 1


def load_json(path: Path, label: str):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"score-seeded-defects: cannot parse {label} {path}: {exc}", file=sys.stderr)
        return None


def matches(finding: dict, defect: dict) -> bool:
    """True when a scored finding is located on the defect's path and range."""
    if normalize_path(finding.get("locator", {}).get("path")) != defect.get("path"):
        return False
    return overlaps(
        line_range(finding.get("locator")),
        (defect.get("line"), defect.get("end_line")),
    )


def score(findings: list, defects: list):
    """Match scored findings to defects one-to-one and report the counts.

    Matching is greedy in descending shared-line count, with ties broken by
    finding order and then defect id. A defect or finding is consumed at most
    once, so a duplicate report of the same defect is one true positive and
    one false positive. Findings without a usable locator cannot match and are
    false positives. Rows whose status is `Rejected` are excluded.
    """
    scored = [
        (index, finding)
        for index, finding in enumerate(findings)
        if finding.get("status") != "Rejected"
    ]

    used_finding: set[int] = set()
    used_defect: set[int] = set()
    matched_pairs: list[tuple[int, int, int]] = []

    candidate_pairs = []
    for f_position, (_original_index, finding) in enumerate(scored):
        for d_index, defect in enumerate(defects):
            if matches(finding, defect):
                candidate_pairs.append((f_position, d_index, f_position, d_index))

    # Sort by descending shared-line count, then finding order, then defect id.
    candidate_pairs.sort(
        key=lambda pair: (
            -overlap_lines(
                line_range(scored[pair[0]][1].get("locator")),
                (defects[pair[1]].get("line"), defects[pair[1]].get("end_line")),
            ),
            pair[2],
            pair[3],
        )
    )

    for f_position, d_index, _, _ in candidate_pairs:
        if f_position in used_finding or d_index in used_defect:
            continue
        used_finding.add(f_position)
        used_defect.add(d_index)
        matched_pairs.append((f_position, d_index, 0))

    matched_finding_ids = {f_position for f_position, _, _ in matched_pairs}
    true_positives = len(matched_pairs)
    false_positives = len(scored) - len(matched_finding_ids)
    false_negatives = len(defects) - len(used_defect)

    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) else 0.0
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) else 0.0

    return {
        "true_positives": true_positives,
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "scored_findings": len(scored),
        "planted_defects": len(defects),
        "recall": recall,
        "precision": precision,
        "matched_defect_ids": sorted(defects[d]["id"] for _, d, _ in matched_pairs),
    }


def print_report(result: dict) -> None:
    print("score-seeded-defects:")
    print(f"  planted defects: {result['planted_defects']}")
    print(f"  scored findings: {result['scored_findings']}")
    print(f"  true positives:  {result['true_positives']}")
    print(f"  false positives: {result['false_positives']}")
    print(f"  false negatives: {result['false_negatives']}")
    print(f"  recall:  {result['recall']:.3f}")
    print(f"  precision: {result['precision']:.3f}")
    if result["matched_defect_ids"]:
        print("  matched defects: " + ", ".join(result["matched_defect_ids"]))


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Score a Lens findings sidecar against the seeded-defects fixture manifest."
    )
    parser.add_argument("findings", help="path to the lens-findings/1 sidecar JSON")
    parser.add_argument(
        "--manifest",
        required=True,
        help="path to evals/fixtures/seeded-defects/manifest.json",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit the machine-readable measurement as JSON",
    )
    args = parser.parse_args(argv)

    findings_path = Path(args.findings)
    if not findings_path.is_file():
        print(f"score-seeded-defects: findings sidecar not found: {findings_path}", file=sys.stderr)
        return 1
    manifest_path = Path(args.manifest)
    if not manifest_path.is_file():
        print(f"score-seeded-defects: manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    findings_doc = load_json(findings_path, "findings sidecar")
    if findings_doc is None:
        return 1
    manifest = load_json(manifest_path, "manifest")
    if manifest is None:
        return 1

    if not isinstance(findings_doc, dict) or findings_doc.get("schema") != SCHEMA:
        print(f"score-seeded-defects: sidecar schema is not {SCHEMA}", file=sys.stderr)
        return 1
    findings = findings_doc.get("findings")
    if not isinstance(findings, list):
        print("score-seeded-defects: sidecar findings is not a list", file=sys.stderr)
        return 1

    defects = manifest.get("defects")
    if not isinstance(defects, list):
        print("score-seeded-defects: manifest defects is not a list", file=sys.stderr)
        return 1

    result = score(findings, defects)

    if args.json:
        print(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        print_report(result)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
