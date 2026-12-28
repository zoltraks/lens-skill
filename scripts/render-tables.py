#!/usr/bin/env python3
"""Render `audit-model.json` sections as source-width-aligned Markdown tables.

Produces the Scorecard Summary, the headline score rows, the frozen criteria
table, and the requirements registry table for a single-project model, or for
one project of a multi-project model with `--project`.

Usage:
    python3 scripts/render-tables.py <audit-model.json> \
        --part scorecard|headline|criteria|requirements|coverage|all \
        [--project NAME] [--lang en|pl] [--output FILE]

Exit code 0 means the render ran, 2 means usage or read errors.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

DIMENSIONS = [
    ("functional_suitability", "Functional Suitability", "product"),
    ("testability", "Testability", "product"),
    ("design_soundness", "Design Soundness", "product"),
    ("code_quality", "Code Quality", "product"),
    ("code_style", "Code Style", "product"),
    ("stack_alignment", "Stack Alignment", "product"),
    ("dependency_health", "Dependency Health", "product"),
    ("maintainability", "Maintainability", "product"),
    ("structure", "Structure", "product"),
    ("deployability", "Deployability", "product"),
    ("scalability", "Scalability", "product"),
    ("security", "Security", "product"),
    ("compliance", "Compliance", "product"),
    ("observability", "Observability", "product"),
    ("operational_safety", "Operational Safety", "product"),
    ("documentation", "Documentation", "product"),
    ("api_compatibility", "API Compatibility", "product"),
    ("delivery_continuity", "Delivery & Continuity", "process"),
    ("originality_licensing", "Originality & Licensing", "process"),
    ("skill_definition", "Skill Definition", "process"),
]
DIMENSION_ORDER = [ident for ident, _, _ in DIMENSIONS]
DIMENSION_NAMES = {ident: name for ident, name, _ in DIMENSIONS}
DIMENSION_GROUP = {ident: group for ident, _, group in DIMENSIONS}

BANDS = {
    10: ((9, "Excellent"), (7, "Good"), (4, "Average"), (1, "Poor")),
    5: ((5, "Excellent"), (4, "Good"), (3, "Average"), (2, "Poor"), (1, "Bad")),
    3: ((3, "Excellent"), (2, "Average"), (1, "Poor")),
}
CATALOGUE_FILE = "references/criteria-catalogue.json"


def _cap(cell: str) -> str:
    """Table cells start on a capital letter; non-letters pass through."""
    return cell[:1].upper() + cell[1:] if cell[:1].islower() else cell


def render_table(headers: list[str], rows: list[list[str]]) -> str:
    """One Markdown table with format-table.py source-width alignment."""
    rows = [[_cap(str(c)) for c in row] for row in rows]
    widths = [len(h) for h in headers]
    for row in rows:
        for j, cell in enumerate(row):
            widths[j] = max(widths[j], len(cell))
    lines = [
        "| " + " | ".join(h.ljust(widths[j]) for j, h in enumerate(headers))
        + " |",
        "|" + "|".join("-" * (w + 2) for w in widths) + "|",
    ]
    for row in rows:
        lines.append(
            "| "
            + " | ".join(c.ljust(widths[j]) for j, c in enumerate(row))
            + " |"
        )
    return "\n".join(lines)


def band_of(score: float, scale_max: int) -> str:
    """Band label for the half-up integer of a headline score."""
    value = int(math.floor(Fraction(str(score)) + Fraction(1, 2)))
    for floor, name in BANDS.get(scale_max, BANDS[10]):
        if value >= floor:
            return name
    return BANDS.get(scale_max, BANDS[10])[-1][1]


def score_value(score, scale_max: int, interval) -> str:
    cell = f"{float(score):.1f}/{scale_max} ({band_of(score, scale_max)})"
    if interval:
        cell += f" [{interval[0]:g}-{interval[1]:g}]"
    return cell


def load_catalogue() -> dict:
    """Best-effort catalogue load for criteria ordering; {} when absent."""
    path = Path(__file__).resolve().parent.parent / CATALOGUE_FILE
    if not path.is_file():
        return {}
    try:
        catalogue = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return catalogue if isinstance(catalogue, dict) else {}


def scope_records(model: dict, project: str | None) -> dict:
    scores = model.get("scores", {})
    if project is None:
        return scores
    record = scores.get("per_project", {}).get(project)
    return record if isinstance(record, dict) else {}


def render_scorecard(model: dict, project: str | None) -> str:
    scores = model.get("scores", {})
    scale_max = scores.get("scale_max", 10)
    dims = scores.get("dimensions", {})
    prefix = f"{project}." if project else ""
    rows = []
    for ident in DIMENSION_ORDER:
        record = dims.get(prefix + ident)
        if record is None or record.get("applicable") is False:
            continue
        score = record.get("score")
        if score is None:
            cell = "Unknown"
        else:
            cell = f"{score}/{scale_max}"
        rows.append([DIMENSION_NAMES[ident], cell])
    table = render_table(["Dimension", "Score"], rows)
    notes = [
        f"{DIMENSION_NAMES[ident]}: {dims[prefix + ident]['note']}"
        for ident in DIMENSION_ORDER
        if dims.get(prefix + ident, {}).get("note")
        and dims[prefix + ident].get("applicable") is not False
    ]
    return table + ("\n\n" + "\n".join(notes) if notes else "")


def _lowest_clause(records: dict, lowest: list, prefix: str, scale_max: int) -> str:
    dims = records.get("dimensions", {})
    names = []
    for ident in lowest:
        record = dims.get(f"{prefix}{ident}") or dims.get(ident) or {}
        score = record.get("score")
        names.append(
            f"{DIMENSION_NAMES.get(ident, ident)} "
            + (f"{score:g}/{scale_max}" if score is not None else "Unknown")
        )
    return ", lowest " + ", ".join(names)


def render_headline(model: dict, project: str | None) -> str:
    scores = model.get("scores", {})
    scale_max = scores.get("scale_max", 10)
    prefix = f"{project}." if project else ""
    records = scope_records(model, project)
    product = records.get("product", {})
    process = records.get("process", {})
    single = records.get("single", {})
    dims = scores.get("dimensions", {})
    count = {}
    for group in ("product", "process"):
        count[group] = sum(
            1 for ident in DIMENSION_ORDER
            if DIMENSION_GROUP[ident] == group
            and dims.get(prefix + ident) is not None
            and dims[prefix + ident].get("applicable", True)
        )

    if product.get("published"):
        value = score_value(
            product.get("score"), scale_max, product.get("interval")
        )
        basis = (
            f"Tier-weighted mean of {count['product']} product dimensions"
            + _lowest_clause(scores, product.get("lowest", []), prefix, scale_max)
        )
    else:
        value = "Not published"
        basis = (
            f"tier weight {product.get('eligible_weight', 0)} of "
            f"{product.get('applicable_weight', 0)} eligible"
        )
    product_row = ["Product Quality", value, basis]

    if process.get("published"):
        value = score_value(
            process.get("score"), scale_max, process.get("interval")
        )
        basis = (
            f"Equal-weight mean of {count['process']} process dimensions"
            + _lowest_clause(scores, process.get("lowest", []), prefix, scale_max)
        )
    else:
        value = "Not published"
        basis = (
            f"{process.get('scored', 0)} of "
            f"{process.get('applicable', 0)} applicable process dimensions "
            "scored"
        )
    process_row = ["Engineering Process", value, basis]

    table = render_table(
        ["Score", "Value", "Basis"], [product_row, process_row]
    )

    if single.get("score") is None:
        blend = "The overall score is Not published."
    elif single.get("flag") == "product-only":
        blend = (
            "The overall score is the product value alone (Product-only) - "
            "Engineering Process is Not published."
        )
    else:
        blend = (
            "The overall score blends product quality (0.7) and "
            "engineering process (0.3)."
        )
    ceiling = single.get("ceiling")
    if isinstance(ceiling, dict):
        reasons = ", ".join(
            str(r).replace(":", " ") for r in ceiling.get("reasons", [])
        )
        blend += (
            f"\n\nThe overall is capped at ceiling {ceiling.get('limit')}: "
            f"{reasons}."
        )

    return table + "\n\n" + blend


def render_criteria(model: dict, project: str | None, catalogue: dict) -> str:
    criteria = [
        c for c in model.get("criteria", [])
        if c.get("channel") in ("score", "conformance")
    ]
    if project is not None:
        criteria = [
            c for c in criteria
            if str(c.get("dimension", "")).startswith(project + ".")
        ]
    order = [
        entry.get("id") for entry in catalogue.get("criteria", [])
    ]
    criteria.sort(
        key=lambda c: (
            order.index(c.get("catalogue_id"))
            if c.get("catalogue_id") in order else len(order)
        )
    )
    rows = []
    for c in criteria:
        dimension = str(c.get("dimension", ""))
        leaf = dimension.partition(".")[2] if "." in dimension else dimension
        weight = c.get("weight")
        weight_cell = (
            f"{weight:g}" if isinstance(weight, (int, float)) else str(weight)
        )
        if c.get("channel") == "conformance":
            weight_cell = "-"
        rows.append(
            [
                str(c.get("id", "")),
                DIMENSION_NAMES.get(leaf, leaf),
                weight_cell,
                str(c.get("level") or "-"),
                OUTCOME_DISPLAY.get(c.get("outcome") or "-",
                                    c.get("outcome") or "-"),
            ]
        )
    return render_table(
        ["Criteria", "Dimension", "Weight", "Level", "Outcome"], rows
    )


def render_requirements(model: dict, project: str | None) -> str:
    rows = []
    for r in model.get("requirements", []):
        evidence = r.get("evidence", [])
        rows.append(
            [
                str(r.get("id", "")),
                str(r.get("obligation", "")),
                str(r.get("status", "")),
                ", ".join(str(e) for e in evidence) if evidence else "-",
            ]
        )
    return render_table(
        ["Requirement", "Obligation", "Status", "Evidence"], rows
    )


OUTCOME_WORD = {
    "PASS": "Pass", "PARTIAL": "Partial", "FAIL": "Fail",
    "UNKNOWN": "Unknown", "NOT_ASSESSED": "Unknown",
    "NOT_APPLICABLE": "N/A",
}


OUTCOME_DISPLAY = {
    "NOT_ASSESSED": "Not assessed",
    "NOT_APPLICABLE": "N/A",
}

PILLAR_LABELS = {
    "ARC": "Architecture & Design", "CQY": "Code Quality",
    "SEC": "Security & Compliance", "INF": "Delivery & Operations",
    "AIP": "AI Provenance", "CPR": "Licensing & Provenance",
    "API": "API Compatibility", "STR": "Structure",
}


def _pillar(finding: dict) -> str | None:
    """Pillar label from the finding's field or its `FND-<code>-NNN` prefix."""
    pillar = finding.get("pillar")
    if pillar:
        return str(pillar)
    parts = str(finding.get("id", "")).split("-")
    return PILLAR_LABELS.get(parts[1]) if len(parts) > 2 else None


def _title(entry: dict, fallback: str = "<title>") -> str:
    """Block title for a register row; placeholder when the model carries none."""
    title = entry.get("title") or entry.get("name")
    if isinstance(title, str) and title.strip():
        return title.strip()
    return fallback


def render_findings(model: dict, project: str | None) -> str:
    """Findings summary table: one row per model finding."""
    crit_outcome = {
        c.get("id"): c.get("outcome") for c in model.get("criteria", [])
    }
    prefix = f"{project}::" if project else ""
    rows = []
    for f in model.get("findings", []):
        pillar = _pillar(f)
        if pillar is None:
            continue
        severity = str(f.get("severity", "")).title()
        outcome = crit_outcome.get(f.get("criteria"), "")
        rows.append(
            [
                prefix + str(f.get("id", "")),
                pillar,
                severity,
                _title(f),
                OUTCOME_WORD.get(outcome, "<result>"),
                str(f.get("status", "Open")),
                str(f.get("change", "New")),
            ]
        )
    header = ["Finding", "Pillar", "Severity", "Title", "Result", "Status",
              "Change"]
    for column in ("Change", "Status"):
        index = header.index(column)
        values = {row[index] for row in rows}
        if len(values) <= 1:
            header.pop(index)
            for row in rows:
                row.pop(index)
    return render_table(header, rows)


def render_risks(model: dict, project: str | None) -> str:
    """Risk register table: one row per model risk.

    The Description cell carries the block title so the register row matches
    its `### <ID> <title>` detail block, per the register-fields contract.
    """
    prefix = f"{project}::" if project else ""
    rows = []
    for r in model.get("risks", []):
        mitigation = r.get("mitigation") or r.get("controls") or "<mitigation>"
        description = str(r.get("description", "")).rstrip(" .")
        title = _title(r)
        if title != description:
            description = f"{title} - {description}" if description else title
        rows.append(
            [
                prefix + str(r.get("id", "")),
                description,
                str(r.get("finding", "")),
                str(r.get("impact", "")).title(),
                str(r.get("likelihood", "")).title(),
                str(r.get("severity", "")).title(),
                str(mitigation),
            ]
        )
    return render_table(
        ["Risk", "Description", "Source", "Impact", "Likelihood", "Severity",
         "Mitigation"], rows
    )


def render_roadmap(model: dict, project: str | None) -> str:
    """Remediation roadmap table: one row per model recommendation."""
    prefix = f"{project}::" if project else ""
    rows = []
    for r in model.get("recommendations", []):
        action = (
            r.get("title") or r.get("name") or r.get("postcondition")
            or "<action>"
        )
        verification = r.get("verification") or "<verification>"
        rows.append(
            [
                prefix + str(r.get("id", "")),
                str(r.get("priority", "")),
                str(r.get("finding", "")),
                str(action),
                str(r.get("impact", "")).title() if r.get("impact") else
                str(r.get("severity", "")).title() or "<impact>",
                str(r.get("effort", "")).title() if r.get("effort") else "-",
                str(r.get("complexity", "")).title() if r.get("complexity")
                else "-",
                str(verification),
            ]
        )
    return render_table(
        ["Rec", "Priority", "Finding", "Recommendation", "Impact", "Effort",
         "Complexity", "Verification"], rows
    )


def render_evidence(model: dict, project: str | None) -> str:
    """Evidence ledger table: one row per model evidence record."""
    rows = []
    tags = set()
    for e in model.get("evidence", []):
        locator = e.get("locator") or {}
        source = locator.get("path") or e.get("method") or "<source>"
        result = e.get("result") or "<result>"
        tag = str(e.get("type", "Observation"))
        tags.add(tag)
        rows.append([str(e.get("id", "")), str(source), str(result), tag])
    if len(tags) > 1:
        return render_table(["Evidence", "Source", "Result", "Type"], rows)
    return render_table(["Evidence", "Source", "Result"], [row[:3] for row in rows])


COVERAGE_BUCKETS = (
    ("investigated", "Investigated"),
    ("no-change", "No change"),
    ("needs-evidence", "Needs evidence"),
    ("not-investigated", "Not investigated in this run"),
)


def render_coverage(model: dict, project: str | None) -> str:
    """Coverage rollup plus no-change/unresolved/skip detail from coverage.items[]."""
    items = model.get("coverage", {}).get("items", []) or []
    counts = {key: 0 for key, _ in COVERAGE_BUCKETS}
    for item in items:
        if isinstance(item, dict) and item.get("disposition") in counts:
            counts[item["disposition"]] += 1
    summary = render_table(
        ["Coverage", "Count"],
        [[label, str(counts[key])] for key, label in COVERAGE_BUCKETS],
    )
    detail_items = [
        item for item in items
        if isinstance(item, dict)
        and item.get("disposition") in ("no-change", "needs-evidence", "not-investigated")
    ]
    if not detail_items:
        return summary
    labels = dict(COVERAGE_BUCKETS)
    rows = []
    for item in detail_items:
        reason = (
            item.get("skipped_reason")
            if item.get("disposition") == "not-investigated"
            else item.get("resolution")
        )
        rows.append(
            [
                str(item.get("id", "")),
                str(item.get("kind", "")),
                labels[item["disposition"]],
                str(item.get("question", "")),
                str(reason or ""),
            ]
        )
    return summary + "\n\n" + render_table(
        ["Item", "Kind", "Coverage", "Question", "Reason"], rows
    )


def render_followup(model: dict, project: str | None) -> str:
    """Follow-up Plan table: one row per P1/P2 finding, uniform columns drop."""
    rows = []
    for c in model.get("recommendations", []):
        if c.get("priority") not in ("P1", "P2"):
            continue
        rows.append(
            [
                str(c.get("finding", "")),
                str(c.get("priority", "")),
                str(c.get("owner", "") or ""),
                str(c.get("verification", "")),
                str(c.get("trigger", "") or ""),
            ]
        )
    header = ["Finding", "Priority", "Owner", "Evidence", "Trigger"]
    owners = {row[2] for row in rows}
    if len(owners) <= 1 or owners == {""}:
        index = header.index("Owner")
        header.pop(index)
        for row in rows:
            row.pop(index)
    for column in ("Trigger", "Priority", "Evidence"):
        if column not in header:
            continue
        index = header.index(column)
        values = {row[index] for row in rows}
        if len(values) <= 1:
            header.pop(index)
            for row in rows:
                row.pop(index)
    return render_table(header, rows)


SPLICE_MARKERS = {
    "scorecard": r"\*\*Scorecard Summary\*\*[^\n]*$",
    "criteria": r"\*\*Criteria table\*\*[^\n]*$",
    "requirements": r"^## Requirements Conformance[^\n]*$",
    "findings": r"^## Technical Findings[^\n]*$",
    "risks": r"^## Risk Register[^\n]*$",
    "roadmap": r"^## Remediation Roadmap[^\n]*$",
    "evidence": r"^### Evidence List[^\n]*$",
}


def block_titles(text: str) -> dict[str, str]:
    """Map `### <id>` heading prefixes to their block titles."""
    titles = {}
    for match in re.finditer(
        r"^### ((?:FND|RSK|REC|TDR)-[A-Z]+-\d{3}):?\s+(.+)$", text, re.MULTILINE
    ):
        titles[match.group(1)] = match.group(2).strip()
    return titles


def fill_titles(table: str, titles: dict[str, str]) -> str:
    """Replace `<title>` cells using the report's own block headings."""
    lines = table.split("\n")
    for index, line in enumerate(lines):
        if "<title>" not in line:
            continue
        ident = next(
            (identifier for identifier in titles if identifier in line), None
        )
        if ident:
            lines[index] = line.replace("<title>", titles[ident])
    return "\n".join(lines)


def splice_table(report: Path, marker: str, table: str) -> bool:
    """Replace the first table after `marker` inside `report` in place."""
    text = report.read_text(encoding="utf-8")
    match = re.search(marker, text, re.MULTILINE)
    if not match:
        return False
    rest = text[match.end() :]
    table_match = re.search(r"(\n[ \t]*\n)((?:\|[^\n]*\n)+)", rest)
    if not table_match:
        return False
    new_table = fill_titles(table.strip("\n"), block_titles(text))
    updated = (
        text[: match.end()]
        + rest[: table_match.start()]
        + table_match.group(1)
        + new_table
        + "\n"
        + rest[table_match.end() :]
    )
    if updated == text:
        return False
    eol = "\r\n" if b"\r\n" in report.read_bytes() else "\n"
    with open(report, "w", encoding="utf-8", newline=eol) as handle:
        handle.write(updated)
    return True


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Render audit-model.json sections as Markdown tables"
    )
    parser.add_argument("model", help="path to the audit-model.json file")
    parser.add_argument(
        "--part",
        required=True,
        choices=(
            "scorecard", "headline", "criteria", "requirements",
            "findings", "risks", "roadmap", "evidence", "followup", "coverage",
            "registers", "all",
        ),
        help="which table(s) to render",
    )
    parser.add_argument(
        "--project", help="render one project of a multi-project model"
    )
    parser.add_argument(
        "--lang", default="en", choices=("en", "pl"), help="table language"
    )
    parser.add_argument("--output", help="write to FILE instead of stdout")
    parser.add_argument(
        "--splice",
        metavar="REPORT",
        help="replace the first table after the part's section marker "
        "inside REPORT in place",
    )
    args = parser.parse_args(argv)

    if args.lang == "pl":
        print(
            "render-tables: --lang pl has no translation keys yet - rendering "
            "English labels",
            file=sys.stderr,
        )

    path = Path(args.model)
    if not path.is_file():
        print(f"render-tables: no such file: {args.model}", file=sys.stderr)
        return 2
    try:
        model = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"render-tables: cannot parse {args.model}: {exc}", file=sys.stderr)
        return 2
    if not isinstance(model, dict):
        print("render-tables: top-level value is not an object", file=sys.stderr)
        return 2

    if args.project is not None:
        names = {
            p.get("name")
            for p in model.get("scope", {}).get("projects", [])
            if isinstance(p, dict) and p.get("name")
        }
        known = names | set(
            model.get("scores", {}).get("per_project", {})
        )
        if args.project not in known:
            print(
                f"render-tables: unknown project {args.project!r}",
                file=sys.stderr,
            )
            return 2

    catalogue = load_catalogue()
    register_parts = [
        lambda: render_findings(model, args.project),
        lambda: render_risks(model, args.project),
        lambda: render_roadmap(model, args.project),
        lambda: render_evidence(model, args.project),
        lambda: render_followup(model, args.project),
    ]
    parts = {
        "scorecard": lambda: render_scorecard(model, args.project),
        "headline": lambda: render_headline(model, args.project),
        "criteria": lambda: render_criteria(model, args.project, catalogue),
        "requirements": lambda: render_requirements(model, args.project),
        "findings": lambda: render_findings(model, args.project),
        "risks": lambda: render_risks(model, args.project),
        "roadmap": lambda: render_roadmap(model, args.project),
        "evidence": lambda: render_evidence(model, args.project),
        "followup": lambda: render_followup(model, args.project),
        "coverage": lambda: render_coverage(model, args.project),
    }
    if args.splice:
        if args.part not in SPLICE_MARKERS:
            print(
                f"render-tables: --splice has no marker for part "
                f"{args.part!r} - supported: {', '.join(sorted(SPLICE_MARKERS))}",
                file=sys.stderr,
            )
            return 2
        report = Path(args.splice)
        if not report.is_file():
            print(
                f"render-tables: no such report: {args.splice}",
                file=sys.stderr,
            )
            return 2
        table = parts[args.part]()
        if splice_table(report, SPLICE_MARKERS[args.part], table):
            print(f"spliced {args.part} table into {args.splice}")
        else:
            print(
                f"render-tables: no marker table found in {args.splice} "
                f"for part {args.part}",
                file=sys.stderr,
            )
            return 1
        return 0

    if args.part == "all":
        keys = list(parts)
        if not model.get("coverage", {}).get("items"):
            keys.remove("coverage")
        selected = [parts[key] for key in keys]
    elif args.part == "registers":
        selected = register_parts
    else:
        selected = [parts[args.part]]
    text = "\n\n".join(render() for render in selected) + "\n"

    if args.output:
        with Path(args.output).open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
