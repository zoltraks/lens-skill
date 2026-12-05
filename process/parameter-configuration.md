# Parameter Configuration

## Purpose

> **Scope:** The audit parameter surfaces, their defaults, and the resolution rules applied before any audit begins

> **Key items:** core parameters table, the mandatory ask, automated resolution, output location and filename rules, re-audit parameters

Before beginning the audit, the agent runs the Parameter Configuration phase in `process/audit-workflow/parameter-phase.md` and MUST ask whether to accept defaults, configure options, or specify the operation to run.

Read the sections the task needs - grep the `## ` headings for the section map.

Defaults are:

| Parameter               | Default                                                                                                                                                                                                                                                                                                                      |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Report style            | a style named in the request, then the recovered previous style on re-audit - `audit` reorganized governance report (fallback default, `audit (legacy)` for the preserved metadata-first layout), `hunt` defect-hunt report (`hunt (legacy)` for the preserved verdict/domain layout), or `review` execution-register report |
| Report delivery         | File if `audit/` or `report/` exists under `docs/`, `document/`, or `doc/` - `review/` or `reviews/` for a review report - else Inline                                                                                                                                                                                       |
| Output location         | Resolved across `docs/`, `document/`, `doc/` roots or the repository root                                                                                                                                                                                                                                                    |
| Output filename         | `AUDIT-1.0.md` or language-specific revisioned name, `AUDIT-<revision>.md` on re-audit - `HUNT.md`/`REVIEW.md` for a first hunt/review                                                                                                                                                                                       |
| Report language         | Match the language of the user's request                                                                                                                                                                                                                                                                                     |
| Language output         | `pair` when the report language is not English or a previous report was a language pair, `single` when the request scopes to one language                                                                                                                                                                                    |
| Detail level            | Detailed                                                                                                                                                                                                                                                                                                                     |
| Evaluation scale        | 1-10 (options: 1-5, 1-3, Stars - count via follow-up)                                                                                                                                                                                                                                                                        |
| Improvement suggestions | Include with priorities (P1-P4 roadmap)                                                                                                                                                                                                                                                                                      |
| Trade-off analysis      | Standalone section + embedded into relevant findings                                                                                                                                                                                                                                                                         |
| Project layout          | `combined` (default) - groups every register into shared tables with a `Project` column; `separate` gives each project its own `##` block (multi-project only). The agent may ask this when intake confirms more than one project.                                                                                           |
| Descriptive mode        | Enabled - a Glossary section defines every acronym used and body occurrences link to it                                                                                                                                                                                                                                      |
| Evidence mode           | `Source only` (default, `source-only`), `Basic execution` (`executed-readonly`) analyzers, or `Full execution` (`executed-commands`) commissioned commands                                                                                                                                                                   |

When intake detected a runnable suite or build - test directories, CI configuration, or test scripts - the presented defaults summary annotates the `Evidence mode` row with a note such as `a runnable suite exists at <path>; Full execution could run it`.

The annotation is informational only - it adds no question surface, and automated runs keep the `source-only` default.

The agent MUST ask this question, MUST NOT skip it, and MUST wait for the user response before starting the audit - core configuration covers unresolved delivery, report-shape, and evidence-mode choices, while the remaining advanced parameters apply the defaults unless explicitly requested.

An automated or unattended request resolves intake gates to discovered or default answers and writes the report without asking per `process/audit-workflow/audit-intake.md`.
In a non-interactive request, present the configuration decision and wait for the user's reply per `process/decision-modes.md`.
Explicit parameter statements still take precedence.

Output location resolves under the audited root: `audit/` > `report/` > bare root across `docs/`, `document/`, `doc/` > repository root - a `report/` base descends into its style-matching `audit/` or `review/` subdirectory, a dedicated `review/` or `reviews/` directory wins for a review report, and a recorded version or date subdirectory pattern is reused.

The output filename carries the report revision:
`AUDIT-1.0.md` for a first audit or the language-specific revisioned name such as `AUDYT-1.0.md`.
The bare filename is the audit-style alternative, while a first hunt or review takes the bare `HUNT.md` / `REVIEW.md` stem with `HUNT-1.0.md` / `REVIEW-1.0.md` revisioned, a previous report gives the incremented revision - the last decimal component increments and carries on nine, so `1.0` becomes `1.1`, `1.9` becomes `2.0`, and `9.9` becomes `10.0` - and is never overwritten, a bare `<stem>.md` is renamed to its revisioned name first, and the agent confirms with the user before writing unless the run is automated.

If the user accepts defaults or says "bypass", apply the remaining routine configuration defaults. Required approvals remain pending.

On `Configure options` the agent asks the unresolved core parameter questions in `process/audit-workflow/parameter-phase.md`.

On `Specify operation` the gate resolves through the `operation-selection` surface in `process/audit-workflow/parameter-phase.md` - a full-audit default, the operations catalog, or a custom operation description.

Each prompt marks the default and ends with `Use default: <value>` and `Use defaults for all remaining questions` - when the request asks for parameters in JSON or another machine-readable format, or names `json` or `diagnostic` mode, apply `process/json-exchange.md` to every pending question surface.
A diagnostic, timing, verbose, or informational mode applies `process/operation-timing.md` to the operation's closing report.
A context usage, verbose, or diagnostic mode applies `process/context-usage.md` before it.
Non-English reports load the matching `translations/` file and apply every translation, style, and encoding rule.

## Rerunning An Audit

When the user asks to rerun, regenerate, or update an audit, or a previous report exists in the audited location, resolve the audit mode per `process/audit-workflow/audit-intake.md` and `synthesis/report-comparison.md`: re-audit, re-audit with changed parameters, or fresh audit.

The previous report is never overwritten - write the next revision-numbered file such as `AUDIT-1.1.md`, renaming a bare `<stem>.md` previous report to its revisioned name first.

A style named in the request takes precedence over the recovered previous style - asking for a general audit report after a `HUNT` report proposes `audit` - while an unnamed style keeps the recovered value as the proposed default.

## Evidence Parameters

Two advanced parameters govern what evidence may be touched.

They apply the defaults unless the request names them.

| Parameter               | Default                                              | What it controls                                                         |
|-------------------------|------------------------------------------------------|--------------------------------------------------------------------------|
| `evidence-exclusions`   | none                                                 | User-declared paths or patterns withheld from evidence gathering         |
| `dependency-advisories` | `off` under `source-only`, `on` under executed modes | Whether a commissioned advisory sweep may run or be fetched for the SBOM |

The `evidence-exclusions` lists paths, file names, or glob patterns the audit never opens, quotes, or summarizes - the canonical use is a prior report when the user asks for a fresh, independent audit.

Honored exclusions are recorded in the Auditing Methodology section, and every parallel scout brief repeats them per `process/parallel-execution.md`.

Excluding the previous report degrades a re-audit to a full audit - no baseline exists to diff against, and the report states the exclusion rather than a changes section.

The `dependency-advisories` permits the sweep only where the evidence mode allows it - `executed-readonly` for non-mutating scanners such as `npm audit` or `osv-scanner`, `executed-commands` for other commissioned commands, or an explicit web-fetch commission for public advisory data.

When a lockfile or dependency manifest exists and the evidence mode allows the sweep, the check-surface census per `references/check-surface.md` names the ecosystem's advisory command in the proposed commission set and `dependency-advisories` resolves `on` unless the request or the narrowed commission set declines it.

When the sweep runs, advisory IDs land in the SBOM `Advisory` column per `assessment/dependency-review.md`.

When it is `off`, declined, or the evidence mode disallows it, the column keeps its honest `Not checked` or `N` entries - freshness flags alone never claim advisory status, and a `source-only` audit never implies the sweep ran.
