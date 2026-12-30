"""Mechanical consistency checker for Lens audit and review reports.

Runs structural, formatting, traceability, score-disclosure, and parity checks.
Copy into the audited repository's report-production directory as
``validate-report.tmp.py`` when validating a generated report.

Report style is read from the ``Report Style`` row in Document Information and
selects the audit, hunt, or review section contract. A ``Review Scope:
Structure`` row in a review report selects the structure variant contract.
Files in the ``REVIEW``/``PRZEGLĄD`` family whose names carry a custom suffix
run as ``custom`` reports - shared mechanical checks only, no structural
contract. Reports matching the removed amendment-review shape (``Review and
Amendment Instructions`` title, ``Findings and Corrections`` subsection, or
``Action Proposals`` section) run as ``legacy`` and fail with a pointer to the
current contract.

Usage:
  python validate-report.py <report.md> [--repo-root <dir>]
       [--model <audit-model.json>] [--state <audit-state.json>]
  python validate-report.py --dump-contract

Exit code 0 means all checks pass, 1 means failures were found.

With ``--repo-root`` the validator also checks that ``path:line`` citations in
finding ``Targets``/``Evidence`` fields resolve to real files within range.

With ``--model`` the ``model consistency`` check cross-checks scorecard cells,
overall scores, register blocks, evidence citations, and the criteria table
against the canonical audit model. With ``--state`` the ``state consistency``
check validates the run-state artifact's shape, phase vocabulary, gates, and
declared artifacts.

``--dump-contract`` prints the mechanically enforced contract as JSON - required
sections, field lists, token sets, and the hunt- and check-specific rules - so an
agent can load the machine-readable surface without parsing the documentation
corpus.
"""

from __future__ import annotations

import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

NL = "\n"
EMDASH = chr(0x2014)
ENDASH = chr(0x2013)
ARROW = chr(0x2192)
LEGACY_SECTIONS = [
    "Document Information",
    "Audit Coverage",
    "Executive Summary",
    "System Context",
    "Software Bill of Materials",
    "License Compliance",
    "Health Dashboard",
    "Delivery Practice",
    "High-Level Observations",
    "Auditing Methodology",
    "Scoring Rubrics",
    "Architectural Assessment",
    "Structure Review",
    "Solution Comparison",
    "Strengths and What's Working",
    "Technical Findings",
    "Risk Register",
    "Scope Exclusions",
    "Known Limitations",
    "Validation Protocol",
    "Remediation Roadmap",
    "Reference Sources",
]
LEGACY_BRIEF_SECTIONS = {
    "Document Information",
    "Audit Coverage",
    "Executive Summary",
    "System Context",
    "Health Dashboard",
    "High-Level Observations",
    "Strengths and What's Working",
    "Scope Exclusions",
    "Known Limitations",
    "Reference Sources",
}
AUDIT_ORDER = [
    # the default audit layout of `process/report-format.md` - metadata and
    # navigation first, the promoted Health Dashboard behind the summary
    # block, and every remaining section in the legacy order so no content
    # is dropped. Conditional positions are pinned too
    "Document Information",
    "Contents",
    "Audit Coverage",
    "Project Inventory",
    "Executive Summary",
    "Changes Since Previous Audit",
    "Health Dashboard",
    "System Context",
    "Software Bill of Materials",
    "License Compliance",
    "Delivery Practice",
    "High-Level Observations",
    "Auditing Methodology",
    "Scoring Rubrics",
    "Architectural Assessment",
    "Structure Review",
    "Solution Comparison",
    "Threat Model",
    "API Contract Conformance",
    "Skill Definition Conformance",
    "Guidance Conformance",
    "AI System Assessment",
    "Standards Conformance",
    "Requirements Conformance",
    "Baseline Conformance",
    "Structure Conformance",
    "API Compatibility & Versioning Discipline",
    "Code Style",
    "Strengths and What's Working",
    "Technical Findings",
    "Technical Debt Register",
    "Risk Register",
    "Scope Exclusions",
    "Known Limitations",
    "Further Verification",
    "Executed Evidence",
    "Validation Protocol",
    "Contradiction Register",
    "Remediation Roadmap",
    "Glossary Index",
    "Reference Sources",
]
AUDIT_SECTIONS = {
    # always-required subset of AUDIT_ORDER - the rest stay conditional
    "Health Dashboard",
    "Executive Summary",
    "Contents",
    "High-Level Observations",
    "Strengths and What's Working",
    "Document Information",
    "Audit Coverage",
    "Scope Exclusions",
    "Known Limitations",
    "System Context",
    "Architectural Assessment",
    "Structure Review",
    "Solution Comparison",
    "Delivery Practice",
    "Software Bill of Materials",
    "License Compliance",
    "Technical Findings",
    "Risk Register",
    "Remediation Roadmap",
    "Auditing Methodology",
    "Scoring Rubrics",
    "Validation Protocol",
    "Reference Sources",
}
AUDIT_BRIEF_SECTIONS = LEGACY_BRIEF_SECTIONS | {"Contents"}
CONDITIONAL_SECTIONS = {
    "Glossary Index",
    "Evidence List",
    "Executed Evidence",
    "Artifact Manifest",
    "API Contract Conformance",
    "API Compatibility & Versioning Discipline",
    "Skill Definition Conformance",
    "Guidance Conformance",
    "AI System Assessment",
    "Standards Conformance",
    "Requirements Conformance",
    "Baseline Conformance",
    "Structure Conformance",
    "Project Structure Conformance",
    "Code Style",
    "Code Style Conformance",
    "Project Inventory",
    "Threat Model",
    "Technical Debt Register",
    "Recommendation Classification",
    "Changes Since Previous Audit",
    "Contradiction Register",
    "Further Verification",
    "Follow-up Plan",
    "Contents",
}


def split_code(lines: list[str]) -> list[bool]:
    flags: list[bool] = []
    inside = False
    for line in lines:
        if line.lstrip().startswith("```"):
            inside = not inside
            flags.append(True)
            continue
        flags.append(inside)
    return flags


def strip_spans(value: str) -> str:
    value = re.sub(r"`[^`]*`", "", value)
    return re.sub(r"\]\([^)]*\)", "]", value)


LINK_MARKUP = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")


def cell_text(cell: str) -> str:
    match = re.fullmatch(r"\[([^\]]+)\]\([^)]*\)", cell)
    return match.group(1) if match else cell


def check_headings(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        if re.match(r"^#{4,} ", line):
            failures.append(f"line {index + 1}: heading is deeper than ###")
            continue
        if re.match(r"^#{1,3} ", line):
            if index + 1 < len(lines) and lines[index + 1].strip() != "":
                failures.append(f"line {index + 1}: heading is not followed by one blank line")
            if index > 0 and lines[index - 1].strip() != "":
                failures.append(f"line {index + 1}: heading is not preceded by one blank line")
    return failures


ID_RANGE = re.compile(r"\b[A-Z]{2,8}-[A-Z0-9-]*\d+\.\.")
ABBREV_TAIL = re.compile(
    r"(?:e\.g\.|i\.e\.|etc\.|vs\.|cf\.|ca\.|approx\.|U\.S\.|U\.K\.|"
    r"tj\.|np\.|itp\.|itd\.|m\.in\.|tzw\.|n\.bw\.|ang\.|por\.|zw\.|nr\.|"
    r"ok\.|im\.|prof\.|dr\.|inż\.|mgr\.|hab\.|płk\.|św\.)$"
)
SINGLE_INITIAL = re.compile(r"\b[A-ZĄĆĘŁŃÓŚŹŻ]\.$")
SENT_JOIN = re.compile(r"[.?!](?=\s+[A-ZĄĆĘŁŃÓŚŹŻ[(])")
NON_PROSE = re.compile(r"#{1,6}\s|\||[-*+]\s|\d+[.)]\s|>|<!--|\*\*")


def prose_line(line: str, fenced: bool) -> bool:
    # A prose paragraph line is flush-left and carries no markdown block
    # marker - list items, table rows, headings, quotes, comments, bold
    # run headings, and indented continuations are not prose.
    return bool(line.strip()) and not fenced and not (
        line[:1].isspace() or NON_PROSE.match(line)
    )


def sentence_breaks_on(text: str) -> bool:
    """Detect the layout from content alone - a complete prose sentence
    sharing a paragraph with another prose line means the flowing layout,
    where blank-separated sentences are off."""
    lines = text.replace("\r\n", "\n").split("\n")
    fences = split_code(lines)
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if (
            prose_line(line, fenced)
            and line.rstrip().endswith((".", "!", "?"))
            and index + 1 < len(lines)
        ):
            nxt = lines[index + 1]
            if (
                prose_line(nxt, fences[index + 1])
                and not nxt.lstrip()[:1].islower()
            ):
                return False
    return True


def check_sentence_breaks(
    lines: list[str], fences: list[bool], breaks_on: bool
) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or not line.strip():
            continue
        value = strip_spans(line)
        collapsed = strip_spans(
            re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)
        )
        if ID_RANGE.search(collapsed):
            failures.append(
                f"line {index + 1}: identifier range written with '..' - cite each "
                f"register identifier individually: {line[:80]}"
            )
        if re.match(r"^#{1,3} ", line) or line.startswith("|"):
            continue
        # The raw tail decides what the reader sees: a trailing code span or
        # link means the prose did not end at an earlier period - a wrapped
        # quote-subject like `…`. `Option` / continues is a legal break.
        tail = line.rstrip()
        if re.search(r"[,;:]\.$", strip_spans(tail)):
            failures.append(f"line {index + 1}: doubled end mark: {line[:80]}")
        elif (
            tail.endswith(".")
            and not ABBREV_TAIL.search(tail)
            and not re.match(r"^\s*\d+\.$", tail)
            and index + 1 < len(lines)
        ):
            nxt = lines[index + 1]
            if (
                nxt.strip()
                and not fences[index + 1]
                and not re.match(r"^\s*(#{1,6}\s|\||[-*+]\s|>|```|<!--)", nxt)
            ):
                if nxt.lstrip()[:1].islower():
                    failures.append(
                        f"line {index + 1}: sentence split at line break (period "
                        f"then lowercase continuation): {line[:80]}"
                    )
        if breaks_on and prose_line(line, fenced):
            for match in SENT_JOIN.finditer(collapsed):
                prefix = collapsed[: match.start() + 1]
                if ABBREV_TAIL.search(prefix) or SINGLE_INITIAL.search(prefix):
                    continue
                joined = collapsed[match.start() + 2 :]
                words = len(
                    re.sub(r"[`()\[\];,:.-]", " ", joined).split()
                )
                if words > 20:
                    failures.append(
                        f"line {index + 1}: long sentence joins a shared line - "
                        f"a sentence over 20 words is its own paragraph: {line[:80]}"
                    )
                break
    return failures


def check_sentence_breaks_row(text: str) -> list[str]:
    if re.search(
        r"\|\s*(?:Sentence breaks|Podział zdań)\s*\|", text, re.IGNORECASE
    ):
        return [
            "Document Information carries a Sentence breaks row - the layout "
            "is detected from content and the row is never written"
        ]
    return []


def check_semicolons(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        probe = strip_spans(line)
        if ";" in probe:
            failures.append(
                f"line {index + 1}: semicolon in prose - use a comma or split the "
                f"sentence: {line[:80]}"
            )
    return failures


def check_star_field_lines(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        if re.match(r"^\*\s*\*\*[A-Za-z][^*]*:\*\*", line):
            failures.append(
                f"line {index + 1}: field line carries a '* ' bullet - "
                f"register fields use '- **Label:**' only: {line[:80]}"
            )
    return failures


def check_loose_field_lists(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or line.strip() != "":
            continue
        j = index - 1
        while j >= 0 and lines[j].strip() == "":
            j -= 1
        k = index + 1
        while k < len(lines) and lines[k].strip() == "":
            k += 1
        nxt = lines[k] if k < len(lines) else ""
        if not nxt.startswith("- **"):
            continue
        prev = lines[j] if j >= 0 else ""
        if prev.startswith("- **") or prev.startswith("  "):
            failures.append(
                f"line {index + 1}: blank line inside a field list - "
                "'- **Field:**' items stay tight with no blank lines between"
            )
    return failures


def check_spaced_punctuation(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or line.startswith("|"):
            continue
        # Code spans mask to a word char so `cmd .` stays invisible while a
        # real `word .` still flags - blanking the span would leave `word ,`
        # artifacts that read as spaced punctuation.
        probe = re.sub(r"`[^`]*`", "x", line)
        if re.search(r"\S +[.,]", probe):
            failures.append(
                f"line {index + 1}: space before punctuation: {line[:80]}"
            )
    return failures


def check_split_link_atoms(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        if re.search(r"\]\([^)]*$", line):
            failures.append(
                f"line {index + 1}: link atom split across lines - "
                "a link is unbreakable, move the whole atom to its own line"
            )
    return failures


def check_paren_enumeration(lines: list[str], fences: list[bool]) -> list[str]:
    abbrev = {"e.g", "i.e", "etc", "vs", "cf", "ca", "approx", "no",
              "dr", "st", "inc", "ltd", "jr", "sr", "u.s"}
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or not prose_line(line, fenced):
            continue
        for m in re.finditer(r"\([^()]*(?:\([^()]*\)[^()]*)*\)", strip_spans(line)):
            inner = m.group(0)[1:-1]
            for j in re.finditer(r"\. [A-Z]", inner):
                prev = inner[: j.start()].split()
                w = prev[-1].rstrip(".").lower() if prev else ""
                if w in abbrev:
                    continue
                failures.append(
                    f"line {index + 1}: enumeration inside parentheses uses "
                    f"'. ' - separate with a comma: {line[:80]}"
                )
                break
    return failures


def check_paren_balance(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or not prose_line(line, fenced):
            continue
        if strip_spans(line).count("(") != strip_spans(line).count(")"):
            failures.append(
                f"line {index + 1}: line breaks inside an unclosed parenthesis - "
                f"keep the parenthetical on one line: {line[:80]}"
            )
    return failures


def check_dashes(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        value = strip_spans(line)
        for character, name in ((EMDASH, "em dash"), (ENDASH, "en dash"), (ARROW, "arrow")):
            if character in value:
                failures.append(
                    f"line {index + 1}: {name} found - use ASCII '-' or '->': "
                    f"{line[:80]}"
                )
    return failures


def table_blocks(lines: list[str], fences: list[bool]) -> list[tuple[int, list[str]]]:
    blocks: list[tuple[int, list[str]]] = []
    index = 0
    while index < len(lines):
        if fences[index] or not lines[index].startswith("|"):
            index += 1
            continue
        start = index
        rows: list[str] = []
        while index < len(lines) and not fences[index] and lines[index].startswith("|"):
            rows.append(lines[index])
            index += 1
        blocks.append((start, rows))
    return blocks


def raw_cells(line: str) -> list[str]:
    parts = line.split("|")
    return parts[1:-1] if len(parts) >= 2 and parts[-1].strip() == "" else parts[1:]


def content_cells(line: str) -> list[str]:
    return [cell.strip() for cell in raw_cells(line)]


def is_separator(cells: list[str]) -> bool:
    return bool(cells) and all(cell and set(cell) <= {"-"} for cell in cells)


def sep_like(cells: list[str]) -> bool:
    return (
        bool(cells)
        and all(set(cell) <= {"-", ":"} for cell in cells)
        and any("-" in cell for cell in cells)
    )



def check_style_conventions(lines: list[str], fences: list[bool]) -> list[str]:
    """Hard surface rules the reference reports enforce: no contents table,
    bolded Overall score row, bare project names in the Projects row."""
    failures = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        if (
            re.match(r"^\s*\|[^|]*\|\s*[a-z]", line)
            and "Document Information" in "\n".join(lines[max(0, index - 25) : index])
        ):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            first = cells[1][:40] if len(cells) > 1 else ""
            tokens = {
                "executed-commands", "executed-readonly", "source-only",
                "audit", "review", "hunt", "standard", "detailed",
                "compact", "full", "structure", "single", "multi",
            }
            if (
                first
                and first[0].islower()
                and first[0].isalpha()
                and not first.startswith("`")
                and (" " in first or first.lower() in tokens)
            ):
                failures.append(
                    f"line {index + 1}: Document Information value starts "
                    "lowercase - descriptive values capitalize the first letter"
                )
        if index == 0:
            m = re.match(r"^#\s+(.+)$", line)
            if m and (
                not re.match(r"^.+ Audit Report$", m.group(1).strip())
                or " - " in m.group(1)
                or re.search(r"\blens\b", m.group(1), re.IGNORECASE)
            ):
                failures.append(
                    "line 1: document title must be '# <System Name> Audit Report' - "
                    "no skill name or suffix ('Lens audit report', '- audit', and similar)"
                )
        if re.match(r"^#{1,3}\s+Table of Contents\s*$", line.strip()):
            failures.append(
                f"line {index + 1}: '## Table of Contents' is never written - "
                "reports carry no contents section; the fixed section order "
                "and Health Dashboard provide navigation"
            )
        m = re.match(r"^\s*\|\s*Overall score\s*\|", line)
        if m:
            failures.append(
                f"line {index + 1}: Overall score row must render "
                "'| **Overall score** | **<score>** (<band>) |' - "
                "field name and score display bold"
            )
        m = re.search(r"\[Project `?([^`\]]+)`?\]\(#project-", line)
        if m and "Projects" in line:
            failures.append(
                f"line {index + 1}: Projects row link text carries a 'Project' "
                f"prefix - render bare names like '[{m.group(1)}](#project-...)'"
            )
    return failures

def check_tables(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for start, rows in table_blocks(lines, fences):
        end = start + len(rows)
        if start > 0 and lines[start - 1].strip():
            failures.append(
                f"line {start + 1}: table is not preceded by a blank line"
            )
        if end < len(lines) and lines[end].strip():
            failures.append(
                f"line {end + 1}: table is not followed by a blank line"
            )
        for offset, row in enumerate(rows):
            if row.startswith("||"):
                failures.append(f"line {start + offset + 1}: table row starts with '||'")
        if len(rows) < 2:
            continue
        sep_index = next(
            (index for index, row in enumerate(rows) if sep_like(content_cells(row))),
            None,
        )
        if sep_index is None:
            failures.append(f"line {start + 1}: table has no separator row")
            continue
        if sep_index != 1:
            failures.append(
                f"line {start + sep_index + 1}: separator row is not the second table row"
            )
        for index, cell in enumerate(content_cells(rows[sep_index])):
            if "-" not in cell:
                failures.append(
                    f"line {start + sep_index + 1}: separator cell {index + 1} has no hyphen"
                )
        for index, row in enumerate(rows):
            if index != sep_index and is_separator(content_cells(row)):
                failures.append(
                    f"line {start + index + 1}: duplicate separator row inside table"
                )
        data_rows = [
            row
            for index, row in enumerate(rows)
            if index not in (0, sep_index) and not is_separator(content_cells(row))
        ]
        if data_rows:
            ncols = max(len(content_cells(row)) for row in data_rows)
            for column in range(ncols):
                if all(
                    column >= len(content_cells(row))
                    or content_cells(row)[column] in ("", "-")
                    for row in data_rows
                ):
                    failures.append(
                        f"line {start + 1}: column {column + 1} carries no value in any row"
                    )
        if sep_index != 1:
            continue
        header = content_cells(rows[0])
        widths = [len(cell) for cell in header]
        for position, row in enumerate(rows[2:], start=2):
            cells = content_cells(row)
            if is_separator(cells):
                continue
            if len(cells) != len(header):
                failures.append(f"line {start + position + 1}: table column count differs from header")
                continue
            widths = [max(widths[index], len(cell)) for index, cell in enumerate(cells)]
        raw_separator = raw_cells(rows[1])
        if any(cell != cell.strip() for cell in raw_separator):
            failures.append(f"line {start + 2}: table separator has spaces around hyphens")
        if len(raw_separator) != len(widths):
            failures.append(f"line {start + 2}: table separator column count differs from header")
        else:
            for index, cell in enumerate(raw_separator):
                expected = "-" * (widths[index] + 2)
                if cell != expected:
                    failures.append(
                        f"line {start + 2}: separator width in column {index + 1} is not {len(expected)}"
                    )
        header_positions = [index for index, char in enumerate(rows[0]) if char == "|"]
        for offset, row in enumerate(rows[2:], start=2):
            if is_separator(content_cells(row)):
                continue
            positions = [index for index, char in enumerate(row) if char == "|"]
            if positions != header_positions:
                failures.append(f"line {start + offset + 1}: table pipes are not vertically aligned")
    return failures


def check_bold_markers(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        stripped = strip_spans(line)
        if len(re.findall(r"\*\*", stripped)) % 2:
            failures.append(
                f"line {index + 1}: unbalanced '**' marker: {line[:80]}"
            )
        if re.search(r"\*-\s*\*\*|\*\*\s*-\*(?!\*)", stripped):
            failures.append(
                f"line {index + 1}: stray '*' adjacent to '**' marker: {line[:80]}"
            )
        if re.match(r"^\*\*[^*]+\.\*\*\s*$", line):
            failures.append(
                f"line {index + 1}: bold pseudo-heading ends with a period: {line[:80]}"
            )
        if re.search(r"\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2}", line):
            failures.append(
                f"line {index + 1}: '..' range - use 'between X and Y' or 'X to Y': {line[:80]}"
            )
    return failures


def check_ids(text: str) -> list[str]:
    failures: list[str] = []
    findings = set(re.findall(r"FND-[A-Z]{3}-[0-9]{3}", text))
    for match in re.finditer(r"RSK-[0-9]{3}.{0,240}?(FND-[A-Z]{3}-[0-9]{3})", text, re.DOTALL):
        if match.group(1) not in findings:
            failures.append(f"risk cites unknown finding {match.group(1)}")
    for match in re.finditer(r"REC-[0-9]{3}.{0,240}?(FND-[A-Z]{3}-[0-9]{3})", text, re.DOTALL):
        if match.group(1) not in findings:
            failures.append(f"recommendation cites unknown finding {match.group(1)}")
    return failures


FINDING_REQUIRED = [
    "Pillar:",
    "Severity:",
    "Type:",
    "Targets:",
    "Basis:",
    "Criteria:",
    "Impact:",
    "Recommendation:",
    "Method:",
    "Confidence:",
    "Mitigation:",
    "Evidence:",
]
RISK_REQUIRED = [
    "Severity:",
    "Likelihood:",
    "Residual:",
    "Impact:",
    "Trigger:",
    "Controls:",
    "Mitigation:",
    "Closure:",
    "Source:",
    "Confidence:",
]
FINDING_STATUS = ("Open", "Closed", "Pass")
CHANGE_VALUES = ("New", "Unchanged", "Reopened", "Closed")
RISK_STATUS = ("Open", "Accepted", "Transferred", "Monitoring", "Closed")
VERIFICATION_QUALIFIERS = ("Verified", "Confirmed", "Reported")
FINDING_PILLARS = ("ARC", "CQY", "SEC", "INF", "AIP", "CPR", "API", "STR")
FINDING_ID = re.compile(r"FND-(?:ARC|CQY|SEC|INF|AIP|CPR|API|STR)-\d{3}")
ABSENCE_VALUES = ("No documented rationale", "Deliberate - recorded decision",
                  "Undetermined")
EMPTY_FIELD_VALUE = re.compile(r"^(N/?A|N/D|NOT SPECIFIED|NIEOKREŚLON)\b", re.IGNORECASE)


def field_value(block: str, field: str) -> str:
    match = re.search(rf"\*\*{re.escape(field)}:\*\*\s*(.*)", block)
    return match.group(1).strip() if match else ""


def field_token(value: str) -> str:
    """The leading vocabulary token of a field or cell value - a token and
    its qualifier join with a comma (`High, chain traced`)."""
    return value.split(",", 1)[0].split(" ")[0].strip()


def check_description_paragraphs(lines: list[str]) -> list[str]:
    failures: list[str] = []
    for index, line in enumerate(lines):
        if not re.match(r"^### (FND|RSK|REC|TDR)-", line):
            continue
        cursor = index + 1
        body: list[str] = []
        while cursor < len(lines) and not re.match(r"^[*-] \*\*", lines[cursor])                 and not lines[cursor].startswith("#"):
            body.append(lines[cursor])
            cursor += 1
        if not any(segment.strip() for segment in body):
            failures.append(
                f"{line[4:][:70]}: missing description paragraph after heading"
            )
    return failures


def check_finding_blocks(lines: list[str]) -> list[str]:
    if is_defect(NL.join(lines)):
        return check_defect_blocks(lines)
    if is_brief(NL.join(lines)):
        return check_brief_blocks(lines)
    failures: list[str] = []
    mode = evidence_mode(NL.join(lines))
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        pillar = re.match(r"FND-([A-Z]{3})-\d{3}", name)
        if pillar and pillar.group(1) not in FINDING_PILLARS:
            failures.append(
                f"{name}: pillar code '{pillar.group(1)}' is not one of "
                f"{'/'.join(FINDING_PILLARS)} - expected FND-<pillar>-NNN"
            )
        for field in FINDING_REQUIRED:
            if f"**{field}**" not in block:
                failures.append(
                    f"{name}: missing {field[:-1]} - expected literal "
                    f"'- **{field}** <value>'"
                )
        status = field_value(block, "Status")
        if status and not re.match(rf"^({'|'.join(FINDING_STATUS)})\b", status):
            failures.append(f"{name}: Status is not a lifecycle value (Open/Closed/Pass)")
        change = field_value(block, "Change")
        if change and not re.match(rf"^({'|'.join(CHANGE_VALUES)})\b", change):
            failures.append(f"{name}: Change is not a provenance value (New/Unchanged/Reopened/Closed)")
        absence = field_value(block, "Absence")
        if absence and not EMPTY_FIELD_VALUE.match(absence) \
                and not re.match(rf"^({'|'.join(ABSENCE_VALUES)})\b", absence):
            failures.append(f"{name}: Absence is not an allowed token")
        for field in ("Security", "Exploitability", "Absence"):
            value = field_value(block, field)
            if EMPTY_FIELD_VALUE.match(value):
                failures.append(f"{name}: {field} renders {value.split(' ')[0]} - omit the line entirely")
        criteria_field = field_value(block, "Criteria")
        if EMPTY_FIELD_VALUE.match(criteria_field):
            failures.append(
                f"{name}: Criteria renders {criteria_field.split(' ')[0]} - name a declared "
                "criteria-table row instead"
            )
        verification = field_value(block, "Verification")
        if verification and not re.match(r"^(Yes|No)\b", verification):
            failures.append(f"{name}: Verification value must start with Yes or No")
        confirmation = field_value(block, "Confirmation")
        if confirmation and not re.match(r"^(Yes|No)\b", confirmation):
            failures.append(f"{name}: Confirmation value must start with Yes or No")
        if mode in ("executed-readonly", "executed-commands") and not confirmation:
            failures.append(
                f"{name}: missing Confirmation - expected literal "
                "'- **Confirmation:** <Yes | No - execution basis>' "
                "under executed evidence modes"
            )
        if mode == "source-only" and confirmation:
            failures.append(f"{name}: Confirmation is omitted under source-only")
        breaking = field_value(block, "Breaking")
        if breaking and not re.match(r"^(None|Internal|Public API)\b", breaking):
            failures.append(f"{name}: Breaking is not None/Internal/Public API")
        applicability = field_value(block, "Applicability")
        if applicability and not re.match(
            r"^(applicable|conditional|inapplicable|unverified)\b", applicability
        ):
            failures.append(f"{name}: Applicability is not an allowed token")
    return failures


CRITERIA_ID_SHAPE = re.compile(r"^[A-Z]{3}-[A-Z0-9]+(?:-[A-Z0-9]+)*$")
CRITERIA_REDUNDANT_ONE = re.compile(r"^([A-Z]{3}-[A-Z]+(?:-[A-Z]+)*)-(0?1)$")


def declared_criteria(lines: list[str]) -> tuple[list[str], list[str]]:
    criteria: list[str] = []
    heading_issues: list[str] = []
    for index, line in enumerate(lines):
        if re.match(
            r"(?:\*\*Criteri\w*\s+tables?\*\*|#{2,3}\s+Criteri\w*\s+tables?\s*$)",
            line,
        ) and not re.match(
            r"(?:\*\*Criteria table\*\*|#{2,3}\s+Criteria table\s*$)",
            line,
            re.IGNORECASE,
        ):
            heading_issues.append(
                f"line {index + 1}: use '**Criteria table**' - "
                "the criteria table heading is plural-only"
            )
            continue
        if not re.match(
            r"(?:\*\*Criteria table\*\*|#{2,3}\s+Criteria table\s*$)",
            line,
            re.IGNORECASE,
        ):
            continue
        j = index + 1
        while j < len(lines) and not lines[j].lstrip().startswith("|"):
            if re.match(r"\*\*[^*]+\*\*", lines[j]) or lines[j].startswith("#"):
                break
            j += 1
        if j >= len(lines) or not lines[j].lstrip().startswith("|"):
            continue
        header = [cell.strip() for cell in lines[j].strip("|").split("|")]
        if not header or header[0].lower() != "criteria":
            continue
        j += 1
        if j < len(lines) and set(lines[j].strip()) <= set("|-: "):
            j += 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            cell = lines[j].strip("|").split("|")[0].strip().strip("`")
            if cell and not cell.startswith("<"):
                criteria.append(cell)
            j += 1
    return criteria, heading_issues


def check_readiness_vs_criteria(text: str) -> list[str]:
    """READY verdict conflicts with unresolved critical/high criteria rows."""
    failures: list[str] = []
    ready_stated = False
    for line in text.split("\n"):
        if "readiness" not in line.lower():
            continue
        if re.search(r"\bPENDING\b|\bNOT\s+READY\b|\bNOT\s+ASSESSED\b", line):
            continue
        if re.search(r"\bREADY\b", line):
            ready_stated = True
            break
    if not ready_stated:
        return failures
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if not re.match(
            r"(?:\*\*Criteria table\*\*|#{2,3}\s+Criteria table\s*$)",
            line,
            re.IGNORECASE,
        ):
            continue
        j = index + 1
        while j < len(lines) and not lines[j].lstrip().startswith("|"):
            if re.match(r"\*\*[^*]+\*\*", lines[j]) or lines[j].startswith("#"):
                break
            j += 1
        if j >= len(lines) or not lines[j].lstrip().startswith("|"):
            continue
        header = [
            cell.strip().lower()
            for cell in lines[j].strip("|").split("|")
        ]
        try:
            crit_col = header.index("criticality")
            out_col = header.index("outcome")
        except ValueError:
            continue
        j += 1
        if j < len(lines) and set(lines[j].strip()) <= set("|-: "):
            j += 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            cells = [
                cell.strip().strip("`").upper()
                for cell in lines[j].strip("|").split("|")
            ]
            if (
                len(cells) > max(crit_col, out_col)
                and cells[crit_col] in ("CRITICAL", "HIGH")
                and cells[out_col] in ("UNKNOWN", "NOT_ASSESSED")
            ):
                failures.append(
                    f"line {j + 1}: READY verdict conflicts with unresolved "
                    f"{cells[crit_col].lower()} criterion {cells[0]}"
                )
            j += 1
    return failures


def check_criteria_references(lines: list[str], style: str) -> list[str]:
    declared_list, failures = declared_criteria(lines)
    declared = set(declared_list)
    for cid in declared_list:
        if not CRITERIA_ID_SHAPE.match(cid):
            failures.append(
                f"Criteria table: '{cid}' must use a three-letter uppercase prefix "
                "(e.g. TST-UNIT, MNT-COHES, DEP-BUILD, SCA-POOL, COM-DATA, DLY-HIST, SKL-PRES)"
            )
            continue
        one = CRITERIA_REDUNDANT_ONE.match(cid)
        if one:
            stem = one.group(1)
            has_sibling = any(
                other != cid and other.startswith(stem + "-") for other in declared
            )
            if not has_sibling:
                failures.append(
                    f"Criteria table: '{cid}' has an unnecessary '-{one.group(2)}' suffix - "
                    f"use '{stem}' when no '{stem}-02' sibling exists"
                )
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    used = False
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        value = field_value(block, "Criteria")
        if not value or value.startswith("<"):
            continue
        used = True
        token = re.split(r"\s+-\s+|,\s*", value, maxsplit=1)[0].strip()
        if declared and token not in declared:
            failures.append(
                f"{name}: Criteria '{token}' is not a declared criteria-table row"
            )
    if used and not declared and style == "audit":
        failures.append(
            "findings name criteria but no Criteria table is declared - "
            "add the Criteria table to Auditing Methodology per "
            "process/report-format/methodology-scoring.md"
        )
    return failures


def check_risk_blocks(lines: list[str]) -> list[str]:
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### RSK-")]
    fnd_blocks = {m.group(1) for line in lines
                  for m in [re.match(r"###\s+(FND-[A-Z]{3}-\d{3})", line)] if m}
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        for field in RISK_REQUIRED:
            if f"**{field}**" not in block:
                failures.append(
                    f"{name}: missing {field[:-1]} - expected literal "
                    f"'- **{field}** <value>'"
                )
        status = field_value(block, "Status")
        if status and not re.match(rf"^({'|'.join(RISK_STATUS)})\b", status):
            failures.append(f"{name}: Status is not a treatment value (Open/Accepted/Transferred/Monitoring/Closed)")
        owner = field_value(block, "Owner")
        if owner and EMPTY_FIELD_VALUE.match(owner):
            failures.append(f"{name}: Owner renders an unspecified value - omit the line entirely")
        if re.search(r"^\*\s+\*\*Owner:\*\*\s*$", block, re.MULTILINE):
            failures.append(f"{name}: Owner renders an empty value - omit the line entirely")
        source = field_value(block, "Source")
        if source and fnd_blocks:
            src = re.search(FINDING_ID, source)
            if not src or src.group(0) not in fnd_blocks:
                failures.append(f"{name}: Source does not name a defined finding")
    # Summary rows must carry each block's title text so translation pairs
    # can verify the register against its detail blocks. Glossary-link
    # markup inside a cell is normalized away before comparing.
    for start in starts:
        hm = re.match(r"###\s+(RSK-\d{3}):?\s*(.*)$", lines[start])
        if not hm:
            continue
        ident = hm.group(1)
        title = re.sub(r"\s*\(.*?\)\s*$", "", hm.group(2).strip())
        for line in lines:
            if re.match(rf"^\|\s*\[{re.escape(ident)}\]", line):
                plain = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line)
                if title not in plain:
                    failures.append(
                        f"{ident}: register row does not contain its block title"
                    )
                break
    return failures


REC_REQUIRED = [
    "Priority:",
    "Finding:",
    "Condition:",
    "Impact:",
    "Effort:",
    "Complexity:",
    "Verification:",
]
TDR_REQUIRED = [
    "Category:",
    "Source:",
]
TDR_CATEGORIES = ("Reliability", "Performance Efficiency", "Security", "Maintainability")
TDR_STATUS = ("Open", "In progress", "Resolved")


def check_rec_blocks(lines: list[str]) -> list[str]:
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### REC-")]
    rec_ids = {m.group(1) for start in starts
               for m in [re.match(r"###\s+(REC-\d{3})", lines[start])] if m}
    fnd_blocks = {m.group(1) for line in lines
                  for m in [re.match(r"###\s+(FND-[A-Z]{3}-\d{3})", line)] if m}
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        for field in REC_REQUIRED:
            if f"**{field}**" not in block:
                failures.append(
                    f"{name}: missing {field[:-1]} - expected literal "
                    f"'- **{field}** <value>'"
                )
        priority = field_value(block, "Priority")
        if priority and not re.match(r"^P[1-4]\b", priority):
            failures.append(f"{name}: Priority is not P1-P4")
        finding = field_value(block, "Finding")
        if finding:
            ref = re.search(FINDING_ID, finding)
            if not ref or ref.group(0) not in fnd_blocks:
                failures.append(f"{name}: Finding does not name a defined finding")
        desc_zone = block.split("- **", 1)[0]
        if re.search(r"Resolves\s+\[?FND-", desc_zone):
            failures.append(
                f"{name}: description restates 'Resolves FND-XXX' - "
                "the Finding field already carries that link"
            )
        depends = field_value(block, "Depends")
        if depends and not re.match(r"^none\b", depends, re.IGNORECASE):
            for ref in re.findall(r"REC-\d{3}", depends):
                if ref not in rec_ids:
                    failures.append(f"{name}: Depends cites undefined {ref}")
    return failures


def check_tdr_blocks(lines: list[str]) -> list[str]:
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### TDR-")]
    fnd_blocks = {m.group(1) for line in lines
                  for m in [re.match(r"###\s+(FND-[A-Z]{3}-\d{3})", line)] if m}
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        for field in TDR_REQUIRED:
            if f"**{field}**" not in block:
                failures.append(
                    f"{name}: missing {field[:-1]} - expected literal "
                    f"'- **{field}** <value>'"
                )
        category = field_value(block, "Category")
        if category and not re.match(rf"^({'|'.join(TDR_CATEGORIES)})\b", category):
            failures.append(f"{name}: Category is not a CISQ characteristic")
        status = field_value(block, "Status")
        if status and not re.match(rf"^({'|'.join(TDR_STATUS)})\b", status):
            failures.append(f"{name}: Status is not Open/In progress/Resolved")
        source = field_value(block, "Source")
        if source and not source.startswith("Direct observation"):
            ref = re.search(FINDING_ID, source)
            if not ref or ref.group(0) not in fnd_blocks:
                failures.append(f"{name}: Source is not a finding or Direct observation")
    return failures


SCORE_INTERVAL = re.compile(
    r"(\d+(?:\.\d+)?)/(\d+)\s*\[(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)\]"
)


def check_scorecard_interval(text: str) -> list[str]:
    failures: list[str] = []
    for match in SCORE_INTERVAL.finditer(text):
        score, denom, lo, hi = (
            float(match.group(1)), float(match.group(2)),
            float(match.group(3)), float(match.group(4)),
        )
        label = match.group(0)
        if lo >= hi:
            failures.append(
                f"interval {label} is degenerate - omit the brackets when lo equals hi"
            )
        elif not lo <= score <= hi:
            failures.append(
                f"interval {label} does not contain its point score"
            )
        if denom and (lo < 0 or hi > denom):
            failures.append(f"interval {label} falls outside the 0-{int(denom)} scale")
    return failures


LEGACY_FIELDS = [
    "Target Files/Modules",
    "Requirement Basis",
    "Absence Assessment",
    "Verification State",
    "Countercheck",
    "Counter-check",
    "Security Classification",
    "Remediation Status",
    "Remediation Recommendation",
    "Verification Method",
    "Exploitability Narrative",
    "Source Finding",
    "Triggering Condition",
    "Existing Controls",
    "Residual Risk",
    "Treatment State",
    "Closure Trigger",
    "Remediation Cost",
    "Cost of Delay",
]

RENAMED_LABELS = [
    "Mitigating factors",
    "Runtime confirmed",
    "Runtime",
    "Verified",
    "Defect scenario",
    "Evidence level",
    "Provenance basis",
    "Breaking change",
    "Depends on",
    "Effort confidence",
    "Acceptance milestone",
    "Closure evidence",
    "Cost model",
]


def check_legacy_fields(lines: list[str], fences: list[bool], text: str = "") -> list[str]:
    failures: list[str] = []
    pattern = re.compile(r"\*\*(" + "|".join(re.escape(f) for f in LEGACY_FIELDS) + r"):\*\*")
    renamed_labels = list(RENAMED_LABELS)
    renamed = re.compile(r"\*\*(" + "|".join(re.escape(f) for f in renamed_labels) + r"):\*\*")
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        match = pattern.search(line)
        if match:
            failures.append(
                f"line {index + 1}: legacy field name {match.group(1)} - "
                "expected the current field name per findings-registers.md"
            )
        renamed_match = renamed.search(line)
        if renamed_match:
            failures.append(
                f"line {index + 1}: superseded field label {renamed_match.group(1)} - "
                "field labels are single words per findings-registers.md"
            )
    return failures


def findings_heading(text: str) -> str:
    if is_defect(text) or is_brief(text):
        return "Findings"
    if report_style(text) in ("hunt", "review"):
        return "Domain Findings"
    return "Technical Findings"


def check_finding_summary(text: str) -> list[str]:
    block = section_block(text, rf"^#{{2,3}}\s+{findings_heading(text)}\s*$")
    if not block:
        return []
    lines = block.split("\n")
    header_index = next(
        (index for index, line in enumerate(lines) if line.startswith("|") and "FND-" not in line),
        None,
    )
    if header_index is None:
        return []
    cells = [cell.strip() for cell in raw_cells(lines[header_index])]
    failures = []
    for wanted in ("Finding",):
        if wanted not in cells:
            failures.append(f"findings summary table lacks a {wanted} column")
    for legacy in ("Finding ID", "Remediation Status"):
        if legacy in cells:
            failures.append(f"findings summary table still uses legacy column {legacy}")
    if is_defect(text) or is_brief(text):
        vocab_map = DEFECT_SUMMARY_VOCAB if is_defect(text) else BRIEF_SUMMARY_VOCAB
        for wanted in vocab_map:
            if wanted not in cells:
                failures.append(f"findings summary table lacks a {wanted} column")
        for row in lines[header_index + 2 :]:
            if not row.startswith("|"):
                break
            row_cells = [cell.strip() for cell in raw_cells(row)]
            if not any("FND-" in cell for cell in row_cells):
                continue
            for column, vocab in vocab_map.items():
                if column not in cells:
                    continue
                index = cells.index(column)
                if len(row_cells) <= index:
                    continue
                value = row_cells[index]
                if value and not re.match(rf"^({'|'.join(vocab)})\b", value):
                    failures.append(
                        f"findings summary row has bad {column} '{value}' - "
                        f"expected {'/'.join(vocab)}"
                    )
        return failures
    status_idx = cells.index("Status") if "Status" in cells else -1
    change_idx = cells.index("Change") if "Change" in cells else -1
    verification_idx = cells.index("Verification") if "Verification" in cells else -1
    for row in lines[header_index + 2 :]:
        if not row.startswith("|"):
            break
        row_cells = [cell.strip() for cell in raw_cells(row)]
        if not any("FND-" in cell for cell in row_cells):
            continue
        if status_idx >= 0 and len(row_cells) > status_idx:
            value = row_cells[status_idx]
            if value and field_token(value) not in FINDING_STATUS:
                failures.append(
                    f"findings summary row has non-lifecycle Status '{value}' - "
                    "expected Open/Closed/Pass"
                )
        if change_idx >= 0 and len(row_cells) > change_idx:
            value = row_cells[change_idx]
            if value and field_token(value) not in CHANGE_VALUES:
                failures.append(
                    f"findings summary row has non-provenance Change '{value}' - "
                    "expected New/Unchanged/Reopened/Closed"
                )
        if verification_idx >= 0 and len(row_cells) > verification_idx:
            value = row_cells[verification_idx]
            if value and field_token(value) not in VERIFICATION_QUALIFIERS:
                failures.append(
                    f"findings summary row has bad Verification '{value}' - "
                    "expected Verified/Confirmed/Reported or empty"
                )
    return failures


def check_finding_counts(text: str) -> list[str]:
    failures: list[str] = []
    heading = findings_heading(text)
    hunt = heading in ("Domain Findings", "Findings")
    pattern = re.compile(rf"^#{{2,3}}\s+{re.escape(heading)}\s*$", re.MULTILINE)
    for match in pattern.finditer(text):
        rest = text[match.end() :]
        if hunt:
            # ### domain headings interleave with ### FND- blocks inside the register,
            # so only a level-2 heading ends the section.
            end = re.search(r"^##\s", rest, re.MULTILINE)
        else:
            end = re.search(r"^#{2,3}\s+(?!FND-)", rest, re.MULTILINE)
        block = rest[: end.start()] if end else rest
        blocks = len(re.findall(r"^###\s+FND-", block, re.MULTILINE))
        if is_brief(text):
            # The brief register allows one-line `- **FND-` entries instead of
            # blocks for lower severities - both forms count as findings.
            blocks += len(
                re.findall(r"^-\s+\*\*FND-[A-Z]{3}-\d{3}", block, re.MULTILINE)
            )
        # The hunt register opens its per-domain ### headings after the summary table,
        # so the summary ends at the first ### heading of any kind.
        first_block = re.search(
            r"^###\s+\S" if hunt else r"^###\s+FND-", block, re.MULTILINE
        )
        summary_part = block[: first_block.start()] if first_block else block
        rows = 0
        row_ids: set[str] = set()
        for line in summary_part.split("\n"):
            if line.startswith("|") and "FND-" in line:
                rows += 1
                cell_id = re.search(r"FND-[A-Z]{3}-\d{3}", line)
                if cell_id:
                    row_ids.add(cell_id.group(0))
        if is_brief(text):
            block_ids = set(
                re.findall(r"^###\s+(FND-[A-Z]{3}-\d{3})", block, re.MULTILINE)
            )
            for bid in sorted(block_ids - row_ids):
                failures.append(
                    f"{heading}: ### {bid} has a block but no summary-table row - "
                    "every finding carries one row"
                )
        elif blocks and rows != blocks:
            label = "finding record(s)" if is_brief(text) else "### FND- block(s)"
            failures.append(
                f"{heading}: summary cites {rows} finding row(s) "
                f"but the section defines {blocks} {label}"
            )
    return failures


SCORE_PAIR = re.compile(r"(\d+(?:\.\d+)?)/(\d+)")


SCORECARD_MARKER = re.compile(
    r"(?:^#{1,4}\s+Scorecard Summary\s*$|\*\*Scorecard Summary\*\*)",
    re.MULTILINE,
)


SCORECARD_DIMENSIONS = [
    "Functional Suitability",
    "Testability",
    "Design Soundness",
    "Code Quality",
    "Code Style",
    "Stack Alignment",
    "Dependency Health",
    "Maintainability",
    "Structure",
    "Deployability",
    "Scalability",
    "Security",
    "Compliance",
    "Observability",
    "Operational Safety",
    "Documentation",
    "API Compatibility",
    "Delivery & Continuity",
    "Originality & Licensing",
    "Skill Definition",
]

DOC_INFO_FIELDS = {
    "Report Revision",
    "Report Date",
    "Report Style",
    "Review Scope",
    "Detail Level",
    "Evaluation Scale",
    "Language",
    "Translations",
    "Audit Purpose",
    "Target Environment",
    "Verification Scope",
    "Evidence Mode",
    "Subject Revision",
    "Dirty-Tree State",
    "Skill Version",
    "Time taken",
    "Previous Report",
    "Projects",
    "Project",
    "Subject Version",
    "Assessment Scope",
    "Known Horizon",
}
DOC_INFO_REQUIRED = {
    "Report Revision",
    "Report Date",
    "Report Style",
    "Detail Level",
    "Evaluation Scale",
    "Language",
    "Verification Scope",
    "Evidence Mode",
    "Subject Revision",
    "Skill Version",
    "Time taken",
}

DASHBOARD_BLOCK = re.compile(r"^#{2,3}\s+Health Dashboard\s*$", re.MULTILINE)
SCORE_VALUE = re.compile(
    r"^(?:\d+(?:\.\d+)?/\d+|[★☆]+|Unknown)"
    r"(?:\s*\[\d+(?:\.\d+)?-\d+(?:\.\d+)?\])?$"
)


def dimension_slug(name: str) -> str:
    """Model dimension key for a canonical scorecard display name."""
    return re.sub(r"[ _]+", "_", name.replace("&", "").lower()).strip("_")


DIMENSION_IDS = {name: dimension_slug(name) for name in SCORECARD_DIMENSIONS}
DIMENSION_NAMES = {ident: name for name, ident in DIMENSION_IDS.items()}
PHASES = (
    "intake",
    "parameter-configuration",
    "scope-definition",
    "evidence-gathering",
    "category-assessment",
    "synthesis",
    "validation",
)
GATE_TIERS = ("explicit", "convention", "discovered", "default", "automated", "unknown")
REQUIRED_GATES = (
    "audit-mode",
    "project-inclusion",
    "parameters-acceptance",
    "report-delivery",
)
ARTIFACT_KINDS = ("params", "model", "state", "part", "report", "translation", "findings")

# Policy-3 headline records - dimension group and tier mirror
# `references/criteria-catalogue.json` and the same tables in
# scripts/check-model.py; the mirrored-logic parity rule in
# docs/MAINTENANCE.md applies.
DIMENSION_GROUP = {ident: "product" for ident in DIMENSION_IDS.values()}
DIMENSION_GROUP.update(
    {
        "delivery_continuity": "process",
        "originality_licensing": "process",
        "skill_definition": "process",
    }
)
DIMENSION_TIER = {
    "functional_suitability": 3,
    "testability": 3,
    "design_soundness": 2,
    "code_quality": 2,
    "code_style": 1,
    "stack_alignment": 1,
    "dependency_health": 2,
    "maintainability": 2,
    "structure": 1,
    "deployability": 2,
    "scalability": 2,
    "security": 3,
    "compliance": 2,
    "observability": 2,
    "operational_safety": 3,
    "documentation": 2,
    "api_compatibility": 2,
    "delivery_continuity": 1,
    "originality_licensing": 1,
    "skill_definition": 1,
}
HEADLINE_ROWS = ("Product Quality", "Engineering Process", "Overall Score")
HEADLINE_TABLE_ROWS = ("Product Quality", "Engineering Process")
HEADLINE_LABELS = HEADLINE_ROWS + ("Overall score",)
HEADLINE_RECORD = {
    "Product Quality": "product",
    "Engineering Process": "process",
    "Overall Score": "single",
}
HEADLINE_VALUE = re.compile(r"^(\d+(?:\.\d+)?)/(\d+)")
HEADLINE_CEILING = re.compile(r"\bceiling\s+(\d+(?:\.\d+)?)", re.IGNORECASE)
PRODUCT_ONLY = re.compile(r"product-only", re.IGNORECASE)
CEILING_WORD = re.compile(r"\bceiling\b", re.IGNORECASE)
REQUIREMENT_HEADING = re.compile(
    r"^(#{2,4})\s+Requirements Conformance\s*$", re.MULTILINE
)
REQUIREMENT_RANGE = re.compile(
    rf"\b[A-Z]{{1,4}}-\d{{1,3}}\s*"
    rf"(?:\bthrough\b|\bto\b|\.{{2,}}|{chr(0x2026)}|[-{ENDASH}{EMDASH}])"
    rf"\s*[A-Z]{{1,4}}-\d{{1,3}}\b",
    re.IGNORECASE,
)


def dashboard_sections(text: str) -> list[tuple[int, str]]:
    """(position, body) of every `##`/`### Health Dashboard` section - a
    section ends at the next heading whose level is less than or equal to
    the dashboard heading's own level."""
    blocks: list[tuple[int, str]] = []
    for match in DASHBOARD_BLOCK.finditer(text):
        level = len(match.group(0)) - len(match.group(0).lstrip("#"))
        start = match.end()
        boundary = re.search(rf"^#{{1,{level}}}\s", text[start:], re.MULTILINE)
        end = start + (boundary.start() if boundary else len(text) - start)
        blocks.append((start, text[start:end]))
    return blocks


def dimension_tables(block: str, offset: int = 0) -> list[tuple[int, list[list[str]]]]:
    """Return parsed Dimension|Score tables inside a text block with the
    absolute position of each table's first row."""
    found: list[tuple[int, list[str]]] = []
    table: list[str] = []
    tstart = 0
    cursor = 0
    for line in block.split("\n"):
        if line.startswith("|"):
            if not table:
                tstart = cursor
            table.append(line)
        elif table:
            found.append((offset + tstart, table))
            table = []
        cursor += len(line) + 1
    if table:
        found.append((offset + tstart, table))
    parsed = []
    for position, rows in found:
        if len(rows) < 2:
            continue
        header = [cell.strip() for cell in raw_cells(rows[0])]
        if "Dimension" in header and "Score" in header:
            parsed.append(
                (position, [[cell.strip() for cell in raw_cells(row)] for row in rows])
            )
    return parsed


def dimension_name(cell: str) -> str:
    """Display name inside a scorecard dimension cell - a `[Name](#anchor)`
    link uses `Name`, and emphasis and backticks strip away."""
    cell = cell.strip()
    link = re.match(r"\[([^\]]+)\]\([^)]*\)", cell)
    if link:
        cell = link.group(1)
    return cell.strip("*` ")


def check_scorecard_dimensions(text: str) -> list[str]:
    failures: list[str] = []
    tables: list[list[list[str]]] = []
    marked: list[list[list[str]]] = []
    for marker in SCORECARD_MARKER.finditer(text):
        rest = text[marker.end():]
        lines = rest.split("\n")
        table = []
        for line in lines:
            if line.startswith("|"):
                table.append(line)
            elif table:
                break
        if len(table) >= 2:
            parsed = [[cell.strip() for cell in raw_cells(row)] for row in table]
            tables.append(parsed)
            marked.append(parsed)
    multi_project = "Project Inventory" in text
    pivoted = multi_project and audit_variant(text) not in ("", "legacy")
    for table in marked:
        header = table[0]
        if pivoted:
            if not (
                header[0] == "Dimension"
                and len(header) >= 3
                and "Score" not in header
                and all(header[1:])
            ):
                failures.append(
                    "Scorecard Summary header is "
                    f"{header} - the decision-first multi-project scorecard "
                    "carries `Dimension` plus one column per project"
                )
            continue
        allowed = (
            ["Project", "Dimension", "Score"]
            if multi_project
            else ["Dimension", "Score"]
        )
        if header not in (allowed, ["Dimension", "Score"]):
            failures.append(
                "Scorecard Summary header is "
                f"{header} - it carries exactly `Dimension` and `Score` columns"
                + (" plus a leading `Project` column in a multi-project report"
                   if multi_project else "")
            )
    for _, block in dashboard_sections(text):
        tables.extend(parsed for _, parsed in dimension_tables(block))
    seen: set[tuple] = set()
    uniq: list[list[list[str]]] = []
    for table in tables:
        key = tuple(tuple(row) for row in table)
        if key in seen:
            continue
        seen.add(key)
        uniq.append(table)
    for table in uniq:
        header = table[0]
        if "Dimension" not in header:
            continue
        if "Score" not in header:
            if not pivoted:
                continue
            position = -1
            for row in table[2:]:
                name = dimension_name(row[0])
                if name in ("", "Overall score"):
                    continue
                try:
                    pos = SCORECARD_DIMENSIONS.index(name)
                except ValueError:
                    failures.append(
                        f"scorecard dimension '{name}' is not in the canonical "
                        "set - keep the 20 fixed names so reports stay comparable"
                    )
                    continue
                if pos <= position:
                    failures.append(
                        f"scorecard dimension '{name}' is out of canonical order"
                    )
                position = max(position, pos)
                scores = [cell.strip() for cell in row[1:]]
                if scores and all(cell == "N/A" for cell in scores):
                    failures.append(
                        f"scorecard keeps an N/A row: {name} - "
                        "omit rows not applicable to any project"
                    )
                elif any(
                    cell != "N/A" and not SCORE_VALUE.match(cell)
                    for cell in scores
                ):
                    failures.append(
                        f"scorecard cells for '{name}' are {scores} - "
                        "expected n/m, star bar, Unknown, or N/A per project"
                    )
            continue
        position = -1
        last_project = None
        dim_idx = header.index("Dimension")
        score_idx = header.index("Score")
        proj_idx = header.index("Project") if "Project" in header else -1
        for row in table[2:]:
            if len(row) <= max(dim_idx, score_idx):
                continue
            name = dimension_name(row[dim_idx])
            score = row[score_idx].strip()
            if name in ("", "Overall score"):
                continue
            row_project = (
                row[proj_idx].strip()
                if proj_idx >= 0 and len(row) > proj_idx
                else None
            )
            if row_project != last_project:
                position = -1
                last_project = row_project
            try:
                pos = SCORECARD_DIMENSIONS.index(name)
            except ValueError:
                failures.append(
                    f"scorecard dimension '{name}' is not in the canonical set - "
                    "keep the 20 fixed names so reports stay comparable"
                )
                continue
            if pos <= position:
                failures.append(
                    f"scorecard dimension '{name}' is out of canonical order"
                )
            position = max(position, pos)
            if score == "N/A":
                failures.append(
                    f"scorecard keeps an N/A row: {name} - omit N/A rows entirely"
                )
            elif not SCORE_VALUE.match(score):
                failures.append(
                    f"scorecard cell for '{name}' is '{score}' - expected n/m, "
                    "star bar, or Unknown"
                )
    return failures


def check_health_dashboard(text: str) -> list[str]:
    failures: list[str] = []
    blocks = [block for _, block in dashboard_sections(text)]
    if "Document Information" not in text:
        return failures
    if not blocks:
        return failures  # required-sections already reports a missing dashboard
    multi_project = "Project Inventory" in text
    required = ("Risk Map", "Scorecard Summary", "Team & Continuity")
    for index, block in enumerate(blocks, 1):
        for label in required:
            pattern = rf"(\*\*{re.escape(label)}\*\*|^#+\s+{re.escape(label)}\s*$)"
            if not re.search(pattern, block, re.MULTILINE):
                failures.append(
                    f"Health Dashboard {index} has no '{label}' - the dashboard "
                    "carries a Risk Map, a Scorecard Summary, and a Team & Continuity line"
                )
        scorecard_at = re.search(
            r"(?:^#{1,4}\s+Scorecard Summary\s*$|\*\*Scorecard Summary\*\*)",
            block,
            re.MULTILINE,
        )
        pre = block[: scorecard_at.start()] if scorecard_at else block
        tc = re.search(r"\*\*Team & Continuity\*\*\s*(.+)", block)
        if tc and tc.group(1).startswith("Not collected"):
            failures.append(
                f"Health Dashboard {index}: Team & Continuity carries a "
                "Not-collected token - omit the line when nothing was collected"
            )
        shared = re.search(
            r"^#{1,3}\s+Evaluation Legend\s*$[\s\S]*?\|\s*Band\s*\|\s*Score\s*\|",
            text,
            re.MULTILINE,
        )
        if not shared and (
            "**Legend**" not in pre
            or not re.search(r"\|\s*Band\s*\|\s*Score\s*\|", pre)
        ):
            failures.append(
                f"Health Dashboard {index} has no Legend table before "
                "the Scorecard Summary - emit `**Legend**` and a "
                "Band/Score table with one row per scale band"
            )
        if audit_variant(text) == "decision":
            risk_at = re.search(
                r"(?:^#{1,4}\s+Risk Map\s*$|\*\*Risk Map\*\*)",
                block,
                re.MULTILINE,
            )
            if scorecard_at and risk_at and risk_at.start() < scorecard_at.start():
                failures.append(
                    f"Health Dashboard {index} shows the Risk Map before "
                    "the Scorecard Summary - the decision-first layout leads "
                    "with the scorecard"
                )
            if not re.search(
                r"(?:\*\*Interpretation limits\*\*|^#+\s+Interpretation Limits\s*$)",
                block,
                re.MULTILINE,
            ):
                failures.append(
                    f"Health Dashboard {index} has no Interpretation limits "
                    "note - the decision-first dashboard keeps readiness "
                    "limits adjacent to the scorecard"
                )
            if multi_project and not re.search(
                r"\|\s*Project\s*\|\s*Published score\s*\|\s*Readiness\s*\|",
                block,
            ):
                failures.append(
                    f"Health Dashboard {index} lacks the project overview "
                    "table - the decision-first dashboard opens with a "
                    "`Project | Published score | Readiness | "
                    "Key qualification` table"
                )
    for index, block in enumerate(blocks, 1):
        matrix = re.search(r"\*\*Risk Map\*\*[\s\S]*?(?=\n\*\*|\n#{1,4}\s|\Z)", block)
        if matrix:
            for rline in matrix.group(0).splitlines():
                if not rline.lstrip().startswith("|") or "Impact" in rline:
                    continue
                cells = [c.strip() for c in rline.strip().strip("|").split("|")]
                if (
                    len(cells) > 1
                    and cells[0]
                    and set(cells[0]) - set("|-: ")
                    and all(not c for c in cells[1:])
                ):
                    failures.append(
                        f"Health Dashboard {index}: Risk Map carries empty impact "
                        f"row '{cells[0]}' - omit rows with no risk in any cell"
                    )
    return failures


def check_doc_info_fields(text: str) -> list[str]:
    failures: list[str] = []
    defect = is_defect(text)
    brief = is_brief(text)
    heading = "Document Information"
    if defect:
        required = DEFECT_DOC_INFO_REQUIRED
    elif brief:
        required = BRIEF_DOC_INFO_REQUIRED
    else:
        required = DOC_INFO_REQUIRED
    match = re.search(rf"^#{{2,3}}\s+{heading}\s*$", text, re.MULTILINE)
    if not match:
        return failures
    rest = text[match.end():]
    boundary = re.search(r"^#{2,3}\s+", rest, re.MULTILINE)
    block = rest[: boundary.start() if boundary else len(rest)]
    labels: list[str] = []
    values: dict[str, str] = {}
    for line in block.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in raw_cells(line)]
        if len(cells) < 2:
            continue
        label = cells[0].strip("*` ")
        if not label or set(label) <= {"-", ":"} or label in ("Field", "Value"):
            continue
        if set(cells[1].strip()) <= {"-", ":"}:
            continue
        labels.append(label)
        values[label] = cells[1].strip()
    for field in sorted(required - set(labels)):
        failures.append(f"{heading} misses required row '{field}'")
    for label in labels:
        if label not in DOC_INFO_FIELDS:
            failures.append(
                f"{heading} carries non-canonical row '{label}'"
            )
    if "Skill Version" in values:
        if not re.fullmatch(r"\d+\.\d+\.\d+", values["Skill Version"]):
            failures.append(
                f"Skill Version renders '{values['Skill Version']}' - expected a bare "
                "version like 2.6.5, never prefixed with the skill name"
            )
    for label, value in values.items():
        if value in ("", "Not specified"):
            failures.append(
                f"{heading} row '{label}' carries an empty or "
                "Not specified value - omit the row instead"
            )
    return failures


def check_scorecard_mean(text: str) -> list[str]:
    failures: list[str] = []
    summaries: list[tuple[float, int]] = []
    for marker in SCORECARD_MARKER.finditer(text):
        rest = text[marker.end() :]
        lines = rest.split("\n")
        table = []
        for line in lines:
            if line.startswith("|"):
                table.append(line)
            elif table:
                break
        if len(table) < 3:
            continue
        header = [cell.strip() for cell in raw_cells(table[0])]
        score_idx = header.index("Score") if "Score" in header else -1
        if score_idx < 0:
            continue
        values: list[float] = []
        for row in table[2:]:
            cells = [cell.strip() for cell in raw_cells(row)]
            if len(cells) <= score_idx:
                continue
            pairs = SCORE_PAIR.findall(cells[score_idx])
            if pairs:
                num, denom = float(pairs[-1][0]), float(pairs[-1][1])
                if denom:
                    values.append(num / denom)
            elif "★" in cells[score_idx]:
                values.append(cells[score_idx].count("★") / 5)
        if values:
            summaries.append((sum(values) / len(values), len(values)))
    overalls: list[tuple[float, int]] = []
    for line in text.split("\n"):
        if line.startswith("|"):
            cells = [cell.strip() for cell in raw_cells(line)]
            if len(cells) >= 2 and cells[0].strip("*") == "Overall score":
                pairs = SCORE_PAIR.findall(cells[1])
                if pairs:
                    num, denom = float(pairs[-1][0]), float(pairs[-1][1])
                    if denom:
                        overalls.append((num / denom, int(denom)))
        else:
            paragraph = re.search(
                r"^Overall:\s*.*?(\d+(?:\.\d+)?)/(\d+)", strip_spans(line)
            )
            if paragraph:
                num, denom = float(paragraph.group(1)), int(paragraph.group(2))
                if denom:
                    overalls.append((num / denom, denom))
    if len(summaries) > len(overalls):
        failures.append(
            f"{len(summaries)} scorecard table(s) found but only "
            f"{len(overalls)} 'Overall score' row(s) - every scorecard must state its overall"
        )
    for index, ((mean, count), (stated, denom)) in enumerate(zip(summaries, overalls), 1):
        expected_even = round(mean * denom, 1)
        expected_up = math.floor(mean * denom * 10 + 0.5) / 10
        stated_display = stated * denom
        if abs(stated_display - expected_even) > 1e-9 and abs(stated_display - expected_up) > 1e-9:
            failures.append(
                f"scorecard {index}: stated overall {stated_display:g}/{denom} does not equal "
                f"the recomputed mean {expected_up:g}/{denom} of {count} displayed "
                "dimension scores"
            )
    return failures


def check_ledger_columns(text: str) -> list[str]:
    failures: list[str] = []
    ledger = section_block(text, r"Evidence List")
    if not ledger:
        return []
    header = None
    for line in ledger.split("\n"):
        if line.startswith("|"):
            header = line
            break
    if header is None:
        return []
    cells = [cell.strip() for cell in raw_cells(header)]
    if "Execution" in cells:
        failures.append("evidence ledger still has an Execution column")
    if "Evidence ID" in cells:
        failures.append("evidence ledger still uses legacy header Evidence ID")
    if "Project" in cells and "Project Inventory" not in text:
        failures.append("single-project ledger carries a Project column")
    return failures


def check_scorecard_na(text: str) -> list[str]:
    failures: list[str] = []
    marker = SCORECARD_MARKER.search(text)
    if not marker:
        return []
    rest = text[marker.end():]
    rows = []
    for line in rest.split("\n"):
        if line.startswith("|"):
            rows.append(line)
            continue
        if rows:
            break
    if not rows:
        return []
    header = [cell.strip() for cell in raw_cells(rows[0])]
    pivoted = "Score" not in header and len(header) >= 3
    for row in rows[2:]:
        cells = [cell.strip() for cell in raw_cells(row)]
        if len(cells) >= 2 and (
            (pivoted and all(cell == "N/A" for cell in cells[1:]))
            or (not pivoted and cells[1] == "N/A")
        ):
            failures.append(f"scorecard summary keeps an N/A row: {cells[0]}")
    return failures


def check_security_classification(lines: list[str]) -> list[str]:
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        match = re.search(r"\* \*\*Security:\*\*\s*(.*)", block)
        if match and not EMPTY_FIELD_VALUE.match(match.group(1).strip()) \
                and not re.search(r"CWE-[0-9]+|\bUnknown\b|\bNIEZNANE\b", match.group(1)):
            failures.append(f"{lines[start][4:70]}: security classification lacks CWE or an unknown token")
        if "**Pillar:** Security & Compliance" not in block:
            continue
        severity = re.search(r"\* \*\*Severity:\*\*\s*(.*)", block)
        narrative = re.search(r"\* \*\*Exploitability:\*\*\s*(.*)", block)
        if severity and narrative and re.search(r"\b(critical|high|krytyczna|wysoka)\b", severity.group(1), re.IGNORECASE):
            if re.fullmatch(r"N/?A|N/D", narrative.group(1).strip()):
                failures.append(f"{lines[start][4:70]}: Critical/High security finding's exploitability narrative is bare N/A without a reason")
    return failures


def check_type_tags(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    table_has_type = False
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced:
            continue
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if not set(line) <= set("|- "):
                table_has_type = "Type" in cells
            if not line.startswith("| EVD-"):
                continue
            if table_has_type and not any(
                cell in ("Observation", "Concern") for cell in cells
            ):
                failures.append(f"line {index + 1}: evidence ledger row lacks an Observation/Concern tag")
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        match = re.search(r"\* \*\*Type:\*\*\s*(.*)", block)
        if match and match.group(1).strip() not in ("Observation", "Concern"):
            failures.append(f"{lines[start][4:70]}: Type is not Observation or Concern")
    return failures


PAR_RESULTS = ("Applied", "Pass", "N/A")
PAR_COUNT = 36


def check_par_rows(text: str) -> list[str]:
    failures: list[str] = []
    if "## Validation Protocol" not in text:
        return failures
    for number in range(1, PAR_COUNT + 1):
        if not re.search(rf"^\|\s*PAR-{number}(?:\s|\||:)", text, re.MULTILINE):
            failures.append(f"missing Validation Protocol row PAR-{number}")
    for match in re.finditer(r"^\|\s*PAR-\d+\s*\|\s*([^|]*)\|", text, re.MULTILINE):
        result = cell_text(match.group(1).strip())
        if result and not result.startswith("<") and result not in PAR_RESULTS:
            failures.append(
                f"Validation Protocol row has non-check result '{result}' - "
                f"expected {'/'.join(PAR_RESULTS)}"
            )
    return failures


def heading_slugs(text: str) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if not match:
            continue
        base = re.sub(r"[^\w -]", "", match.group(1).lower()).replace(" ", "-")
        seen = counts.get(base, 0)
        counts[base] = seen + 1
        slugs.add(base if seen == 0 else f"{base}-{seen}")
    return slugs


GLOSSARY_VARIANTS: dict[str, list[str]] = {
    "HTTP(S)": ["HTTP(S)", "HTTPS", "HTTP"],
    "P1-P4": ["P1-P4", "P1", "P2", "P3", "P4"],
    "ISO": ["ISO/IEC", "ISO"],
    "CISQ": ["CISQ/SQALE", "CISQ"],
    "AI": ["AI/ML", "AI"],
}


def glossary_variants(term: str) -> list[str]:
    variants = list(GLOSSARY_VARIANTS.get(term, [term]))
    if re.fullmatch(r"[A-Z]{2,}", term):
        variants.append(term + "s")
    return variants


COMPOUND_NEIGHBOR_STOPWORDS = {
    "The", "A", "An", "This", "That", "These", "Those", "Each", "Every", "All", "Any", "No",
    "Not", "Both", "Same", "Only", "Just", "Even", "Such", "Its", "Our", "Their", "Per", "Via",
    "For", "From", "Into", "On", "In", "At", "By", "As", "To", "Of", "Or", "And", "But", "So",
    "Yet", "If", "When", "While", "Where", "How", "Why", "What", "Which", "Who", "With",
    "Without", "Within", "Is", "Are", "Was", "Were", "Be", "Been", "Do", "Does", "Did", "Has",
    "Have", "Had", "Can", "Could", "Will", "Would", "Shall", "Should", "May", "Might", "Must",
    "Than", "Then", "Thus", "Also", "After", "Before", "During", "Until", "Since", "Over",
    "Under", "Fits", "Use", "Uses", "Used", "Using",
}

# Mapped validation copies still carry Polish prose - Polish function words
# join the exemption set so a translated report's `Każde [FND](#fnd)` does
# not read as a capitalized compound name. Keep in sync with the
# `_PL` set in `scripts/link-glossary.py`.
COMPOUND_NEIGHBOR_STOPWORDS |= {
    "I", "A", "O", "W", "We", "Z", "Ze", "Na", "Do", "Dla", "Od", "Po",
    "Przez", "Przy", "Pod", "Nad", "Przed", "Za", "Ku", "U", "Bez",
    "Nie", "To", "Ten", "Ta", "Te", "Tych", "Tym", "Tego", "Tej",
    "Jest", "Są", "Był", "Była", "Było", "Będzie", "Oraz", "Lub",
    "Albo", "Ale", "Więc", "Gdy", "Gdzie", "Jak", "Co", "Czy",
    "Który", "Która", "Które", "Którego", "Której", "Każdy", "Każda",
    "Każde", "Wszystkie", "Wszystko", "Jego", "Jej", "Ich", "Sam",
    "Sama", "Tak", "Także", "Również", "Ma", "Mają", "Może", "Mogą",
    "Musi", "Stanowi", "Między", "Obok", "Poza", "Wraz", "Jako",
}


def compound_context(line: str, start: int, end: int) -> bool:
    j = start
    while j > 0 and line[j - 1] not in " \t":
        j -= 1
    if not re.search(r"[A-Za-z0-9]", line[j:start]):
        prev = line[:j].rstrip()
        if prev:
            prev_token = _compound_word(prev.split()[-1], trailing=False)
            if (
                prev_token not in COMPOUND_NEIGHBOR_STOPWORDS
                and _capitalized_word(prev_token)
            ):
                return True
    k = end
    while k < len(line) and line[k] not in " \t":
        k += 1
    if re.fullmatch(r"[\"'`)\]}*]*", line[end:k]):
        nxt = line[k:].lstrip()
        if nxt:
            next_token = _compound_word(nxt.split()[0], trailing=True)
            if _capitalized_word(next_token):
                return True
    return False


def _compound_word(token: str, trailing: bool) -> str:
    link = re.fullmatch(r"\[([^\]]+)\]\([^)]*\)", token)
    if link:
        return link.group(1)
    if trailing:
        return re.sub(r"[^\w]+$", "", token)
    return re.sub(r"^[^\w]+", "", token)


def _capitalized_word(token: str) -> bool:
    """Unicode-aware `[A-Z][A-Za-z0-9]*` - mapped validation copies still
    carry Polish diacritics, so `Zgodność API` must read as a compound."""
    return bool(
        re.fullmatch(r"[^\W\d_][^\W_]*(?:\.[^\W_]+)*", token)
        and token[0].isupper()
    )


FIELD_VALUE_LABELS = (
    "Pillar",
    "Severity",
    "Type",
    "Security",
    "Status",
    "Change",
    "Absence",
    "Verification",
    "Confidence",
    "Class",
    "Result",
    "Priority",
    "Likelihood",
    "Residual",
    "Owner",
    "Exploitability",
)

FIELD_LINE = re.compile(
    r"^\s*[*-]\s+\*\*(?:" + "|".join(FIELD_VALUE_LABELS) + r"):\*\*"
)


def mask_field_value(masked: str) -> str:
    match = FIELD_LINE.match(masked)
    if not match:
        return masked
    return masked[: match.end()] + " " * (len(masked) - match.end())


def slugify(heading: str) -> str:
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def check_glossary(text: str) -> list[str]:
    failures: list[str] = []
    if "Document Information" not in text:
        return failures
    heading = re.search(r"^#{2,3}\s+Glossary Index\s*$", text, re.MULTILINE)
    if not heading:
        if re.search(r"^#{2,3}\s+Glossary\s*$", text, re.MULTILINE):
            return failures
        exclusions = re.search(r"^#{2,3}\s+Scope Exclusions\s*$", text, re.MULTILINE)
        scope = ""
        if exclusions:
            following = re.search(r"^#{2,3}\s+", text[exclusions.end():], re.MULTILINE)
            scope = text[exclusions.end() : exclusions.end() + following.start() if following else len(text)]
        if not re.search(r"glossar|descriptive", scope, re.IGNORECASE):
            failures.append("report has no Glossary section and Scope Exclusions does not justify the omission")
        return failures
    rest = text[heading.end():]
    following = re.search(r"^##\s+", rest, re.MULTILINE)
    g_end = heading.end() + (following.start() if following else len(rest))
    sub_slugs: dict[str, str] = {}
    sub_terms: list[str] = []
    for match in re.finditer(r"^###\s+(.+?)\s*$", text[heading.end() : g_end], re.MULTILINE):
        sub_heading = match.group(1)
        term = re.split(r"\s*\(", sub_heading, maxsplit=1)[0].strip()
        sub_terms.append(term)
        sub_slugs[term] = slugify(sub_heading)
    if sub_terms != sorted(sub_terms, key=str.lower):
        failures.append("glossary descriptions are not in alphabetical order")
    table: list[str] = []
    for line in text[heading.end() : g_end].split("\n"):
        if line.startswith("###"):
            break
        if line.startswith("|"):
            table.append(line)
            continue
        if table:
            break
    terms: list[str] = []
    term_links: dict[str, str] = {}
    bad_cells = 0
    for row in table[2:]:
        if not row.startswith("|") or re.match(r"^\|[\s\-:|]+\|?$", row):
            continue
        cell = row.split("|")[1].strip()
        link = re.fullmatch(r"\[([^\]]+)\]\(#([^)]+)\)", cell)
        if link:
            terms.append(link.group(1))
            term_links[link.group(1)] = link.group(2)
        elif re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9/().+-]*", cell):
            terms.append(cell)
        else:
            bad_cells += 1
    if bad_cells:
        failures.append(f"glossary index has {bad_cells} malformed term cell(s)")
    if terms != sorted(terms, key=str.lower):
        failures.append("glossary terms are not in alphabetical order")
    if len(terms) != len(set(terms)):
        failures.append("glossary has duplicate terms")
    for required in ("SLO", "RPO", "RTO"):
        if required not in terms:
            failures.append(f"glossary is missing required term {required}")
    for term, anchor in term_links.items():
        if term not in sub_slugs:
            failures.append(f"glossary term {term} links to #{anchor} but has no ### description")
        elif anchor != sub_slugs[term]:
            failures.append(f"glossary term {term} links to #{anchor}, expected #{sub_slugs[term]}")
    for term in sub_slugs:
        if term not in terms:
            failures.append(f"glossary ### description {term} has no index-table row")
        elif term not in term_links:
            failures.append(f"glossary term {term} has a ### description but is not linked in the index table")
    slugs = heading_slugs(text)
    for term, anchor in term_links.items():
        if anchor not in slugs:
            failures.append(f"glossary term {term} links to missing anchor #{anchor}")
    failures.extend(check_glossary_triplets(text, text[heading.end() : g_end]))
    failures.extend(check_glossary_body_links(text, terms, sub_slugs))
    return failures


REGISTER_TRIPLETS = ("FND", "EVD", "TDR", "RSK", "REC", "PAR")


def check_glossary_triplets(text: str, glossary_block: str) -> list[str]:
    if not re.search(r"\|\s*Detail Level\s*\|\s*Detailed\b", text, re.IGNORECASE):
        return []
    declared_crit, _ = declared_criteria(text.split("\n"))
    crit_prefixes = [
        cid.split("-", 1)[0]
        for cid in declared_crit
        if re.match(r"^[A-Z]{3}-", cid)
    ]
    fnd_pillars = re.findall(r"^###\s+FND-([A-Z]{3})-\d{3}\b", text, re.MULTILINE)
    if not crit_prefixes and not fnd_pillars:
        return []
    triplet_table = None
    for tbl in tables_in(glossary_block):
        hdr, rows = table_cells(tbl)
        if hdr and cell_text(hdr[0]).strip().lower() == "triplet":
            triplet_table = rows
            break
    if triplet_table is None:
        return [
            "Detailed report with a Glossary is missing the '**Identifier triplets**' "
            "table (Triplet | Scope | Description)"
        ]
    failures: list[str] = []
    triplets: list[str] = []
    for row in triplet_table:
        if not row:
            continue
        code = cell_text(row[0]).strip().strip("`")
        if not re.fullmatch(r"[A-Z]{3}", code):
            failures.append(
                f"Glossary Identifier triplets row '{code}' is not a three-letter uppercase code"
            )
            continue
        triplets.append(code)
    if len(triplets) != len(set(triplets)):
        failures.append("Glossary Identifier triplets table has duplicate rows")
    if triplets[:2] != ["FND", "EVD"]:
        failures.append(
            "Glossary Identifier triplets table must start with 'FND' then 'EVD'"
        )
    needed_registers = ["FND", "EVD"]
    for reg in ("TDR", "RSK", "REC", "PAR"):
        if re.search(rf"\b{reg}-\d+\b", text):
            needed_registers.append(reg)
    needed_criteria: list[str] = []
    for code in crit_prefixes + fnd_pillars:
        if code not in needed_registers and code not in needed_criteria:
            needed_criteria.append(code)
    for code in needed_registers + needed_criteria:
        if code not in triplets:
            failures.append(
                f"Glossary Identifier triplets table is missing '{code}'"
            )
    reg_positions = [triplets.index(r) for r in needed_registers if r in triplets]
    crit_positions = [triplets.index(c) for c in needed_criteria if c in triplets]
    if reg_positions and crit_positions and max(reg_positions) > min(crit_positions):
        failures.append(
            "Glossary Identifier triplets table must list register triplets "
            "(FND, EVD, ...) before criteria/pillar triplets"
        )
    return failures


def check_glossary_body_links(text: str, terms: list[str], sub_slugs: dict[str, str]) -> list[str]:
    section_names = set(re.findall(r"^##\s+(.+?)\s*$", text, re.MULTILINE))
    failures: list[str] = []
    variant_map: dict[str, str] = {}
    for term in terms:
        for variant in glossary_variants(term):
            variant_map[variant] = term
    if not variant_map:
        return failures
    pattern = re.compile("|".join(re.escape(v) for v in sorted(variant_map, key=len, reverse=True)))
    sub_anchors = set(sub_slugs.values())
    unlinked = 0
    in_fence = False
    in_glossary = False
    for lineno, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.match(r"^##\s+Glossary Index\s*$", line):
            in_glossary = True
            continue
        if in_glossary:
            if re.match(r"^##\s+\S", line):
                in_glossary = False
            else:
                continue
        if re.match(r"^#{1,6}\s", line):
            continue
        masked = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)
        for link in re.finditer(r"\[([^\]]+)\]\(#([^)]+)\)", masked):
            link_text, anchor = link.group(1), link.group(2)
            if anchor != "glossary" and anchor not in sub_anchors:
                continue
            if link_text in section_names:
                continue
            if compound_context(masked, link.start(), link.end()):
                failures.append(
                    f"line {lineno}: [{link_text}](#{anchor}) links an acronym inside a capitalized compound name"
                )
                continue
            term = variant_map.get(link_text)
            if term is None:
                failures.append(f"line {lineno}: link [{link_text}](#{anchor}) text is not a glossary term")
            else:
                expected = sub_slugs.get(term, "glossary")
                if anchor != expected:
                    failures.append(f"line {lineno}: [{link_text}](#{anchor}) should link to #{expected}")
        masked = re.sub(r"\[[^\]]*\]\([^)]*\)", lambda m: " " * len(m.group(0)), masked)
        masked = re.sub(r"https?://\S+", lambda m: " " * len(m.group(0)), masked)
        masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), masked)
        masked = mask_field_value(masked)
        for match in pattern.finditer(masked):
            start, end = match.start(), match.end()
            before = masked[start - 1] if start else " "
            after = masked[end] if end < len(masked) else " "
            if re.match(r"[\w/#.-]", before) or re.match(r"[\w/-]", after):
                continue
            if compound_context(masked, start, end):
                continue
            unlinked += 1
            if unlinked <= 30:
                failures.append(f"line {lineno}: unlinked acronym {match.group(0)}")
    if unlinked > 30:
        failures.append(f"unlinked acronym occurrences total: {unlinked}")
    return failures


REF_TOKEN = (
    r"(?:[\w][\w.-]*::)?"
    r"(?:FND-(?:ARC|CQY|SEC|INF|AIP|CPR|API|STR)-\d{3}"
    r"|EVD-\d{3}|RSK-\d{3}|REC-\d{3}|TDR-\d{3}|PAR-\d+)"
)
REF_PATTERN = re.compile(REF_TOKEN)
REF_LINK = re.compile(r"\[(" + REF_TOKEN + r")\]\(#([^)]+)\)")
REF_BLOCK_HEADING = re.compile(
    r"^#{3,6}\s+((?:FND-(?:ARC|CQY|SEC|INF|AIP|CPR|API|STR)|RSK|REC|TDR)-\d{3})"
    r"(?=\s|:|$)"
)
REF_PROJECT_SUFFIX = re.compile(r"\(([^()]+)\)\s*$")


REF_ROW_TOKEN = re.compile(r"(?:[\w][\w.-]*::)?(?:EVD-\d{3}|PAR-\d+)")


def defining_row_id(line: str) -> tuple[str, int]:
    """Return (identifier, second-pipe index) when the row's first cell is
    exactly one register identifier - the row is its own definition."""
    second_pipe = line.find("|", 1)
    if second_pipe < 0:
        return "", -1
    text = cell_text(line[1:second_pipe].strip())
    if not REF_PATTERN.fullmatch(text):
        return "", -1
    return text, second_pipe


def register_definitions(
    lines: list[str], fences: list[bool]
) -> tuple[dict[str, list[str]], dict[str, str], dict[str, str]]:
    """Return (block ID -> heading slugs, row-defined ID -> section slug,
    family -> section slug) collected from the report's own register
    definitions."""
    blocks: dict[str, list[str]] = {}
    row_ids: dict[str, str] = {}
    section: dict[str, str] = {}
    counts: dict[str, int] = {}
    last_slug = ""
    for line, fenced in zip(lines, fences):
        if fenced:
            continue
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            base = slugify(heading.group(2))
            seen = counts.get(base, 0)
            counts[base] = seen + 1
            last_slug = base if seen == 0 else f"{base}-{seen}"
            block = REF_BLOCK_HEADING.match(line)
            if block:
                blocks.setdefault(block.group(1), []).append(last_slug)
            continue
        if line.startswith("|"):
            token, _ = defining_row_id(line)
            bare = token.rsplit("::", 1)[-1]
            family = next(
                (f for f in ("EVD", "PAR") if bare.startswith(f + "-")), None
            )
            if token and last_slug:
                row_ids.setdefault(bare, last_slug)
            if family and family not in section and last_slug:
                section[family] = last_slug
    return blocks, row_ids, section


def check_reference_links(
    lines: list[str], fences: list[bool], text: str,
    external_ids: set[str] | None = None,
) -> list[str]:
    failures: list[str] = []
    external_ids = external_ids or set()
    blocks, row_ids, section = register_definitions(lines, fences)
    slugs = heading_slugs(text)
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or re.match(r"^#{1,6}\s", line):
            continue
        lineno = index + 1
        for link in REF_LINK.finditer(line):
            token, anchor = link.group(1), link.group(2)
            bare = token.rsplit("::", 1)[-1]
            if bare.startswith(("EVD-", "PAR-")):
                family = "EVD" if bare.startswith("EVD-") else "PAR"
                expected = section.get(family)
                if expected is not None and anchor != expected:
                    failures.append(
                        f"line {lineno}: [{token}](#{anchor}) should link to "
                        f"#{expected}"
                    )
                elif expected is None and anchor not in slugs:
                    failures.append(
                        f"line {lineno}: [{token}](#{anchor}) links to a "
                        "missing anchor"
                    )
            else:
                candidates = blocks.get(bare, [])
                if anchor not in slugs:
                    failures.append(
                        f"line {lineno}: [{token}](#{anchor}) links to a "
                        "missing anchor"
                    )
                elif candidates and anchor not in candidates:
                    failures.append(
                        f"line {lineno}: [{token}](#{anchor}) does not point "
                        f"at a ### {bare}: heading"
                    )
                elif (
                    not candidates
                    and bare in row_ids
                    and anchor != row_ids[bare]
                ):
                    failures.append(
                        f"line {lineno}: [{token}](#{anchor}) should link to "
                        f"#{row_ids[bare]}"
                    )
        masked = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)
        masked = LINK_MARKUP.sub(lambda m: " " * len(m.group(0)), masked)
        masked = re.sub(r"https?://\S+", lambda m: " " * len(m.group(0)), masked)
        masked = re.sub(r"\[[^\]]*\]", lambda m: " " * len(m.group(0)), masked)
        first, cell_end = (
            defining_row_id(line) if line.startswith("|") else ("", -1)
        )
        for match in REF_PATTERN.finditer(masked):
            start, end = match.start(), match.end()
            before = masked[start - 1] if start else " "
            after = masked[end] if end < len(masked) else " "
            if re.match(r"[\w/#.:-]", before) or re.match(r"[\w/-]", after):
                continue
            token = match.group(0)
            bare = token.rsplit("::", 1)[-1]
            if first and bare == first.rsplit("::", 1)[-1] and start < cell_end:
                continue
            if bare in blocks:
                hint = (
                    " - ambiguous across projects, qualify it as "
                    "<project>::" + bare
                    if len(blocks[bare]) > 1
                    else ""
                )
                failures.append(
                    f"line {lineno}: unlinked register reference {token}{hint}"
                )
            elif bare in row_ids:
                failures.append(
                    f"line {lineno}: unlinked register reference {token}"
                )
            elif bare in external_ids:
                continue
            else:
                failures.append(
                    f"line {lineno}: {token} cites an undefined register "
                    "identifier"
                )
    return failures


# The revision is optional: a project may keep revision-free names such as `BRIEF-EN` and
# rename them when the set is filed with a release - the Report Style row decides the contract.
REVIEW_CANONICAL_STEM = re.compile(
    r"^(?:REVIEW|PRZEGLĄD|PRZEGLAD|BRIEF|SKRÓT|SKROT)(?:-\d+(?:\.\d+)?)?(?:-(?:EN|PL))?$"
)
REVIEW_FAMILY_STEM = re.compile(
    r"(?:^|[-_])(?:REVIEW|PRZEGLĄD|PRZEGLAD|BRIEF|SKRÓT|SKROT)(?:-|$)"
)
LEGACY_REVIEW_SHAPE = re.compile(
    r"(?m)^#\s+.+\bReview and Amendment Instructions\s*$"
    r"|^###\s+Findings and Corrections\s*$"
    r"|^##\s+Action Proposals\s*$"
)


def report_kind(path: str, text: str) -> str:
    """Classify the file as 'legacy', 'custom', or 'audit'.

    Files matching the removed amendment-review shape are 'legacy' - they fail
    with a pointer to the current contract rather than a wall of missing
    sections. REVIEW/PRZEGLĄD-family filenames with a custom suffix are
    'custom' - validated mechanically only. Everything else, including
    canonical REVIEW/PRZEGLĄD filenames, is an 'audit'-kind report whose
    section contract is selected by the Report Style row.
    """
    stem = Path(path).stem.upper()
    if LEGACY_REVIEW_SHAPE.search(text):
        return "legacy"
    if REVIEW_FAMILY_STEM.search(stem) and not REVIEW_CANONICAL_STEM.fullmatch(stem):
        return "custom"
    return "audit"


def section_block(text: str, heading_pattern: str) -> str:
    match = re.search(heading_pattern, text, re.MULTILINE)
    if not match:
        return ""
    block = text[match.end():]
    following = re.search(r"^##\s+", block, re.MULTILINE)
    return block[: following.start()] if following else block


def heading_depth(match: re.Match) -> int:
    return len(match.group(0)) - len(match.group(0).lstrip("#"))


def section_end(rest: str, depth: int, skip_registers: bool = False) -> int:
    """Offset where a section ends inside `rest` - the next heading of the
    same or shallower depth, so a `###` section inside a multi-project
    `##` block stops at its sibling `###` headings instead of running
    into the next project. `skip_registers` keeps `### FND-`/`RSK-`/
    `REC-`/`TDR-` register-item headings inside their parent section."""
    pattern = rf"^#{{1,{depth}}}\s+"
    if skip_registers:
        pattern += r"(?!(?:FND|RSK|REC|TDR)-)"
    match = re.search(pattern, rest, re.MULTILINE)
    return match.start() if match else len(rest)


STRUCTURE_VARIANT_SECTIONS = [
    "Document Information",
    "Project Context",
    "Structural Overview",
    "Findings",
    "Positive Practices",
    "Recommendations",
    "Prioritization",
    "Limitations and Assumptions",
]
STRUCTURE_VERDICT_AREAS = (
    "Directory organization",
    "Naming conventions",
    "Component placement",
    "Supporting-artifact layout",
    "Consistency",
)
CONFORMANCE_STATUS_TOKENS = {"Pass", "Partial", "Fail", "Unknown", "N/A"}
CONFORMANCE_VERDICT_TOKENS = {"Passed", "Partially", "Failed"}


def check_structure_and_naming(text: str) -> list[str]:
    if re.search(r"\|\s*Detail Level\s*\|\s*Brief\b", text, re.IGNORECASE):
        return []
    failures: list[str] = []
    for match in re.finditer(r"^#{2,3}\s+Structure Review\s*$", text, re.MULTILINE):
        rest = text[match.end() :]
        block = rest[: section_end(rest, heading_depth(match))]
        verdict_rows: dict[str, str] = {}
        for table in tables_in(block):
            header, rows = table_cells(table)
            if len(header) >= 2 and header[0] == "Area" and header[1] == "Verdict":
                for row in rows:
                    if len(row) >= 2:
                        verdict_rows[cell_text(row[0]).strip()] = cell_text(row[1]).strip()
        if not verdict_rows:
            failures.append(
                "Structure Review is missing the Area | Verdict | Basis table"
            )
        else:
            for area in STRUCTURE_VERDICT_AREAS:
                if area not in verdict_rows:
                    failures.append(
                        f"Structure Review verdict table is missing row '{area}'"
                    )
                elif verdict_rows[area] not in CONFORMANCE_VERDICT_TOKENS:
                    failures.append(
                        f"Structure Review '{area}' verdict '{verdict_rows[area]}' "
                        f"is not in {sorted(CONFORMANCE_VERDICT_TOKENS)}"
                    )
    for match in re.finditer(
        r"^#{2,3}\s+Structure Conformance\s*$", text, re.MULTILINE
    ):
        rest = text[match.end() :]
        block = rest[: section_end(rest, heading_depth(match))]
        status_tables = 0
        for table in tables_in(block):
            header, rows = table_cells(table)
            if "Status" not in header:
                continue
            status_tables += 1
            sidx = header.index("Status")
            for row in rows:
                if len(row) > sidx:
                    token = cell_text(row[sidx]).strip()
                    if token not in CONFORMANCE_STATUS_TOKENS:
                        failures.append(
                            f"Structure Conformance status '{token}' "
                            f"is not in {sorted(CONFORMANCE_STATUS_TOKENS)}"
                        )
        if status_tables == 0:
            failures.append(
                "Structure Conformance has no conformance table with a Status column"
            )
    for match in re.finditer(r"^#{2,3}\s+Code Style\s*$", text, re.MULTILINE):
        rest = text[match.end() :]
        block = rest[: section_end(rest, heading_depth(match))]
        status_tables = 0
        for table in tables_in(block):
            header, rows = table_cells(table)
            if "Status" not in header:
                continue
            status_tables += 1
            sidx = header.index("Status")
            for row in rows:
                if len(row) > sidx:
                    token = cell_text(row[sidx]).strip()
                    if token not in CONFORMANCE_STATUS_TOKENS:
                        failures.append(
                            f"Code Style status '{token}' "
                            f"is not in {sorted(CONFORMANCE_STATUS_TOKENS)}"
                        )
        if status_tables == 0:
            failures.append(
                "Code Style has no sub-score or lens table with a Status column"
            )
    return failures


def check_structure_variant_sections(text: str) -> list[str]:
    headings = [
        match.group(1).strip()
        for match in re.finditer(r"^##\s+(.+?)\s*$", text, re.MULTILINE)
    ]
    failures = [
        f"missing required structure-review section: {section}"
        for section in STRUCTURE_VARIANT_SECTIONS
        if section not in headings
    ]
    present = [h for h in headings if h in STRUCTURE_VARIANT_SECTIONS]
    if present != [s for s in STRUCTURE_VARIANT_SECTIONS if s in present]:
        failures.append("structure-review sections are not in the canonical order")
    return failures


REFERENCE_PATH_EXT = re.compile(
    r"\.(?:adoc|bat|c|cc|cfg|cmd|conf|cpp|cs|csproj|csv|go|gradle|h|hpp|ini|java|"
    r"js|json|jsx|kt|lock|md|markdown|mod|php|properties|ps1|py|rb|rs|rst|sh|sln|"
    r"sql|sum|toml|ts|tsx|txt|xml|ya?ml)$",
    re.IGNORECASE,
)
REFERENCE_PATH_NAMES = {
    "codeowners", "containerfile", "dockerfile", "gemfile", "jenkinsfile",
    "justfile", "license", "makefile", "notice", "pipfile", "procfile",
    "rakefile", "taskfile", "vagrantfile",
}


def check_references_section(text: str) -> list[str]:
    match = re.search(r"^##\s+Reference Sources\s*$", text, re.MULTILINE)
    if not match:
        return []
    failures: list[str] = []
    trailing = re.findall(
        r"^##\s+(.+?)\s*$", text[match.end() :], re.MULTILINE
    )
    if any(name != "Glossary" for name in trailing):
        failures.append("Reference Sources is not the final section of the report")
    block = text[match.end() :]
    end = re.search(r"^##\s+", block, re.MULTILINE)
    if end:
        block = block[: end.start()]
    if (
        not re.search(r"\]\(https?://", block)
        and not re.search(r"No external sources consulted", block)
        and not re.search(r"\]\(<url>\)", block)
        and not re.search(r"^[-*]\s+\S", block, re.MULTILINE)
        and not any(
            header and header[0] == "Reference"
            for header, _rows in (table_cells(t) for t in tables_in(block))
        )
    ):
        failures.append(
            "Reference Sources section carries no source entry or declared absence - "
            "linked sources render a [title](url) link paragraph, unlinked sources "
            "render their title without a link, `No external sources consulted` "
            "replaces the table"
        )
    for table in tables_in(block):
        header, rows = table_cells(table)
        if not header or header[0] != "Reference":
            continue
        for cells in rows:
            if not cells:
                continue
            first = cells[0]
            inner = first[1:-1] if first.startswith("`") and first.endswith("`") else ""
            base = first.rsplit("/", 1)[-1].rstrip("/*}").lower()
            looks_path = base in REFERENCE_PATH_NAMES
            if inner:
                looks_path = looks_path or (
                    REFERENCE_PATH_EXT.search(inner) is not None
                    or "{" in inner
                    or "*" in inner
                    or inner.endswith("/")
                    or (
                        "/" in inner
                        and re.fullmatch(r"[\w.\-]+(?:/[\w.\-{}*]+)+/?", inner)
                        is not None
                    )
                )
            if looks_path:
                failures.append(
                    f"Reference Sources row '{first}' looks like a repository path - "
                    "the section lists external authoritative sources, internal "
                    "artifacts belong to the evidence ledger"
                )
    return failures


REPORT_STYLES = ("audit", "hunt", "review", "brief")


def check_required_sections(text: str) -> list[str]:
    if "Document Information" not in text and "Report Overview" not in text:
        return ["missing required section: Document Information"]
    style = report_style(text)
    if style not in REPORT_STYLES:
        return [
            f"unknown Report Style '{style}' - expected "
            f"{'/'.join(REPORT_STYLES)}"
        ]
    if style in ("hunt", "review", "brief"):
        if style == "hunt" and is_defect(text):
            required = DEFECT_SECTIONS
        elif style == "hunt":
            required = HUNT_SECTIONS
        elif style == "brief":
            required = BRIEF_SECTIONS
        else:
            required = REVIEW_SECTIONS
        headings = set(re.findall(r"^#{2,3}\s+(.+?)\s*$", text, re.MULTILINE))
        return [
            f"missing required section: {section}"
            for section in required
            if section not in headings
        ]
    detail = re.search(r"\|\s*Detail Level\s*\|\s*([^|]+)", text)
    brief = detail is not None and detail.group(1).strip() == "Brief"
    legacy = audit_variant(text) == "legacy"
    required = set(
        (LEGACY_BRIEF_SECTIONS if legacy else AUDIT_BRIEF_SECTIONS)
        if brief
        else (LEGACY_SECTIONS if legacy else AUDIT_SECTIONS)
    )
    ordered = list(LEGACY_SECTIONS if legacy else AUDIT_ORDER)
    if not brief:
        required.add("Recommendation Classification")
        if legacy:
            ordered.append("Recommendation Classification")
    headings = set(re.findall(r"^#{2,3}\s+(.+?)\s*$", text, re.MULTILINE))
    return [f"missing required section: {section}" for section in ordered if section in required and section not in headings]


def check_section_structure(lines: list[str], fences: list[bool]) -> list[str]:
    """Audit-style reports carry the canonical required sections in contract
    order and no `##` heading outside the required and conditional catalogue."""
    text = "\n".join(lines)
    failures: list[str] = []
    if report_style(text) != "audit":
        return failures
    if "Document Information" not in text:
        return ["missing required section: Document Information"]
    headings = [
        match.group(1)
        for line, fenced in zip(lines, fences)
        if not fenced
        for match in [re.match(r"^##\s+(.+?)\s*$", line)]
        if match
    ]
    legacy = audit_variant(text) == "legacy"
    order = LEGACY_SECTIONS if legacy else AUDIT_ORDER
    required = set(order)
    seen = set(headings)
    present = [name for name in headings if name in required]
    expected = [name for name in order if name in seen]
    for found, wanted in zip(present, expected):
        if found != wanted:
            failures.append(
                f"section order deviates from the contract at '## {found}' - "
                f"expected '## {wanted}' next in canonical order"
            )
            break
    known = required | CONDITIONAL_SECTIONS
    project_names = set()
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] == "Projects":
            project_names.update(
                re.findall(r"\[([^\]]+)\]\(#", cells[1])
            )
    for name in headings:
        if name in known or name.startswith("Project ") or name in project_names:
            continue
        failures.append(
            f"unexpected section '## {name}' - the audit contract defines no "
            "such section; rename it to a canonical or conditional section or "
            "remove it"
        )
    return failures


def check_coverage_rows(text: str) -> list[str]:
    start = re.search(r"^##\s+Audit Coverage\s*$", text, re.MULTILINE)
    if not start:
        return []
    rest = text[start.end() :]
    following = re.search(r"^#{1,3}\s", rest, re.MULTILINE)
    section = rest[: following.start()] if following else rest
    table = [line for line in section.split("\n") if line.startswith("|")]
    failures: list[str] = []
    if len(table) < 3:
        return failures
    header = [cell.strip() for cell in raw_cells(table[0])]
    if "Status" not in header:
        return failures
    status_idx = header.index("Status")
    name_idx = header.index("Report type") if "Report type" in header else 0
    for row in table[2:]:
        cells = [cell.strip() for cell in raw_cells(row)]
        if len(cells) <= status_idx:
            continue
        if cells[status_idx] and cells[status_idx] not in ("Covered", "Partially", "Not done"):
            name = cells[name_idx] if len(cells) > name_idx and cells[name_idx] else row
            failures.append(
                f"coverage row '{name}' has status '{cells[status_idx]}', "
                "expected Covered, Partially, or Not done - the taxonomy vocabulary "
                "is uppercase, but Status cells render title case like every other "
                "report vocabulary, and NOT APPLICABLE rows are omitted"
            )
            continue
        name = cells[name_idx] if len(cells) > name_idx else ""
        if (
            cells[status_idx] == "Covered"
            and re.search(r"SBOM|software bill of materials", name, re.IGNORECASE)
            and not re.search(
                r"^#{2,3}\s+Software Bill of Materials\s*$", text, re.MULTILINE
            )
        ):
            failures.append(
                f"coverage row '{name}' claims Covered but no Software Bill of "
                "Materials section exists - a module inventory is not an SBOM"
            )
    return failures


def check_rec_classification(text: str) -> list[str]:
    failures: list[str] = []
    starts = [
        match.end()
        for match in re.finditer(r"^#{2,3}\s+Recommendation Classification\s*$", text, re.MULTILINE)
    ]
    if not starts:
        return failures
    classified: list[str] = []
    for end in starts:
        rest = text[end:]
        following = re.search(r"^#{1,3}\s", rest, re.MULTILINE)
        section = rest[: following.start()] if following else rest
        table = [line for line in section.split("\n") if line.startswith("|")]
        rec_idx = 0
        if table:
            header_cells = [cell.strip() for cell in raw_cells(table[0])]
            if "Rec" in header_cells:
                rec_idx = header_cells.index("Rec")
        for line in table:
            cells = raw_cells(line)
            # Only the row's Rec cell counts - citing another REC in a
            # text cell such as Basis is not a second classification.
            if len(cells) > rec_idx:
                classified += re.findall(r"REC-\d{3}", cells[rec_idx])
        if len(table) >= 2:
            header = [cell.strip() for cell in raw_cells(table[0])]
            if "Class" in header:
                class_idx = header.index("Class")
                for row in table[2:]:
                    row_cells = [cell.strip() for cell in raw_cells(row)]
                    if len(row_cells) <= class_idx or not re.search(r"REC-\d{3}", row):
                        continue
                    if row_cells[class_idx] not in ("Recommended", "Optional", "Not recommended"):
                        failures.append(f"classification row has invalid class '{row_cells[class_idx]}'")
    defined = re.findall(r"^###\s+(REC-\d{3})", text, re.MULTILINE)
    for rec in sorted(set(defined)):
        if classified.count(rec) != defined.count(rec):
            failures.append(
                f"{rec} appears {classified.count(rec)} time(s) in classification sections, "
                f"expected {defined.count(rec)}"
            )
    for rec in sorted(set(classified) - set(defined)):
        failures.append(f"classification cites unknown {rec}")
    return failures


def check_final_state(text: str) -> list[str]:
    # Reports carry no state marker - every generated report is final by construction, so
    # this gate runs on every report that declares Document Information.
    # Checks keyed on English anchors stay lenient on non-English reports, matching the
    # English-mapped validation copy convention.
    if "Document Information" not in text:
        return []
    failures: list[str] = []
    if (
        "## Validation Protocol" in text
        and not re.search(r"^\|\s*PAR-1\s*\|", text, re.MULTILINE)
    ):
        failures.append("Validation Protocol carries no PAR rows")
    if "## Validation Protocol" in text and "Parity baseline" not in text:
        failures.append("Validation Protocol has no parity baseline result")
    if re.search(r"^##\s+Evidence Ledger\s*$", text, re.MULTILINE):
        failures.append(
            "evidence register section heading must be `## Evidence List`"
        )
    if "## Validation Protocol" in text and "Parity baseline" in text and not re.search(
        r"^\|\s*Parity baseline\s*\|", text, re.MULTILINE
    ):
        failures.append(
            "Parity baseline must render as a Validation Protocol table row"
        )
    return failures


MATURITY_LEVELS = (
    "Prototype",
    "Early development",
    "Pre-production",
    "Production-ready",
    "Undetermined",
)
EXEC_SUMMARY_FIELDS = (
    "System type",
    "Scope",
    "Source basis",
    "Maturity level",
    "Overall score",
)


def check_executive_summary(text: str) -> list[str]:
    """The audit Executive Summary opens with the Field/Value key-value table
    from summary-changes.md. A multi-project report's combined `## Executive
    Summary` carries the per-project table instead, so a first table with a
    `Project` column exempts that one section."""
    if "Document Information" not in text or report_style(text) != "audit":
        return []
    failures: list[str] = []
    for match in re.finditer(r"^(#{2,3})\s+Executive Summary\s*$", text, re.MULTILINE):
        level = len(match.group(1))
        rest = text[match.end() :]
        following = re.search(rf"^#{{1,{level}}}\s", rest, re.MULTILINE)
        block = rest[: following.start()] if following else rest
        tables = tables_in(block)
        if level == 2 and audit_variant(text) == "decision":
            actions = re.search(
                r"^###\s+Immediate Actions\s*$", block, re.MULTILINE
            )
            if not actions:
                failures.append(
                    "Executive Summary lacks the `### Immediate Actions` "
                    "preview - the decision-first layout previews up to five "
                    "recommendations and links the complete roadmap"
                )
            else:
                preview = tables_in(block[actions.end():])
                if preview and len(preview[0]) - 2 > 5:
                    failures.append(
                        "Immediate Actions preview carries more than five "
                        "recommendation rows - cap the preview at five and "
                        "link the complete Remediation Roadmap"
                    )
        if tables:
            header = [cell.strip() for cell in raw_cells(tables[0][0])]
            if "Project" in header:
                continue
        kv = None
        for table in tables:
            header = [cell.strip() for cell in raw_cells(table[0])]
            if header[:2] == ["Field", "Value"]:
                kv = table
                break
        if kv is None:
            failures.append(
                "Executive Summary lacks the required Field/Value key-value table "
                "(System type, Scope, Source basis, Maturity level, Overall score)"
            )
            continue
        fields = {}
        for row in kv[2:]:
            cells = [cell.strip() for cell in raw_cells(row)]
            if len(cells) >= 2:
                fields[cells[0].strip("*").strip()] = cells[1]
        for wanted in EXEC_SUMMARY_FIELDS:
            if wanted not in fields:
                failures.append(f"Executive Summary table lacks the {wanted} row")
        first_table_at = block.find("|")
        preamble = block[: first_table_at] if first_table_at >= 0 else block
        if re.search(
            r"\b(?:Bad|Poor|Average|Good|Excellent)\b|★", preamble
        ):
            failures.append(
                "Executive Summary carries a score-band legend - "
                "the legend list belongs in Health Dashboard"
            )
        for row in kv[2:]:
            cells = [
                cell.strip().strip("*").strip() for cell in raw_cells(row)
            ]
            if cells and cells[0] in HEADLINE_TABLE_ROWS:
                failures.append(
                    f"headline row '{cells[0]}' sits in the Field/Value "
                    "table - sub-scores belong in the headline score table"
                )
        level_value = fields.get("Maturity level", "")
        if level_value:
            clean = cell_text(level_value).strip().strip("`")
            if not clean.startswith("<") and clean not in MATURITY_LEVELS:
                failures.append(
                    f"Maturity level '{level_value}' is not one of "
                    f"{'/'.join(MATURITY_LEVELS)}"
                )
    return failures


def check_score_disclosure(lines: list[str]) -> list[str]:
    failures: list[str] = []
    for index, line in enumerate(lines):
        if "overall score" not in line.lower() or not re.search(r"\d+\.\d+\s*/\s*\d+", line):
            continue
        window = " ".join(lines[index : index + 6]).lower()
        if "lowest" not in window:
            failures.append(f"line {index + 1}: overall score has no lowest-dimension floor")
    return failures


def check_project_qualification(text: str) -> list[str]:
    if "Project Inventory" not in text:
        return []
    failures: list[str] = []
    if re.search(r"\|\s*(both|either|the projects)\s*\|", text, re.IGNORECASE):
        failures.append("shared multi-project table uses an ambiguous project label")
    return failures


def check_trailing(lines: list[str]) -> list[str]:
    failures: list[str] = []
    nonempty = [line for line in lines if line.strip()]
    if any("End of audit report" in line for line in nonempty[-5:]):
        failures.append("closing line 'End of audit report' is present")
    for index, line in enumerate(lines):
        if line != line.rstrip():
            failures.append(f"line {index + 1}: trailing whitespace")
            if len(failures) > 20:
                break
    previous_blank = False
    for index, line in enumerate(lines):
        if line.strip() == "":
            if previous_blank:
                failures.append(f"line {index + 1}: consecutive blank lines")
            previous_blank = True
        else:
            previous_blank = False
    if len(lines) > 2 and lines[-1] == "" and lines[-2] == "":
        failures.append("file ends with a blank line")
    return failures


HUNT_SECTIONS = [
    "Document Information",
    "Audit Coverage",
    "Verdict",
    "System Context",
    "Methodology And Evidence",
    "Journey Traces",
    "Domain Findings",
    "Risk Register",
    "Remediation Phases",
    "Scope Exclusions",
    "Known Limitations",
    "Reference Sources",
]

HUNT_DOMAINS = (
    "Correctness",
    "Security",
    "Reliability",
    "Performance",
    "Dependencies",
    "Deployment",
    "Testability",
    "Documentation",
    "Maintainability",
    "Provenance",
)
HUNT_RATINGS = ("Red", "Amber", "Green", "Not assessed")
HUNT_VERDICTS = ("Ready", "Conditionally ready", "Not ready")
HUNT_GATE_RESULTS = ("Met", "Not met", "Not assessable")
HUNT_HOP_STATUS = ("conforming", "failing", "not assessable")
HUNT_MATCH_VALUES = ("conforming", "partially conforming", "failing", "not assessable")

REVIEW_SECTIONS = [
    "Document Information",
    "Audit Coverage",
    "Verdict",
    "System Context",
    "Check Plan And Methodology",
    "Execution Register",
    "Domain Findings",
    "Risk Register",
    "Improvement Plan",
    "Scope Exclusions",
    "Known Limitations",
    "Reference Sources",
]

REVIEW_RESULTS = ("Pass", "Fail", "Error", "Blocked", "Skipped", "Not run", "N/A")
REVIEW_EVIDENCE_LEVELS = ("Source", "Model", "App", "Deployed", "Unknown")
PROVENANCE_BASIS_VALUES = ("Declared", "Attested", "Supplied", "Indicated", "Undetermined")
REVIEW_DISPOSITIONS = ("Planned", "Deferred", "Accepted - no action", "Unresolved")

DEFECT_SECTIONS = [
    "Document Information",
    "Contents",
    "Health Assessment",
    "Findings",
    "Remediation Plan",
    "Previous Findings",
    "Scope and Limitations",
]

DEFECT_CONDITIONAL_SECTIONS = {
    "Contradiction Register",
    "Journey Traces",
    "Methodology And Evidence",
    "Executed Evidence",
    "Artifact Manifest",
    "Reference Sources",
    "Project Inventory",
    "Glossary",
}

# Sections from the shared or legacy contract that the defect report folds,
# merges, or never carries - each maps to its successor section, or None
# when no successor exists.
DEFECT_MOVED_SECTIONS = {
    "Audit Coverage": None,
    "Glossary Index": "Glossary",
    "Executive Summary": "Document Information",
    "Verdict": "Health Assessment",
    "Domain Ratings": "Health Assessment",
    "System Context": "Document Information",
    "Domain Findings": "Findings",
    "Technical Findings": "Findings",
    "Risk Register": "Findings",
    "Remediation Phases": "Remediation Plan",
    "Remediation Roadmap": "Remediation Plan",
    "Recommendation Classification": "Remediation Plan",
    "Improvement Plan": "Remediation Plan",
    "Retest": "Previous Findings",
    "Retest Register": "Previous Findings",
    "Changes Since Previous Audit": "Previous Findings",
    "Scope Exclusions": "Scope and Limitations",
    "Known Limitations": "Scope and Limitations",
    "Further Verification": "Scope and Limitations",
    "Validation Protocol": None,
    "Scorecard Summary": "Health Assessment",
    "Health Dashboard": "Health Assessment",
    "Software Bill of Materials": None,
    "Threat Model": "Findings",
}

DEFECT_CLASSES = ("Defect", "Improvement", "Hypothesis", "Observation")
DEFECT_SEVERITIES = ("Critical", "High", "Medium", "Low", "Informational")
DEFECT_STATUS = ("In Progress", "Resolved", "Verified", "Reopened", "Rejected", "Open")
DEFECT_UNRESOLVED = ("Open", "In Progress", "Reopened")
DEFECT_DISPOSITIONS = (
    "Accepted Risk",
    "Out of Scope",
    "Won't Fix",
    "Planned",
    "Deferred",
    "None",
)
DEFECT_DECISION_DISPOSITIONS = ("Deferred", "Accepted Risk", "Won't Fix")
DEFECT_PRIORITIES = ("P0", "P1", "P2", "P3")
DEFECT_CONFIDENCE = ("High", "Medium", "Low")
DEFECT_CHANGES = (
    "Reclassified",
    "Still Open",
    "Resolved",
    "Reopened",
    "Deferred",
    "Accepted",
    "Retired",
    "New",
)
DEFECT_READINESS = ("Not Assessed", "At Risk", "Blocked", "Ready")
DEFECT_REQUIRED_FIELDS = (
    "Component",
    "Class",
    "Severity",
    "Status",
    "Disposition",
    "Priority",
    "Confidence",
    "Impact",
    "Evidence",
    "Recommendation",
    "Verification",
)
DEFECT_DECISION_FIELDS = ("Reason", "Owner", "Decided", "Review", "Conditions")
DEFECT_DOC_INFO_REQUIRED = {
    "Report Revision",
    "Report Date",
    "Report Style",
    "Detail Level",
    "Language",
    "Evidence Mode",
    "Subject Revision",
    "Skill Version",
    "Time taken",
}
DEFECT_SUMMARY_VOCAB = {
    "Severity": DEFECT_SEVERITIES,
    "Class": DEFECT_CLASSES,
    "Status": DEFECT_STATUS,
    "Disposition": DEFECT_DISPOSITIONS,
    "Priority": DEFECT_PRIORITIES,
}

BRIEF_SECTIONS = [
    "Document Information",
    "Current State",
    "Findings",
    "Plan",
    "Known And Deferred",
    "Evidence And Trust",
]

BRIEF_CONDITIONAL_SECTIONS = {
    "Changes Since Previous Report",
    "Glossary",
}

# Sections from the shared or legacy contract that the brief folds, merges, or
# moves to the evidence companion - each maps to its successor section, the
# string "EVIDENCE-FILE" for content that moved to the evidence file, or None
# when no successor exists.
BRIEF_MOVED_SECTIONS = {
    "Executive Summary": "Current State",
    "Verdict": "Current State",
    "Domain Ratings": "Current State",
    "Health Dashboard": "Current State",
    "Domain Findings": "Findings",
    "Technical Findings": "Findings",
    "Risk Register": "Findings",
    "Improvement Plan": "Plan",
    "Remediation Phases": "Plan",
    "Remediation Roadmap": "Plan",
    "Recommendation Classification": "Plan",
    "Scope Exclusions": "Evidence And Trust",
    "Known Limitations": "Evidence And Trust",
    "Further Verification": "Evidence And Trust",
    "Changes Since Previous Audit": "Changes Since Previous Report",
    "Audit Coverage": "EVIDENCE-FILE",
    "Glossary Index": "EVIDENCE-FILE",
    "System Context": "EVIDENCE-FILE",
    "Check Plan And Methodology": "EVIDENCE-FILE",
    "Execution Register": "EVIDENCE-FILE",
    "Retest Register": "EVIDENCE-FILE",
    "Metrics Snapshot": "EVIDENCE-FILE",
    "Artifact Manifest": "EVIDENCE-FILE",
    "Executed Evidence": "EVIDENCE-FILE",
    "Validation Protocol": "EVIDENCE-FILE",
    "Reference Sources": "EVIDENCE-FILE",
    "Journey Traces": "EVIDENCE-FILE",
    "Report Context": "EVIDENCE-FILE",
}

BRIEF_STATUS = (
    "Open",
    "Planned",
    "In Progress",
    "Known",
    "Investigating",
    "Fixed",
    "Not a defect",
)
BRIEF_VERIFIED = ("Exec", "Src", "Hyp")
BRIEF_PRIORITIES = ("P1", "P2", "P3")
BRIEF_GATE_RESULTS = ("Met", "Met (provisional)", "Not met", "Not assessable")
BRIEF_VERDICTS = ("Ready", "Conditionally ready", "Not ready", "Not assessable")
BRIEF_REQUIRED_FIELDS = (
    "Area",
    "Severity",
    "Priority",
    "Status",
    "Verification",
    "Observation",
    "Impact",
    "Fix",
    "Closure",
)
BRIEF_DECISION_FIELDS = ("Reason", "Owner", "Review", "Control")
BRIEF_DOC_INFO_REQUIRED = {
    "Report Revision",
    "Report Date",
    "Report Style",
    "Language",
    "Evidence Mode",
    "Subject Revision",
    "Previous Report",
    "Known Horizon",
    "Skill Version",
    "Time taken",
}
BRIEF_SUMMARY_VOCAB = {
    "Severity": DEFECT_SEVERITIES,
    "Status": BRIEF_STATUS,
    "Verification": BRIEF_VERIFIED,
    "Priority": BRIEF_PRIORITIES,
}
BRIEF_BUDGET_LINES = 250
BRIEF_BUDGET_BYTES = 20 * 1024


def tables_in(block: str) -> list[list[str]]:
    tables: list[list[str]] = []
    current: list[str] = []
    for line in block.split("\n"):
        if line.startswith("|"):
            current.append(line)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def table_cells(table: list[str]) -> tuple[list[str], list[list[str]]]:
    header = [cell.strip() for cell in raw_cells(table[0])]
    rows = [
        [cell.strip() for cell in raw_cells(row)]
        for row in table[2:]
        if row.startswith("|")
    ]
    return header, rows


def check_hunt_ratings(text: str) -> list[str]:
    verdict = section_block(text, r"^##\s+Verdict\s*$")
    if not verdict:
        return []
    table = next(
        (
            candidate
            for candidate in tables_in(verdict)
            if {"Domain", "Rating"}
            <= {cell.strip() for cell in raw_cells(candidate[0])}
        ),
        None,
    )
    if table is None:
        return [
            "verdict section has no domain ratings table "
            "(expected header 'Domain | Rating | Basis')"
        ]
    header, rows = table_cells(table)
    rating_idx = header.index("Rating")
    basis_idx = header.index("Basis") if "Basis" in header else -1
    failures: list[str] = []
    seen: set[str] = set()
    for row in rows:
        if len(row) <= rating_idx or not row[0]:
            continue
        domain = row[0]
        seen.add(domain)
        rating = row[rating_idx]
        if rating not in HUNT_RATINGS:
            failures.append(
                f"domain '{domain}' has rating '{rating}' - "
                f"expected one of {'/'.join(HUNT_RATINGS)}"
            )
            continue
        basis = row[basis_idx] if 0 <= basis_idx < len(row) else ""
        if rating in ("Red", "Amber") and not re.search(r"FND-[A-Z]{3}-\d{3}", basis):
            failures.append(
                f"{rating} domain '{domain}' names no FND- finding in its Basis cell"
            )
    for domain in HUNT_DOMAINS:
        if domain not in seen:
            failures.append(f"domain ratings table lacks the fixed domain '{domain}'")
    return failures


def check_hunt_verdict(text: str) -> list[str]:
    verdict = section_block(text, r"^##\s+Verdict\s*$")
    if not verdict:
        return []
    failures: list[str] = []
    if not re.search(
        r"Verdict\s*[:*]*\s*\**(Conditionally ready|Not ready|Ready)\b", verdict
    ):
        failures.append(
            "verdict section states no verdict token - "
            "expected 'Verdict: Ready', 'Conditionally ready', or 'Not ready'"
        )
    gates = next(
        (
            candidate
            for candidate in tables_in(verdict)
            if {"Gate", "Result"}
            <= {cell.strip() for cell in raw_cells(candidate[0])}
        ),
        None,
    )
    if gates is None:
        failures.append(
            "verdict section has no hard-gates table "
            "(expected header 'Gate | Result | Basis')"
        )
    else:
        header, rows = table_cells(gates)
        result_idx = header.index("Result")
        for row in rows:
            if len(row) > result_idx and row[result_idx] \
                    and row[result_idx] not in HUNT_GATE_RESULTS:
                failures.append(
                    f"gate '{row[0][:50]}' has result '{row[result_idx]}' - "
                    f"expected {'/'.join(HUNT_GATE_RESULTS)}"
                )
    if not re.search(r"[Tt]op[- ]five", verdict):
        failures.append("verdict section lacks a top-five action list")
    elif not re.search(
        r"(?m)^\s*(?:\d+\.|[-*])\s+.*\b(REC-\d{3}|FND-[A-Z]{3}-\d{3})", verdict
    ):
        failures.append("top-five actions do not cite REC- or FND- identifiers")
    strengths = 0
    seen_marker = False
    for line in verdict.split("\n"):
        if re.match(r"^Strengths\b", line):
            seen_marker = True
            continue
        if not seen_marker:
            continue
        if re.match(r"^[-*]\s", line):
            strengths += 1
        elif re.match(r"^#{1,3}\s", line):
            break
    if strengths > 5:
        failures.append(f"verdict lists {strengths} strengths - the cap is five")
    return failures


def check_hunt_journeys(text: str) -> list[str]:
    block = section_block(text, r"^##\s+Journey Traces\s*$")
    if not block:
        return []
    failures: list[str] = []
    findings = set(re.findall(r"FND-[A-Z]{3}-\d{3}", text))
    hop_tables = 0
    for table in tables_in(block):
        if not table:
            continue
        header, rows = table_cells(table)
        if {"Hop", "Status"} <= set(header):
            hop_tables += 1
            status_idx = header.index("Status")
            for row in rows:
                if len(row) <= status_idx or not row[status_idx]:
                    continue
                status = row[status_idx].strip().lower()
                if status not in HUNT_HOP_STATUS:
                    failures.append(
                        f"journey hop '{row[0][:50]}' has status '{row[status_idx]}' - "
                        f"expected {'/'.join(HUNT_HOP_STATUS)}"
                    )
                    continue
                cited = re.findall(r"FND-[A-Z]{3}-\d{3}", " ".join(row))
                if status == "failing":
                    if not cited:
                        failures.append(
                            f"failing hop '{row[0][:50]}' cites no FND- finding"
                        )
                    for fid in cited:
                        if fid not in findings:
                            failures.append(
                                f"failing hop '{row[0][:50]}' cites undefined {fid}"
                            )
        elif "Representation match" in header:
            match_idx = header.index("Representation match")
            for row in rows:
                if len(row) > match_idx and row[match_idx]:
                    value = row[match_idx].strip().lower()
                    if value not in HUNT_MATCH_VALUES:
                        failures.append(
                            f"producer/consumer row '{row[0][:50]}' has match "
                            f"'{row[match_idx]}' - expected {'/'.join(HUNT_MATCH_VALUES)}"
                        )
    if hop_tables == 0:
        failures.append(
            "journey traces has no hop table (expected header 'Hop | Status | Evidence')"
        )
    return failures


DISPOSITION_SECTION = {
    "hunt": "Remediation Phases",
    "review": "Improvement Plan",
    "audit": "Remediation Roadmap",
}


def disposition_regions(text: str) -> list[tuple[str, str]]:
    """(owning ## heading, region text) pairs for the disposition sections.

    A roadmap/phase section at ### level lives inside a per-project ## block and
    cites bare FND ids, so each region records its enclosing ## heading.
    """
    level2 = [
        (match.start(), match.group(1).strip())
        for match in re.finditer(r"^##\s+(.+?)\s*$", text, re.MULTILINE)
    ]
    style = report_style(text)
    name = DISPOSITION_SECTION.get(style, "Remediation Roadmap")
    if is_defect(text):
        name = "Remediation Plan"
    names = [name]
    if style not in ("hunt", "review"):
        names.append("Recommendation Classification")
    regions: list[tuple[str, str]] = []
    for name in names:
        for match in re.finditer(
            rf"^#{{2,3}}\s+{re.escape(name)}\s*$", text, re.MULTILINE
        ):
            rest = text[match.end() :]
            region = rest[
                : section_end(rest, heading_depth(match), skip_registers=True)
            ]
            owner = next(
                (title for position, title in reversed(level2) if position < match.start()),
                "",
            )
            regions.append((owner, region))
    return regions


def check_finding_disposition(text: str, lines: list[str]) -> list[str]:
    regions = disposition_regions(text)
    if not regions:
        return []
    qualified: set[str] = set()
    by_owner: dict[str, set[str]] = {}
    for owner, region in regions:
        found = re.findall(r"[\w.-]+::FND-[A-Z]{3}-\d{3}|FND-[A-Z]{3}-\d{3}", region)
        qualified.update(token for token in found if "::" in token)
        by_owner.setdefault(owner, set()).update(
            token.split("::")[-1] for token in found
        )
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        status = field_value(block, "Status")
        if re.match(r"^(Closed|Pass)\b", status):
            continue
        fid = re.search(r"FND-[A-Z]{3}-\d{3}", lines[start]).group(0)
        qualifier = re.search(r"\(([\w.-]+)\)\s*$", lines[start])
        label = f"{qualifier.group(1)}::{fid}" if qualifier else fid
        covered = label in qualified
        if not covered:
            covered = any(fid in ids for ids in by_owner.values())
        if not covered:
            failures.append(
                f"finding {label} maps to no remediation entry and no "
                "'Accepted - no action' disposition"
            )
    return failures


def check_hunt_classification(text: str, owner: str = "Remediation Phases") -> list[str]:
    if re.search(r"^#{2,3}\s+Recommendation Classification\s*$", text, re.MULTILINE):
        return [
            "hunt report carries a Recommendation Classification section - "
            f"disposition lives in {owner}"
        ]
    return []


def check_review_classification(text: str) -> list[str]:
    if re.search(r"^#{2,3}\s+Recommendation Classification\s*$", text, re.MULTILINE):
        return [
            "review report carries a Recommendation Classification section - "
            "disposition lives in the Improvement Plan"
        ]
    return []


def check_review_execution_register(text: str) -> list[str]:
    block = section_block(text, r"^##\s+Execution Register\s*$")
    if not block:
        return []
    register = next(
        (
            candidate
            for candidate in tables_in(block)
            if {"Check", "Command", "Result"}
            <= {cell.strip() for cell in raw_cells(candidate[0])}
        ),
        None,
    )
    if register is None:
        return [
            "execution register has no check table "
            "(expected columns Check, Command, Result plus interpretation metadata)"
        ]
    header, rows = table_cells(register)
    result_idx = header.index("Result")
    interp_idx = header.index("Interpretation") if "Interpretation" in header else -1
    failures: list[str] = []
    for row in rows:
        if len(row) <= result_idx or not row[result_idx]:
            continue
        status = row[result_idx].strip()
        if status not in REVIEW_RESULTS:
            failures.append(
                f"check '{row[0][:50]}' has result '{status}' - "
                f"expected {'/'.join(REVIEW_RESULTS)}"
            )
            continue
        if status != "Pass" and (
            interp_idx < 0 or len(row) <= interp_idx or not row[interp_idx]
        ):
            failures.append(
                f"check '{row[0][:50]}' is {status} but states no Interpretation"
            )
    return failures


def check_hunt_scenarios(lines: list[str]) -> list[str]:
    """Scenario is required on High/Critical findings under the
    `audit` and `hunt` report styles - the call site gates on style."""
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        severity = field_token(field_value(block, "Severity"))
        if severity.lower() not in ("high", "critical"):
            continue
        if not field_value(block, "Scenario"):
            failures.append(
                f"{lines[start][4:70]}: {severity} finding lacks a Scenario - "
                "expected '- **Scenario:** <initial conditions; steps; expected; "
                "observed; confirmation level>'"
            )
    return failures


def defect_blocks(lines: list[str]) -> list[tuple[str, str]]:
    """(heading label, block text) pairs for every ### FND- block."""
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    blocks: list[tuple[str, str]] = []
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(
            end,
            next(
                (i for i in range(start + 1, len(lines)) if lines[i].startswith("#")),
                end,
            ),
        )
        blocks.append((lines[start][4:][:70], NL.join(lines[start:end])))
    return blocks


def check_defect_blocks(lines: list[str]) -> list[str]:
    """The canonical finding record of the defect hunt contract."""
    failures: list[str] = []
    for name, block in defect_blocks(lines):
        pillar = re.match(r"FND-([A-Z]{3})-\d{3}", name)
        if pillar and pillar.group(1) not in FINDING_PILLARS:
            failures.append(
                f"{name}: pillar code '{pillar.group(1)}' is not one of "
                f"{'/'.join(FINDING_PILLARS)} - expected FND-<pillar>-NNN"
            )
        for field in DEFECT_REQUIRED_FIELDS:
            if f"**{field}:**" not in block:
                failures.append(
                    f"{name}: missing {field} - expected literal "
                    f"'- **{field}:** <value>'"
                )
        for field, vocab in (
            ("Class", DEFECT_CLASSES),
            ("Severity", DEFECT_SEVERITIES),
            ("Status", DEFECT_STATUS),
            ("Disposition", DEFECT_DISPOSITIONS),
            ("Priority", DEFECT_PRIORITIES),
            ("Confidence", DEFECT_CONFIDENCE),
        ):
            value = field_value(block, field)
            if value and not re.match(rf"^({'|'.join(vocab)})\b", value):
                failures.append(
                    f"{name}: {field} '{value[:30]}' is not one of "
                    f"{'/'.join(vocab)}"
                )
        disposition = field_value(block, "Disposition")
        decided = next(
            (token for token in DEFECT_DECISION_DISPOSITIONS
             if disposition.startswith(token)),
            "",
        )
        if decided:
            for field in DEFECT_DECISION_FIELDS:
                if f"**{field}:**" not in block:
                    failures.append(
                        f"{name}: {decided} disposition requires a {field} field"
                    )
        elif disposition.startswith("Out of Scope") and "**Reason:**" not in block:
            failures.append(f"{name}: Out of Scope disposition requires a Reason field")
        evidence = field_value(block, "Evidence")
        if evidence and EMPTY_FIELD_VALUE.match(evidence):
            failures.append(
                f"{name}: Evidence renders {evidence.split(' ')[0]} - "
                "name the source locations that establish the finding"
            )
    return failures


def check_defect_sections(lines: list[str], fences: list[bool]) -> list[str]:
    """The defect contract's ## section catalogue - anything outside the
    required and conditional sets, and every section the redesign folded or
    removed, is flagged."""
    failures: list[str] = []
    headings = [
        match.group(1)
        for line, fenced in zip(lines, fences)
        if not fenced
        for match in [re.match(r"^##\s+(.+?)\s*$", line)]
        if match
    ]
    known = set(DEFECT_SECTIONS) | DEFECT_CONDITIONAL_SECTIONS
    for name in headings:
        if name in known or name.startswith(("Appendix ", "Project ")):
            continue
        if name in DEFECT_MOVED_SECTIONS:
            moved = DEFECT_MOVED_SECTIONS[name]
            if moved:
                failures.append(
                    f"unexpected section '## {name}' - its content lives in "
                    f"'## {moved}' under the defect contract"
                )
            else:
                failures.append(
                    f"unexpected section '## {name}' - the defect report never "
                    "carries it"
                )
        else:
            failures.append(
                f"unexpected section '## {name}' - the defect contract defines "
                "no such section"
            )
    if "Glossary" in headings and headings[-1] != "Glossary":
        failures.append(
            "## Glossary is not the last section - the defect contract renders "
            "the glossary at the bottom of the report"
        )
    text = NL.join(lines)
    for prefix, label in (
        ("RSK-", "risk register blocks"),
        ("REC-", "recommendation blocks"),
        ("TDR-", "debt register blocks"),
    ):
        if re.search(rf"^###\s+{prefix}", text, re.MULTILINE):
            failures.append(
                f"defect report carries {label} - risk and action live on the "
                "canonical finding records"
            )
    return failures


def check_defect_health(text: str, lines: list[str]) -> list[str]:
    """Health Assessment figures reconcile against the finding blocks."""
    block = section_block(text, r"^##\s+Health Assessment\s*$")
    if not block:
        return []
    failures: list[str] = []
    overview = section_block(text, r"^##\s+Document Information\s*$")
    if not re.search(
        rf"(?i)\breadiness\b\*{{0,2}}\s*:\s*\**\s*"
        rf"({'|'.join(DEFECT_READINESS)})\b",
        overview + block,
    ):
        failures.append(
            "Health Assessment lacks a '**Readiness:** <token>' line - "
            f"expected {'/'.join(sorted(DEFECT_READINESS))}"
        )
    counts: dict[tuple[str, str], int] = {}
    dispositions: dict[str, int] = {}
    for _name, finding in defect_blocks(lines):
        severity = next(
            (token for token in DEFECT_SEVERITIES
             if field_value(finding, "Severity").startswith(token)),
            "",
        )
        classification = next(
            (token for token in DEFECT_CLASSES
             if field_value(finding, "Class").startswith(token)),
            "",
        )
        if severity and classification:
            counts[(severity, classification)] = (
                counts.get((severity, classification), 0) + 1
            )
        disposition = next(
            (token for token in DEFECT_DISPOSITIONS
             if field_value(finding, "Disposition").startswith(token)),
            "",
        )
        if disposition:
            dispositions[disposition] = dispositions.get(disposition, 0) + 1
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Severity" in header and "Defect" in header:
            missing = [column for column in DEFECT_CLASSES if column not in header]
            if missing:
                failures.append(
                    f"severity table lacks class column(s) {', '.join(missing)}"
                )
            else:
                for row in rows:
                    if not row or not row[0].strip():
                        continue
                    severity = row[0].strip().strip("*`")
                    for column in DEFECT_CLASSES:
                        index = header.index(column)
                        if len(row) <= index:
                            continue
                        cell = row[index].strip()
                        if not cell:
                            continue
                        if not cell.isdigit():
                            failures.append(
                                f"Health Assessment severity row '{severity}' has "
                                f"non-numeric {column} count '{cell}'"
                            )
                            continue
                        actual = counts.get((severity, column), 0)
                        if int(cell) != actual:
                            failures.append(
                                f"Health Assessment counts {cell} {severity} "
                                f"{column} finding(s) but the register holds {actual}"
                            )
        elif "Disposition" in header:
            seen = set()
            for row in rows:
                if not row or not row[0].strip():
                    continue
                token = row[0].strip().strip("*`")
                if token not in DEFECT_DISPOSITIONS:
                    failures.append(
                        f"disposition table row '{token}' is not one of "
                        f"{'/'.join(sorted(DEFECT_DISPOSITIONS))}"
                    )
                    continue
                seen.add(token)
                count_idx = header.index("Findings") if "Findings" in header else -1
                if count_idx < 0 or len(row) <= count_idx:
                    continue
                cell = row[count_idx].strip()
                if not cell.isdigit():
                    continue
                actual = dispositions.get(token, 0)
                if int(cell) != actual:
                    failures.append(
                        f"disposition table counts {cell} '{token}' finding(s) "
                        f"but the register holds {actual}"
                    )
            for token, count in sorted(dispositions.items()):
                if count and token not in seen:
                    failures.append(
                        f"disposition table omits '{token}' - {count} finding(s) "
                        "carry it in the register"
                    )
    return failures


def check_defect_plan(text: str, lines: list[str]) -> list[str]:
    """The Remediation Plan cites defined findings, and every unresolved
    `Disposition: Planned` finding is planned exactly once."""
    block = section_block(text, r"^##\s+Remediation Plan\s*$")
    if not block:
        return []
    failures: list[str] = []
    defined = {
        match.group(1)
        for match in re.finditer(r"^###\s+(FND-[A-Z]{3}-\d{3})", text, re.MULTILINE)
    }
    cited = re.findall(r"FND-[A-Z]{3}-\d{3}", block)
    for fid in sorted(set(cited) - defined):
        failures.append(f"Remediation Plan cites {fid} but no ### FND- block defines it")
    planned = set()
    for _name, finding in defect_blocks(lines):
        fid = re.search(r"FND-[A-Z]{3}-\d{3}", _name)
        status = next(
            (token for token in DEFECT_STATUS
             if field_value(finding, "Status").startswith(token)),
            "",
        )
        disposition = field_value(finding, "Disposition")
        if status in DEFECT_UNRESOLVED and disposition.startswith("Planned"):
            planned.add(fid.group(0) if fid else "")
    for fid in sorted(planned - set(cited)):
        failures.append(
            f"{fid} is unresolved with Disposition: Planned but the "
            "Remediation Plan never cites it"
        )
    for fid in sorted(planned):
        if cited.count(fid) > 1:
            failures.append(
                f"{fid} appears {cited.count(fid)} times in the Remediation Plan - "
                "each action cites its finding once"
            )
    return failures


def check_defect_previous(text: str) -> list[str]:
    """The Previous Findings change table tracks stable identifiers across
    revisions - current findings keep blocks, resolved ones drop them."""
    block = section_block(text, r"^##\s+Previous Findings\s*$")
    if not block:
        return []
    failures: list[str] = []
    defined = {
        match.group(1)
        for match in re.finditer(r"^###\s+(FND-[A-Z]{3}-\d{3})", text, re.MULTILINE)
    }
    closed = ("Resolved", "Retired")
    tables = [
        candidate
        for candidate in tables_in(block)
        if {"Finding", "Change"} <= {
            cell.strip() for cell in raw_cells(candidate[0])
        }
    ]
    if not tables and "first" not in block.lower():
        failures.append(
            "Previous Findings lacks a Finding/Change table and no "
            "first-assessment note"
        )
    for candidate in tables:
        header, rows = table_cells(candidate)
        change_idx = header.index("Change")
        find_idx = header.index("Finding")
        for row in rows:
            if len(row) <= max(change_idx, find_idx):
                continue
            value = row[change_idx].strip()
            change = next(
                (
                    token
                    for token in DEFECT_CHANGES
                    if value.lower().startswith(token.lower())
                ),
                "",
            )
            if value and not change:
                failures.append(
                    f"Previous Findings Change '{value}' is not one of "
                    f"{'/'.join(sorted(DEFECT_CHANGES))}"
                )
            fid_match = re.search(r"FND-[A-Z]{3}-\d{3}", row[find_idx])
            if not fid_match:
                continue
            fid = fid_match.group(0)
            if change in closed and fid in defined:
                failures.append(
                    f"{fid} reads {change} but still carries a ### FND- block - "
                    "closed findings live in Previous Findings only"
                )
            if change and change not in closed and fid not in defined:
                failures.append(
                    f"{fid} reads {change} but no ### FND- block defines it - "
                    "an open finding needs its canonical record"
                )
    return failures


def brief_oneliner_ids(lines: list[str]) -> set[str]:
    """FND identifiers carried as `- **FND-` one-line entries."""
    return {
        match.group(1)
        for line in lines
        for match in [re.match(r"^-\s+\*\*(FND-[A-Z]{3}-\d{3})", line)]
        if match
    }


def brief_summary_statuses(text: str) -> dict[str, str]:
    """fid -> Status token for every finding in the brief summary table."""
    block = section_block(text, r"^##\s+Findings\s*$")
    statuses: dict[str, str] = {}
    if not block:
        return statuses
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Status" not in header:
            continue
        sidx = header.index("Status")
        for row in rows:
            fid = next(
                (
                    m.group(0)
                    for cell in row
                    for m in [re.search(r"FND-[A-Z]{3}-\d{3}", cell)]
                    if m
                ),
                None,
            )
            if fid is None or len(row) <= sidx:
                continue
            value = row[sidx].strip()
            token = next((t for t in BRIEF_STATUS if value.startswith(t)), "")
            if token:
                statuses[fid] = token
        if statuses:
            return statuses
    return statuses


def check_brief_sections(lines: list[str], fences: list[bool]) -> list[str]:
    """The brief contract's ## section catalogue - anything outside the
    required and conditional sets, and every section the redesign folded or
    moved to the evidence file, is flagged."""
    failures: list[str] = []
    headings = [
        match.group(1)
        for line, fenced in zip(lines, fences)
        if not fenced
        for match in [re.match(r"^##\s+(.+?)\s*$", line)]
        if match
    ]
    known = set(BRIEF_SECTIONS) | BRIEF_CONDITIONAL_SECTIONS
    for name in headings:
        if name in known or name.startswith(("Appendix ", "Project ")):
            continue
        if name in BRIEF_MOVED_SECTIONS:
            moved = BRIEF_MOVED_SECTIONS[name]
            if moved == "EVIDENCE-FILE":
                failures.append(
                    f"unexpected section '## {name}' - the brief contract "
                    "omits it; keep such detail in the run's working artifacts"
                )
            elif moved:
                failures.append(
                    f"unexpected section '## {name}' - its content lives in "
                    f"'## {moved}' under the brief contract"
                )
            else:
                failures.append(
                    f"unexpected section '## {name}' - the brief report never "
                    "carries it"
                )
        else:
            failures.append(
                f"unexpected section '## {name}' - the brief contract defines "
                "no such section"
            )
    order = BRIEF_SECTIONS + ["Changes Since Previous Report", "Glossary"]
    present = [name for name in headings if name in order]
    if present != sorted(present, key=order.index):
        failures.append("brief sections are not in the contract order")
    if "Glossary" in headings and headings[-1] != "Glossary":
        failures.append("## Glossary is not the last section - it always renders last")
    text = NL.join(lines)
    for prefix, label in (
        ("RSK-", "risk register blocks"),
        ("REC-", "recommendation blocks"),
        ("TDR-", "debt register blocks"),
    ):
        if re.search(rf"^###\s+{prefix}", text, re.MULTILINE):
            failures.append(
                f"brief report carries {label} - risk and action live on the "
                "canonical finding records"
            )
    return failures


def check_brief_state(
    text: str, export: dict[str, str] | None = None
) -> list[str]:
    """Current State carries the verdict, gate results, and a status-count
    table reconciling against the Findings summary."""
    block = section_block(text, r"^##\s+Current State\s*$")
    if not block:
        return []
    failures: list[str] = []
    if not re.search(
        rf"(?i)\bverdict\b\*{{0,2}}\s*(?::\**\s*|reads\s+\**|is\s+\**)"
        rf"({'|'.join(BRIEF_VERDICTS)})\b",
        block,
    ):
        failures.append(
            "Current State lacks a verdict line - expected one of "
            f"{'/'.join(BRIEF_VERDICTS)}"
        )
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Gate" not in header or "Result" not in header:
            continue
        ridx = header.index("Result")
        for row in rows:
            if len(row) <= ridx:
                continue
            value = row[ridx].strip()
            if value and not any(
                value.startswith(token) for token in BRIEF_GATE_RESULTS
            ):
                failures.append(
                    f"gate Result '{value}' is not one of "
                    f"{'/'.join(BRIEF_GATE_RESULTS)}"
                )
    status_tables = [
        candidate
        for candidate in tables_in(block)
        if {"Status", "Findings"}
        <= {cell.strip() for cell in raw_cells(candidate[0])}
    ]
    if not status_tables:
        failures.append("Current State lacks the Status/Findings count table")
        return failures
    header, rows = table_cells(status_tables[0])
    sidx = header.index("Status")
    cidx = header.index("Findings")
    declared: dict[str, int] = {}
    for row in rows:
        if len(row) <= max(sidx, cidx):
            continue
        label = row[sidx].strip()
        token = next((t for t in BRIEF_STATUS if label.startswith(t)), "")
        if label and not token:
            failures.append(
                f"status table row '{label}' is not a known status - expected "
                f"{'/'.join(BRIEF_STATUS)}"
            )
            continue
        digits = re.sub(r"[^\d]", "", row[cidx])
        declared[token] = int(digits) if digits else 0
    actual: dict[str, int] = {}
    merged = dict(export or {})
    merged.update(brief_summary_statuses(text))
    for status in merged.values():
        actual[status] = actual.get(status, 0) + 1
    for status, count in declared.items():
        if actual.get(status, 0) != count:
            failures.append(
                f"status table counts {count} {status} finding(s) but the "
                f"Findings summary carries {actual.get(status, 0)}"
            )
    for status in actual:
        if status not in declared:
            failures.append(
                f"Findings summary carries {status} findings the status "
                "table omits"
            )
    return failures


def check_brief_blocks(lines: list[str]) -> list[str]:
    """The canonical finding record of the brief contract."""
    failures: list[str] = []
    for name, block in defect_blocks(lines):
        pillar = re.match(r"FND-([A-Z]{3})-\d{3}", name)
        if pillar and pillar.group(1) not in FINDING_PILLARS:
            failures.append(
                f"{name}: pillar code '{pillar.group(1)}' is not one of "
                f"{'/'.join(FINDING_PILLARS)} - expected FND-<pillar>-NNN"
            )
        for field in BRIEF_REQUIRED_FIELDS:
            if f"**{field}:**" not in block:
                failures.append(
                    f"{name}: missing {field} - expected literal "
                    f"'- **{field}:** <value>'"
                )
        for field, vocab in (
            ("Severity", DEFECT_SEVERITIES),
            ("Priority", BRIEF_PRIORITIES),
            ("Status", BRIEF_STATUS),
            ("Verification", BRIEF_VERIFIED),
        ):
            value = field_value(block, field)
            if value and not re.match(rf"^({'|'.join(vocab)})\b", value):
                failures.append(
                    f"{name}: {field} '{value[:30]}' is not one of "
                    f"{'/'.join(vocab)}"
                )
        status = field_value(block, "Status")
        if status.startswith("Known"):
            for field in BRIEF_DECISION_FIELDS:
                if f"**{field}:**" not in block:
                    failures.append(
                        f"{name}: Known status requires a {field} field"
                    )
        if field_value(block, "Blocks") and not field_value(
            block, "Priority"
        ).startswith("P1"):
            failures.append(
                f"{name}: a gate-blocker carries Priority other than P1"
            )
        for field in ("Observation", "Impact", "Fix", "Closure"):
            value = field_value(block, field)
            if value and EMPTY_FIELD_VALUE.match(value):
                failures.append(
                    f"{name}: {field} renders {value.split(' ')[0]} - "
                    "state the content or omit the field"
                )
    return failures


def brief_findings_export_path(
    report_path: Path,
    model_path: str | None = None,
    state_path: str | None = None,
) -> Path:
    base = re.sub(r"-(?:EN|PL)$", "", report_path.stem)
    name = f"{base}-findings.json"
    if model_path is not None:
        return Path(model_path).parent / name
    if state_path is not None:
        return Path(state_path).parent / name
    probe = report_path.resolve().parent
    for directory in (probe, *probe.parents):
        if (directory / "work").is_dir():
            return directory / "work" / name
    return Path("work") / name


def brief_findings_statuses(
    report_path: Path,
    model_path: str | None = None,
    state_path: str | None = None,
) -> dict[str, str] | None:
    """fid -> status from the `<stem>-findings.json` canonical register, or
    None when the export is absent or unparseable."""
    path = brief_findings_export_path(report_path, model_path, state_path)
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    findings = data.get("findings") if isinstance(data, dict) else None
    if not isinstance(findings, list):
        return None
    return {
        entry["id"]: entry.get("status", "")
        for entry in findings
        if isinstance(entry, dict) and entry.get("id")
    }


def check_brief_findings_export(
    report_path: Path,
    text: str,
    model_path: str | None = None,
    state_path: str | None = None,
) -> list[str]:
    """When the canonical findings export exists in the audit work tree it must
    parse, keep each pillar's numbering contiguous from 001, use the brief
    status vocabulary, and include every finding the report names."""
    path = brief_findings_export_path(report_path, model_path, state_path)
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"findings export '{path.name}' does not parse - {exc}"]
    findings = data.get("findings") if isinstance(data, dict) else None
    if not isinstance(findings, list):
        return [f"findings export '{path.name}' carries no 'findings' list"]
    failures: list[str] = []
    ids = []
    families: dict[str, list[int]] = {}
    for entry in findings:
        if (
            not isinstance(entry, dict)
            or not isinstance(entry.get("id"), str)
            or not entry.get("id")
        ):
            failures.append("findings export entry without an 'id'")
            continue
        fid = entry["id"]
        ids.append(fid)
        pillar = re.match(r"FND-([A-Z]{3})-(\d{3})", str(fid))
        if not pillar:
            failures.append(f"findings export id '{fid}' is not FND-<pillar>-NNN")
            continue
        families.setdefault(pillar.group(1), []).append(int(pillar.group(2)))
        status = entry.get("status", "")
        if status not in BRIEF_STATUS:
            failures.append(
                f"findings export {fid} status '{status}' is not one of "
                f"{'/'.join(BRIEF_STATUS)}"
            )
    for pillar, numbers in families.items():
        if numbers != list(range(1, len(numbers) + 1)):
            failures.append(
                f"findings export FND-{pillar} numbering is not contiguous "
                "from 001 in register order"
            )
    named = set(
        re.findall(r"FND-[A-Z]{3}-\d{3}", text)
    ) | brief_oneliner_ids(text.split("\n"))
    for fid in sorted(named - set(ids)):
        failures.append(
            f"report names {fid} but the findings export does not define it"
        )
    return failures


def check_brief_plan(
    text: str, lines: list[str], export: dict[str, str] | None = None
) -> list[str]:
    """The Plan cites defined findings, and every Planned or In Progress
    finding is planned exactly once."""
    block = section_block(text, r"^##\s+Plan\s*$")
    if not block:
        return []
    failures: list[str] = []
    defined = {
        match.group(1)
        for match in re.finditer(r"^###\s+(FND-[A-Z]{3}-\d{3})", text, re.MULTILINE)
    } | brief_oneliner_ids(lines) | set(brief_summary_statuses(text)) | set(export or {})
    cited = re.findall(r"FND-[A-Z]{3}-\d{3}", block)
    for fid in sorted(set(cited) - defined):
        failures.append(f"Plan cites {fid} but the report defines no such finding")
    planned = {
        fid
        for fid, status in brief_summary_statuses(text).items()
        if status in ("Planned", "In Progress")
    }
    for fid in sorted(planned - set(cited)):
        failures.append(
            f"{fid} is {brief_summary_statuses(text)[fid]} but the Plan "
            "never cites it"
        )
    for fid in sorted(planned):
        if cited.count(fid) > 1:
            failures.append(
                f"{fid} appears {cited.count(fid)} times in the Plan - "
                "each finding is planned once"
            )
    return failures


def check_brief_known(text: str) -> list[str]:
    """Known And Deferred mirrors every `Known` finding's decision fields."""
    block = section_block(text, r"^##\s+Known And Deferred\s*$")
    if not block:
        return []
    failures: list[str] = []
    known = {
        fid
        for fid, status in brief_summary_statuses(text).items()
        if status == "Known"
    }
    tables = [
        candidate
        for candidate in tables_in(block)
        if {"Finding", "Reason", "Owner", "Review"}
        <= {cell.strip() for cell in raw_cells(candidate[0])}
    ]
    if not tables:
        if known:
            failures.append(
                "Known And Deferred lacks the Finding/Reason/Owner/Review "
                "table for the Known findings it must record"
            )
        elif "None recorded" not in block:
            failures.append(
                "Known And Deferred states no 'None recorded' for an empty set"
            )
        return failures
    header, rows = table_cells(tables[0])
    find_idx = header.index("Finding")
    table_ids = {
        match.group(0)
        for row in rows
        if len(row) > find_idx
        for match in [re.search(r"FND-[A-Z]{3}-\d{3}", row[find_idx])]
        if match
    }
    for fid in sorted(known - table_ids):
        failures.append(
            f"{fid} carries Status: Known but Known And Deferred omits it"
        )
    for fid in sorted(table_ids - known):
        failures.append(
            f"{fid} sits in Known And Deferred but carries no Known status"
        )
    return failures


def check_brief_delta(text: str) -> list[str]:
    """Changes Since Previous Report renders only with a previous report and
    its Change column keeps the provenance vocabulary."""
    failures: list[str] = []
    prev = re.search(r"\|\s*Previous Report\s*\|\s*([^|]+)", text)
    has_prev = prev is not None and bool(
        re.sub(r"[\s`*_-]", "", prev.group(1).lower().replace("none", ""))
    )
    block = section_block(text, r"^##\s+Changes Since Previous Report\s*$")
    if block and not has_prev:
        failures.append(
            "the report carries Changes Since Previous Report but Previous "
            "Report records none - the section renders only against a "
            "previous brief report"
        )
    if not block:
        return failures
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Change" not in header:
            continue
        cidx = header.index("Change")
        for row in rows:
            if len(row) <= cidx:
                continue
            value = row[cidx].strip()
            if value and not next(
                (t for t in DEFECT_CHANGES if value.lower().startswith(t.lower())),
                "",
            ):
                failures.append(
                    f"Changes Since Previous Report Change '{value}' is not "
                    f"one of {'/'.join(sorted(DEFECT_CHANGES))}"
                )
    return failures


def check_brief_budget(lines: list[str], text: str) -> list[str]:
    failures: list[str] = []
    if len(lines) > BRIEF_BUDGET_LINES:
        failures.append(
            f"brief report is {len(lines)} lines - the contract budget is "
            f"{BRIEF_BUDGET_LINES}"
        )
    if len(text.encode("utf-8")) > BRIEF_BUDGET_BYTES:
        failures.append(
            f"brief report is {len(text.encode('utf-8'))} bytes - the "
            f"contract budget is {BRIEF_BUDGET_BYTES}"
        )
    return failures


def check_brief_classification(text: str) -> list[str]:
    if re.search(r"^#{2,3}\s+Recommendation Classification\s*$", text, re.MULTILINE):
        return [
            "brief report carries a Recommendation Classification section - "
            "dispositions live in the Plan"
        ]
    return []


def check_review_dispositions(text: str) -> list[str]:
    block = section_block(text, r"^##\s+Improvement Plan\s*$")
    if not block:
        return []
    failures: list[str] = []
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Disposition" not in header:
            continue
        didx = header.index("Disposition")
        for row in rows:
            if len(row) <= didx or not row[didx]:
                continue
            value = row[didx].strip()
            if value not in REVIEW_DISPOSITIONS:
                failures.append(
                    f"disposition '{value}' is not one of {'/'.join(REVIEW_DISPOSITIONS)}"
                )
    return failures


def check_review_retest(text: str) -> list[str]:
    block = section_block(text, r"^##\s+Execution Register\s*$")
    if not block:
        return []
    failed: list[str] = []
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if {"Check", "Command", "Result"} <= set(header):
            result_idx = header.index("Result")
            for row in rows:
                if len(row) > result_idx and row[result_idx].strip() in (
                    "Fail",
                    "Error",
                    "Blocked",
                ):
                    failed.append(row[0])
    if not failed:
        return []
    retest = section_block(text, r"^##\s+Retest Register\s*$")
    if not retest:
        return [
            f"execution register carries {len(failed)} Fail/Error/Blocked row(s) "
            "but the report has no Retest Register"
        ]
    lowered = retest.lower()
    return [
        f"retest register does not cover failed check '{name[:60]}'"
        for name in failed
        if name.strip().lower() not in lowered
    ]


def check_review_evidence_levels(lines: list[str]) -> list[str]:
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        value = field_value(block, "Level")
        if not value:
            failures.append(
                f"{name}: missing Level - expected literal "
                "'- **Level:** <Source | Model | App | Deployed | Unknown>'"
            )
            continue
        if field_token(value).capitalize() not in REVIEW_EVIDENCE_LEVELS:
            failures.append(
                f"{name}: Level '{value[:60]}' is not one of "
                f"{'/'.join(REVIEW_EVIDENCE_LEVELS)}"
            )
    return failures


def check_aip_provenance(lines: list[str]) -> list[str]:
    """`Provenance` is required on FND-AIP- blocks and omitted elsewhere."""
    failures: list[str] = []
    starts = [index for index, line in enumerate(lines) if line.startswith("### FND-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        block = NL.join(lines[start:end])
        name = lines[start][4:][:70]
        value = field_value(block, "Provenance")
        if name.upper().startswith("FND-AIP-"):
            if not value:
                failures.append(
                    f"{name}: missing Provenance - expected literal "
                    "'- **Provenance:** <Declared / Attested / Supplied / "
                    "Indicated / Undetermined>'"
                )
            elif field_token(value).capitalize() not in PROVENANCE_BASIS_VALUES:
                failures.append(
                    f"{name}: Provenance '{value[:60]}' is not one of "
                    f"{'/'.join(PROVENANCE_BASIS_VALUES)}"
                )
        elif value:
            failures.append(
                f"{name}: Provenance is reserved for FND-AIP- blocks"
            )
    return failures


def check_risk_consistency(lines: list[str], fences: list[bool]) -> list[str]:
    failures: list[str] = []
    blocks: dict[str, list[str]] = {}
    starts = [index for index, line in enumerate(lines) if line.startswith("### RSK-")]
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        end = min(end, next((i for i in range(start + 1, len(lines))
                             if lines[i].startswith("#")), end))
        rid = re.match(r"###\s+(RSK-\d+)", lines[start])
        if rid:
            blocks.setdefault(rid.group(1), []).append(NL.join(lines[start:end]))
    if not blocks:
        return []
    bands = {"low", "medium", "high", "critical"}
    for tstart, rows in table_blocks(lines, fences):
        if len(rows) < 2:
            continue
        header = [cell.strip() for cell in raw_cells(rows[0])]
        if not {"Severity", "Likelihood"} <= set(header):
            continue
        sev_idx = header.index("Severity")
        lik_idx = header.index("Likelihood")
        for row in rows[2:]:
            cells = [cell.strip() for cell in raw_cells(row)]
            rid = next(
                (
                    cell_text(cell).split("::")[-1]
                    for cell in cells
                    if re.fullmatch(r"(?:[\w.-]+::)?RSK-\d{3}", cell_text(cell))
                ),
                None,
            )
            if not rid or rid not in blocks:
                continue
            candidates = blocks[rid]
            for idx, field in ((sev_idx, "Severity"), (lik_idx, "Likelihood")):
                table_token = field_token(cells[idx]).lower() if len(cells) > idx else ""
                if table_token not in bands:
                    continue
                # A bare RSK id can recur across per-project blocks, so flag only
                # when no block carrying the id supports the table cell.
                if not any(
                    field_token(field_value(block, field)).lower() == table_token
                    for block in candidates
                ) and any(
                    field_token(field_value(block, field)).lower() in bands
                    for block in candidates
                ):
                    failures.append(
                        f"{rid}: risk table {field} '{cells[idx]}' matches no "
                        f"{field} value in the {rid} block(s)"
                    )
    return failures


def check_executed_log(text: str) -> list[str]:
    block = section_block(text, r"^#{2,3}\s+Executed Evidence\s*$")
    if not block:
        return []
    failures: list[str] = []
    for candidate in tables_in(block):
        header, rows = table_cells(candidate)
        if "Result" not in header:
            continue
        result_idx = header.index("Result")
        for row in rows:
            if len(row) <= result_idx or not row[result_idx]:
                continue
            status = row[result_idx].strip()
            if not any(
                status == token or status.startswith(token + " ")
                for token in REVIEW_RESULTS
            ):
                failures.append(
                    f"executed log row '{row[0][:50]}' has result "
                    f"'{row[result_idx]}' - expected {'/'.join(REVIEW_RESULTS)}"
                )
    return failures


def check_register_numbering(lines: list[str], fences: list[bool], text: str = "") -> list[str]:
    """Register identifiers are report-global: each block identifier defines
    exactly once in a `### <ID>` heading (each EVD identifier in exactly one
    first-cell ledger row), and every family's numbers run contiguously from
    001 in document order - FND contiguous per pillar."""
    failures: list[str] = []
    brief = bool(text) and is_brief(text)
    sequences: dict[str, list[str]] = {}
    for line, fenced in zip(lines, fences):
        if fenced:
            continue
        block = REF_BLOCK_HEADING.match(line)
        if block:
            ident = block.group(1)
            family = ident.rsplit("-", 1)[0]
            if brief and family.startswith("FND-"):
                continue
            sequences.setdefault(family, []).append(ident)
            continue
        if line.startswith("|"):
            token, _ = defining_row_id(line)
            bare = token.rsplit("::", 1)[-1]
            if bare.startswith("EVD-"):
                sequences.setdefault("EVD", []).append(bare)
    for family, idents in sequences.items():
        seen: set[str] = set()
        for ident in idents:
            if ident in seen:
                failures.append(
                    f"{ident} is defined more than once - register identifiers "
                    "are report-global"
                )
            seen.add(ident)
        numbers = [int(ident.rsplit("-", 1)[1]) for ident in idents]
        expected = list(range(1, len(numbers) + 1))
        if numbers != expected:
            failures.append(
                f"{family} identifiers {', '.join(idents)} do not form a "
                "contiguous sequence starting at 001"
            )
    return failures


FRAME_TOP_LEFT, FRAME_TOP_RIGHT = "╭", "╮"
FRAME_BOT_LEFT, FRAME_BOT_RIGHT = "╰", "╯"
FRAME_SIDE = "│"


def frame_pairs(line: str, left: str, right: str) -> tuple[list[tuple[int, int]], bool]:
    """Pair `left`/`right` frame corners on one line; the second element is
    False when a left corner finds no right corner or the counts differ."""
    pairs: list[tuple[int, int]] = []
    cursor = 0
    while True:
        lpos = line.find(left, cursor)
        if lpos < 0:
            break
        rpos = line.find(right, lpos + 1)
        if rpos < 0:
            return pairs, False
        pairs.append((lpos, rpos))
        cursor = rpos + 1
    return pairs, line.count(left) == line.count(right)


def check_frame_geometry(lines: list[str], fences: list[bool]) -> list[str]:
    """Inside fenced code, every ╭─╮/│/╰─╯ frame keeps identical border
    columns on each of its rows - the side bars align vertically and the
    bottom border spans the top border's columns."""
    failures: list[str] = []
    open_frames: list[tuple[int, int, int]] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if not fenced:
            for _left, _right, start in open_frames:
                failures.append(f"frame opened at line {start} never closes")
            open_frames = []
            continue
        if line.lstrip().startswith("```"):
            continue
        tops, tops_ok = frame_pairs(line, FRAME_TOP_LEFT, FRAME_TOP_RIGHT)
        bots, bots_ok = frame_pairs(line, FRAME_BOT_LEFT, FRAME_BOT_RIGHT)
        if not tops_ok:
            failures.append(
                f"line {index + 1}: unbalanced "
                f"{FRAME_TOP_LEFT}/{FRAME_TOP_RIGHT} frame corners"
            )
        if not bots_ok:
            failures.append(
                f"line {index + 1}: unbalanced "
                f"{FRAME_BOT_LEFT}/{FRAME_BOT_RIGHT} frame corners"
            )
        sides = {i for i, ch in enumerate(line) if ch == FRAME_SIDE}
        still_open: list[tuple[int, int, int]] = []
        for left, right, start in open_frames:
            if (left, right) in bots:
                continue
            still_open.append((left, right, start))
            if left not in sides or right not in sides:
                failures.append(
                    f"line {index + 1}: frame opened at line {start} "
                    f"(columns {left}-{right}) has no side border on this row"
                )
        for left, right in bots:
            if not any(l == left and r == right for l, r, _ in open_frames):
                failures.append(
                    f"line {index + 1}: frame bottom border at columns "
                    f"{left}-{right} matches no open frame"
                )
        open_frames = still_open + [
            (left, right, index + 1) for left, right in tops
        ]
    for _left, _right, start in open_frames:
        failures.append(f"frame opened at line {start} never closes")
    return failures


def report_style(text: str) -> str:
    match = re.search(r"\|\s*Report Style\s*\|\s*([^|]+)", text)
    return match.group(1).strip().lower().split(" (")[0] if match else "audit"


def evidence_mode(text: str) -> str:
    match = re.search(r"\|\s*Evidence Mode\s*\|\s*([^|]+)", text)
    if not match:
        return "source-only"
    mode = match.group(1).strip().lower().replace(" ", "-")
    # Display forms documented in report-opening.md ("Executed read-only")
    # normalize to the canonical token `executed-readonly`.
    return mode.replace("read-only", "readonly")


def review_scope(text: str) -> str:
    match = re.search(r"\|\s*Review Scope\s*\|\s*([^|]+)", text)
    return match.group(1).strip().lower() if match else "full"


def audit_variant(text: str) -> str:
    """The audit genre variant recorded in Report Style - 'decision' (the
    default reorganized contract) or 'legacy' (the pre-redesign
    metadata-first layout)."""
    match = re.search(r"\|\s*Report Style\s*\|\s*([^|]+)", text)
    if not match or report_style(text) != "audit":
        return ""
    if "(" in match.group(1):
        return match.group(1).split("(", 1)[1].rstrip(") ").strip().lower()
    return "decision"


def hunt_variant(text: str) -> str:
    """The hunt genre variant recorded in Report Style - 'defect' (the default
    contract) or 'legacy' (the pre-redesign verdict/domain layout)."""
    match = re.search(r"\|\s*Report Style\s*\|\s*([^|]+)", text)
    if not match or not match.group(1).strip().lower().startswith("hunt"):
        return ""
    if "(" in match.group(1):
        return match.group(1).split("(", 1)[1].rstrip(") ").strip().lower()
    return "defect"


def is_defect(text: str) -> bool:
    return report_style(text) == "hunt" and hunt_variant(text) != "legacy"


def is_brief(text: str) -> bool:
    return report_style(text) == "brief"


def check_snapshot_identity(text: str) -> list[str]:
    if "Document Information" not in text and "Report Overview" not in text:
        return []
    failures: list[str] = []
    if not re.search(r"\|\s*Subject Revision\s*\|\s*\S", text):
        failures.append("metadata table lacks a Subject Revision snapshot anchor")
    if not re.search(r"\|\s*Report Style\s*\|", text):
        failures.append("metadata table lacks a Report Style row")
    if not re.search(r"\|\s*Evidence Mode\s*\|", text):
        failures.append("metadata table lacks an Evidence Mode row")
    return failures


def check_evidence_sections(text: str) -> list[str]:
    if "Document Information" not in text and "Report Overview" not in text:
        return []
    if review_scope(text) == "structure":
        return []
    mode = evidence_mode(text)
    if mode in ("executed-readonly", "executed-commands"):
        if report_style(text) == "review":
            if not re.search(r"^#{2,3}\s+Artifact Manifest\s*$", text, re.MULTILINE):
                return ["executed review report has no Artifact Manifest section"]
            return []
        if is_brief(text):
            return []
        if not re.search(r"^#{2,3}\s+Executed Evidence\s*$", text, re.MULTILINE):
            return [f"{mode} report has no Executed Evidence section"]
        return []
    if mode not in ("source-only",):
        return [
            f"Evidence Mode '{mode}' is not a known mode - expected "
            "source-only, executed-readonly, or executed-commands"
        ]
    if is_defect(text) or is_brief(text):
        return []
    if not re.search(r"^#{2,3}\s+Further Verification\s*$", text, re.MULTILINE):
        return ["source-only report has no Further Verification section"]
    return []


def check_summary_verified(text: str) -> list[str]:
    failures: list[str] = []
    heading = findings_heading(text)
    for match in re.finditer(
        rf"^#{{2,3}}\s+{re.escape(heading)}\s*$", text, re.MULTILINE
    ):
        rest = text[match.end() :]
        block = rest[
            : section_end(rest, heading_depth(match), skip_registers=True)
        ]
        details = {
            m.group(1): block[m.start() :]
            for m in re.finditer(r"^###\s+(FND-[A-Z]{3}-\d{3})", block, re.MULTILINE)
        }
        rows = block.split("\n")
        header_index = next(
            (i for i, line in enumerate(rows) if line.startswith("|") and "FND-" not in line),
            None,
        )
        if header_index is None:
            continue
        header = [cell.strip() for cell in raw_cells(rows[header_index])]
        if "Verification" not in header:
            continue
        vidx = header.index("Verification")
        for row in rows[header_index + 2 :]:
            if not row.startswith("|"):
                break
            cells = [cell.strip() for cell in raw_cells(row)]
            fid = next(
                (
                    cell_text(cell).split("::")[-1]
                    for cell in cells
                    if re.fullmatch(r"(?:[\w.-]+::)?FND-[A-Z]{3}-\d{3}", cell_text(cell))
                ),
                None,
            )
            if not fid or fid not in details:
                continue
            detail = details[fid]
            claimed = cells[vidx] if len(cells) > vidx else ""
            verification = field_value(detail, "Verification").lower()
            confirmation = field_value(detail, "Confirmation").lower()
            if claimed.startswith("Verified") and not verification:
                failures.append(f"{fid}: summary says Verified but block has no Verification field")
            if claimed.startswith("Confirmed") and not confirmation.startswith("yes"):
                failures.append(f"{fid}: summary says Confirmed but block does not confirm it")
    return failures


def check_fresh_audit_claims(lines: list[str], fences: list[bool]) -> list[str]:
    text = NL.join(lines)
    if re.search(
        r"^#{2,3}\s+Changes Since Previous (Audit|Report)\s*$", text, re.MULTILINE
    ):
        return []
    failures: list[str] = []
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        if fenced or re.search(
            r"parity baseline|industry baseline|comparison baseline|stack baseline",
            line,
            re.IGNORECASE,
        ):
            continue
        probe = re.sub(
            r"\[changes since previous audit\]\([^)]*\)", " ", line, flags=re.IGNORECASE
        )
        probe = re.sub(
            r"[\"'`\u201c\u201d]*changes since previous audit[\"'`\u201c\u201d]*",
            " ",
            probe,
            flags=re.IGNORECASE,
        )
        if re.search(r"baseline|previous (audit|report|revision)", probe, re.IGNORECASE) and re.search(
            r"better|improv|differ|regress|compar|since", probe, re.IGNORECASE
        ):
            failures.append(
                f"line {index + 1}: comparative claim against a previous report in a fresh audit"
            )
    return failures


UNSAFE_CERTAINTY_PATTERNS = (
    (
        re.compile(
            r"\bzero[-\s]risk\b|\brisk[-\s]free\b|"
            r"\bno\s+risk(?:\s+(?:remains|exists|of|to|that|because|since|as|and)\b|[.,!?)]|$)",
            re.IGNORECASE,
        ),
        "absolute zero/no-risk claim",
    ),
    (
        re.compile(r"\bno false[- ]positives?\b", re.IGNORECASE),
        "absolute no-false-positives claim",
    ),
    (
        re.compile(
            r"\bimpossible to exploit\b|\bcannot be exploited\b",
            re.IGNORECASE,
        ),
        "absolute exploitability claim",
    ),
    (
        re.compile(
            r"\bguarantee(?:d|s)?\b[^.\n]{0,80}\b(?:fix|prevent|eliminate|secure|safe|safety|risk|exploit)\b|"
            r"\b(?:fix|prevent|eliminate|secure)[^.\n]{0,80}\bguarantee(?:d|s)?\b",
            re.IGNORECASE,
        ),
        "guaranteed remediation or safety claim",
    ),
    (
        re.compile(r"\bfully eliminates?\b|\beliminates? all\b", re.IGNORECASE),
        "absolute elimination claim",
    ),
    (
        re.compile(r"\bsafe to apply without\b", re.IGNORECASE),
        "unsafe remediation certainty claim",
    ),
)

EXECUTION_PASS_CLAIM = re.compile(
    r"\b(?:all\s+)?tests?\s+(?:pass|passed|are passing)\b|"
    r"\btest suite\s+(?:passes|passed)\b|"
    r"\bbuild\s+(?:passes|passed|succeeds|succeeded)\b",
    re.IGNORECASE,
)
EXECUTION_PASS_QUALIFIER = re.compile(
    r"\b(?:whether|if|when|would|could|should|shall|may|might|"
    r"not\s+(?:yet\s+)?(?:run|executed)|never\s+(?:run|executed)|"
    r"without\s+(?:running|execution)|report(?:ed|s)?|document(?:ed|s)?|"
    r"committed|artifact|output|recorded|expected|target|criteria|criterion|"
    r"command|procedure|proposed|recommend(?:ed|ation)?|future|pending|"
    r"unexecuted)\b",
    re.IGNORECASE,
)
UNIT_EXTRAPOLATION_CLAIM = re.compile(
    r"\b(?:observed|measured|counted)\b[^.\n]{0,120}"
    r"\b(?:day|days|week|weeks|window)\b[^.\n]{0,120}"
    r"\b(?:per\s+month|monthly|per\s+year|annually|yearly)\b",
    re.IGNORECASE,
)
UNIT_EXTRAPOLATION_QUALIFIER = re.compile(
    r"\b(?:averag\w*|rate|extrapolat\w*|estimat\w*|assuming|"
    r"approximate\w*|about|roughly|reported|documented|baseline|normalized)\b",
    re.IGNORECASE,
)
STALE_EXTERNAL_CLAIM = re.compile(
    r"\b(?:latest\s+(?:version|release|LTS|documentation|standard|advisory)|"
    r"current\s+(?:documentation|advisory)|current\s+standard\b(?!\s+library))\b",
    re.IGNORECASE,
)
VERSION_OR_DATE = re.compile(
    r"\b(?:19|20)\d{2}(?:-\d{2}-\d{2})?\b|\bv?\d+(?:\.\d+)+(?:[-+][\w.-]+)?\b"
)


CERTAINTY_QUALIFIER = re.compile(
    r"\b(?:cannot|can't|could not|does not|do not|never|not|without|"
    r"no evidence|insufficient evidence|unknown|unproven)\b",
    re.IGNORECASE,
)


def certainty_qualified(probe: str, start: int) -> bool:
    """True when nearby words negate or bound the absolute-certainty phrase."""
    prefix = probe[max(0, start - 100) : start]
    boundary = max(prefix.rfind("."), prefix.rfind("\n"), prefix.rfind("|"))
    return bool(CERTAINTY_QUALIFIER.search(prefix[boundary + 1 :]))


def check_claim_language(text: str, lines: list[str], fences: list[bool]) -> list[str]:
    """Flag high-precision typed-claim language defects without rewriting prose.

    The checker is deliberately conservative: it reports only patterns whose
    evidentiary defect is independent of project domain. It never edits or
    softens the report text itself.
    """
    failures: list[str] = []
    mode = evidence_mode(text)
    section = ""
    future_sections = {
        "Further Verification",
        "Known Limitations",
        "Validation Protocol",
    }
    for index, (line, fenced) in enumerate(zip(lines, fences)):
        heading = re.match(r"^#{2,3}\s+(.+?)\s*$", line)
        if heading:
            section = heading.group(1).strip()
        if fenced:
            continue
        probe = strip_spans(line)
        if not probe.strip():
            continue
        for pattern, label in UNSAFE_CERTAINTY_PATTERNS:
            match = pattern.search(probe)
            if match and not certainty_qualified(probe, match.start()):
                failures.append(
                    f"line {index + 1}: {label} exceeds what audit evidence can certify"
                )
        if (
            mode == "source-only"
            and section not in future_sections
            and EXECUTION_PASS_CLAIM.search(probe)
            and not EXECUTION_PASS_QUALIFIER.search(probe)
        ):
            failures.append(
                f"line {index + 1}: assertive test/build pass claim in a source-only report"
            )
        if (
            UNIT_EXTRAPOLATION_CLAIM.search(probe)
            and not UNIT_EXTRAPOLATION_QUALIFIER.search(probe)
        ):
            failures.append(
                f"line {index + 1}: observed-window units are presented as a longer-period rate"
            )
        if STALE_EXTERNAL_CLAIM.search(probe) and not VERSION_OR_DATE.search(probe):
            failures.append(
                f"line {index + 1}: stale-sensitive external claim lacks a version or date"
            )
    return failures


def check_roadmap_structure(text: str) -> list[str]:
    """The audit-style Remediation Roadmap renders once at level 2, carrying
    Recommendation Classification and Follow-up Plan only as ### subsections."""
    if "Document Information" not in text or report_style(text) != "audit":
        return []
    failures: list[str] = []
    level2 = [
        (match.start(), match.group(1).strip())
        for match in re.finditer(r"^##\s+(.+?)\s*$", text, re.MULTILINE)
    ]
    roadmaps = [i for i, (_, title) in enumerate(level2) if title == "Remediation Roadmap"]
    if len(roadmaps) > 1:
        failures.append("more than one level-2 Remediation Roadmap section")
    elif roadmaps and audit_variant(text) == "legacy" and (
        roadmaps[0] + 1 >= len(level2)
        or level2[roadmaps[0] + 1][1] != "Reference Sources"
    ):
        failures.append(
            "Remediation Roadmap is the penultimate section - it must immediately "
            "precede Reference Sources"
        )
    if re.search(r"^###\s+Remediation Roadmap\s*$", text, re.MULTILINE):
        failures.append(
            "Remediation Roadmap renders once at level 2 - a per-project ### "
            "block is forbidden"
        )
    for match in re.finditer(
        r"^##\s+(Recommendation Classification|Follow-up Plan)\s*$", text, re.MULTILINE
    ):
        failures.append(
            f"{match.group(1)} renders as a ### subsection inside "
            "Remediation Roadmap, never a standalone section"
        )
    positions: dict[str, int] = {}
    for match in re.finditer(
        r"^###\s+(Recommendation Classification|Follow-up Plan)\s*$", text, re.MULTILINE
    ):
        positions[match.group(1)] = match.start()
        owner = next(
            (title for position, title in reversed(level2) if position < match.start()),
            "",
        )
        if owner != "Remediation Roadmap":
            failures.append(
                f"### {match.group(1)} sits outside the Remediation Roadmap "
                f"(inside '{owner or 'no level-2 section'}')"
            )
    if (
        "Recommendation Classification" in positions
        and "Follow-up Plan" in positions
        and positions["Recommendation Classification"] > positions["Follow-up Plan"]
    ):
        failures.append(
            "Follow-up Plan is the last subsection of the Remediation Roadmap - "
            "it must follow Recommendation Classification"
        )
    return failures


def check_followup_plan(text: str) -> list[str]:
    """Follow-up Plan table: Finding/Priority/Evidence columns, FND-keyed rows."""
    block = section_block(text, r"^###\s+Follow-up Plan\s*$")
    if not block:
        return []
    lines = block.split("\n")
    header_index = next(
        (index for index, line in enumerate(lines) if line.startswith("|")),
        None,
    )
    if header_index is None:
        return []
    cells = [cell.strip() for cell in raw_cells(lines[header_index])]
    failures = []
    if "Finding" not in cells:
        failures.append("follow-up plan table lacks a Finding column")
    for wanted in ("Priority", "Evidence"):
        if wanted not in cells:
            failures.append(f"follow-up plan table lacks a {wanted} column")
    fnd_idx = cells.index("Finding") if "Finding" in cells else -1
    for row in lines[header_index + 2 :]:
        if not row.startswith("|"):
            break
        row_cells = [cell.strip() for cell in raw_cells(row)]
        if fnd_idx >= 0 and len(row_cells) > fnd_idx:
            value = row_cells[fnd_idx]
            if "FND-" not in value:
                failures.append(
                    f"follow-up plan row keys '{value[:40]}' - every row must "
                    "reference a specific FND-XXX finding"
                )
    return failures


def check_valueless_rows(lines: list[str]) -> list[str]:
    """Metric or Field/Value rows whose value records nothing."""
    failures: list[str] = []
    for index, line in enumerate(lines):
        if not line.startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 2:
            continue
        if cells[0] == "Previous Report":
            continue
        if cells[1] in ("0", "None", "-"):
            failures.append(
                f"line {index + 1}: metric row '{cells[0]}' carries no "
                "information - omit valueless rows"
            )
    return failures


def check_register_prose(text: str, lines: list[str]) -> list[str]:
    """Register-block prose: short titles, sentence-formed paragraphs, spacing."""
    failures: list[str] = []
    if re.search(r"\n{3,}", text):
        failures.append(
            "consecutive blank lines found - paragraphs separate by exactly "
            "one blank line"
        )
    fence = False
    for index, line in enumerate(lines):
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        match = re.match(r"^### ((?:FND|RSK|REC|TDR)-\S+):?\s*(.+)$", line)
        if not match:
            continue
        ident, title = match.group(1), match.group(2)
        if len(title) > 80:
            failures.append(
                f"{ident}: block title is {len(title)} chars - the narrative "
                "belongs in the description paragraph, not the title"
            )
        cursor = index + 1
        while (
            cursor < len(lines)
            and not re.match(r"^[*-] \*\*", lines[cursor])
            and not lines[cursor].startswith("#")
        ):
            paragraph = lines[cursor].strip()
            cursor += 1
            if not paragraph or paragraph.startswith("|"):
                continue
            if re.fullmatch(r"<[^<>]+>", paragraph):
                continue
            if not (paragraph[0].isupper() or paragraph[0].isdigit()
                    or paragraph[0] == "["):
                failures.append(
                    f"{ident}: paragraph starts '{paragraph[0]}' - sentences "
                    "start on a capital letter or digit"
                )
            if not paragraph.endswith("."):
                failures.append(
                    f"{ident}: paragraph does not end with a period"
                )
            if re.match(r"(?i)^the defect\s*:", paragraph):
                failures.append(
                    f"{ident}: paragraph opens on a meta prefix - "
                    "describe the defect directly, no 'The defect:' label"
                )
            prose = re.sub(r"`[^`]*`", "", paragraph)
            if "..." in prose or prose.endswith(("..,", "..")):
                failures.append(
                    f"{ident}: paragraph carries truncation marks - "
                    "write complete sentences, never ellipsis-truncate"
                )
            for sentence in re.split(r"(?<=\.)\s+(?=[A-Z`0-9\[])", paragraph):
                counted = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", sentence)
                words = len(
                    re.sub(r"[`()\[\];,:.-]", " ", counted).split()
                )
                if words > 20:
                    failures.append(
                        f"{ident}: sentence of {words} words exceeds the "
                        "20-word limit - split it"
                    )
                if sentence.startswith(("And ", "So ")):
                    failures.append(
                        f"{ident}: sentence opens on a conjunction - "
                        "rephrase the opening"
                    )
    return failures


SBOM_COLUMNS = ["Component", "Version", "License", "Risk", "Advisory", "Source"]
SBOM_RISK_VALUES = ("None", "Review", "Conflict", "Unknown")
SBOM_ADVISORY_VALUES = (
    "Applicable", "Mitigated", "Not applicable", "Under investigation", "None identified", "Not checked"
)


def check_sbom_table(text: str) -> list[str]:
    match = re.search(r"^#{2,3}\s+Software Bill of Materials\s*$", text, re.MULTILINE)
    if not match:
        return []
    rest = text[match.end() :]
    block = rest[: section_end(rest, heading_depth(match))]
    header_line = next(
        (line for line in block.split("\n") if line.lstrip().startswith("|")), None
    )
    if header_line is None:
        return []
    header = [cell.strip() for cell in raw_cells(header_line)]
    expected = list(SBOM_COLUMNS)
    if header and header[0] == "Project":
        expected = ["Project"] + expected
    failures: list[str] = []
    if header != expected:
        failures.append(
            f"SBOM table header is {header} - expected {expected} "
            "per references/sbom-schema.md"
        )
        return failures
    rows = block.split("\n")
    try:
        sep_at = rows.index(header_line) + 1
    except ValueError:
        sep_at = 1
    offset = 1 if header[0] == "Project" else 0
    risk_idx, advisory_idx = 3 + offset, 4 + offset
    for row in rows[sep_at + 1 :]:
        if not row.lstrip().startswith("|"):
            break
        cells = [cell.strip() for cell in raw_cells(row)]
        if len(cells) <= advisory_idx:
            continue
        risk = field_token(cells[risk_idx])
        if risk not in SBOM_RISK_VALUES:
            failures.append(
                f"SBOM row carries Risk '{cells[risk_idx][:40]}' - expected "
                "None/Review/Conflict/Unknown"
            )
        advisory = " ".join(cells[advisory_idx].split()[:2]).rstrip(",")
        if advisory not in SBOM_ADVISORY_VALUES:
            failures.append(
                f"SBOM row carries Advisory '{cells[advisory_idx][:40]}' - expected "
                "Applicable/Mitigated/Not applicable/Under investigation/None identified/Not checked"
            )
    return failures


def check_roadmap_breaking(text: str) -> list[str]:
    if "**Breaking:**" not in text:
        return []
    if report_style(text) == "audit" and audit_variant(text) != "legacy":
        # the default audit roadmap overview is compact by contract - the
        # Breaking assessment stays in the finding and REC- detail records
        return []
    failures: list[str] = []
    for match in re.finditer(r"^#{2,3}\s+Remediation Roadmap\s*$", text, re.MULTILINE):
        rest = text[match.end() :]
        block = rest[: section_end(rest, heading_depth(match))]
        header = next(
            (line for line in block.split("\n") if line.startswith("|") and "Rec" in line),
            None,
        )
        if header is None:
            continue
        cells = [cell.strip() for cell in raw_cells(header)]
        if "Breaking" not in cells:
            failures.append("roadmap table lacks a Breaking column though findings assess it")
    return failures


PATH_LINE = re.compile(r"(?:[\w.\-]+/)*[\w.\-]+\.[A-Za-z]{1,6}:\d+(?:-\d+)?")


def check_evidence_paths(text: str, repo_root: str | None) -> list[str]:
    if repo_root is None:
        return []
    root = Path(repo_root).resolve()
    failures: list[str] = []
    seen: set[str] = set()
    for line in text.split("\n"):
        if "**Targets:**" not in line and "**Evidence:**" not in line:
            continue
        for citation in PATH_LINE.findall(line):
            if citation in seen:
                continue
            seen.add(citation)
            rel, _, span = citation.rpartition(":")
            first = int(span.split("-")[0])
            target = root / rel
            if not target.is_file():
                failures.append(f"evidence path does not exist: {citation}")
                continue
            with target.open(encoding="utf-8", errors="replace") as handle:
                total = sum(1 for _ in handle)
            if first > total:
                failures.append(f"evidence line {first} beyond file length {total}: {citation}")
            if len(failures) > 20:
                return failures
    return failures


VERSION_DIR = re.compile(r"v?\d+\.\d+(?:\.\d+)?")
DATE_DIR = re.compile(r"\d{4}-\d{2}-\d{2}")


def dir_pattern(name: str) -> str | None:
    if VERSION_DIR.fullmatch(name):
        return "version-numbered"
    if DATE_DIR.fullmatch(name):
        return "date-named"
    return None


def check_location(path: str) -> list[str]:
    parent = Path(path).resolve().parent
    own = dir_pattern(parent.name)
    if own is None:
        return []
    siblings = [
        dir_pattern(child.name)
        for child in parent.parent.iterdir()
        if child.is_dir() and child != parent
    ]
    other = "date-named" if own == "version-numbered" else "version-numbered"
    if siblings.count(other) > siblings.count(own):
        return [
            f"report directory '{parent.name}' is {own} but its siblings are predominantly {other}"
        ]
    return []


def covered_dimension_tables(text: str) -> list[tuple[int, list[list[str]]]]:
    """(position, parsed table) of every Dimension|Score table under a
    `Scorecard Summary` marker or inside a `Health Dashboard` section."""
    tables: list[tuple[int, list[list[str]]]] = []
    for marker in SCORECARD_MARKER.finditer(text):
        cursor = marker.end()
        rows: list[str] = []
        tstart = 0
        for line in text[marker.end() :].split("\n"):
            if line.startswith("|"):
                if not rows:
                    tstart = cursor
                rows.append(line)
            elif rows:
                break
            cursor += len(line) + 1
        if len(rows) >= 2:
            parsed = [[cell.strip() for cell in raw_cells(row)] for row in rows]
            header = parsed[0]
            if "Dimension" in header and "Score" in header:
                tables.append((tstart, parsed))
            elif (
                header
                and header[0] == "Dimension"
                and "Score" not in header
                and len(header) >= 3
            ):
                # default-style pivot - expand `Dimension | <project> | ...`
                # into long-form `Project | Dimension | Score` rows so every
                # downstream check reads one shape
                expanded = [["Project", "Dimension", "Score"], ["---"] * 3]
                for row in parsed[2:]:
                    for col, project in enumerate(header[1:], start=1):
                        if len(row) > col:
                            expanded.append([project, row[0], row[col]])
                tables.append((tstart, expanded))
    for position, block in dashboard_sections(text):
        tables.extend(dimension_tables(block, position))
    deduped: list[tuple[int, list[list[str]]]] = []
    seen: set[int] = set()
    for position, table in tables:
        if position in seen:
            continue
        seen.add(position)
        deduped.append((position, table))
    return deduped


def project_ranges(text: str, names: set[str]) -> list[tuple[int, int, str]]:
    """Char ranges of multi-project `## Project <name>` sections - a bare
    `## <name>` heading also names its project."""
    headings = list(re.finditer(r"^##\s+(.+?)\s*$", text, re.MULTILINE))
    ranges: list[tuple[int, int, str]] = []
    for index, match in enumerate(headings):
        title = match.group(1).strip()
        project = re.match(r"Project\s+`?([^`\s]+)`?\s*$", title)
        if project and project.group(1) in names:
            name = project.group(1)
        elif title in names:
            name = title
        else:
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        ranges.append((match.start(), end, name))
    return ranges


def section_project(ranges: list[tuple[int, int, str]], position: int) -> str | None:
    for start, end, name in ranges:
        if start <= position < end:
            return name
    return None


def project_cell_name(cell: str, names: set[str]) -> str | None:
    """Project identifier carried by a combined-layout `Project` column cell -
    accepts `Project `<name>``, a bare name, or a link wrapping either."""
    text = cell_text(cell).strip()
    text = LINK_MARKUP.sub(r"\1", text)
    text = text.strip().strip("*").strip().replace("`", "").strip()
    match = re.match(r"Project\s+(.+?)\s*$", text)
    if match:
        text = match.group(1).strip()
    return text if text in names else None


SCORE_CELL = re.compile(
    r"^(\d+(?:\.\d+)?)/(\d+)"
    r"(?:\s*\[\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*\])?$"
)
STAR_CELL = re.compile(
    r"^([★☆]+)"
    r"(?:\s*\[\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*\])?$"
)
OVERALL_VALUE = re.compile(
    r"Overall score\*{0,2}\s*\|?\s*\*{0,2}(\d+(?:\.\d+)?)/(\d+)"
)
REGISTER_HEADING = re.compile(r"^###\s+(FND-[A-Z]{3}-\d{3}|RSK-\d{3}|REC-\d{3})")
EVD_TOKEN = re.compile(r"EVD-\d{3}")


def parse_score_cell(cell: str) -> tuple[str, float | None, list[float] | None]:
    """Classify a scorecard Score cell: ("score", point, interval),
    ("unknown", None, None), or ("other", None, None)."""
    cell = cell.strip().strip("*`").strip()
    if cell == "Unknown":
        return ("unknown", None, None)
    match = SCORE_CELL.match(cell)
    if match:
        interval = (
            [float(match.group(3)), float(match.group(4))]
            if match.group(3) is not None
            else None
        )
        return ("score", float(match.group(1)), interval)
    match = STAR_CELL.match(cell)
    if match:
        interval = (
            [float(match.group(2)), float(match.group(3))]
            if match.group(2) is not None
            else None
        )
        return ("score", float(match.group(1).count("★")), interval)
    return ("other", None, None)


def expected_score(record, scale_max) -> str:
    """How a model dimension record renders as a scorecard cell."""
    if not isinstance(record, dict) or record.get("score") is None:
        return "Unknown"
    return f"{float(record['score']):g}/{scale_max}"


def half_up1(value: Fraction) -> Fraction:
    """Half-up rounding to one decimal - the headline rounding rule."""
    return Fraction(math.floor(value * 10 + Fraction(1, 2))) / 10


def headline_rows(text: str) -> list[tuple[int, str, str, str]]:
    """(position, label, value cell, line) of each table row whose first
    cell names one of the three headline score records."""
    found: list[tuple[int, str, str, str]] = []
    cursor = 0
    for line in text.split("\n"):
        if line.startswith("|"):
            cells = [cell.strip() for cell in raw_cells(line)]
            label = cells[0].strip("*` ") if cells else ""
            if len(cells) >= 2 and label in HEADLINE_LABELS:
                found.append((cursor, label, cells[1], line))
        cursor += len(line) + 1
    return found


def displayed_group_scores(
    tables: list[tuple[int, list[list[str]]]], start: int, end: int
) -> dict[str, list[tuple[str, float | None]]]:
    """Scorecard dimension rows inside the char range [start, end), grouped
    as `product`/`process` lists of (dimension id, displayed point or None)
    - `None` marks a displayed `Unknown` cell, which counts as applicable
    but not eligible."""
    groups: dict[str, list[tuple[str, float | None]]] = {
        "product": [],
        "process": [],
    }
    for tstart, table in tables:
        if not start <= tstart < end:
            continue
        header = table[0]
        dim_idx = header.index("Dimension")
        score_idx = header.index("Score")
        for row in table[2:]:
            if len(row) <= max(dim_idx, score_idx):
                continue
            ident = DIMENSION_IDS.get(dimension_name(row[dim_idx]))
            if ident is None:
                continue
            kind, point, _ = parse_score_cell(row[score_idx])
            groups[DIMENSION_GROUP[ident]].append(
                (ident, point if kind == "score" else None)
            )
    return groups


def group_headline(
    group: str, displayed: list[tuple[str, float | None]]
) -> Fraction | None:
    """Recomputed headline sub-score over the displayed scorecard cells:
    the tier-weighted product mean or the equal-weight process mean.
    `None` when the displayed rows do not support publication - a tier-3
    product row without a score, or eligible weight/count not over half
    of the displayed (applicable) weight/count."""
    scored = [(ident, point) for ident, point in displayed if point is not None]
    if group == "product":
        tier3_ok = all(
            point is not None
            for ident, point in displayed
            if DIMENSION_TIER[ident] == 3
        )
        app_weight = sum(
            (Fraction(DIMENSION_TIER[d]) for d, _ in displayed), Fraction(0)
        )
        elig_weight = sum(
            (Fraction(DIMENSION_TIER[d]) for d, _ in scored), Fraction(0)
        )
        if not scored or not tier3_ok or elig_weight * 2 <= app_weight:
            return None
        mean = sum(
            (
                Fraction(DIMENSION_TIER[d]) * Fraction(str(point))
                for d, point in scored
            ),
            Fraction(0),
        ) / elig_weight
        return half_up1(mean)
    if not displayed or len(scored) * 2 <= len(displayed):
        return None
    return half_up1(
        sum((Fraction(str(point)) for _, point in scored), Fraction(0))
        / len(scored)
    )


def check_headline_disclosure(text: str) -> list[str]:
    """Policy-3 audit headline contract: every Executive Summary carries
    the Product Quality, Engineering Process, and Overall Score rows, a
    numeric sub-score names its lowest dimensions nearby, the Overall
    Score names `Product-only` when Engineering Process is `Not published`
    and `ceiling` when it sits below the value recomputed from the
    displayed sub-scores, and each value recomputes from the displayed
    scorecard scores under the catalogue tier weights."""
    if "Document Information" not in text or report_style(text) != "audit":
        return []
    failures: list[str] = []
    lines = text.split("\n")
    marks = list(re.finditer(r"^##\s+.+?\s*$", text, re.MULTILINE))
    level2 = [
        (
            match.start(),
            marks[index + 1].start() if index + 1 < len(marks) else len(text),
        )
        for index, match in enumerate(marks)
    ]
    cards = covered_dimension_tables(text)
    found = headline_rows(text)
    for match in re.finditer(
        r"^(#{2,3})\s+Executive Summary\s*$", text, re.MULTILINE
    ):
        level = len(match.group(1))
        rest = text[match.end() :]
        following = re.search(rf"^#{{1,{level}}}\s", rest, re.MULTILINE)
        block = rest[: following.start()] if following else rest
        start = match.end()
        end = start + len(block)
        block_tables = tables_in(block)
        if block_tables:
            header = [cell.strip() for cell in raw_cells(block_tables[0][0])]
            if "Project" in header:
                continue  # combined multi-project summary
        placeholder = any(
            cell.strip().startswith("<")
            for table in block_tables
            for row in table
            for cell in raw_cells(row)
        )
        if placeholder:
            continue  # unfilled scaffold - placeholders never validate
        rows: dict[str, tuple[int, str, str]] = {}
        overall_row_dup = False
        for pos, label, value, line in found:
            if not start <= pos < end:
                continue
            if label == "Overall Score":
                overall_row_dup = True
                continue
            if label == "Overall score":
                label = "Overall Score"
            if label not in rows:
                rows[label] = (pos, value, line)
        for label in HEADLINE_TABLE_ROWS:
            if label not in rows:
                failures.append(
                    f"Executive Summary table lacks the {label} row"
                )
        if "Overall Score" not in rows:
            failures.append(
                "Executive Summary Field/Value table lacks the "
                "Overall score row"
            )
        if overall_row_dup:
            failures.append(
                "Executive Summary score table duplicates the overall - "
                "the Overall score lives in the Field/Value table, "
                "remove the Overall Score row"
            )
        sub_positions = [
            rows[label][0]
            for label in HEADLINE_TABLE_ROWS
            if label in rows
        ]
        tail = text[max(sub_positions):end] if sub_positions else block
        scope = (0, len(text))
        if level == 3:
            scope = next(
                ((s, e) for s, e in level2 if s <= match.start() < e), scope
            )
        displayed = displayed_group_scores(cards, *scope)
        shown: dict[str, tuple[float | None, str]] = {}
        for label in HEADLINE_ROWS:
            entry = rows.get(label)
            if entry is None:
                continue
            pos, value, line = entry
            numeric = HEADLINE_VALUE.match(value.strip().strip("*").strip())
            if (
                numeric is not None
                and label in HEADLINE_TABLE_ROWS
                and not re.fullmatch(
                    r"\d+(?:\.\d+)?/\d+\s*\([^)]*\)(\s*\[[^\]]*\])?",
                    value.strip().strip("*").strip(),
                )
            ):
                failures.append(
                    f"headline {label} value cell lacks the "
                    "`<score>/<scale> (<band>)` display - the Value cell "
                    "holds only the score display and its band"
                )
            shown[label] = (
                float(numeric.group(1)) if numeric else None,
                numeric.group(2) if numeric else "10",
            )
            if numeric is not None and label != "Overall Score":
                lno = text[:pos].count("\n")
                window = " ".join(lines[lno : lno + 6]).lower()
                if "lowest" not in window:
                    failures.append(
                        f"line {lno + 1}: headline {label} value has no "
                        "lowest-dimension floor"
                    )
        for label, group in (
            ("Product Quality", "product"),
            ("Engineering Process", "process"),
        ):
            entry = rows.get(label)
            if entry is None:
                continue
            _, value, _ = entry
            cell = value.strip()
            numeric = HEADLINE_VALUE.match(cell)
            if numeric is None and cell != "Not published":
                continue
            expected = group_headline(group, displayed[group])
            if expected is None:
                if numeric is not None:
                    failures.append(
                        f"headline {label} {cell} does not recompute from "
                        "the displayed scores (Not published)"
                    )
            elif numeric is None or Fraction(numeric.group(1)) != expected:
                denom = shown[label][1]
                failures.append(
                    f"headline {label} {cell} does not recompute from the "
                    f"displayed scores ({float(expected):.1f}/{denom})"
                )
        entry = rows.get("Overall Score")
        if entry is not None:
            _, value, line = entry
            cell = value.strip().strip("*").strip()
            probe = line + "\n" + tail
            numeric = HEADLINE_VALUE.match(cell)
            product_num = shown.get("Product Quality", (None, ""))[0]
            process_num = shown.get("Engineering Process", (None, ""))[0]
            process_cell = rows.get("Engineering Process", (0, "", ""))[1]
            if product_num is None:
                raw = None
            elif process_num is None:
                raw = Fraction(str(product_num))
            else:
                raw = half_up1(
                    Fraction(7, 10) * Fraction(str(product_num))
                    + Fraction(3, 10) * Fraction(str(process_num))
                )
            ceiling = HEADLINE_CEILING.search(probe)
            capped = (
                min(raw, Fraction(ceiling.group(1)))
                if raw is not None and ceiling is not None
                else raw
            )
            if numeric is not None:
                if process_cell.strip() == "Not published" and not PRODUCT_ONLY.search(
                    probe
                ):
                    failures.append(
                        f"headline Overall Score {cell} does not name "
                        "Product-only while Engineering Process is "
                        "Not published"
                    )
                if (
                    raw is not None
                    and Fraction(numeric.group(1)) < raw
                    and not CEILING_WORD.search(probe)
                ):
                    failures.append(
                        f"headline Overall Score {cell} does not name "
                        "ceiling while it sits below the recomputed "
                        f"{float(raw):g}"
                    )
                if capped is None:
                    failures.append(
                        f"headline Overall Score {cell} does not recompute "
                        "from the displayed scores (Not published)"
                    )
                elif Fraction(numeric.group(1)) != capped:
                    failures.append(
                        f"headline Overall Score {cell} does not recompute "
                        "from the displayed scores "
                        f"({float(capped):.1f}/{numeric.group(2)})"
                    )
            elif cell == "Not published" and capped is not None:
                denom = shown.get("Product Quality", (None, "10"))[1]
                failures.append(
                    "headline Overall Score Not published does not recompute "
                    f"from the displayed scores ({float(capped):.1f}/{denom})"
                )
    return failures


def requirements_tables(
    text: str,
) -> list[tuple[list[str], list[list[str]]]]:
    """(header, rows) of each requirements conformance table - located by a
    `Requirements Conformance` heading or by a `Requirement | Obligation |
    Status` header signature."""
    found: list[tuple[list[str], list[list[str]]]] = []
    seen: set[tuple] = set()

    def add(table: list[str]) -> None:
        header, rows = table_cells(table)
        if not header or header[0].strip("*` ") != "Requirement":
            return
        key = (tuple(header), tuple(tuple(row) for row in rows))
        if key in seen:
            return
        seen.add(key)
        found.append((header, rows))

    for match in REQUIREMENT_HEADING.finditer(text):
        level = len(match.group(1))
        rest = text[match.end() :]
        following = re.search(rf"^#{{1,{level}}}\s", rest, re.MULTILINE)
        block = rest[: following.start()] if following else rest
        for table in tables_in(block):
            add(table)
    for table in tables_in(text):
        header, _ = table_cells(table)
        if len(header) >= 3 and [
            cell.strip("*` ") for cell in header[:3]
        ] == ["Requirement", "Obligation", "Status"]:
            add(table)
    return found


def check_requirements_table(text: str) -> list[str]:
    """One row per requirement - a Requirements Conformance table never
    merges several requirements into a single range row such as
    `A-01 through A-11` or `A-01..A-11`."""
    if "Document Information" not in text or report_style(text) != "audit":
        return []
    failures: list[str] = []
    for _, rows in requirements_tables(text):
        for row in rows:
            if not row:
                continue
            cell = cell_text(row[0]).strip("*` ")
            if REQUIREMENT_RANGE.search(cell):
                failures.append(
                    f"requirements table row {cell!r} merges several "
                    "requirements - one row per requirement"
                )
    return failures


def register_blocks(lines: list[str]) -> dict[str, list[tuple[str, str]]]:
    """Block id -> (family, block text) for `### FND-`, `### RSK-`, and
    `### REC-` register detail blocks."""
    starts = [
        (index, REGISTER_HEADING.match(line).group(1))
        for index, line in enumerate(lines)
        if REGISTER_HEADING.match(line)
    ]
    blocks: dict[str, list[tuple[str, str]]] = {"FND": [], "RSK": [], "REC": []}
    for position, (start, ident) in enumerate(starts):
        end = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
        cursor = start + 1
        while cursor < end and not re.match(r"^#{1,3}\s", lines[cursor]):
            cursor += 1
        family = ident.split("-", 1)[0]
        blocks[family].append((ident, NL.join(lines[start:cursor])))
    return blocks


def check_model_consistency(text: str, model: dict, style: str) -> list[str]:
    """Cross-check the rendered report against the canonical audit model:
    scorecard cells, overall scores, register blocks, evidence citations,
    and the criteria table."""
    failures: list[str] = []
    if "Document Information" not in text:
        return failures
    scope = model.get("scope", {})
    if not isinstance(scope, dict):
        scope = {}
    named = {
        p.get("name")
        for p in scope.get("projects", [])
        if isinstance(p, dict) and p.get("name")
    }
    multi = len(named) >= 2
    ranges = project_ranges(text, named) if multi else []
    scores = model.get("scores", {})
    if not isinstance(scores, dict):
        scores = {}
    dims = scores.get("dimensions", {})
    if not isinstance(dims, dict):
        dims = {}
    scale_max = scores.get("scale_max", 10)
    criteria = model.get("criteria", [])
    applicable_keys = {
        c.get("dimension")
        for c in criteria
        if c.get("channel", "score") == "score"
        and c.get("outcome") != "NOT_APPLICABLE"
    }
    lines = text.split("\n")

    if style == "audit":
        covered: dict[str | None, set[str]] = {}
        for tstart, table in covered_dimension_tables(text):
            project = section_project(ranges, tstart) if multi else None
            header = table[0]
            dim_idx = header.index("Dimension")
            score_idx = header.index("Score")
            proj_idx = header.index("Project") if "Project" in header else -1
            for row in table[2:]:
                if len(row) <= max(dim_idx, score_idx):
                    continue
                name = dimension_name(row[dim_idx])
                if name not in DIMENSION_IDS:
                    continue  # scorecard dimensions already reports it
                leaf = DIMENSION_IDS[name]
                row_project = project
                if proj_idx >= 0 and len(row) > proj_idx:
                    cell_project = project_cell_name(row[proj_idx], named)
                    if cell_project is None:
                        failures.append(
                            f"scorecard row for '{name}' carries Project "
                            f"'{row[proj_idx].strip()[:40]}' - expected one of "
                            f"{sorted(named)}"
                        )
                    else:
                        row_project = cell_project
                key = f"{row_project}.{leaf}" if row_project else leaf
                covered.setdefault(row_project, set()).add(key)
                kind, point, interval = parse_score_cell(row[score_idx])
                if kind == "other":
                    continue  # scorecard grammar already reports the cell
                record = dims.get(key)
                expected = expected_score(record, scale_max)
                where = f"{row_project} " if row_project else ""
                cell = row[score_idx].strip()
                score = record.get("score") if isinstance(record, dict) else None
                record_interval = (
                    record.get("interval") if isinstance(record, dict) else None
                )
                if kind == "unknown":
                    if score is not None:
                        mismatch = True
                    elif key not in applicable_keys:
                        mismatch = True
                        expected = "not applicable"
                    else:
                        mismatch = False
                else:
                    mismatch = score is None or float(score) != point
                if mismatch:
                    failures.append(
                        f"scorecard {where}{name}: report shows {cell!r}, "
                        f"model has {expected}"
                    )
                elif interval is not None:
                    failures.append(
                        f"scorecard {where}{name}: interval belongs in the "
                        f"scorecard disclosure line, not the cell"
                    )
                if isinstance(record_interval, list) and len(record_interval) == 2:
                    rendered_int = (
                        f"[{float(record_interval[0]):g}-"
                        f"{float(record_interval[1]):g}]"
                    )
                    if rendered_int not in text:
                        failures.append(
                            f"scorecard {where}{name}: model interval "
                            f"{rendered_int} is not disclosed in the report"
                        )
        for key in sorted(k for k in applicable_keys if isinstance(k, str)):
            project = None
            leaf = key
            if multi and "." in key:
                prefix, _, leaf = key.partition(".")
                if prefix in named:
                    project = prefix
            if key not in covered.get(project, set()):
                where = f"{project} " if project else ""
                display = DIMENSION_NAMES.get(leaf, leaf)
                failures.append(
                    f"scorecard {where}omits applicable dimension {display}"
                )

        overall = scores.get("overall", {})
        if not isinstance(overall, dict):
            overall = {}
        per_project = scores.get("per_project", {})
        if not isinstance(per_project, dict):
            per_project = {}
        cursor = 0
        for line in lines:
            match = OVERALL_VALUE.search(strip_spans(line))
            if match:
                value = float(match.group(1))
                shown = f"{match.group(1)}/{match.group(2)}"
                if multi:
                    project = section_project(ranges, cursor)
                    record = per_project.get(project) if project else None
                    score = (
                        record.get("score") if isinstance(record, dict) else None
                    )
                    if score is None and isinstance(record, dict):
                        single = record.get("single")
                        if isinstance(single, dict):
                            score = single.get("score")
                    where = f"{project} " if project else ""
                else:
                    score = overall.get("score")
                    if score is None:
                        single = scores.get("single")
                        if isinstance(single, dict):
                            score = single.get("score")
                    where = ""
                expected = (
                    f"{float(score):g}/{scale_max}" if score is not None else "none"
                )
                if score is None or abs(float(score) - value) >= 0.001:
                    failures.append(
                        f"overall score {where}{shown} differs from the "
                        f"model {expected}"
                    )
            cursor += len(line) + 1

        for pos, label, value, line in headline_rows(text):
            if label == "Overall score":
                label = "Overall Score"
            project = section_project(ranges, pos) if multi else None
            where = f"{project} " if project else ""
            records = per_project.get(project) if multi else scores
            record = (
                records.get(HEADLINE_RECORD[label])
                if isinstance(records, dict)
                else None
            )
            if record is None and label == "Overall Score" and isinstance(
                records, dict
            ):
                record = records.get("overall")
                if record is None and "score" in records:
                    record = records
            cell = value.strip().strip("*").strip()
            if cell.startswith("<"):
                continue
            numeric = HEADLINE_VALUE.match(cell)
            shown = numeric.group(0) if numeric else cell
            if not isinstance(record, dict):
                if numeric is not None:
                    failures.append(
                        f"headline {label} {where}{shown} differs from the "
                        "model none"
                    )
                continue
            score = record.get("score")
            if label == "Overall Score":
                expected_value = score
            else:
                expected_value = (
                    score
                    if record.get("published", score is not None)
                    else None
                )
            expected = (
                f"{float(expected_value):g}/{scale_max}"
                if expected_value is not None
                else "Not published"
            )
            mismatch = False
            if expected_value is None:
                mismatch = numeric is not None or cell != "Not published"
            elif numeric is None or abs(
                float(numeric.group(1)) - float(expected_value)
            ) >= 0.001:
                mismatch = True
            if label == "Overall Score":
                flags = []
                want_only = record.get("flag") == "product-only"
                if want_only:
                    flags.append("Product-only")
                ceiling = record.get("ceiling")
                want_ceiling = isinstance(ceiling, dict)
                if want_ceiling:
                    flags.append(f"ceiling {ceiling.get('limit')}")
                if flags:
                    expected += " (" + ", ".join(flags) + ")"
                lno = text[:pos].count("\n")
                probe = "\n".join(lines[lno : lno + 15])
                if bool(PRODUCT_ONLY.search(probe)) != want_only:
                    mismatch = True
                if bool(CEILING_WORD.search(probe)) != want_ceiling:
                    mismatch = True
            if mismatch:
                failures.append(
                    f"headline {label} {where}{shown} differs from the "
                    f"model {expected}"
                )

    findings = {f.get("id"): f for f in model.get("findings", [])}
    risks = {r.get("id"): r for r in model.get("risks", [])}
    recommendations = {r.get("id"): r for r in model.get("recommendations", [])}
    blocks = register_blocks(lines)
    for family, model_map, label in (
        ("FND", findings, "findings"),
        ("RSK", risks, "risks"),
    ):
        report_ids = [ident for ident, _ in blocks[family]]
        if len(report_ids) != len(model_map):
            failures.append(
                f"report has {len(report_ids)} {family} blocks, "
                f"model has {len(model_map)}"
            )
        for ident in report_ids:
            if ident not in model_map:
                failures.append(f"{ident} appears in the report but not in the model")
        for ident in model_map:
            if ident not in report_ids:
                failures.append(f"{ident} appears in the model but not in the report")
        for ident, block in blocks[family]:
            record = model_map.get(ident)
            if record is None:
                continue
            shown = field_value(block, "Severity")
            expected = record.get("severity")
            if (
                shown
                and not shown.startswith("<")
                and expected
                and field_token(shown).upper() != str(expected).upper()
            ):
                failures.append(
                    f"{ident}: report severity {field_token(shown)} differs "
                    f"from the model {expected}"
                )
    report_recs = [ident for ident, _ in blocks["REC"]]
    if not report_recs:
        for line in lines:
            if line.startswith("|"):
                report_recs.extend(re.findall(r"REC-\d{3}", line))
        report_recs = sorted(set(report_recs))
    if len(report_recs) != len(recommendations):
        failures.append(
            f"report has {len(report_recs)} REC blocks, "
            f"model has {len(recommendations)}"
        )
    for ident in report_recs:
        if ident not in recommendations:
            failures.append(f"{ident} appears in the report but not in the model")
    for ident in recommendations:
        if ident not in report_recs:
            failures.append(f"{ident} appears in the model but not in the report")

    evidence_ids = {e.get("id") for e in model.get("evidence", [])}
    fences = split_code(lines)
    cited: set[str] = set()
    ledger_ids: set[str] = set()
    for line, fenced in zip(lines, fences):
        if fenced:
            continue
        cited.update(EVD_TOKEN.findall(line))
        if line.startswith("|"):
            cells = raw_cells(line)
            if cells:
                plain = re.sub(
                    r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[0]
                ).strip("*` ")
                if EVD_TOKEN.fullmatch(plain):
                    ledger_ids.add(plain)
    for ident in sorted(cited - evidence_ids):
        failures.append(f"report cites {ident} not present in the model")
    if len(ledger_ids) != len(evidence_ids):
        failures.append(
            f"evidence ledger lists {len(ledger_ids)} records, "
            f"model has {len(evidence_ids)}"
        )

    if style == "audit":
        outcomes = {
            c.get("id"): c.get("outcome") for c in criteria
        }
        for header, rows in criteria_tables(lines):
            column = next(
                (
                    index
                    for index, cell in enumerate(header)
                    if cell.lower() in ("outcome", "result", "status")
                ),
                None,
            )
            if column is None:
                continue
            for row in rows:
                if len(row) <= column:
                    continue
                cid = row[0].strip().strip("`")
                expected = outcomes.get(cid)
                if expected is None:
                    continue
                shown = row[column].strip()
                normalized = shown.upper().replace(" ", "_").replace("-", "_")
                if normalized in ("N/A", "NOT_APPLICABLE"):
                    normalized = "NOT_APPLICABLE"
                if normalized != expected:
                    failures.append(
                        f"criteria table {cid}: report {shown} differs "
                        f"from the model {expected}"
                    )
        requirements = {
            r.get("id"): r
            for r in model.get("requirements", [])
            if isinstance(r, dict)
        }
        report_rows: list[tuple[str, str]] = []
        for header, rows in requirements_tables(text):
            column = next(
                (
                    index
                    for index, cell in enumerate(header)
                    if cell.lower() == "status"
                ),
                None,
            )
            for row in rows:
                if not row:
                    continue
                rid = cell_text(row[0]).strip("*` ")
                shown = (
                    row[column].strip()
                    if column is not None and len(row) > column
                    else ""
                )
                report_rows.append((rid, shown))
        if report_rows or requirements:
            report_ids = [rid for rid, _ in report_rows]
            if len(report_rows) != len(requirements):
                failures.append(
                    f"requirements table lists {len(report_rows)} rows, "
                    f"model has {len(requirements)}"
                )
            for rid in dict.fromkeys(report_ids):
                if rid not in requirements:
                    failures.append(
                        f"{rid} appears in the report but not in the model"
                    )
            for rid in requirements:
                if rid not in report_ids:
                    failures.append(
                        f"{rid} appears in the model but not in the report"
                    )
            for rid, shown in report_rows:
                record = requirements.get(rid)
                if record is None:
                    continue
                normalized = shown.upper().replace(" ", "_").replace("-", "_")
                if normalized in ("N/A", "NOT_APPLICABLE"):
                    normalized = "NOT_APPLICABLE"
                expected = record.get("status")
                if normalized != expected:
                    failures.append(
                        f"requirements table {rid}: report {shown} differs "
                        f"from the model {expected}"
                    )
    return failures


def criteria_tables(lines: list[str]) -> list[tuple[list[str], list[list[str]]]]:
    """(header, rows) of each table under a `**Criteria table**` or
    `##/### Criteria table` marker."""
    found: list[tuple[list[str], list[list[str]]]] = []
    for index, line in enumerate(lines):
        if not re.match(
            r"(?:\*\*Criteria table\*\*|#{2,3}\s+Criteria table\s*$)",
            line,
            re.IGNORECASE,
        ):
            continue
        j = index + 1
        while j < len(lines) and not lines[j].lstrip().startswith("|"):
            if re.match(r"\*\*[^*]+\*\*", lines[j]) or lines[j].startswith("#"):
                break
            j += 1
        if j >= len(lines) or not lines[j].lstrip().startswith("|"):
            continue
        header = [cell.strip() for cell in lines[j].strip("|").split("|")]
        if not header or header[0].lower() != "criteria":
            continue
        j += 1
        if j < len(lines) and set(lines[j].strip()) <= set("|-: "):
            j += 1
        rows: list[list[str]] = []
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            rows.append([cell.strip() for cell in lines[j].strip("|").split("|")])
            j += 1
        found.append((header, rows))
    return found


def check_state_consistency(state: dict, state_path: Path, repo_root: str | None) -> list[str]:
    """Validate a `work/audit-state.json` run-state artifact: schema shape,
    canonical phase vocabulary, required gates, and declared artifacts."""
    failures: list[str] = []
    if not isinstance(state, dict):
        return ["state file is not a JSON object"]
    if state.get("state_version") != 1:
        failures.append(f"state_version is {state.get('state_version')!r}, expected 1")
    run = state.get("run", {})
    if not isinstance(run, dict):
        run = {}
    phase = run.get("phase")
    if phase != "validation":
        failures.append(
            f"run.phase is {phase!r}, expected validation - a report under "
            "final validation is in the validation phase"
        )
    completed = run.get("completed_phases")
    if completed != list(PHASES[:6]) and completed != list(PHASES):
        failures.append(
            f"completed_phases {completed!r} must list intake through "
            "synthesis in workflow order"
        )
    for value in (completed or []) + (run.get("failed_phases") or []):
        if value not in PHASES:
            failures.append(f"phase name {value!r} is not a workflow phase")
    if not isinstance(run.get("started"), str) or not run["started"].strip():
        failures.append("run.started is not recorded")
    gates = state.get("gates", {})
    if not isinstance(gates, dict):
        failures.append("gates is not recorded")
        gates = {}
    for surface in REQUIRED_GATES:
        entry = gates.get(surface)
        if not isinstance(entry, dict):
            failures.append(f"gate {surface} is not recorded")
            continue
        if (
            not isinstance(entry.get("resolution"), str)
            or not entry["resolution"].strip()
            or entry.get("tier") not in GATE_TIERS
        ):
            failures.append(f"gate {surface}: resolution or tier is invalid")
    artifacts = state.get("artifacts", [])
    if not isinstance(artifacts, list):
        failures.append("artifacts is not a list")
        artifacts = []
    if repo_root is not None:
        base = Path(repo_root)
    elif state_path.parent.name == "work":
        base = state_path.parent.parent
    else:
        base = state_path.parent
    for entry in artifacts:
        if not isinstance(entry, dict):
            failures.append(f"artifact entry {entry!r} is not an object")
            continue
        path = entry.get("path")
        kind = entry.get("kind")
        if kind not in ARTIFACT_KINDS:
            failures.append(f"artifact {path!r}: kind {kind!r} is not an artifact kind")
        declared = entry.get("declared_phase")
        if declared not in PHASES:
            failures.append(f"phase name {declared!r} is not a workflow phase")
        if isinstance(path, str) and kind not in ("part", "findings"):
            target = Path(path)
            if not target.is_absolute():
                target = base / target
            if not target.is_file():
                failures.append(
                    f"declared artifact {path!r} ({kind}) is missing"
                )
    timestamps = state.get("timestamps", {})
    if not isinstance(timestamps, dict):
        timestamps = {}
    for key in ("created", "updated"):
        value = timestamps.get(key)
        if not isinstance(value, str) or not value.strip():
            failures.append(f"timestamps.{key} is not recorded")
    return failures


def report_contract() -> dict:
    """The mechanically enforced contract, generated from the live constants."""
    return {
        "schema": "lens-report-contract/1",
        "field_syntax": "- **Field:** value - asterisk bullet, bold name, colon outside the bold",
        "evidence_modes": ["source-only", "executed-readonly", "executed-commands"],
        "id_patterns": {
            "finding": "FND-<pillar>-NNN",
            "finding_pillars": list(FINDING_PILLARS),
            "project_qualified": "FND-<pillar>-NNN (<project>) - bare ID, heading suffix",
            "numbering": "report-global - every register identifier defines "
            "exactly once and numbers contiguously from 001 in document "
            "order, FND contiguous per pillar",
            "risk": "RSK-NNN",
            "recommendation": "REC-NNN",
            "debt": "TDR-NNN",
            "evidence": "EVD-NNN",
            "validation": "PAR-NN",
            "reference_links": "every register identifier cited outside its "
            "defining location links to its definition - ### heading anchors "
            "for FND/RSK/REC/TDR blocks, the register's section anchor for "
            "EVD/PAR rows",
        },
        "styles": {
            "audit": {
                "default_variant": "decision",
                "decision": {
                    "sections": AUDIT_ORDER,
                    "required_sections": sorted(AUDIT_SECTIONS),
                    "brief_sections": sorted(AUDIT_BRIEF_SECTIONS),
                    "conditional_sections": sorted(CONDITIONAL_SECTIONS),
                    "findings_section": "Technical Findings",
                    "dashboard": "Scorecard Summary leads (pivoted "
                    "Dimension x project matrix for multi-project reports), "
                    "then Interpretation limits, Risk Map, Team & Continuity",
                    "executive_summary": "### Immediate Actions previews up to "
                    "five recommendations and links the complete roadmap",
                    "contents": "required after Document Information - links "
                    "grouped by reader task",
                    "roadmap_subsections": {
                        "Recommendation Classification":
                            "required at Standard/Detailed - ### inside Remediation Roadmap",
                        "Follow-up Plan":
                            "### subsection closing Remediation Roadmap when a P1/P2 "
                            "recommendation exists - no standalone section",
                    },
                    "recommendation_classification":
                        "required at Standard/Detailed inside Remediation Roadmap",
                    "finding_disposition": "every open ### FND- block is cited in the "
                    "roadmap/classification region or carries an explicit disposition",
                    "defect_scenarios": "required on High/Critical findings",
                },
                "legacy": {
                    "sections": LEGACY_SECTIONS,
                    "brief_sections": sorted(LEGACY_BRIEF_SECTIONS),
                    "conditional_sections": sorted(CONDITIONAL_SECTIONS),
                    "findings_section": "Technical Findings",
                    "roadmap_subsections": {
                        "Recommendation Classification":
                            "required at Standard/Detailed - ### inside Remediation Roadmap",
                        "Follow-up Plan":
                            "### subsection closing Remediation Roadmap when a P1/P2 "
                            "recommendation exists - no standalone section",
                    },
                    "recommendation_classification":
                        "required at Standard/Detailed inside Remediation Roadmap",
                    "finding_disposition": "every open ### FND- block is cited in the "
                    "roadmap/classification region or carries an explicit disposition",
                    "defect_scenarios": "required on High/Critical findings",
                },
            },
            "hunt": {
                "default_variant": "defect",
                "defect": {
                    "sections": DEFECT_SECTIONS,
                    "conditional_sections": sorted(DEFECT_CONDITIONAL_SECTIONS),
                    "removed_sections": DEFECT_MOVED_SECTIONS,
                    "findings_section": "Findings",
                    "domains": list(HUNT_DOMAINS),
                    "classes": list(DEFECT_CLASSES),
                    "severities": list(DEFECT_SEVERITIES),
                    "statuses": list(DEFECT_STATUS),
                    "unresolved_statuses": list(DEFECT_UNRESOLVED),
                    "dispositions": list(DEFECT_DISPOSITIONS),
                    "decision_dispositions": list(DEFECT_DECISION_DISPOSITIONS),
                    "priorities": list(DEFECT_PRIORITIES),
                    "confidence": list(DEFECT_CONFIDENCE),
                    "changes": list(DEFECT_CHANGES),
                    "readiness": list(DEFECT_READINESS),
                    "finding_required": list(DEFECT_REQUIRED_FIELDS),
                    "decision_fields": list(DEFECT_DECISION_FIELDS),
                    "doc_info_required": sorted(DEFECT_DOC_INFO_REQUIRED),
                    "recommendation_classification": "forbidden - actions live in the Remediation Plan",
                    "register_blocks": "RSK-/REC-/TDR- blocks forbidden - one canonical finding record",
                },
                "legacy": {
                    "sections": HUNT_SECTIONS,
                    "conditional_sections": [
                        "Glossary Index",
                        "Contradiction Register",
                        "Further Verification",
                        "Executed Evidence",
                    ],
                    "findings_section": "Domain Findings",
                    "domains": list(HUNT_DOMAINS),
                    "ratings": list(HUNT_RATINGS),
                    "verdicts": list(HUNT_VERDICTS),
                    "gate_results": list(HUNT_GATE_RESULTS),
                    "hop_status": list(HUNT_HOP_STATUS),
                    "match_values": list(HUNT_MATCH_VALUES),
                    "strengths_cap": 5,
                    "defect_scenarios": "required on High/Critical findings",
                    "recommendation_classification": "forbidden - disposition lives in Remediation Phases",
                },
            },
            "brief": {
                "sections": BRIEF_SECTIONS,
                "conditional_sections": sorted(BRIEF_CONDITIONAL_SECTIONS),
                "moved_sections": BRIEF_MOVED_SECTIONS,
                "findings_section": "Findings",
                "statuses": list(BRIEF_STATUS),
                "decision_fields": list(BRIEF_DECISION_FIELDS),
                "verified": list(BRIEF_VERIFIED),
                "priorities": list(BRIEF_PRIORITIES),
                "gate_results": list(BRIEF_GATE_RESULTS),
                "verdicts": list(BRIEF_VERDICTS),
                "finding_required": list(BRIEF_REQUIRED_FIELDS),
                "doc_info_required": sorted(BRIEF_DOC_INFO_REQUIRED),
                "budget": {
                    "lines": BRIEF_BUDGET_LINES,
                    "bytes": BRIEF_BUDGET_BYTES,
                },
                "changes": list(DEFECT_CHANGES),
                "recommendation_classification":
                    "forbidden - dispositions live in the Plan",
                "register_blocks": "RSK-/REC-/TDR-/EVD-/PAR- registers forbidden - "
                    "one canonical finding record, the summary table carries "
                    "every finding",
                "glossary": "optional, always the last section, report-relevant "
                    "terms only",
                "working_artifacts": "optional only - evidence extractions or a "
                    "findings JSON may live in a temporary working directory, "
                    "never beside the report",
            },
            "review": {
                "default_variant": "legacy",
                "legacy": {
                "sections": REVIEW_SECTIONS,
                "conditional_sections": [
                    "Glossary Index",
                    "Contradiction Register",
                    "Further Verification",
                    "Artifact Manifest",
                    "Retest Register",
                    "Metrics Snapshot",
                    "Technical Debt Register",
                    "Follow-up Plan",
                    "Appendix <letter>: <title>",
                ],
                "findings_section": "Domain Findings",
                "domains": list(HUNT_DOMAINS),
                "ratings": list(HUNT_RATINGS),
                "verdicts": list(HUNT_VERDICTS),
                "gate_results": list(HUNT_GATE_RESULTS),
                "strengths_cap": 5,
                "execution_register": {
                    "required_columns": ["Check", "Command", "Result"],
                    "recommended_columns": [
                        "Cwd",
                        "Tool & Version",
                        "Input revision",
                        "Exit status",
                        "Interpretation",
                        "Artifact",
                    ],
                    "results": list(REVIEW_RESULTS),
                    "non_pass_requires_interpretation": True,
                },
                "evidence_levels": list(REVIEW_EVIDENCE_LEVELS),
                "retest_register": "required when the Execution Register carries "
                "FAIL/ERROR/BLOCKED rows - one row per failed check",
                "artifact_manifest": "required under executed-readonly/executed-commands",
                "dispositions": list(REVIEW_DISPOSITIONS),
                "recommendation_classification": "forbidden - disposition lives in the Improvement Plan",
                "structure_variant": {
                    "detection": "Review Scope row in Document Information reads Structure",
                    "sections": STRUCTURE_VARIANT_SECTIONS,
                },
                },
            },
        },
        "fields": {
            "finding_required": [field.rstrip(":") for field in FINDING_REQUIRED],
            "risk_required": [field.rstrip(":") for field in RISK_REQUIRED],
            "legacy_forbidden": LEGACY_FIELDS,
            "renamed_labels": RENAMED_LABELS,
            "aip_finding_required": ["Provenance"],
            "provenance_basis_exclusive_to": "FND-AIP-",
        },
        "tokens": {
            "finding_status": list(FINDING_STATUS),
            "change": list(CHANGE_VALUES),
            "risk_status": list(RISK_STATUS),
            "verification": list(VERIFICATION_QUALIFIERS),
            "absence": list(ABSENCE_VALUES),
            "breaking_change": ["None", "Internal", "Public API"],
            "applicability": ["applicable", "conditional", "inapplicable", "unverified"],
            "recommendation_class": ["Recommended", "Optional", "Not recommended"],
            "coverage_status": ["Covered", "Partially", "Not done"],
            "conformance_status": sorted(CONFORMANCE_STATUS_TOKENS),
            "structure_verdict": sorted(CONFORMANCE_VERDICT_TOKENS),
            "validation_record_result": list(PAR_RESULTS),
            "check_result": list(REVIEW_RESULTS),
            "evidence_level": list(REVIEW_EVIDENCE_LEVELS),
            "provenance_basis": list(PROVENANCE_BASIS_VALUES),
            "evidence_mode": ["source-only", "executed-readonly", "executed-commands"],
        },
        "scorecard_dimensions": SCORECARD_DIMENSIONS,
        "dimension_ids": [DIMENSION_IDS[name] for name in SCORECARD_DIMENSIONS],
        "health_dashboard_markers": [
            "Risk Map",
            "Scorecard Summary",
            "Team & Continuity",
        ],
        "doc_info": {
            "required": sorted(DOC_INFO_REQUIRED),
            "allowed": sorted(DOC_INFO_FIELDS),
        },
        "run_state": {
            "state_version": 1,
            "phases": list(PHASES),
            "gate_tiers": list(GATE_TIERS),
            "required_gates": list(REQUIRED_GATES),
            "artifact_kinds": list(ARTIFACT_KINDS),
        },
        "par_rows": PAR_COUNT,
        "tables": {
            "sbom_columns": list(SBOM_COLUMNS),
            "findings_summary_columns": [
                "Finding",
                "Result",
                "Status",
                "Change",
                "Verification",
            ],
            "evidence_ledger": "no Execution column, no legacy Evidence ID header, "
            "type tags Observation/Concern, Project column only in multi-project",
            "coverage": "Status cells render Covered, Partially, or Not done",
        },
        "rules": [
            "headings no deeper than ###, preceded and followed by one blank line",
            "no line ends a sentence with '.' and continues it lowercase on the "
            "next line, no doubled end marks, no '..' identifier ranges",
            "the audit Executive Summary carries the Field/Value key-value table "
            "with System type, Scope, Source basis, Maturity level, and Overall "
            "score rows; Maturity level is Prototype/Early development/"
            "Pre-production/Production-ready/Undetermined",
            "no semicolons in prose, no em/en dashes or Unicode arrows outside code",
            "scorecard means are recomputed from numeric Score cells; 'Overall score' "
            "rows belong to the Executive Summary table and must match the mean",
            "every stated overall score needs the word 'lowest' within six lines",
            "no ambiguous project labels ('both', 'either', 'the projects') in "
            "shared tables when a Project Inventory exists",
            "failing journey hops must cite a defined FND- identifier",
            "every open finding maps to a remediation entry or an "
            "'Accepted - no action'/'Deferred' disposition - Remediation Plan "
            "under hunt, Improvement Plan under review, roadmap/classification "
            "under audit",
            "defect findings carry Status (technical lifecycle) and "
            "Disposition (management decision) as separate fields, and a "
            "Deferred/Accepted Risk/Won't Fix disposition requires the "
            "Reason/Owner/Decided/Review/Conditions decision fields",
            "the Health Assessment severity/class and disposition tables "
            "reconcile against the defect register's finding blocks",
            "finding identifiers stay stable across report revisions - a "
            "Resolved or Retired previous finding drops its block and lives "
            "in Previous Findings only",
            "risk table Severity/Likelihood cells must match the RSK- block fields",
            "register identifiers are report-global - defined exactly once "
            "and contiguous from 001 per family, FND contiguous per pillar",
            "fenced frame drawings keep identical border columns on every "
            "row of the frame",
            "a coverage row claiming SBOM/component-inventory Covered requires a "
            "Software Bill of Materials section - a module inventory is not an SBOM",
            "High/Critical findings carry a Scenario field under the "
            "audit and hunt (legacy) styles",
            "Error/Blocked are runner states, never product failures - "
            "Not run is never a pass",
            "a model reproduction never upgrades app-level reachability",
            "Executed Evidence and Execution Register Result cells take the "
            "check-status vocabulary",
            "table column widths count the full [text](target) and "
            "![alt](src) markup in source text - brackets, text, and target "
            "together",
        ],
    }


LANGUAGE_ROW = re.compile(
    r"^\|\s*(Language|Język|Sprache|Langue|Lingua|Idioma)\s*\|\s*([^|]+)\|",
    re.MULTILINE | re.IGNORECASE,
)
ENGLISH_VALUES = {"english", "angielski"}

TRANSLATED_REPORT_GUIDANCE = (
    "lint-polish.py <report> --rules <translations/polish-language.md>",
    "lint-prose.py <report>",
    "link-glossary.py <report> --lang pl --check",
    "map-translation.py <report> --rules <translations/polish-language.md>"
    " --en <english-sibling.md>",
    "format-table.py <mapped-copy> and validate-report.py <mapped-copy>",
    "check-translation.py <report>",
)


def non_english_language(text: str) -> str | None:
    """Return a `label: value` string when the Document Information
    language row declares a non-English report, else None. The row shares
    the Document Information table with the Report Style row - anchoring
    the scan on that table keeps it correct under every section layout
    without risking a stray `Language` cell in an unrelated table."""
    lines = text.split("\n")
    region = text
    style_at = next(
        (
            index
            for index, line in enumerate(lines)
            if re.match(r"^\|\s*(?:Report Style|Styl raportu)\s*\|", line)
        ),
        None,
    )
    if style_at is not None:
        top = style_at
        while top > 0 and lines[top - 1].startswith("|"):
            top -= 1
        bottom = style_at
        while bottom + 1 < len(lines) and lines[bottom + 1].startswith("|"):
            bottom += 1
        region = "\n".join(lines[top : bottom + 1])
    else:
        sections = [i for i, line in enumerate(lines) if line.startswith("## ")]
        if len(sections) > 1:
            region = "\n".join(lines[: sections[1]])
    match = LANGUAGE_ROW.search(region)
    if not match:
        return None
    label, value = match.group(1).strip(), match.group(2).strip()
    if label.lower() == "language" and value.lower() in ENGLISH_VALUES:
        return None
    return f"{label}: {value}"


def reconfigure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="backslashreplace")
        except Exception:
            pass


def main(
    path: str,
    repo_root: str | None = None,
    model_path: str | None = None,
    state_path: str | None = None,
) -> int:
    reconfigure_stdio()
    model = None
    if model_path is not None:
        try:
            model = json.loads(Path(model_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(
                f"validate-report: cannot parse model {model_path}: {exc}",
                file=sys.stderr,
            )
            return 2
        if not isinstance(model, dict):
            print(
                "validate-report: model top-level value is not an object",
                file=sys.stderr,
            )
            return 2
    state = None
    if state_path is not None:
        try:
            state = json.loads(Path(state_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(
                f"validate-report: cannot parse state {state_path}: {exc}",
                file=sys.stderr,
            )
            return 2
        if not isinstance(state, dict):
            print(
                "validate-report: state top-level value is not an object",
                file=sys.stderr,
            )
            return 2
    text = Path(path).read_text(encoding="utf-8")
    lines = text.replace("\r\n", "\n").split("\n")
    fences = split_code(lines)
    language = non_english_language(text)
    if language is not None:
        print(f"report language: {language}")
        print(
            "validate-report.py checks the English report contract only; "
            "running it on a translated report produces false failures."
        )
        print("Use the translated-report gates instead:")
        for step in TRANSLATED_REPORT_GUIDANCE:
            print(f"  {step}")
        return 2
    kind = report_kind(path, text)
    export = (
        brief_findings_statuses(Path(path), model_path, state_path)
        if is_brief(text)
        else None
    )
    external = (
        set(export or {})
        | set(brief_summary_statuses(text))
        | brief_oneliner_ids(lines)
        if is_brief(text)
        else set()
    )
    checks = [
        ("headings", check_headings(lines, fences)),
        ("semicolons", check_semicolons(lines, fences)),
                    ("paren balance", check_paren_balance(lines, fences)),
                    ("paren enumeration", check_paren_enumeration(lines, fences)),
                    ("star field lines", check_star_field_lines(lines, fences)),
                    ("loose field lists", check_loose_field_lists(lines, fences)),
                    ("spaced punctuation", check_spaced_punctuation(lines, fences)),
                    ("split link atoms", check_split_link_atoms(lines, fences)),
        ("non-ASCII dashes and arrows", check_dashes(lines, fences)),

        (
            "sentence line breaks",
            check_sentence_breaks(lines, fences, sentence_breaks_on(text)),
        ),
        ("sentence breaks row", check_sentence_breaks_row(text)),
        ("tables", check_tables(lines, fences)),
        ("surface conventions", check_style_conventions(lines, fences)),
        ("frame geometry", check_frame_geometry(lines, fences)),
        ("bold markers", check_bold_markers(lines, fences)),
        ("location pattern", check_location(path)),
        ("trailing whitespace and ending", check_trailing(lines)),
    ]
    variant = ""
    if kind == "legacy":
        checks.append(
            (
                "legacy contract",
                [
                    "file follows the removed amendment-review contract - "
                    "that report type was deleted; regenerate it as a "
                    "review-style report per process/report-format/review-legacy.md"
                ],
            )
        )
    elif kind == "audit":
        style = report_style(text)
        variant = "structure" if style == "review" and review_scope(text) == "structure" else ""
        if variant:
            checks.extend(
                [
                    ("structure-variant sections", check_structure_variant_sections(text)),
                    ("FND cross-references", check_ids(text)),
                    ("register reference links", check_reference_links(lines, fences, text, external)),
                    ("register numbering", check_register_numbering(lines, fences, text)),
                    ("finding-block fields", check_finding_blocks(lines)),
                    ("criteria references", check_criteria_references(lines, style)),
                    ("legacy field names", check_legacy_fields(lines, fences, text)),
                    ("Observation/Concern tags", check_type_tags(lines, fences)),
                    ("snapshot identity", check_snapshot_identity(text)),
                    ("evidence sections", check_evidence_sections(text)),
                    ("claim language", check_claim_language(text, lines, fences)),
                    ("evidence paths", check_evidence_paths(text, repo_root)),
                    ("final-state gate", check_final_state(text)),
                ]
            )
        else:
            checks.extend(
                [
                    ("required sections", check_required_sections(text)),
                    ("section structure", check_section_structure(lines, fences)),
                    ("executive summary table", check_executive_summary(text)),
                    ("coverage rows", check_coverage_rows(text)),
                    ("FND/RSK/REC cross-references", check_ids(text)),
                    ("register reference links", check_reference_links(lines, fences, text, external)),
                    ("register numbering", check_register_numbering(lines, fences, text)),
                    ("finding-block fields", check_finding_blocks(lines)),
                    ("criteria references", check_criteria_references(lines, style)),
                    ("description paragraphs", check_description_paragraphs(lines)),
                    ("risk-block fields", check_risk_blocks(lines)),
                    ("recommendation blocks", check_rec_blocks(lines)),
                    ("debt blocks", check_tdr_blocks(lines)),
                    ("legacy field names", check_legacy_fields(lines, fences, text)),
                    ("findings summary columns", check_finding_summary(text)),
                    ("findings count", check_finding_counts(text)),
                    ("scorecard intervals", check_scorecard_interval(text)),
                    ("ledger columns", check_ledger_columns(text)),
                    ("scorecard N/A rows", check_scorecard_na(text)),
                    ("scorecard dimensions", check_scorecard_dimensions(text)),
                    ("health dashboard", check_health_dashboard(text)),
                    ("document information fields", check_doc_info_fields(text)),
                    ("security classifications", check_security_classification(lines)),
                    ("project qualification", check_project_qualification(text)),
                    ("PAR-1..PAR-33", check_par_rows(text)),
                    ("recommendation classification", check_rec_classification(text)),
                    ("Observation/Concern tags", check_type_tags(lines, fences)),
                    ("snapshot identity", check_snapshot_identity(text)),
                    ("evidence sections", check_evidence_sections(text)),
                    ("summary verification labels", check_summary_verified(text)),
                    ("fresh-audit claims", check_fresh_audit_claims(lines, fences)),
                    ("claim language", check_claim_language(text, lines, fences)),
                    ("sbom table", check_sbom_table(text)),
                    ("roadmap breaking column", check_roadmap_breaking(text)),
                    ("follow-up plan", check_followup_plan(text)),
                    ("valueless rows", check_valueless_rows(lines)),
                    ("register prose", check_register_prose(text, lines)),
                    ("evidence paths", check_evidence_paths(text, repo_root)),
                    ("glossary", check_glossary(text)),
                    ("final-state gate", check_final_state(text)),
                    ("risk detail consistency", check_risk_consistency(lines, fences)),
                    ("executed log vocabulary", check_executed_log(text)),
                    ("references links", check_references_section(text)),
                ]
            )
            if style == "hunt":
                if hunt_variant(text) == "legacy":
                    checks.extend(
                        [
                            ("hunt domain ratings", check_hunt_ratings(text)),
                            ("hunt verdict elements", check_hunt_verdict(text)),
                            ("hunt journey traces", check_hunt_journeys(text)),
                            ("hunt finding disposition", check_finding_disposition(text, lines)),
                            ("hunt classification ban", check_hunt_classification(text)),
                        ]
                    )
                else:
                    checks.extend(
                        [
                            ("defect sections", check_defect_sections(lines, fences)),
                            ("defect health assessment", check_defect_health(text, lines)),
                            ("defect remediation plan", check_defect_plan(text, lines)),
                            ("defect previous findings", check_defect_previous(text)),
                            ("hunt journey traces", check_hunt_journeys(text)),
                            ("hunt classification ban", check_hunt_classification(text, "the Remediation Plan")),
                        ]
                    )
            elif style == "review":
                checks.extend(
                    [
                        ("review verdict elements", check_hunt_verdict(text)),
                        ("review domain ratings", check_hunt_ratings(text)),
                        ("review execution register", check_review_execution_register(text)),
                        ("review evidence levels", check_review_evidence_levels(lines)),
                        ("review retest register", check_review_retest(text)),
                        ("review finding disposition", check_finding_disposition(text, lines)),
                        ("review dispositions", check_review_dispositions(text)),
                        ("review classification ban", check_review_classification(text)),
                    ]
                )
            elif style == "brief":
                checks.extend(
                    [
                        ("brief sections", check_brief_sections(lines, fences)),
                        (
                            "brief findings export",
                            check_brief_findings_export(
                                Path(path), text, model_path, state_path
                            ),
                        ),
                        ("brief current state", check_brief_state(text, export)),
                        ("brief plan", check_brief_plan(text, lines, export)),
                        ("brief known and deferred", check_brief_known(text)),
                        ("brief delta", check_brief_delta(text)),
                        ("brief budget", check_brief_budget(lines, text)),
                        ("brief classification ban", check_brief_classification(text)),
                    ]
                )
            elif style == "audit":
                checks.extend(
                    [
                        ("headline disclosure", check_headline_disclosure(text)),
                        ("readiness vs unresolved criteria", check_readiness_vs_criteria(text)),
                        ("requirements table", check_requirements_table(text)),
                        ("structure and naming conformance", check_structure_and_naming(text)),
                        ("audit finding disposition", check_finding_disposition(text, lines)),
                        ("roadmap structure", check_roadmap_structure(text)),
                    ]
                )
            if style != "audit":
                checks.extend(
                    [
                        ("scorecard mean", check_scorecard_mean(text)),
                        ("score disclosure", check_score_disclosure(lines)),
                    ]
                )
            if style == "audit" or hunt_variant(text) == "legacy":
                checks.append(("defect scenarios", check_hunt_scenarios(lines)))
            checks.append(("AIP provenance basis", check_aip_provenance(lines)))
        if model is not None and (
            "Document Information" in text or "Report Overview" in text
        ):
            checks.append(
                ("model consistency", check_model_consistency(text, model, style))
            )
        if state is not None and (
            "Document Information" in text or "Report Overview" in text
        ):
            checks.append(
                (
                    "state consistency",
                    check_state_consistency(state, Path(state_path), repo_root),
                )
            )
    if kind == "audit":
        label = report_style(text)
        if variant:
            label = f"{label} ({variant})"
        elif label == "hunt":
            label = f"hunt ({hunt_variant(text) or 'defect'})"
        elif label == "audit":
            label = f"audit ({audit_variant(text) or 'decision'})"
    else:
        label = kind
    print(f"report style: {label}")
    failures = 0
    for name, problems in checks:
        status = "FAIL" if problems else "PASS"
        total = f" ({len(problems)} issue(s))" if problems else ""
        print(f"[{status}] {name}{total}")
        for problem in problems[:10]:
            print(f"       {problem}")
        if len(problems) > 10:
            print(f"       ... and {len(problems) - 10} more")
        failures += len(problems)
    print(f"{failures} issue(s) found")
    return 1 if failures else 0


if __name__ == "__main__":
    argv = sys.argv[1:]
    if argv == ["--dump-contract"]:
        print(json.dumps(report_contract(), indent=2))
        raise SystemExit(0)
    USAGE = (
        "Usage: python validate-report.py <report.md> [--repo-root <dir>] "
        "[--model <audit-model.json>] [--state <audit-state.json>] | "
        "--dump-contract"
    )
    if not argv or argv[0].startswith("-"):
        print(USAGE)
        raise SystemExit(1)
    report_path = argv[0]
    options = {"--repo-root": None, "--model": None, "--state": None}
    index = 1
    while index < len(argv):
        flag = argv[index]
        if flag not in options or index + 1 >= len(argv) or options[flag] is not None:
            print(USAGE)
            raise SystemExit(1)
        options[flag] = argv[index + 1]
        index += 2
    raise SystemExit(
        main(report_path, options["--repo-root"], options["--model"], options["--state"])
    )
