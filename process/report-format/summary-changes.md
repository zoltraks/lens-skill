# Summary And Changes

## Purpose

> **Scope:** Executive summary and the previous-audit comparison block

> **Key items:** readiness threshold, changes since previous audit

## Contents

| Section                      | Line |
|------------------------------|------|
| Executive Summary            | 18   |
| Changes Since Previous Audit | 160  |

Read only the sections relevant to the task.

## Executive Summary

Provide a compact overview a reader can absorb without the detail sections.

Carry no score-band legend here - the legend list lives in Health Dashboard, before the Scorecard Summary, so no score appears before its band is defined.

Use a key-value table:

| Field             | Value                                                 |
|-------------------|-------------------------------------------------------|
| System type       | <prototype / codebase / production system / proposal> |
| Scope             | <what was reviewed and what was excluded>             |
| Source basis      | <running system / inspected code / description>       |
| Maturity level    | <maturity level>                                      |
| **Overall score** | <score display>                                       |

Maturity level is one of: `Prototype`, `Early development`, `Pre-production`, `Production-ready`, or `Undetermined`.

When the report language is not English, the value is rendered per the matching `translations/` file.

For numeric scales, use `<mean>/<scale> (<band>)` and `<score>/<scale>`.

For `5 stars` or `3 stars`, use the rounded star bar followed by the exact mean in parentheses, for example `★★★☆☆ (3.4/5)`.

The `Overall score` row renders its field name and its score display bold - the overall appears exactly once, in this row.

Under scoring policy 3 the key-value table is followed by the headline score table, rendered from the model with `scripts/render-tables.py --part headline` rather than typed by hand:

| Score               | Value           | Basis                                                       |
|---------------------|-----------------|-------------------------------------------------------------|
| Product Quality     | <score display> | Tier-weighted mean of <n> product dimensions, lowest <dims> |
| Engineering Process | <score display> | Equal-weight mean, lowest <dims>                            |

The headline table carries no `Overall Score` row - the overall already appears once, bolded, in the key-value table.

The key-value table carries no sub-score rows - `Product Quality` and `Engineering Process` belong in the headline score table.

A score table Value cell holds only the score display with its band - `<score>/<scale> (<band>)`, an unresolved-interval suffix allowed, or `Not published` - basis text never enters the cell.

Each numeric `Product Quality` and `Engineering Process` value names its lowest-scoring eligible dimensions with the word `lowest` - the validator checks the six-line window after the value, and the Basis cell carries it.

A sub-score that fails its publish gate renders `Not published` - the process record gates on scored count, the product record on tier-3 eligibility and eligible tier weight.

A descriptive paragraph directly below the headline table carries the blend basis:
the product/process weights, `Product-only` when `Engineering Process` is `Not published`, and `ceiling` with its limit and reasons when the overall sits below the value recomputed from the displayed sub-scores.

The lowest-scoring applicable dimension and its score go in a paragraph below the blend paragraph, so a weak pillar is never hidden inside the average, for example `Lowest-scoring dimensions: Security ★★☆☆☆.` Exclude `N/A` and `Unknown` dimensions from both values.

When several dimensions tie for the lowest score, name them all.

Omit the row and the paragraph only when no dimensions were scored.

When the report language is not English, apply the table header and field name translations from the matching `translations/` file.

Do not add a "Summary description" row to this table.

Long descriptive text in a table cell makes the table unreadable in plain text.

The summary description belongs in a paragraph after the table, as described below.

**Summary description**

When the report language is not English, apply the heading translation from the matching `translations/` file.

Write one paragraph immediately after the table.

State the system's purpose in one sentence.

Summarize the overall condition in one sentence.

Note the maturity level and anchor it to evidence from later sections.

Mention any critical finding that the reader should know first.

Keep the paragraph to four sentences maximum.

Break lines that exceed the selected wrap width (default 100) per `docs/STYLE.md`.

The maturity level must be justified by evidence in later sections, not asserted.

The Executive Summary never carries a sentence disclaiming that the final report is not a production acceptance - readiness and sign-off state are expressed through the readiness fields.

**Coverage and risk flags**

Point the reader at the Audit Coverage table in one line, naming only the statuses that matter for reading the report, for example "This report covers the engineering audit types.

No penetration test or compliance certification was performed".

Flag a `High` contributor-concentration rating from Delivery Practice and any `Conflict` license risk from License Compliance here, one line each, since both are material deal-level facts a summary reader should not have to dig for.

Omit a flag line when it does not apply.

**Production Readiness Threshold**

When the report language is not English, apply the heading translation from the matching `translations/` file.

State the conditions and evidence required to justify `Production-ready` for the stated deployment.

Tie conditions to risk IDs and required verification, without inventing numeric coverage thresholds.

Distinguish adopted acceptance criteria from proposed improvements and identify who must confirm unapproved criteria.

For readiness or due diligence, add an **Evidence And Decision Limits** paragraph stating which required checks are documented, which were not run, critical uncertainties, and sign-off state.

Keep any "builds", "tests pass", "secure", or "production-ready" claim within the evidence actually collected, carrying the same qualifications as the detailed findings.

Add **Readiness Cost** using `synthesis/remediation-roadmap.md`, with the supported range or `Insufficient information`, known subtotal, exclusions, and unestimated work.

For due diligence, summarize support continuity, ownership cost, roadmap, supplier, IP, and data obligations, including missing business evidence.

Proposed targets and gates are not stakeholder-approved requirements until confirmed.

Incomplete required checks or unassigned verification ownership leave sign-off pending, regardless of the scorecard average.

The readiness statement names the complete readiness threshold and its authority - a `Ready` verdict means the readiness criteria are met under the stated evidence, never that every check passed or that production was verified.

**Narrative length**

The Executive Summary stays a summary - roughly 300 to 500 words of prose across its description, coverage and risk flags, and readiness paragraphs when the material allows.

It interprets the scorecard rather than repeating it:
dimension values live in Health Dashboard, never re-listed here.

### Immediate Actions

Under the `audit` style the section closes with a level-3 `### Immediate Actions` subsection - the immediate-action preview so Contents can link it directly.

It presents up to five existing recommendations drawn from Remediation Roadmap, selected by the report's priority order (`P1` before `P2`, then project and identifier order) and rendered as a compact index:

| Rec | Priority | Project | Recommendation |
|-----|----------|---------|----------------|

A single-project report omits the `Project` column.

One sentence under the table states the selection rule - for example `Preview lists the five highest-priority mandatory recommendations by roadmap priority` - and links the complete register `[Remediation Roadmap](#remediation-roadmap)`.

When more mandatory actions exist than the preview shows, say so explicitly - the preview is a preview, never a silent truncation.

The preview carries no new content: no owners, no dates, and no commitments that the roadmap records do not already state.

`audit (legacy)` reports have no Immediate Actions subsection.

## Changes Since Previous Audit

Include this section only when a previously created audit report was found during intake and confirmed as the re-audit baseline, per `synthesis/report-comparison.md`.

Omit it entirely for a first audit or a fresh audit.

Both are normal cases, so no omission note is needed in Scope Exclusions.

Open with a report reference table:

| Field            | Previous Report | Current Report |
|------------------|-----------------|----------------|
| File             | <path>          | <filename>     |
| Revision         | <revision>      | <revision>     |
| Date             | <date>          | <date>         |
| Detail level     | <level>         | <level>        |
| Evaluation scale | <scale>         | <scale>        |

When the previous report records no revision, show `1.0 (assumed)` in the Revision row.

When parameters differ between reports, state the difference in a paragraph below the table before comparing content, since a scale or detail-level change affects comparability.

When the previous report predates the current schema, read its field and column names through the legacy mapping in `synthesis/report-comparison.md` and name the rename as a capability change in this section.

When the report language is not English, apply the column header translations from the matching `translations/` file.

**Finding transitions**

Present a table of findings that changed remediation state or first appeared since the previous report:

| Finding | Previous | Current | Note               |
|---------|----------|---------|--------------------|
| FND-XXX | Open     | Closed  | <closing evidence> |
| FND-XXX | Open     | Open    | still reproduces   |
| FND-XXX | -        | New     | first reported     |

A previous finding that no longer reproduces stays in the table as `Closed` with the evidence that closes it, it is never silently dropped.

**Baseline calibration**

Immediately after the finding-transition table, write one short calibration note rendered from `calibration.reaudit_accuracy`.
State how many prior findings were reviewed and how many were confirmed, retracted, or unresolved.
Explain in one sentence that `confirmed` means independent evidence supports the original claim at the baseline, while `retracted` means evidence shows the claim did not hold there.
A verified closure without independent baseline evidence remains unresolved and never counts as confirmation.
Name every retraction with its evidence reference in the comparison detail.

**Score delta**

Present a per-dimension score comparison:

| Dimension | Previous | Current | Direction |
|-----------|----------|---------|-----------|
| <name>    | <score>  | <score> | Up        |

Direction uses `Up`, `Down`, or `Unchanged`.

When the evaluation scale changed between reports, mark the direction `Unknown` for affected dimensions instead of comparing raw numbers.

After the tables, write one paragraph per material change.

Summarize which findings moved state, which `RSK-XXX` risks were added or mitigated, and which category statuses changed.

Anchor every claim to a `FND-XXX`, `RSK-XXX`, or `EVD-XXX` in the current report.

**Rules**

- New findings keep their assigned `FND-XXX` IDs and appear as `New` in the transition table.
- Mark a comparison element `Unknown` when the previous report cannot supply it, do not guess.
- For multi-project reports, place the combined section after the condensed combined Executive Summary, give each compared project its own level-3 subsection, and qualify every identifier with the project identifier.
- Do not include plaintext secrets, passwords, or cryptographic keys in comparison text.
