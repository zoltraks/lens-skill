# Report Format

## Purpose

> **Scope:** The required structure and template for the final audit report

> **Key items:** document information, technology stack, executive summary, health dashboard, auditing methodology, scoring rubrics, system context, architectural assessment, detailed technical findings, unified risk register, trade-off analysis, remediation roadmap, scope exclusions

This file defines the exact shape of the audit report and indexes the per-section specifications under `process/report-format/`.

The `audit` style leads with metadata and navigation: Document Information and a grouped Contents open the report, the project inventory and Executive Summary follow, the scorecard-led Health Dashboard closes the front block, and every remaining section keeps the legacy order - a reorganization that drops nothing.

A request or a recovered previous report naming `audit (legacy)` produces the pre-redesign metadata-first layout defined in `process/report-format/audit-legacy.md`, which reuses the section contracts defined here under the former section order.

The `hunt` report style follows `process/report-format/hunt-style.md` - the defect-report contract built around one canonical record per finding - or the preserved `hunt (legacy)` variant in `process/report-format/hunt-legacy.md`, which reuses the finding, risk, and roadmap contracts defined here under its own section order.

The `brief` report style follows `process/report-format/brief-style.md` - the compact status-driven decision brief with governed finding statuses and a self-contained findings summary - or the preserved `review (legacy)` variant in `process/report-format/review-legacy.md`, which adds an execution register, evidence levels, and a retest register on top of the same contracts.
A structure-scoped request renders the variant defined in `process/report-format/structure-review.md` instead.

For a fast mechanical view before producing a report, `process/report-contract.md` lists only the validator-enforced constraints, and `scripts/validate-report.py --dump-contract` emits the same surface as JSON.

Produce the sections in this order.

The report applies to any software subject: a prototype, a codebase under development, or an already-running production system.

Adjust which categories apply, not the structure.

Keep every section even when content is `Unknown`.

A present-but-empty section signals a gap, a missing section hides it.

## Contents

| Section                                     | Line | What it covers                              |
|---------------------------------------------|------|---------------------------------------------|
| Formatting Rules                            | 46   | Formatting Rules guidance                   |
| Report Delivery And Parameter Configuration | 320  | Report delivery and output configuration    |
| Detail Level Configuration                  | 365  | Standard, detailed, and brief reports       |
| Conditional Sections                        | 459  | Inclusion criteria for conditional sections |
| Section Order                               | 512  | Single-project and multi-project order      |
| Specification Files                         | 596  | Per-section specification file index        |
| Pre-Delivery Mechanical Checklist           | 639  | Final mechanical checks                     |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Formatting Rules

Use a hybrid table-paragraph format in every section.

Tables provide the scannable summary.

Paragraphs below the table provide the detailed evidence, risks, and reasoning.

In tables, use shortened, general values.

Every table cell's prose begins with a capital letter - `In-tree`, not `in-tree` - in header and body cells alike.
Cells opening with a code span or link (an identifier, command, or path) keep their verbatim form.
the capital-first rule covers prose starts, never identifier casing.

One or two words per cell.

Do not crowd table cells with long explanations.

Save detail for the paragraphs.

Do not number section headings.

Use the section name as the heading, for example "Executive Summary", not "2.

Executive Summary".

When the user requests a specific language, translate the section heading into that language.

Use `#` for the document title, `##` for top-level sections, and `###` for subsections and finding or register blocks.

Do not use `####` or deeper headings.

Use Title Case for English section names and keep them short, avoid trailing punctuation and descriptive qualifiers in parentheses.

The matching `translations/` file defines the casing rule for non-English reports.

Keep column headers identical to the templates below across every audit.

Prefer single-word column headers where the shorter form stays unambiguous - multi-word headers wrap badly in narrow plain-text layouts.

When the user requests a specific language, translate the column headers into that language while keeping the structure identical.

Keep table cells single-line and use commas for compact lists, placing explanations below the table.

Tables may exceed the prose wrap width because rendered cells wrap, but the formatted source width stays within a 300-character budget.

When a cell's detail stretches the table beyond that budget, shorten the cell to a compact summary and move the removed detail into a paragraph directly below the table - the detail is relocated, never dropped.

One or more columns may render as separate paragraphs below the table instead of columns, and the paragraph names the column whose content it carries.

Preserve identifiers and gap tokens intact even when they exceed the usual cell word limit.

Place descriptive paragraphs immediately after each table.

In the paragraphs, explain every aspect with concrete evidence, file paths, and reasoning.

Use short sentences - each stands on its own line, and sentences that develop one statement group into one paragraph on consecutive lines.

Start each detailed paragraph with a bold heading on its own line - no trailing period inside the bold markers.

Put the status, score, or severity inline after the heading, separated by a space.

Then add an empty line, then the paragraph body.

Do not run the heading and the body together on the same line.

Use this bold-heading pattern for paragraphs that expand on a table row.

For actual section or subsection titles, use markdown header syntax (`##` or `###`) rather than bold text.

Every sentence occupies one logical line - prose lines are never hard-wrapped for width.

Sentences that develop one statement group into a paragraph on consecutive lines - the lines render as a single paragraph while the source keeps one sentence per line.

A blank line separates distinct thoughts into their own paragraphs.

Each line is a complete sentence - never chop a sentence into continuation fragments, and a sentence opens with a word, not a code span or an emphasis marker.

Do not break inside inline code, file paths, or URLs.

List items, `- **Field:**` register lines, table cells, and headings are already one unit per line and stay unsplit.

The flowing paragraph layout is suppressed only when the user explicitly asks for blank-separated sentences - phrasing such as "one sentence per paragraph" or "separate every sentence with a blank line".

The layout is never declared in Document Information - the flowing or separated layout is detected from the content itself: a paragraph of consecutive complete-sentence lines marks the flowing layout.

Do not use the semicolon character in prose.

Join closely related clauses with a comma or split them into separate sentences.

The rule does not apply to code blocks, inline code, or file paths, per `docs/STYLE.md`.

Use a language tag on fenced code blocks that contain code.

Leave diagrams, directory trees, console output, and plain text untagged, and do not leave a blank line as the first or last line inside a fenced block.

Do not add a Contents or table-of-contents section.

The `docs/STYLE.md` file requires one in documents over 300 lines, but the report navigates by its fixed section order and the Health Dashboard, so the omission is deliberate.

Leave one blank line between a table and any adjacent block - a paragraph, a bold paragraph heading, a list, or a heading.

A non-table line butting directly onto a `|` row is a layout defect:
renderers disagree about where the table ends.

Literal names of software, tools, packages, and special files render in code spans - `Node.js`, `package-lock.json`, `nginx`, `LICENSE` - so a literal name stands apart from prose.

Generic concepts stay plain text, and a governed vocabulary token or a linked glossary term keeps its own rendering.

Match names case-sensitively: a package name that collides with a prose word is wrapped only where it names the artifact, never where the word is used.

### Table Formatting Rules

Apply these rules to every table in the report.

**Delimiters**: Use pipe characters (`|`) to delimit columns.

Place one space after the leading pipe and one space before the trailing pipe.

**Header separator**: Place a separator line immediately after the header row.

The separator contains only hyphens and pipe characters.

The hyphens are contiguous with the pipe characters.
Do not add spaces between pipes and hyphens.

The separator width for each column equals the column width plus two hyphens.

Minimum column width is three characters.

Correct separator format:

```markdown
|---------|--------|
```

Incorrect separator format (spaces around hyphens):

```markdown
| ------- | ------ |
```

**Empty cells**: A cell may be empty only in a column the separator row declares.

Every separator cell carries at least one hyphen.
A space-only separator cell is a defect, not a layout choice.

A column that is empty in every row is not a column - delete it.

An intentionally empty first cell keeps the single-pipe start and padding like any other cell - `||` is never a valid row start.

**Cell padding**: Pad every cell with trailing spaces so it matches the widest cell in that column.

Empty cells must also be padded.

Use left alignment for all cells.

Never truncate cell contents.

**Column width**: Calculate the column width as the maximum character width of all cells in that column, including the header.

Include all Markdown formatting characters (backticks, asterisks, spaces, punctuation) in the width measurement.

Link and image markup counts in full: a `[text](target)` or `![alt](src)` cell measures brackets, text, and target together.
Nothing is stripped before measuring.

**Compacting**: After calculating column widths, compact the table by removing any padding that exceeds the widest cell in each column.

The compacted version - minimum width that fits every cell - is the correct version.

**Checklist for every table**:

- Identify all cells including the header row.
- Measure each cell width including all formatting characters - link and image markup counts its full source text.
- Determine the maximum width per column.
- Pad every cell with trailing spaces to match the column maximum.
- Build the separator with hyphens equal to the column width plus two, no spaces.
- Keep at least one hyphen in every separator cell, and drop any column that stays empty in every row.
- Verify all `|` separators align vertically in plain text.
- Never put a literal `|` inside a cell, even inside backticks or code spans.
  Table parsers split on every `|` regardless of code formatting, so write "pipe" or use a different character.

**Automated formatting**

Format every table with a script, do not count column widths by hand.

Manual counting is error-prone and produces misaligned columns, per `docs/STYLE.md`.

Before delivering a File-mode report, run a script that implements the checklist above:
parse each table, measure every cell width in source text, pad each cell to the column maximum, and rebuild each separator as the column width plus two hyphens.

Handle both `\n` and `\r\n` input and preserve the file's original line-ending style.

The `scripts/format-table.py` tool in the skill repository is the canonical implementation.

Copy it into the audited repository under a `.tmp.` name, for example `format-table.tmp.py`, instead of writing a new formatter by hand.

Place the script copy in `work/` when that directory exists in the audited repository.

Use an existing `temp` or `temporary` directory when `work/` is unavailable, and use the repository root only when none exists.

Run it on the report file, verify that all `|` separators align vertically, then remove the copy.

For Inline delivery, apply the same formatting to the report text before emitting the response.

Running the formatting script on the report file is part of producing the report.

It is not execution of the audited project.

Example for finding summary:

```markdown
**FND-SEC-001 Hardcoded JWT signing key** `Critical`

`src/backend/appsettings.json` contains a plaintext JWT symmetric key.
```

Example for scorecard dimension:

```markdown
**Security** Score: `2/10`

The repository contains multiple plaintext secrets in tracked files.
```

When `5 stars` is selected, the same dimension uses a five-position star bar:

```markdown
**Security** Score: `★★☆☆☆`

The repository contains multiple plaintext secrets in tracked files.
```

**Hyphen rule**

Use the standard ASCII hyphen-minus `-` (U+002D) for all hyphens, dashes, and minus signs.

Do not use the em dash `-` (U+2014) or en dash `-` (U+2013) anywhere in the report.

**No closing line**

Do not add a closing line such as "End of audit report." or "---" at the end of the document.
Do not add production metadata either - a "Report generated by <tool> <version> under <mode>" sentence or equivalent attribution never ships in the report body.

The final section is the Reference Sources section, end the report after the final section without any trailing boilerplate.

### Register Reference Links

Every register identifier cited outside its defining location is a Markdown link to the definition.

The register families are `EVD-NNN` (Evidence Ledger), `FND-<pillar>-NNN` (findings), `RSK-NNN` (risks), `REC-NNN` (recommendations), `TDR-NNN` (technical debt), and `PAR-NN` (Validation Protocol rows), including project-qualified forms such as `FND-SEC-001` - the bare identifier alone.

`FND`, `RSK`, `REC`, and `TDR` identifiers link to their `### <ID>` block heading anchor, for example `[FND-SEC-001](#fnd-sec-001-hardcoded-jwt-signing-key)`.

The `EVD` and `PAR` identifiers are defined as table rows, not headings, so they link to the anchor of the section holding the register table, for example `[EVD-004](#evidence-list)` or `[PAR-10](#validation-protocol)`.

The defining location itself stays unlinked:
the `### <ID>` heading and the register row whose first cell carries the identifier.

Each register identifier has exactly one `### <ID>` block in the report - a citation from another project's section uses the project-qualified link, never a second heading.

A register identifier with no defining `###` block in the current revision, for example a finding `Closed` in this audit that survives only in the Changes Since Previous Audit disposition table, is cited inside a code span - an unlinked bare citation of a retired identifier fails validation.

A register identifier whose entry lives only in a sibling report - for example a finding the brief lists as a register row but never carries as a `###` block - stays plain text when cited: register links never cross file boundaries.

Cite every register identifier individually - never render an identifier range such as `RSK-007..RSK-014` or `FND-SEC-001..004` - list each identifier as its own link or cell entry.

Fenced code, inline code, existing links, and URLs are exempt.

Apply the pass with `scripts/link-references.py`, never by hand.
It derives anchors from the report's own headings, so it applies unchanged to every report language.

Draft every citation as the bare identifier with no link markup - the linker inserts the `[ID](#anchor)` form itself, and a hand-written link is preserved verbatim, so a guessed anchor survives the pass and only fails at validation.

## Report Delivery And Parameter Configuration

Report delivery and output-file selection are determined during the Parameter Configuration phase in `process/audit-workflow/parameter-phase.md`.

Do not ask delivery questions here, they are handled upstream.

The delivery question presents `Inline`, each applicable concrete file path, and `Custom report file` in one prompt.

Selecting a file path chooses both delivery and output location.

When the user names an output file in the original request, for example "write the audit to AUDIT.md", honor that filename without asking again.

Resolve the output directory using the location rules in `process/audit-workflow/parameter-phase.md` unless a full path was given.

When the user states only a File preference without naming a path, ask the same question with `Inline` omitted.

Retain the applicable file-location and `Custom report file` options.

When the user invokes an audit without naming an output file, the Parameter Configuration phase resolves the output base and offers the applicable file paths in the delivery question.

Default delivery is **File** when an `audit/` or `report/` directory exists under `docs/`, `document/`, or `doc/` in the audited repository or directory, otherwise **Inline**.

Location resolution, subdirectory-pattern matching, and the delivery-question options are defined in `process/audit-workflow/parameter-phase.md`, which is the single source of truth: the pattern recorded during Output location discovery there determines whether a version-numbered, date-named, or plain base path is offered.

The default filename carries the report revision: `AUDIT-1.0.md` for a first English audit, or the language-specific revisioned name such as `AUDYT-1.0.md`, with the filename without the revision number offered as an alternative.

A `hunt` -style report uses the `HUNT` stem instead - or the language-specific stem such as `USTERKI` - and defaults to the bare `HUNT.md` for a first report, with `HUNT-1.0.md` offered as the revisioned alternative.

A `review` -style report uses the `REVIEW` stem - `PRZEGLĄD` in Polish - under the same bare-first default.

When a previous audit report exists, the filename carries the new revision whether the audit mode is re-audit or fresh audit, for example `AUDIT-2.0.md`, and the previous file is never overwritten.

A bare `<stem>.md` previous report is renamed to `<stem>-<revision>.md` before the new report is written, per `synthesis/report-comparison.md`.

The `Custom report file` asks the user to specify the location and filename before writing.

For a single-dimension request that produces only a short subsection, returning the result inline is acceptable without asking, unless the user asked for a file.

Every file-delivered Markdown report is checked against a machine-readable findings export named `<stem>-findings.json` per `references/findings-export-schema.md`.
The export is generated from `work/audit-model.json` during the delivery gate, declared in the run state with artifact kind `findings`, and written beside the model in the gitignored `work/` tree.
A language pair shares one export because both renderings draw on the same finding register.
The export is validation scratch, not a report sibling or tracked delivery artifact, and follows the `work/` retention rule after delivery.
Inline-only delivery has no report stem and therefore produces no export.
When the inline result is later saved as a report file, the exporter can generate the export against that path.

## Detail Level Configuration

The report adapts to the detail level chosen during Parameter Configuration.

The default detail level is `Detailed`.

The `Standard` and `Brief` remain available when the user selects them during configuration or explicitly requests them.

**Standard**

All twenty-two baseline sections are present in full, subject to explicit parameter exclusions:

- Document Information
- Audit Coverage
- Executive Summary
- System Context (including the Technology Stack subsection)
- Software Bill of Materials
- License Compliance
- Health Dashboard
- Delivery Practice
- High-Level Observations
- Auditing Methodology
- Scoring Rubrics
- Architectural Assessment
- Structure Review
- Solution Comparison
- Strengths and What's Working
- Technical Findings (all findings with full Description, Impact, Recommendation, and Method)

Every scaffolded field on a finding block is required output - `Method`, `Mitigation`, and `Scenario` are never dropped.
`Method` carries the concrete check that confirms the finding.
`Mitigation` lists what limits the exposure (`Brak` when none).
`Scenario` carries the initial-conditions, steps, expected, observed, confirmation narrative.

Every criteria identifier cited in a `- **Criteria:**` field appears as a row in the Auditing Methodology criteria table - citing an undeclared criteria entry is a defect.

Every `FND-` identifier appears in the Remediation Roadmap or the finding block carries an explicit `Accepted - no action` disposition - an undisposed finding is

a defect.

- Risk Register
- Remediation Roadmap (full matrix with P1-P4, impact/effort/complexity, verification)
- Scope Exclusions
- Known Limitations
- Validation Protocol
- Reference Sources

In addition, any conditional sections whose criteria are met are included in full.

See the Conditional Sections rule below for the inclusion criteria of the Data Flow Diagram, Design Patterns, Architecture Decision Records, Threat Model, API Contract Conformance, Skill Definition Conformance, Guidance Conformance, AI System Assessment, Standards Conformance, Requirements Conformance, Baseline Conformance, Structure Conformance, Code Style, API Compatibility & Versioning Discipline, Technical Debt Register, and Follow-up Plan.

**Detailed**

Same sections as Standard, plus the following extensions.

At the Detailed level, evaluate each conditional section's criteria explicitly and include each one that applies:

- Executive Summary includes a longer Production Readiness Threshold paragraph.
- Health Dashboard includes an expanded Risk Map with all risks plotted.
- Architectural Assessment includes deeper critique with additional industry baseline comparisons.
- Strengths section includes 8-10 bullet points.
- Each finding includes extended verification methods and alternative remediation paths.
- Solution Comparison includes additional trade-offs surfaced during assessment.
- Remediation Roadmap includes additional context for each recommendation (blocking dependencies, estimated timeframes).
- Threat Model expands reasoning for all six STRIDE categories at each boundary, which are checked at every detail level, including explicit no-material-threat outcomes.
- Technical Debt Register, when included, lists cost of delay for every item rather than only the top items.

**Brief**

Condensed output for rapid review:

- Document Information (full)
- Glossary (when Descriptive mode is enabled)
- Executive Summary (summary table, evidence limits, readiness gate, and cost uncertainty)
- Changes Since Previous Audit (report reference and finding transition tables only) when a re-audit was confirmed
- System Context (Technology Stack subsection only)
- Health Dashboard (scorecard summary and risk map only)
- High-Level Observations (full)
- Strengths and What's Working (top 3 bullets only)
- Top 5 findings only (summary table and abbreviated detail blocks)
- Top 5 risks only (summary table)
- Key trade-offs only (top 2, no full table)
- Key recommendations only (top 5, no full matrix)
- Scope Exclusions (full)
- Known Limitations (full)
- Validation Protocol (full)
- Reference Sources (full)

Omitted in Brief: full Auditing Methodology, Scoring Rubrics, the System Context aspects beyond the Technology Stack subsection, Architectural Assessment critique, full findings, full risk register, full trade-offs, full roadmap, and Recommendation Classification.

Retain a compact check summary and evidence IDs in Scope Exclusions, and blocked/unrun checks in Known Limitations.

Do not omit critical decision limitations to meet the shorter format.

## Conditional Sections

Some sections and subsections apply only to certain kinds of system.

Include a section only when it is relevant to the subject under audit.

A section that does not apply must be omitted entirely, not included as an empty placeholder.

This differs from the rule for always-present sections, where a present-but-empty section signals a gap.

The conditional sections below describe a specific capability (an API, a trust boundary, recurring structure) that some subjects simply do not have, forcing such a section would mislead the reader.

When a conditional section is omitted, state the omission once in the Scope Exclusions section with a one-line justification, so the reader knows the omission was deliberate.

The following sections and subsections are conditional.

Each lists its inclusion criteria and the assessment file that governs it:

| Section / Subsection                                              | Include When                                                                         | Governing File                            |
|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------|
| Data Flow Diagram (in Architectural Assessment)                   | The system moves data across one or more trust boundaries                            | `assessment/data-flow.md`                 |
| Design Patterns (in Architectural Assessment)                     | The codebase is large enough to exhibit recurring structure                          | `assessment/design-patterns.md`           |
| Architecture Decision Records (in Architectural Assessment)       | The system is production-bound with significant decisions                            | `assessment/change-management.md`         |
| Threat Model (standalone)                                         | The system has a security-relevant attack surface or boundary                        | `assessment/threat-model.md`              |
| API Contract Conformance (standalone)                             | The system defines, exposes, or consumes an API contract                             | `assessment/api-contract.md`              |
| Skill Definition Conformance (standalone)                         | The subject holds `SKILL.md` files or other agent-facing artifacts                   | `assessment/skill-definition.md`          |
| Guidance Conformance (standalone)                                 | The subject carries a structured agent-guidance documentation set                    | `assessment/agent-guidance.md`            |
| AI System Assessment (standalone)                                 | The project trains, serves, or materially depends on AI                              | `assessment/ai-system.md`                 |
| Standards Conformance (standalone)                                | The project contains documented development standards                                | `assessment/standards-conformance.md`     |
| Requirements Conformance (standalone)                             | The subject carries a document declaring product requirements or acceptance criteria | `assessment/requirements-conformance.md`  |
| Baseline Conformance (standalone)                                 | The subject ships code a bundled stack or purpose baseline covers                    | `assessment/baseline-conformance.md`      |
| Structure Conformance (standalone)                                | The subject contains source code or a structured documentation set                   | `assessment/structure-review.md`          |
| Code Style (standalone)                                           | The subject contains source code files                                               | `assessment/code-style.md`                |
| API Compatibility & Versioning Discipline (standalone)            | The subject is a reusable library or package                                         | `assessment/api-compatibility.md`         |
| Technical Debt Register (standalone)                              | Structural debt distinct from risks is surfaced                                      | `synthesis/debt-register.md`              |
| Follow-up Plan (subsection of Remediation Roadmap)                | The roadmap contains a P1 or P2 recommendation                                       | `synthesis/reaudit-plan.md`               |
| Changes Since Previous Audit (standalone)                         | Previous report found and confirmed as the re-audit baseline                         | `synthesis/report-comparison.md`          |
| Glossary Index (standalone)                                       | Descriptive mode is enabled (default)                                                | `process/report-format.md`                |
| Recommendation Classification (subsection of Remediation Roadmap) | Detail level is Standard or Detailed and the roadmap exists                          | `synthesis/remediation-roadmap.md`        |
| Contradiction Register (standalone or in Limitations)             | An external or prior report asserts conflicting claims                               | `synthesis/report-triangulation.md`       |
| Further Verification (standalone)                                 | `source-only` evidence mode - the default                                            | `process/report-format/report-closing.md` |
| Executed Evidence (standalone)                                    | `executed-readonly` or `executed-commands` evidence mode                             | `process/report-format/report-closing.md` |
| Retest Register (standalone, review (legacy) style)               | The Execution Register carries `Fail`/`Error`/`Blocked` rows                         | `process/report-format/review-legacy.md`  |
| Artifact Manifest (standalone, review (legacy) style)             | `executed-readonly` or `executed-commands` evidence mode                             | `process/report-format/review-legacy.md`  |

In a multi-project report, evaluate each section's inclusion criteria independently per project.

A section may apply to one project and be omitted for another, record each deliberate omission in Scope Exclusions.

When in doubt about whether a conditional section applies, prefer including it with explicit `N/A` or `Not specified` markers over silently dropping a relevant concern.

Only omit a section when it genuinely cannot apply to the subject.

## Section Order

The `audit` style keeps the metadata-first opening and promotes the decision surfaces: Document Information and a grouped Contents lead, the project inventory and Executive Summary follow, and the Health Dashboard closes the front block ahead of every assessment.
Every section of the legacy layout stays - the change is reorganization, not removal, with the Glossary Index moved beside Reference Sources.

The report opens with the document title alone - the full metadata table in Document Information is the first level-2 section.

The report has these top-level sections, in this order, with unnumbered headings.

The Specification Files table below maps each section to its specification file.

Sections marked *(conditional)* are included only when their criteria in the Conditional Sections table are met.

The `audit (legacy)` reports keep the former metadata-first order defined in `process/report-format/audit-legacy.md`.

For a **single-project** audit:

- Document Information
- Contents (links grouped by reader task)
- Audit Coverage
- Project Inventory *(conditional - multi-project audit)*
- Executive Summary (closing with the Immediate Actions subsection)
- Changes Since Previous Audit *(conditional)*
- Health Dashboard (Scorecard Summary first, then Interpretation limits, the Risk Map, and Team & Continuity)
- System Context (contains the Technology Stack subsection)
- Software Bill of Materials
- License Compliance
- Delivery Practice
- High-Level Observations
- Auditing Methodology
- Scoring Rubrics
- Architectural Assessment (contains the Design Principles subsection and may contain the conditional Data Flow Diagram, Design Patterns, and Architecture Decision Records subsections)
- Structure Review
- Solution Comparison
- Threat Model *(conditional)*
- API Contract Conformance *(conditional)*
- Skill Definition Conformance *(conditional)*
- Guidance Conformance *(conditional)*
- AI System Assessment *(conditional)*
- Standards Conformance *(conditional)*
- Requirements Conformance *(conditional)*
- Baseline Conformance *(conditional)*
- Structure Conformance *(conditional)*
- API Compatibility & Versioning Discipline *(conditional)*
- Code Style *(conditional)*
- Strengths and What's Working
- Technical Findings
- Technical Debt Register *(conditional)*
- Risk Register
- Scope Exclusions
- Known Limitations
- Further Verification *(source-only mode)* / Executed Evidence
  *(executed-readonly or executed-commands mode, conditional)*
- Validation Protocol
- Contradiction Register *(conditional - external report found at intake)*
- Remediation Roadmap (with Recommendation Classification *(conditional)* and Follow-up Plan *(conditional)* subsections)
- Glossary Index *(when Descriptive mode is enabled)*
- Reference Sources

For a **multi-project** audit, the structure changes.

See `process/report-format/multi-project.md` for the full layout.

In summary:

- Document Information (once)
- Contents (grouped, combined)
- Audit Coverage (once)
- Project Inventory (once)
- Executive Summary (condensed, combined, with the Immediate Actions subsection)
- Changes Since Previous Audit *(conditional)* (combined)
- Health Dashboard (once, combined - the Scorecard Summary pivots to a Dimension x project matrix)
- System Context (once, shared - per-project Technology Stack subsections)
- For `project-layout: combined` - the single shared section set from Software Bill of Materials through Risk Register, with a `Project` column in the register tables.
- For `project-layout: separate` - one level-2 `## Project <name>` section per project, each carrying that same span (assessments, findings, debt, and risks) as `###` subsections, then Solution Comparison (once, combined - cross-project trade-offs only).
- Scope Exclusions (once, shared)
- Known Limitations (once, shared)
- Further Verification *(source-only mode)* / Executed Evidence *(executed-readonly or executed-commands mode, conditional)* (once, shared)
- Validation Protocol (once, shared)
- Contradiction Register *(conditional)* (once, shared)
- Remediation Roadmap (once, shared - compact overview and registers with a Project column, carrying Recommendation Classification and Follow-up Plan subsections)
- Glossary Index *(when Descriptive mode is enabled)* (once)
- Reference Sources (once, shared)

## Specification Files

Each report section is specified in a file under `process/report-format/`.

| File                          | Sections                                                 |
|-------------------------------|----------------------------------------------------------|
| `report-opening.md`           | Document Information, Audit Coverage,                    |
|                               | Glossary                                                 |
| `multi-project.md`            | Multi-Project Report Structure                           |
| `summary-changes.md`          | Executive Summary, Changes Since Previous Audit          |
| `context-compliance.md`       | System Context, Software Bill of Materials, License      |
|                               | Compliance Review                                        |
| `dashboard-observations.md`   | Health Dashboard, Delivery Practice,                     |
|                               | High-Level Observations                                  |
| `methodology-scoring.md`      | Auditing Methodology, Scoring Rubrics                    |
| `architectural-assessment.md` | Architectural Assessment and its conditional subsections |
| `report-analysis.md`          | Solution Comparison, Threat Model                        |
| `conditional-conformance.md`  | API Contract, Skill Definition, Agent Guidance,          |
|                               | AI System, Standards, Requirements, Engineering          |
|                               | Baseline, Structure Conformance, API Compatibility &     |
|                               | Versioning                                               |
| `code-style.md`               | Code Style                                               |
| `findings-registers.md`       | Strengths, Technical Findings, Technical Debt            |
|                               | Register, Risk Register, Remediation Roadmap,            |
|                               | Recommendation Classification                            |
| `report-closing.md`           | Scope Exclusions, Known Limitations, Verification        |
|                               | Handoff, Executed Evidence, Follow-up Plan,              |
|                               | Validation Protocol, Reference Sources                   |
| `audit-legacy.md`             | Audit legacy variant: metadata-first section order,      |
|                               | long-form scorecard, wide roadmap matrix                 |
| `hunt-style.md`               | Hunt defect report (default): report overview, health    |
|                               | assessment, canonical findings, remediation plan,        |
|                               | previous findings                                        |
| `hunt-legacy.md`              | Hunt legacy variant: verdict, domain register, journey   |
|                               | traces, remediation phases                               |
| `brief-style.md`              | Brief report (default): report overview, current state,  |
|                               | canonical findings, plan, known and deferred, evidence   |
|                               | and trust                                                |
| `review-legacy.md`            | Review legacy variant: execution register, evidence      |
|                               | levels, retest register, artifact manifest               |
| `structure-review.md`         | Structure Review section, `FND-STR` findings, structure  |
|                               | review variant contract                                  |

## Pre-Delivery Mechanical Checklist

Run this checklist after writing the report body and before running the formatting script.

It consolidates the mechanical rules from this file and `principles/output-style.md` in one place, every item is mechanical and takes seconds to verify.

| Check            | Rule                                                                                                                                         |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Headings         | `#` title, `##` sections, `###` subsections and blocks, never `####` or deeper                                                               |
| Heading space    | Exactly one empty line after every heading                                                                                                   |
| Delimiters       | Pipe-delimited columns, one space inside leading and trailing pipes                                                                          |
| Separators       | Hyphens contiguous with pipes, width equals column width plus two                                                                            |
| Alignment        | Every column aligned by the formatting script, never padded by hand                                                                          |
| Semicolons       | None outside code blocks, inline code, and file paths                                                                                        |
| Dashes           | ASCII `-` only, no em dash or en dash                                                                                                        |
| Arrows           | ASCII `->` in prose, no Unicode arrow                                                                                                        |
| Prose width      | Lines broken near the selected width (default 100), exempt table rows, URLs, links, paths                                                    |
| Finding blocks   | Every required field present, see the template in Technical Findings                                                                         |
| Coverage matrix  | Present after Document Information, consistent with Scope Exclusions                                                                         |
| SBOM             | Every License cell populated or `Unknown`, direct components manifest-sourced                                                                |
| Type tags        | `Observation` or `Concern` on every evidence-ledger row and every finding                                                                    |
| Exploitability   | `Exploitability` field present on every `High`/`Critical` security finding, `N/A` justified                                                  |
| Glossary         | Every acronym indexed, every body occurrence linked to its anchor                                                                            |
| Identifier links | Every register identifier cited outside its definition links to it, applied by `link-references.py`                                          |
| Diagrams         | Fenced, untagged, no leading or trailing blank line inside the fence, frames and connectors column-aligned per `architectural-assessment.md` |
| Table separation | One blank line between a table and any adjacent block - paragraph, bold heading, list, or heading                                            |
| Bold markers     | `**` pairs balance on every line - a stray marker after a `**Field:**` label renders as literal asterisks                                    |
| Registers        | Every RSK cites an FND, every REC cites an FND, risk-map covers rated risks                                                                  |
| Classification   | At Standard/Detailed, the Recommendation Classification subsection of the Remediation Roadmap lists every REC exactly once                   |
| Project scope    | Inventory lists only intake-confirmed projects, exclusions disclosed in Scope Exclusions                                                     |
| Findings export  | File-delivered report validation uses a current `work/<stem>-findings.json` export generated from the model                                  |
| Location         | Report path matches the output directory recorded during intake                                                                              |
| Ending           | Reference Sources is the last section, no closing line after it                                                                              |

The `scripts/format-table.py` tool in the skill repository is the canonical formatting script, copy it into the audited repository's `work/` directory before use.

The `scripts/lint-prose.py` tool runs the prose rules (semicolons, typographic dashes, arrows, heading spacing, split-sentence and doubled-end-mark defects, `..` identifier ranges, sentences joined inside one paragraph, table rows butting onto surrounding text, and unbalanced `**` markers) on draft parts before assembly, copy it the same way.

Pass `--no-sentence-breaks` only when linting a report whose flowing layout the content detection fails to see.

The `scripts/validate-report.py` tool runs the scriptable items in this checklist plus finding-block field, register cross-reference, and PAR-row checks, copy and run it the same way.

The `scripts/finalize-report.py` tool orchestrates the full sequence - glossary linking, register-reference linking, table formatting, then report validation - against sibling `.tmp.` copies in one call, or against the skill repository directly with `--skill-root <path>` or `LENS_SKILL_ROOT`.
Its `--gate` mode also writes the findings export into `work/` after the model check.

The `scripts/new-report.py --style audit|hunt|review` emits a validated skeleton carrying these sections, table headers, and field-labeled template blocks, so the structure is correct before any content is written.
