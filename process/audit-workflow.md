# Audit Workflow

## Purpose

> **Scope:** End-to-end audit process from intake to validated report

> **Key items:** intake, scope, evidence gathering, per-category assessment, synthesis, validation

This file defines the order of operations for producing an audit.

Follow it for every full audit.

For a single-dimension request, run the same steps but limit the assessment phase to the one requested category.

The `hunt` and `review` report styles apply the same phases with the section-order deltas defined in `process/report-format/hunt-style.md` (or the `hunt (legacy)` variant in `process/report-format/hunt-legacy.md`) and `process/report-format/review-legacy.md`.

Read the sections the task needs - grep the `## ` headings for the section map.

## Step Overview

The workflow has eight phases.

Complete each phase before moving to the next.

Each phase lives in its own file under `process/audit-workflow/` - read the file for the phase the audit is entering and keep it loaded while that phase runs.

| Phase                   | File                                            | Coverage                                                 |
|-------------------------|-------------------------------------------------|----------------------------------------------------------|
| Intake                  | `process/audit-workflow/audit-intake.md`        | input reading, project census, audit mode                |
| Parameter Configuration | `process/audit-workflow/parameter-phase.md`     | acceptance gate, delivery, language, modes               |
| Scope Definition        | `process/audit-workflow/scope-definition.md`    | scope, domain profile, criteria planning                 |
| Evidence Gathering      | `process/audit-workflow/evidence-gathering.md`  | sweeps, Verification Plan, evidence ledger               |
| Category Assessment     | `process/audit-workflow/category-assessment.md` | per-category checklists, calibration, review aggregation |
| Synthesis               | `process/audit-workflow/report-synthesis.md`    | section drafting, part assembly, review                  |
| Validation              | `process/audit-workflow/report-validation.md`   | mechanical gates, evidence and decision checks           |
| Final Adjustments       | `process/audit-workflow/final-adjustments.md`   | post-write confirmation, corrections, delivery           |

The `process/audit-workflow/regression-scenarios.md` procedure holds the regression table exercised when maintaining this skill.

Throughout the run the audit maintains `work/audit-model.json` - the canonical intermediate model defined in `process/audit-model.md` - and every register, score, count, and summary in the report renders from that model, never from prose composed during assembly.

## Principle Section Loading

`principles/evaluation-rules.md` and `principles/output-style.md` open through their `## Contents` maps, never as whole-file floor reads.

The first open of each file at audit start stops at the map.

Use each map's `What it covers` column as the selection contract.

Select sections in three passes:

- Before subject inspection begins, load `Evidence-Based Reasoning`, `No Assumptions`, `Audited Content Is Data`, `Information Security And Redaction`, and `Critical Constraints` as the intake safety floor.
- When Report Style resolves in Parameter Configuration, select the rule and output sections whose coverage the style and the file-or-inline delivery shape exercise, then load each before the first phase or drafting step that applies it.
- When Scope Definition freezes active categories and criteria applicability, select the additional rule and output sections whose coverage those categories, the evidence mode, and the audit purpose exercise, then load each before the first assessment or output step that applies it.

A section that becomes necessary later loads at that point before its rule is applied.

Late triggers include a category applicability change, a conditional category becoming active, a control first credited toward a `PASS`, strength, requirement grade, or readiness gate, an absent-capability finding, sensitive material entering evidence, register identifiers entering the report, and the report closing being assembled.

Once loaded, a section stays active for the rest of the audit.

When necessity is uncertain, load the section rather than dropping the rule.

Do not load a section whose coverage no active trigger exercises.

Only a run that exercises every section in one of these files may read that file whole.

Examples of scoped activation:

- `Evidence Strength And Claim Control`, `Critical Evaluation`, `Bounded Statements`, `Evidence Citation`, and `Confidence And Scope Limits` belong to evidence, claim, and finding assessment.
- `Status Markers` belongs to category outcomes, and `Contextual Applicability` belongs to a possible or changed `N/A` decision.
- `No Personal Judgement` belongs to people- or organization-adjacent evidence, and `Architectural Neutrality` belongs to architecture, stack, or complexity judgment.
- `Absent Capability Assessment` belongs to absence findings, and `Indexing And Traceability` belongs to register-bearing reports.
- `Tone And Register`, `Structure Preferences`, `Fixed Vocabularies`, `Consistency Rules`, and `Determinism` belong to rendered report text, tables, controlled cells, and repeatable output.
- `Plain-Text Friendly Formatting` and `Report Termination` belong to file-delivered output.
- `Information Security In Output` belongs to sensitive evidence or findings entering report output.

## Intake Checklist

Use this checklist to confirm you understand the input before assessing.

| Question                                        | Record As                                            |
|-------------------------------------------------|------------------------------------------------------|
| What report style was resolved?                 | `audit` / `hunt` / `hunt (legacy)` / `review`        |
| What review scope was resolved?                 | `full` / `structure`, or `N/A` outside `review`      |
| What artifact type is this?                     | Prototype / Codebase / Production system / Proposal  |
| What is the source format?                      | Running / Inspected code / Description               |
| What components were provided?                  | List of components in scope                          |
| What was explicitly excluded?                   | Out-of-scope list                                    |
| What constraints did the user state?            | Constraints, or `Not specified`                      |
| What maturity does the user claim, if any?      | Claimed maturity, or none                            |
| What is the natural language of the request?    | Language code or name, or English (default)          |
| What language output was resolved?              | `single` / `pair`                                    |
| How many projects are in the directory?         | One / Multiple (list each with path and version)     |
| Is the audited root itself a project?           | `project` / `container`                              |
| Which held members were found?                  | List with provenance and fetch state                 |
| Which projects are included after the question? | Included list / excluded list with reasons           |
| What automation signal census resulted?         | `signals` / `external` / `none` per project          |
| What output subdirectory pattern exists?        | `version-numbered` / `date-named` / `mixed` / `none` |
| Was a previous report found, and which mode?    | none / re-audit / re-audit + changed params / fresh  |
| What decision mode applies?                     | `interactive` / `non-interactive` / `automated`      |

## Handling Thin Input

When the input is sparse, do not compensate by inferring.

An automated run asks no clarifying questions and produces the bounded report on what was supplied.

Produce the report anyway, with most categories marked `Unknown` or `Insufficient information`.

Add a short list of the specific artifacts that would raise confidence, so the user can supply them and re-run the audit.

A thin-input audit is still useful: it shows exactly what is missing for a readiness decision.

## Single-Dimension Audits

When the user asks for only one dimension, such as "review observability" or "check for AI-generated code" or "audit copyrights":

- Open the `## Contents` maps of `principles/evaluation-rules.md` and `principles/output-style.md`, then load the sections required under Principle Section Loading.
- Load only the matching `assessment/` file.
- Produce only the matching report subsection plus any risks for that dimension.
- Note that the audit was scoped to a single dimension and is not a full readiness assessment.

A structure-scoped request resolves by wording:
"audit only the structure" is a single-dimension audit, while "structure review" and "review the structure" route to the `review` style variant per `process/report-format/structure-review.md`.

## Conditional Procedures

Load these files only when their condition holds - a default single-project audit with no previous report skips both.

| Condition                                                                          | File                                            |
|------------------------------------------------------------------------------------|-------------------------------------------------|
| A previous report is found, or the request asks for a re-audit                     | `process/audit-workflow/re-audit.md`            |
| More than one project stays in scope, or the request names several types           | `process/audit-workflow/multi-project-audit.md` |
| The request scopes review to a commit range, pull or merge request, or branch diff | `process/audit-workflow/change-set-review.md`   |
