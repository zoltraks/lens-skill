# Multilingual Output

## Purpose

> **Scope:** Rendering a report in a language other than English, and shipping the English report with its translation as a pair

> **Key items:** report language, language output, pair filenames, English analysis, single translation pass, declension of table values

This file extends `principles/output-style.md` for non-English and paired output.

Load it with the matching `translations/` file when the resolved report language is not English, or when the run ships a language pair.

## Multilingual Output

When the user requests a specific natural language for the report, translate all user-facing prose into that language.

The default report language is English.

When the request language is ambiguous or cannot be determined, default to English.

**Language output**

When the resolved report language is not English, the run ships a two-file pair by default:
the canonical English report is produced and validated first, then rendered into the report language in a single translation pass that applies the matching `translations/` file.

The translated file is a rendering of the English report, never an independent audit.
It carries identical register identifiers (`EVD`, `FND`, `RSK`, `REC`, `TDR`, `PAR`), severities, revisions, and evidence qualifications, and each file's Document Information names the sibling in its `Translations` row.

Pair filenames share the English report stem and differ only by language suffix, for example `AUDIT-1.4-EN.md` with `AUDIT-1.4-PL.md`, per the naming rules in `process/audit-workflow/parameter-phase.md` and the matching `translations/` file.

Links in the translated file point at its own headings and sections - anchors derive from the translated heading text, never carried over verbatim from the English file.

An explicit request scoped to the non-English language alone ("only the Polish report") produces a single translated file instead, and analysis still runs in English.

A `pair` is also the default when the discovered previous report was produced as a language pair - sibling files sharing the English stem and differing only by a language suffix, such as `AUDIT-1.4-EN.md` with `AUDIT-1.4-PL.md`.

The audit convention continues until an explicit single-language request breaks it:
the new run ships its own `<stem>-EN` file plus the translation sibling in the previous pair's second language, even when the report language is English.

**Analysis language**

Analysis runs in English regardless of the report language.

Evidence notes, finding drafts, partial conclusions, and assembled part files are written in English, and the report is rendered into the report language in a single pass that applies the matching `translations/` file.

Reasoning in English keeps the analysis anchored to the English rules, rubrics, and fixed vocabularies in this skill, and a single render pass applies one terminology convention to the whole document.

When the audited project establishes its own terminology in the report language, for example a project glossary or design documents, prefer those established forms over the translation file's defaults and record the choice.

Direct quotes, code, configuration keys, file paths, and machine tokens are never translated.

**Translation files**

Translation rules for each supported language live in the `translations/` directory.

Each file is named after the language (for example, `translations/polish-language.md`).

When the report language is not English, load the matching translation file and apply every translation defined there.

To add support for a new language, create a new file in `translations/` following the structure of the existing files.

The file must define translations for status and severity vocabulary, section headings, table headers, style rules, and any language-specific encoding or diacritics requirements.

**What must be translated:**

- All section headings (e.g., "Technology Stack", "Executive Summary", "Health Dashboard", "Detailed Technical Findings")
- All table column headers (e.g., "Layer", "Technology", "Category", "Status", "Risks", "Notes", "Dimension", "Score")
- All finding pillar names in the Technical Findings summary table (e.g., "Architecture & Design", "Structure & Organization", "Code Quality", "Security & Compliance", "Infrastructure & CI/CD", "AI Provenance & Code Origin", "Copyrights & Originality")
- All dimension names in the Scorecard Summary (e.g., "Testability", "Design Soundness", "Code Quality")
- All risk names in the Risk Register
- All recommendation summaries in the Remediation Roadmap
- All descriptive paragraphs, evidence, reasoning, and justification text
- "Summary description" and observation paragraph headings
- All descriptive fixed values: maturity levels (`Prototype`, `Early development`, `Pre-production`, `Production-ready`, `Undetermined`), detail level, evaluation scale names, readiness states, and audit-purpose values, rendered per the matching `translations/` file

**What stays unchanged across languages:**

- Record and classification identifiers (`EVD-001`, `FND-XXX`, `RSK-XXX`, `REC-XXX`, `TDR-XXX`, `PAR-NN`, `P1` - `P4`, CWE IDs, CVSS vectors, OWASP IDs)
- File paths, config keys, commands, code snippets, and direct quotes from the input

**Status, severity, and score format:**

The English rendered forms (`Pass`, `Partial`, `Fail`, `Unknown`, `N/A`, `Low`, `Medium`, `High`, `Critical`, `Score:`) are the default.

Each translation file defines the equivalents for its language, which may localize the markers themselves, including result markers such as `NOT RUN`, `NOT ASSESSED`, and `INSUFFICIENT INFORMATION`.

The English forms remain the analysis and validation vocabulary.

The inline format remains identical: the marker follows the bold heading separated by a space.

**Language-specific style rules:**

Each translation file may override English style rules where the target language requires it.

For example, heading capitalization, gender rules for acronyms, diacritics preservation, and encoding requirements are defined per language in the translation file.

**Grammatical agreement:**

Where the report language declines adjectives, a declinable cell or `- **Field:**` value takes the form that agrees with the noun named by its column header.

In a two-column key-value table, the row label's head noun governs instead.

Each translation file defines the agreement paradigms, the governing noun of each governed column and field, and the tokens that do not decline.

**Tokens in running prose:**

When prose cites a fixed-vocabulary value - a severity, a readiness state, a result marker - it renders as a bold natural-case word of the report language, declined as grammar requires, for example `**high**` or `**not ready**`.

Literal token forms appear only in token columns, `- **Field:**` bullet values, and the tables that define the vocabulary.
