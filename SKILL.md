---
name: lens-skill
description: >-
  Audits software by source inspection and produces evidence-based engineering reviews, findings,
  risk registers, and remediation roadmaps. Use when code quality, security, dependencies,
  release readiness, standards conformance, or project structure needs an audit, a defect hunt,
  or a review report. Not for implementing fixes or writing new code.
license: MIT
compatibility: >-
  Requires access to source files and the ability to write Markdown reports.
  Python 3.10+ is used for bundled tools. External sources and upstream checks require network
  access.
metadata:
  version: "3.4.4"
  author: Filip Golewski
---

# Software Audit Skill

> **Type:** Root router and taxonomy

> **Purpose:** Route software audit requests to the relevant procedure and require evidence for findings.

## Task Entry

| Request                        | First step                                                                                                                                                    |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bare activation                | Follow [activation](process/skill-activation.md) and wait for a task.                                                                                         |
| List capabilities              | Read the [operations catalog](process/operation-catalog.md).                                                                                                  |
| Perform a task                 | Choose the operation under [Operations](#operations).                                                                                                         |
| Develop this skill             | Follow [development](process/skill-development.md) and the [repository instructions](AGENTS.md).                                                              |
| Improvement mode               | Apply lessons from the work through this skill's maintenance rules.                                                                                           |
| Training mode                  | Apply on-the-fly adjustments in place - in this skill's own instruction documents, when the need surfaces, in the same change set.                            |
| Review a session               | Follow [session review](process/session-review.md).                                                                                                           |
| Timing                         | Follow [timing](process/operation-timing.md) only.                                                                                                            |
| Context usage                  | Follow [context usage](process/context-usage.md) only.                                                                                                        |
| Verbose                        | Follow [context usage](process/context-usage.md) and [timing](process/operation-timing.md).                                                                   |
| Diagnostic or debugging        | Follow [context usage](process/context-usage.md), [timing](process/operation-timing.md), and [JSON exchange](process/json-exchange.md) for pending questions. |
| JSON mode or questions in JSON | Follow [JSON exchange](process/json-exchange.md) for pending questions.                                                                                       |
| Working mode or update request | Run the [update check](process/skill-update.md) once per session.                                                                                             |

Resolve the operation and target first.
Read the selected procedure and its required resources as each phase begins.
Consult directory indexes to locate an unspecified resource.
Use the target repository's instructions for its artifacts.

Run a procedure's documented commands and check the results.
Read script source when reviewing, modifying, or diagnosing the script.
Resolve and present pending questions under [decision modes](process/decision-modes.md).

## Operations

| Request                                                              | Read first                                                                                         |
|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Audit software, hunt for defects, or review engineering or structure | [Audit workflow](process/audit-workflow.md) and [evaluation rules](principles/evaluation-rules.md) |
| Explain a subject or its observed engineering properties inline      | [Audit intake](process/audit-workflow/audit-intake.md), descriptive route                          |
| Reformat an existing audit report                                    | [Report reformat](process/report-reformat.md)                                                      |
| Compare or benchmark external audit reports                          | [Report benchmark](process/report-benchmark.md)                                                    |
| Transfer or adopt knowledge from a named source                      | [Knowledge transfer](process/knowledge-transfer.md)                                                |
| Prepare an audit prompt for another agent                            | [Audit request](process/audit-request.md)                                                          |
| Produce a project history dataset                                    | [History visualisation](process/history-visualisation.md)                                          |
| Update a prior history visualisation from its last version           | [History visualisation](process/history-visualisation.md), Continuation section                    |
| Compile a dataset into a history visualisation                       | [Visualisation build](process/visualisation-build.md)                                              |
| Feed external standards into this skill                              | [Stack feed](process/stack-feed.md)                                                                |
| List available agent instruction sets                                | [Instructions index](instructions/README.md)                                                       |
| Apply a named agent instruction set                                  | [Instructions index](instructions/README.md), then the named document                              |

For an audit, use the workflow's intake and parameter phase before assessing the subject.
Honor supplied parameters and the documented defaults bypass.
Read [report contract](process/report-contract.md) and [navigation](process/navigation-rules.md) before planning a report, then open the selected style and section rules from [report format](process/report-format.md).
From the report contract read `Every Report`, `Field Blocks`, `Token Casing`, `Scorecard And Overall Score`, and the resolved style's section only, plus `Multi-Project` when intake keeps more than one project. From the report format skip `Report Delivery And Parameter Configuration`, which the parameter phase already resolved, and read only the resolved detail level inside `Detail Level Configuration`.

## Resource Map

Each listed directory carries a `README.md` index naming its files with their load triggers - open the index when a phase needs a file the routed procedure does not name, never bulk-read a directory.

| Directory       | Role                            | Load                                                                                                                     |
|-----------------|---------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| `principles/`   | Rules of evaluation             | Every audit, hunt, or review - `principles/README.md`                                                                    |
| `process/`      | Audit process                   | The routed procedure and the phase files it names - `process/README.md`                                                  |
| `assessment/`   | Assessment categories           | Only files matching the system under audit, conditional files on their inclusion criteria - `assessment/README.md`       |
| `synthesis/`    | Findings and report assembly    | Report assembly - `synthesis/README.md`                                                                                  |
| `translations/` | Report languages                | Only when the report language is not English - `translations/README.md`                                                  |
| `references/`   | Lookup tables                   | Intake, assessment, and report writing when the stack or finding type requires - `references/README.md`                  |
| `instructions/` | Ready-to-use agent instructions | Only on demand - the list operation or a named instruction set, never during audit operations - `instructions/README.md` |
| `assets/`       | Bundled applications            | `assets/visualisation-shell.html` for the visualisation build, `assets/history-pipeline/` for the dataset run            |
| `scripts/`      | Report-production tooling       | `scripts/README.md` for tool classes, usage, and validation order                                                        |
| `tests/`        | Tool contract tests             | Skill maintenance only                                                                                                   |

Timing is armed by default on every operation - close the response with a separate paragraph carrying `<description> operation took <m:ss>`. Naming `no timing` or an equivalent opt-out disarms it for that request only.

The `context usage`, `verbose`, and `diagnostic` modes and development mode evaluate evidence and print qualifying context elements per [context usage](process/context-usage.md).

Scripts are report-production tooling, not analysis of the audited project - run them from the skill tree via `finalize-report.py --skill-root <path>`, or copy them into the audited repository's `work/` directory under a `.tmp.` name and remove the copies when done.

## Evaluation Prompts

- **`evals/evals.json`** - Behavioral regression prompts and expectations.

## Repository Files

These files govern the skill repository itself rather than audit production:

- **`AGENTS.md`** - Agent-facing entry point for repository authoring and maintenance.
- **`README.md`** - Human-facing overview, usage examples, and verification commands.
- **`docs/STYLE.md`** - Style rules for the skill's own documents.
- **`docs/MAINTENANCE.md`** - Repository structure, registration, and validation rules.
- **`docs/VERSIONING.md`** - Version numbering and release conventions.
- **`docs/CONTRIBUTING.md`** - Maintainer model and pre-merge validation expectations.
- **`docs/SECURITY.md`** - Private vulnerability reporting path and covered risks.

## Evidence And Decision Contract

The evidence and decision contract lives in [evidence contract](process/evidence-contract.md).
Load it before audit, review, scorecard, or report-planning work.

## Navigation Rules

The file-selection, section-placement, and report-construction rules live in `process/navigation-rules.md` - apply them to every report.
