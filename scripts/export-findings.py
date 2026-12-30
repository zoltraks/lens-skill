#!/usr/bin/env python3
"""Export the canonical model's findings into a Lens work tree.

The export is the machine-readable validation artifact defined in
`references/findings-export-schema.md`. It is derived only from
`work/audit-model.json`, carries no evidence excerpts or content hashes, and
is deterministic for a stable model and report filename.

Usage:
    python3 scripts/export-findings.py path/to/AUDIT.md --model path/to/work/audit-model.json
    python3 scripts/export-findings.py path/to/AUDIT.md --model path/to/work/audit-model.json --check

Exit code 0 means the export was written or the existing export is current,
1 means export-shape or freshness failures, and 2 means usage, read, or parse
errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCHEMA = "lens-findings/1"
EVIDENCE_KINDS = {
    "DECLARED", "INSPECTED", "STATICALLY_DERIVED",
    "EXECUTED", "MEASURED", "CORROBORATED",
}
SEVERITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
CONFIDENCE = {"HIGH", "MEDIUM", "LOW"}
CLAIM_CLASSES = {
    "confirmed defect", "confirmed structural weakness", "configuration risk",
    "plausible hypothesis", "evidence gap",
}
FINDING_ID = re.compile(r"^FND-[A-Z]{3}-[0-9]{3}$")


def report_stem(report_path: Path) -> str:
    """Canonical report stem shared by a language pair."""
    return re.sub(r"-(?:EN|PL)$", "", report_path.stem)


def export_path(report_path: Path, model_path: Path) -> Path:
    """Canonical scratch export path for a report, shared by a language pair."""
    name = f"{report_stem(report_path)}-findings.json"
    return model_path.parent / name


def positive_int(value) -> bool:
    return type(value) is int and value > 0


def neighboring_newline(path: Path) -> str:
    """Return the first line-ending sequence used by the neighboring report."""
    try:
        raw = path.read_bytes()
    except OSError:
        return "\n"
    cr = raw.find(b"\r")
    lf = raw.find(b"\n")
    positions = [pos for pos in (cr, lf) if pos >= 0]
    if not positions:
        return "\n"
    first = min(positions)
    if raw[first : first + 2] == b"\r\n":
        return "\r\n"
    return "\n"


def repository_relative(path: str) -> bool:
    """Whether a locator path is a portable repository-relative path."""
    if not path.strip() or path.startswith(("/", "\\")) or "\\" in path:
        return False
    if re.match(r"^[A-Za-z]:", path):
        return False
    parts = path.split("/")
    return all(part not in ("", ".", "..") for part in parts)


def line_range(locator: dict) -> tuple[int, int] | None:
    lines = locator.get("lines")
    if (
        isinstance(lines, list)
        and len(lines) == 2
        and all(positive_int(value) for value in lines)
        and lines[1] >= lines[0]
    ):
        return lines[0], lines[1]
    line = locator.get("line")
    if positive_int(line):
        return line, line
    return None


def primary_evidence(finding: dict, evidence_by_id: dict) -> tuple[str | None, dict | None]:
    """Select the export's evidence-kind and locator source deterministically.

    The first cited evidence record with a repository-file line locator is
    primary. When none is code-local, the first cited record is primary and the
    export locator stays null - a line is never fabricated.
    """
    cited = []
    raw_ids = finding.get("evidence", [])
    if isinstance(raw_ids, list):
        for evidence_id in raw_ids:
            if not isinstance(evidence_id, str):
                continue
            record = evidence_by_id.get(evidence_id)
            if isinstance(record, dict):
                cited.append((evidence_id, record))
    for evidence_id, record in cited:
        locator = record.get("locator")
        if not isinstance(locator, dict):
            continue
        if isinstance(locator.get("path"), str) and locator.get("path").strip():
            if line_range(locator) is not None:
                return evidence_id, record
    if cited:
        return cited[0]
    return None, None


def project_owner(criterion: dict, project_names: list[str]) -> str | None:
    dimension = criterion.get("dimension")
    if isinstance(dimension, str) and "." in dimension:
        owner = dimension.partition(".")[0]
        if owner in project_names:
            return owner
    return None


def build_export(model: dict, report_path: Path) -> tuple[dict, list[str]]:
    """Build the canonical export object and collect exportability failures."""
    failures: list[str] = []
    scope = model.get("scope", {})
    scope = scope if isinstance(scope, dict) else {}
    report = {"stem": report_stem(report_path)}
    for key in (
        "subject", "revision", "evidence_mode", "scoring_policy",
        "catalogue_version",
    ):
        value = scope.get(key)
        if value not in (None, ""):
            report[key] = value

    criteria = model.get("criteria", [])
    criteria = criteria if isinstance(criteria, list) else []
    criterion_by_id = {
        entry.get("id"): entry
        for entry in criteria
        if isinstance(entry, dict) and entry.get("id")
    }
    evidence = model.get("evidence", [])
    evidence = evidence if isinstance(evidence, list) else []
    evidence_by_id = {
        entry.get("id"): entry
        for entry in evidence
        if isinstance(entry, dict) and entry.get("id")
    }
    project_names = [
        entry.get("name")
        for entry in scope.get("projects", [])
        if isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry.get("name")
    ]
    multi = len(set(project_names)) >= 2

    raw_findings = model.get("findings", [])
    if not isinstance(raw_findings, list):
        return {"schema": SCHEMA, "report": report, "findings": []}, [
            "model findings is not a list"
        ]

    rows = []
    seen: set[str] = set()
    for finding in raw_findings:
        if not isinstance(finding, dict):
            failures.append("a model finding is not an object")
            continue
        finding_id = finding.get("id")
        label = finding_id if isinstance(finding_id, str) and finding_id else "<no id>"
        if not isinstance(finding_id, str) or not FINDING_ID.fullmatch(finding_id):
            failures.append(f"{label}: id is not FND-<pillar>-NNN")
            continue
        if finding_id in seen:
            failures.append(f"{finding_id}: duplicate finding id")
            continue
        seen.add(finding_id)

        criterion_id = finding.get("criteria")
        criterion = (
            criterion_by_id.get(criterion_id)
            if isinstance(criterion_id, str)
            else None
        )
        if criterion is None:
            failures.append(f"{finding_id}: criteria {criterion_id!r} is undeclared")
            continue
        severity = finding.get("severity")
        if severity not in SEVERITIES:
            failures.append(f"{finding_id}: severity {severity!r} is not declared")
        confidence = finding.get("confidence")
        if confidence not in CONFIDENCE:
            failures.append(
                f"{finding_id}: confidence {confidence!r} is not HIGH, MEDIUM, or LOW"
            )
        status = finding.get("status")
        if not isinstance(status, str) or not status.strip():
            failures.append(f"{finding_id}: status is not recorded")
        claim_class = finding.get("claim_class")
        if claim_class not in CLAIM_CLASSES:
            failures.append(f"{finding_id}: claim_class {claim_class!r} is not declared")
        message = finding.get("observation")
        if not isinstance(message, str) or not message.strip():
            failures.append(f"{finding_id}: observation is empty, so no message can export")

        evidence_ids = finding.get("evidence")
        if not isinstance(evidence_ids, list) or not evidence_ids:
            failures.append(f"{finding_id}: cites no evidence")
            evidence_ids = []
        clean_evidence = []
        for evidence_id in evidence_ids:
            if not isinstance(evidence_id, str) or evidence_id not in evidence_by_id:
                failures.append(f"{finding_id}: cites unknown evidence {evidence_id!r}")
            else:
                clean_evidence.append(evidence_id)
        evidence_id, primary = primary_evidence(finding, evidence_by_id)
        if primary is None:
            failures.append(f"{finding_id}: has no cited evidence record for evidence_kind")
            continue
        evidence_kind = primary.get("kind")
        if evidence_kind not in EVIDENCE_KINDS:
            failures.append(f"{finding_id}: primary evidence kind {evidence_kind!r} is not declared")

        locator = None
        primary_locator = primary.get("locator")
        if isinstance(primary_locator, dict):
            path = primary_locator.get("path")
            lines = line_range(primary_locator)
            if isinstance(path, str) and path.strip() and lines is not None:
                if not repository_relative(path):
                    failures.append(
                        f"{finding_id}: primary evidence path {path!r} is not repository-relative"
                    )
                else:
                    start, end = lines
                    locator = {"path": path, "line": start}
                    if end != start:
                        locator["end_line"] = end

        if multi:
            owner = project_owner(criterion, project_names)
            if owner is None:
                failures.append(f"{finding_id}: owning project is not resolved")

        rule_id = criterion.get("catalogue_id") or criterion_id
        if not isinstance(rule_id, str) or not rule_id.strip():
            failures.append(f"{finding_id}: rule identity is not recorded")

        if failures and any(
            failure.startswith(f"{finding_id}:") for failure in failures
        ):
            continue

        row = {
            "id": finding_id,
            "rule_id": rule_id,
            "criterion_id": criterion_id,
        }
        if multi:
            row["project"] = project_owner(criterion, project_names)
        row.update(
            {
                "severity": severity,
                "confidence": confidence,
                "status": status,
                "claim_class": claim_class,
                "locator": locator,
                "evidence_kind": evidence_kind,
                "evidence": clean_evidence,
                "message": message,
            }
        )
        rows.append(row)

    return {"schema": SCHEMA, "report": report, "findings": rows}, failures


def compare_export(expected: dict, actual) -> list[str]:
    """Compare a parsed export against the freshly derived export object."""
    if not isinstance(actual, dict):
        return ["findings export top-level value is not an object"]
    failures: list[str] = []
    for key in sorted(set(actual) - set(expected)):
        failures.append(f"findings export carries unexpected top-level key {key!r}")
    for key in sorted(set(expected) - set(actual)):
        failures.append(f"findings export lacks top-level key {key!r}")
    if actual.get("schema") != expected.get("schema"):
        failures.append(
            f"findings export schema {actual.get('schema')!r} is not {expected.get('schema')!r}"
        )
    if actual.get("report") != expected.get("report"):
        failures.append("findings export report metadata differs from the model and filename")
    actual_rows = actual.get("findings")
    if not isinstance(actual_rows, list):
        failures.append("findings export findings is not a list")
        actual_rows = []
    expected_rows = expected.get("findings", [])
    actual_by_id = {}
    duplicates = set()
    for row in actual_rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row.get("id"):
            failures.append("findings export has an entry without an id")
            continue
        finding_id = row["id"]
        if finding_id in actual_by_id:
            duplicates.add(finding_id)
        actual_by_id[finding_id] = row
    for finding_id in sorted(duplicates):
        failures.append(f"findings export duplicates {finding_id}")
    expected_ids = [row.get("id") for row in expected_rows]
    for finding_id in expected_ids:
        actual_row = actual_by_id.get(finding_id)
        if actual_row is None:
            failures.append(f"findings export is missing {finding_id}")
            continue
        expected_row = next(row for row in expected_rows if row.get("id") == finding_id)
        if actual_row != expected_row:
            fields = sorted(
                key for key in set(actual_row) | set(expected_row)
                if actual_row.get(key) != expected_row.get(key)
            )
            failures.append(
                f"findings export {finding_id} differs in {', '.join(fields)}"
            )
    extra = sorted(set(actual_by_id) - set(expected_ids))
    for finding_id in extra:
        failures.append(f"findings export carries stale finding {finding_id}")
    actual_order = [row.get("id") for row in actual_rows if isinstance(row, dict)]
    if actual_order != expected_ids and not any(
        "missing" in failure or "stale" in failure for failure in failures
    ):
        failures.append("findings export finding order differs from model order")
    return failures


def read_json(path: Path, label: str):
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"export-findings: cannot parse {label} {path}: {exc}"


def print_failures(failures: list[str]) -> None:
    print(f"export-findings: {len(failures)} failure(s)")
    for failure in failures:
        print(f"  FAIL {failure}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Export model findings into the Lens work tree"
    )
    parser.add_argument("report", help="path to the Markdown report")
    parser.add_argument("--model", required=True, help="path to work/audit-model.json")
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the existing canonical export instead of writing it",
    )
    args = parser.parse_args(argv)

    report_path = Path(args.report)
    if not report_path.is_file():
        print(f"export-findings: report not found: {report_path}", file=sys.stderr)
        return 2
    model_path = Path(args.model)
    if not model_path.is_file():
        print(f"export-findings: no such file: {model_path}", file=sys.stderr)
        return 2
    model, error = read_json(model_path, "model")
    if error:
        print(error, file=sys.stderr)
        return 2
    if not isinstance(model, dict):
        print("export-findings: model top-level value is not an object", file=sys.stderr)
        return 2

    expected, failures = build_export(model, report_path)
    if failures:
        print_failures(failures)
        return 1
    output = export_path(report_path, model_path)

    if args.check:
        if not output.is_file():
            print(f"export-findings: missing findings export: {output}")
            return 1
        actual, error = read_json(output, "findings export")
        if error:
            print(error)
            return 1
        failures = compare_export(expected, actual)
        if failures:
            print_failures(failures)
            return 1
        print(f"PASS findings export current: {output}")
        return 0

    rendered = json.dumps(expected, indent=1, ensure_ascii=False) + "\n"
    try:
        output.write_text(
            rendered,
            encoding="utf-8",
            newline=neighboring_newline(report_path),
        )
    except OSError as exc:
        print(f"export-findings: cannot write {output}: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {output} ({len(expected['findings'])} finding(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
