# Output Style

## Purpose

> **Scope:** Output style, terminology, status and severity vocabularies, consistency rules

> **Key items:** precise structured prose, tables over paragraphs, fixed vocabularies, repeatable output

This file defines how the audit report should read.

It complements `principles/evaluation-rules.md`, which defines what may be said.

Non-English and paired report rendering lives in `principles/multilingual-output.md`, loaded only when the report language is not English or the run ships a pair.

The goal is consistency.

Two audits of similar systems should produce reports of similar shape, vocabulary, and rigor.

## Contents

| Section                        | Line | What it covers                   |
|--------------------------------|------|----------------------------------|
| Tone And Register              | 34   | Neutral, precise report voice    |
| Structure Preferences          | 48   | Tables over paragraphs, ordering |
| Fixed Vocabularies             | 82   | Status and severity word lists   |
| Consistency Rules              | 178  | Same input, same output shape    |
| Plain-Text Friendly Formatting | 192  | Terminal and diff readability    |
| Information Security In Output | 296  | Redaction and disclosure limits  |
| Report Termination             | 308  | End-of-report rules              |
| Determinism                    | 324  | Repeatability guarantees         |

Use the map to read the sections required by the resolved report style, active categories, delivery shape, and current audit phase under `process/audit-workflow.md`.

## Tone And Register

Be precise, structured, and neutral.

Use technical terminology accurately and consistently.

Avoid ambiguity.

Prefer a marked gap over a vague hedge.

Avoid emotional, judgmental, or marketing language.

Write about the system, not the author.

## Structure Preferences

Use a hybrid table-paragraph format throughout the report.

Tables provide scannable summaries.

Paragraphs below tables provide detailed evidence, reasoning, and context.

This keeps the report readable in plain-text consoles while preserving depth.

In tables, use shortened, general values.

One to three words per cell.

Do not crowd table cells with long explanations.

Apply the table formatting rules defined in `process/report-format.md` (Table Formatting Rules section) to every table in the report: compact column widths, trailing-space padding on every cell, and hyphens contiguous with pipes in the separator row.

In paragraphs, use short sentences separated by blank lines.

Each sentence should stand on its own line, with an empty line between consecutive sentences.

Anchor every claim to a concrete fact: a file path, a config key, a command, or a direct quote.

Date and numeric ranges use words, never `..` - `between **2026-08-20**and**2026-10-24**` for a standalone range, `**2026-08-20**to**2026-10-24**` when the range modifies a noun, and the range dates render bold.

Register identifiers are cited individually, never as a range - write `REC-001, REC-002, REC-003`, never `REC-001..003`.

Use headers for section titles rather than bold runs of text.

Keep each finding self-contained so it can be read out of order.

Lead with the status, then the evidence, then the risk, then neutral notes.

## Fixed Vocabularies

Use only the defined vocabularies so that output stays machine-comparable across audits.

Status values:

- `PASS`
- `PARTIAL`
- `FAIL`
- `UNKNOWN`
- `N/A`

Use `N/A` only under the contextual-applicability rule in `principles/evaluation-rules.md`, always with a one-line justification.

Missing-information tokens:

- `UNKNOWN`
- `NOT SPECIFIED`
- `INSUFFICIENT INFORMATION`

Severity values:

- `LOW`
- `MEDIUM`
- `HIGH`
- `CRITICAL`

Use `UNKNOWN` for a missing severity rating, not as a new severity band.

Evidence basis labels are Inspected, Reported, and Inferred.

The audit never executes checks, externally produced results are `REPORTED`.

Confidence uses `HIGH`, `MEDIUM`, and `LOW`, separately from severity.

The evidence ledger has no execution column: the audit never executes checks, so a documented but unrun check writes `NOT RUN` in its `Result` cell and a source observation carries the observed result, separately from category status or scanner findings.

Validation Protocol results are `APPLIED`, `PASS`, or `N/A`, separately from category status.

An `N/A` always carries a justification.

A cell drawn from a fixed vocabulary renders the natural form the report language defines - the uppercase forms in the vocabulary lists above are the canonical token names, never the rendered text.

English cells render these forms:

| Canonical token                                                         | Rendered English                                                                |
|-------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| `PASS`                                                                  | `Pass` in Status and Result cells, `Passed` in Verdict cells                    |
| `PARTIAL`                                                               | `Partial` in Status and Result cells, `Partially` in Verdict and coverage cells |
| `FAIL`                                                                  | `Fail` in Status and Result cells, `Failed` in Verdict cells                    |
| `UNKNOWN`                                                               | `Unknown`                                                                       |
| `N/A`                                                                   | `N/A`                                                                           |
| `LOW` `MEDIUM` `HIGH` `CRITICAL`                                        | `Low` `Medium` `High` `Critical`                                                |
| `MODERATE`                                                              | `Moderate`                                                                      |
| `COVERED` `PARTIALLY` `NOT DONE`                                        | `Covered` `Partially` `Not done`                                                |
| `NOT SPECIFIED`                                                         | `None` in Result cells, `Not specified` elsewhere                               |
| `NOT RUN` `NOT COLLECTED` `NOT ASSESSED` `NOT INSPECTED` `NOT VERIFIED` | `Not run` `Not collected` `Not assessed` `Not inspected` `Not verified`         |
| `NOT PERFORMED`                                                         | `Not performed`                                                                 |
| `EXCLUDED BY SCOPE`                                                     | `Excluded by scope`                                                             |
| `INSUFFICIENT INFORMATION`                                              | `Insufficient information`                                                      |
| `OPEN` `CLOSED` `NEW` `UNCHANGED` `REOPENED`                            | `Open` `Closed` `New` `Unchanged` `Reopened`                                    |
| `VERIFIED` `CONFIRMED` `REPORTED` `EXECUTED`                            | `Verified` `Confirmed` `Reported` `Executed`                                    |
| `APPLIED`                                                               | `Applied`                                                                       |
| `READY` `NOT READY` `PENDING EVIDENCE`                                  | `Ready` `Not ready` `Pending evidence`                                          |
| `IN PROGRESS` `NOT APPLICABLE`                                          | `In progress` `Not applicable`                                                  |

This covers status, severity, result, verification, lifecycle, change, readiness, concentration, and classification cells in every report language - each `translations/` file defines the localized rendered forms for its language.

A token followed by a qualifier inside a `- **Field:**` value or a cell joins with a comma, for example `High, chain traced end to end` or `Undetermined, no rationale found` - the spaced hyphen keeps its aside role, never a token-qualifier join.

Machine tokens stay unchanged: record and classification identifiers (`EVD-001`, `FND-XXX`, `RSK-XXX`, `REC-XXX`, `TDR-XXX`, `PAR-NN`, `P1` - `P4`, CWE IDs, CVSS vectors, OWASP IDs) and tool commands render verbatim in every report language.

Free-text cells and `- **Field:**` values start with a capital letter.
Literal identifiers, paths, commands, and tool or package names keep their natural case - a cell opening `git log` or `deny.toml` stays lowercase because the token is verbatim, not prose.

Register blocks (`FND`, `RSK`, `REC`, `TDR`) keep their title short - the narrative belongs in the description paragraph under the heading, never in the title itself.

Every description paragraph is one or more complete sentences:
each starts on a capital letter or a digit, ends with a period, and runs at most 20 words - split a longer sentence into two.

A sentence never opens on a conjunction such as `And` or `So`.

Paragraphs separate by exactly one blank line.

Maturity levels:

- `Prototype`
- `Early development`
- `Pre-production`
- `Production-ready`
- `Undetermined`

Score scale: integers `1` to `10` by default, with optional `1-5`, `1-3`, `5 stars`, and `3 stars` scales, defined in `synthesis/project-scorecard.md`.

The value `0` is reserved and never used as a score.

## Consistency Rules

Use the same category names and the same order across every audit, as listed in the report format.

Use the same column headers in the risk register and scorecard tables across every audit.

When a category cannot apply to the system's deployment model, keep the section and mark it `N/A` with a one-line justification, rather than silently dropping it or marking it `FAIL`.

When a category could apply but no evidence was provided, mark it `UNKNOWN`.

Do not introduce new status or severity words.

If a nuance is needed, place it in the notes column, not in the marker.

## Plain-Text Friendly Formatting

Write short sentences.

Separate distinct statements with line breaks so the report reads well in plain consoles.

Break lines that exceed the selected wrap width - 100 characters by default - at a natural boundary such as after a comma or clause end, per the Selecting The Wrap Width rule in `docs/STYLE.md`.

Do not break inside inline code, file paths, or URLs.

A wrapped sentence keeps its terminal period on the last line only - a wrap point never adds a `.`
of its own, so a line that ends in `.` and is followed by a line starting with a lowercase letter is a split-sentence defect: join the lines or repunctuate, and the same rule covers a `.` left behind after another mark (`foo,.`), per the wrap rules in `docs/STYLE.md`.

Do not use the semicolon character in prose.

Join closely related clauses with a comma or split them into separate sentences.

The prose scope includes sentences, headings, table cells, and list items, only code blocks, inline code, and file paths are exempt.

An enumeration of parallel items inside a table cell, a `- **Field:**` value, or a list item joins with commas - `one, two, three`.

Reserve the spaced hyphen ` - ` for attaching a qualifier, consequence, or exception to a claim, never for separating the members of an enumeration.

Use single-sentence paragraphs by default.

Every sentence in a prose paragraph stands alone - one empty line separates it from the previous and the next sentence, so each sentence renders as its own paragraph in Markdown.

Single-sentence paragraphs are suppressed only when the user explicitly asks for joined prose - phrasing such as "don't break sentences" or "no blank lines between sentences" - and the suppression

Report prose follows the readable-form rules of the target's declared style plus these floor rules.

A sentence opens with a word, never a code span or an emphasis marker.

No space precedes `,` or `.` and no sentence fragment - `.` or `,` - ever opens a continuation line.

A list item carries one sentence or comma-joined clauses, and field lists stay tight with no blank lines between `- **Field:**` items.

A link atom is unbreakable - never split `[text](url)` across lines - overflow beyond the wrap width is accepted only for that atom.

Table cells stay telegraphic - a row that overflows the width budget splits into two rows.
is recorded in the `Sentence breaks` Document Information row per `process/report-format.md`.

Put exactly one empty line before and after lists of items.

For nested lists, put an empty line between the parent list item and its sublist.

For lists of short sentences, do not use blank lines between list items.

For complex lists, use blank lines.

Avoid numbered lists for non-sequential items.

Use bullet points.

When a prose paragraph lists three or more related items, use a bullet list instead of an inline comma-separated list.

For process or workflow steps, use bold headers separated by empty lines instead of numbered lists.

Keep tables readable as plain text.

Align columns by padding every cell value with trailing spaces so that all `|` column separators in a table align vertically in plain text.

Format every table with an automated script per the Table Formatting Rules in `process/report-format.md`, do not count column widths by hand.

Keep section names short.

Do not put qualifiers in section names using parentheses.

Use headers for section titles rather than bold runs of text.

Put exactly one empty line before a heading that follows content, and exactly one empty line after every markdown header (`#`, `##`, `###`) before the first content line.

Do not use `####` or deeper headings in the report.

In English, use "Title Case" in section and chapter names.

Use standard ASCII double quotes rather than typographic quotes.

Prefer ASCII characters for normal text.

Use the standard ASCII hyphen-minus `-` (U+002D) for all hyphens, dashes, and minus signs.

Do not use the em dash `-` (U+2014) or en dash `-` (U+2013) anywhere in the report.

Use ASCII `->` for arrows in prose, do not use `->` or other typographic arrows outside code blocks.

Box-drawing characters like "│", "├", "└" are allowed in code blocks for directory trees and simple diagrams.

If a diagram already uses box-drawing characters, keep them.

Node-and-edge diagrams the report draws - the Data Flow Diagram and any architecture sketch - follow the frame and connector geometry rules in `process/report-format/architectural-assessment.md`.

Do not replace box-drawing characters with "+", "-", or "`".

Do not leave blank lines as the first or last line inside a fenced code block.

Use a language tag on fenced code blocks that contain code.

Leave diagrams, directory trees, console output, and plain text untagged.

**Hexadecimal and byte values**: Enclose in double backticks (e.g., `` `FF` ``).

**Key terms**: Bold key terms when defining them (e.g., **Term**: Definition).

## Information Security In Output

Never reproduce plaintext secrets, passwords, or cryptographic keys in summaries, observations, risk descriptions, or recommendation text.

When a finding involves a secret, describe the location and nature of the exposure without quoting the value.

Use `[REDACTED]` as a placeholder or a generic phrase such as "plaintext database credentials found in tracking file".

The file path and configuration key that contains the secret may still be cited as evidence.

Only the secret value itself is redacted.

## Report Termination

Do not add a closing line such as "End of audit report." or a trailing horizontal rule `---` at the end of the document.

Reference Sources is the final section, following the Validation Protocol.

End after Reference Sources without trailing boilerplate.

Table-cell and field-value conventions:

- Prose cells and `- **Field:**` values start with an uppercase first letter. Exceptions:
  code spans, identifiers, package names, paths, camelCase names, and controlled-vocabulary tokens render verbatim.
- A datum with no value renders an empty cell - never a placeholder token such as `NOT SPECIFIED` or `Not specified`.
- A column that would carry an empty cell in every data row is omitted from the table.
- Column names prefer a single word - `Owner`, `Evidence`, `Trigger`, `Justification` - over multi-word labels.

## Determinism

Given the same input, aim to produce the same findings, statuses, and scores.

Anchor every judgement to a rule in this skill and to evidence in the input, so that the result is reproducible rather than stylistic.

A metric or Field/Value row whose value is a bare `0`, `None`, or `-` carries no information and is omitted - the absence of an artifact is not a measurement.
