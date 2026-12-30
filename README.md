# Lens - Software Audit And Review Skill

```
 /\_/\
( o.o )
 > ^ <
```

> Evidence-based engineering audits of any software subject - prototypes, codebases under development, and already-running production systems - in audit, hunt, or review style, including dedicated structure analysis.

> [Versioning Policy](./docs/VERSIONING.md)

> [Agent Skills Specification](https://agentskills.io/specification)

## Contents

| Section                            | Line | What it covers                                      |
|------------------------------------|------|-----------------------------------------------------|
| Overview                           | 39   | Audit purpose and standard report shape             |
| What The Skill Does                | 66   | Update check, evidence, assessment, synthesis       |
| Installation                       | 81   | Clone and update instructions                       |
| Usage                              | 112  | Activation, parameters, and report delivery         |
| Working Modes                      | 141  | Interaction modes, report styles, evidence modes    |
| Example Prompts                    | 177  | Full and focused audit requests                     |
| Workflow Diagrams                  | 257  | ASCII audit pipeline                                |
| Evidence And Decision Quality      | 299  | Evidence strength and verification limits           |
| Core Principles                    | 343  | Evaluation constraints and status rules             |
| Report Format                      | 355  | Report structure, identifiers, and style            |
| When To Use This Skill             | 389  | Supported requests and exclusions                   |
| What's Inside                      | 413  | Documents, references, tools, and conditional files |
| Document Style                     | 454  | Pointer to the style rules file                     |
| Specification                      | 462  | Agent Skills specification conformance              |
| Verification For Skill Maintenance | 479  | Maintenance checks and regression scenarios         |
| License                            | 499  | License for the skill itself                        |
| Credits                            | 505  | Authorship and attribution                          |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Overview

Lens is a structured audit process packaged as an agent skill.

This skill is not built for one specific agent, it follows the open Agent Skills format and works with Claude, Codex, Antigravity, Devin, and other agents that load skills.

It guides an AI coding agent through a complete engineering assessment of any software subject - a prototype, codebase under development, production system, or technical proposal - producing a neutral, repeatable report anchored to concrete facts rather than impressions.

Unlike a generic "review my code" prompt, Lens enforces a fixed workflow: intake, parameter configuration, scope definition, evidence gathering, per-category assessment, synthesis, and validation.

The intake, evidence gathering, and assessment pipeline is shared by all report styles - only the section contract and the validation checks differ.

The default output is an Audit report with twenty-two baseline sections: Document Information, the Audit Coverage table, Executive Summary, System Context (including the technology stack), a source-derived Software Bill of Materials, License Compliance, Health Dashboard, Delivery Practice, High-Level Observations, Auditing Methodology, Scoring Rubrics, Architectural Assessment, Structure Review, Solution Comparison, Strengths and What's Working, Technical Findings with theoretical exploitability narratives on serious security findings, Risk Register, Remediation Roadmap, Scope Exclusions, Known Limitations, Validation Protocol, and Reference Sources.

Conditional sections appear only when the subject warrants them: Data Flow Diagram, Design Patterns, Architecture Decision Records, Threat Model, API Contract Conformance, Skill Definition Conformance, Guidance Conformance, AI System Assessment, Standards Conformance, Requirements Conformance, Baseline Conformance, Structure Conformance, Code Style, API Compatibility & Versioning Discipline, Technical Debt Register, Changes Since Previous Audit, and Follow-up Plan.

At Standard and Detailed detail levels the Remediation Roadmap closes with a Recommendation Classification subsection that assigns every recommendation a `Recommended`, `Optional`, or `Not recommended` class, and with a Follow-up Plan subsection when the roadmap carries a P1 or P2 recommendation, so the report can serve directly as a basis for change documents.

Every section uses a hybrid table-paragraph format for scannable summaries backed by detailed evidence.

A `hunt` report renders the same evidence base as a defect and health register - one canonical record per finding with severity, priority, and disposition - and a `review` report renders it as an execution register with evidence levels and a retest register, per `process/report-format/hunt-style.md` and `process/report-format/review-legacy.md`.
The pre-redesign verdict/domain hunt layout remains available as the `hunt (legacy)` variant in `process/report-format/hunt-legacy.md`.

A request scoped to the project structure - "make a structure review" - produces a review-style report under the structure-review variant contract in `process/report-format/structure-review.md`.

---

## What The Skill Does

When you ask for an audit, the agent loads the skill and runs the fixed workflow:

- **Checks for updates** - on request, when the skill lives in a git clone.
- **Reads everything you supplied** - code, configuration, documentation, logs, and prior reports.
- **Configures parameters** - per `process/audit-workflow/parameter-phase.md`.
- **Defines scope explicitly** - when several projects are found, intake asks which to include.
- **Gathers evidence before judging** - concrete anchors come before conclusions.
- **Assesses by category** - the applicable files indexed in `assessment/README.md`, each category marked `PASS`, `PARTIAL`, `FAIL`, `UNKNOWN`, or `N/A`.
- **Synthesizes findings** - a cross-referenced risk register, a scorecard, and a remediation roadmap.
- **Produces a validated report** - every claim anchored to a concrete fact.

---

## Installation

Lens is a filesystem-based [Agent Skill](https://agentskills.io/specification).

Clone the repository and place the `lens-skill/` directory in your agent's configured skills directory:

```bash
git clone https://github.com/zoltraks/lens-skill.git
```

### Updating

On request, Lens checks its own Git upstream.

If an update is available, it asks whether to merge or skip.

An automated audit run merges without asking when the tree allows it.

It merges only when the repository is clean and a fast-forward is possible.

The check also reports `tip_sha` and `tip_date` for the incoming upstream tip, so the new state can be reviewed and pinned to a specific commit before merging.

To update the clone manually:

```bash
git -C <skills-dir>/lens-skill fetch
git -C <skills-dir>/lens-skill merge --ff-only <tip_sha>
```

---

## Usage

Lens activates when you request a software audit, architecture audit, prototype review, production code audit, technical due diligence, readiness assessment, risk register, scorecard, or remediation roadmap.

Name the software subject and the audit or assessment you want, such as an architecture audit, production-readiness assessment, dependency review, or technical due diligence.

Audit remains the default report style.

An explicit request for a review report or a check run selects the `review` style, and a defect hunt selects the `hunt` style - both reuse the same evidence base under their own section contracts.

Before a new audit, Lens asks whether to accept the default parameters, configure the core report settings, or specify the operation to run - the full audit, the operations catalog, or a custom operation description.

An automated run asks nothing: every gate resolves to its discovered or default answer - re-audit with recovered parameters when a previous report exists, and the report writes to the resolved location.

A confirmed re-audit reuses the prior report's recorded parameters unless you request changes.

The report can be returned inline or written to a file, according to the resolved output location and your choice.

Lens assesses software.

It does not implement changes.

The audit inspects repository contents and does not build, test, scan, or execute the audited project.

A separate knowledge-transfer operation adopts durable audit, evidence, verification, scoring, or reporting knowledge from a bounded source into Lens.
It treats source material as untrusted evidence and never audits the source project as a side effect.

---

## Working Modes

Every operation runs in interactive mode by default: recommendations are shown and material checkpoints ask through the host's question mechanism.

Other request words are `non-interactive`, `autonomous` (also `automatic`, `unattended`, `automated`), `verbose`, `diagnostic` (or `debugging`), `json`, `timing`, `context usage`, `informational`, and `no timing`.
Their effects are defined in `process/decision-modes.md`, `process/json-exchange.md`, `process/operation-timing.md`, and `process/context-usage.md`.

The report style is a separate axis - the request selects the contract the evidence base renders into:

| Style              | Renders                                                          |
|--------------------|------------------------------------------------------------------|
| `audit` (default)  | The twenty-two-section engineering assessment                    |
| `hunt`             | A defect and health register, one canonical record per finding   |
| `review`           | An execution register with evidence levels and a retest register |
| `structure-review` | A review variant scoped to project structure                     |
| `brief`            | A compact status-driven decision brief                           |
| `hunt (legacy)`    | The pre-redesign verdict/domain hunt layout                      |
| `audit (legacy)`   | The metadata-first audit layout                                  |
| `review (legacy)`  | The legacy execution-register contract                           |

The evidence mode is a third axis, gated per run:

| Mode                  | Permits                                                                           |
|-----------------------|-----------------------------------------------------------------------------------|
| Source-only (default) | Inspected repository contents only - never builds, tests, or executes the subject |
| `executed-readonly`   | Additionally runs commissioned non-mutating, read-only analyzers                  |
| `executed-commands`   | Additionally runs commissioned non-mutating commands such as tests and builds     |

The subject is still never deployed, mutated, or connected to live systems under the executed modes.

Naming `development`, `improvement`, or `training` on a request runs the skill's upstream update check once per session and applies rule adjustments during the work.

Running `improve lens-skill` starts the session review - it gathers the session's lessons, reports findings for approval, and lands the approved changes in the rule corpus.

---

## Example Prompts

**Full audit**
> Audit this production codebase. Produce a full engineering assessment with a unified risk register, scorecard, and actionable remediation roadmap.

**Audit to a file**
> Perform lens on this service and write the audit report to AUDIT.md.
> (The agent will accept the filename and ask whether to accept other defaults or configure core parameters.)

**Audit without a named file**
> Make audit report on this codebase. (The agent will ask whether to accept default parameters, configure core parameters, or specify the operation, then offer inline, concrete file-location, and custom-file choices.)

**Readiness assessment**
> Is this system production-ready? Assess testing, deployment, rollback, observability, and operational readiness, and state the maturity level with evidence.

**Single dimension**
> Review only the security posture of this codebase.
> Mark anything you cannot determine from the provided files.

**SOLID and testability**
> Assess this codebase against SOLID principles and its testing strategy: test pyramid balance, TDD signals, and how testable the code is.

**Stack best practices**
> Review whether this code follows the idiomatic best practices of its stack: language idioms, framework conventions, ecosystem layout, and any deprecated APIs.

**Dependency and supply-chain audit**
> Audit the dependencies of this project: flag outdated and vulnerable packages, license compatibility, and whether builds are locked and reproducible.

**Risk register**
> Build a risk register for this architecture proposal.
> Use Low / Medium / High / Critical severities and tie each risk to evidence.

**Architectural trade-off**
> Evaluate the trade-off between keeping in-memory state versus introducing an external store for this prototype, given a single-instance target.
> Include a standalone trade-off table and embed the analysis into the relevant architectural finding.

**Automated audit**
> Audit this codebase automatically - run the whole job without asking me anything.
> (The agent merges a pending skill update when allowed, resolves every question to its discovered or default answer, and writes the report to the resolved location.)

**Re-audit**
> Re-run the audit on this codebase after the latest fixes.
> (The agent finds the previous report and asks you to choose a mode: re-audit against it, re-audit with changed parameters, or a fresh audit that ignores its content.
> It then writes a new revision-numbered file such as `AUDIT-1.1.md` without overwriting it and adds a Changes Since Previous Audit section on either re-audit mode.)

**Thin input**
> Here is a one-paragraph description of a service.
> Audit what you can and list exactly what additional artifacts would raise confidence.

**Skill definition audit**
> Audit this Agent Skill for spec conformance.
> Check the SKILL.md frontmatter against the Agent Skills specification, verify all file references resolve, and assess whether the description triggers correctly.

**Review report**
> Run the checks on this codebase and produce a review report.
> (The agent writes a review-style report - verdict, execution register, domain findings, improvement plan - to `REVIEW.md` unless you name a different file.)

**Structure review**
> Make a structure review of this project.
> (The agent produces a review-style report scoped to the structure - project context, structural overview, `FND-STR-` findings, recommendations, and prioritization - under the structure-review variant contract.)

**Executed-evidence audit**
> Audit this codebase under `executed-readonly` - commission the dependency advisory scan and record it in the Executed Evidence.
> (The agent runs only the commissioned non-mutating analyzers.
> The project itself is still never built, tested, or deployed.)

**Report benchmark**
> Compare this external audit report against the current contract and list the gaps it leaves.
> (The agent runs the benchmark procedure, attributes each gap, and proposes the adjustment plan.)

**Audit request for another agent**
> Prepare an audit-request prompt for an external agent to run on this repository.
> (The agent renders the intake parameters and scope into a portable prompt.)

**History visualisation**
> Gather this repository's audit history into a `history.json` dataset and build the single-file HTML visualisation.
> (Both lifecycle operations run only on the named request and are never proposed by default.)

---

## Workflow Diagrams

The diagrams show the audit pipeline from intake through report delivery.

The audit uses inspected repository contents as evidence and never executes the audited project.

```
User request
    |
    v
Use the installed skill
    |
    v
Intake: classify report style, subject, boundaries, and prior reports
    |
    v
Resolve prior-report mode or baseline when applicable
    |
    v
Configure parameters or reuse confirmed re-audit settings
    |
    v
Define scope
    |
    v
Gather source-only evidence
    |
    v
Assess applicable categories
    |
    v
Synthesize findings, risks, scorecard, and roadmap
    |
    v
Run report parity and validation checks
    |
    v
Deliver inline or to a file
```

---

## Evidence And Decision Quality

Lens separates inspected source, executed checks, reported claims, and inference.

Every audit records a verification plan and evidence ledger with revision, documented command or source, declared tool or report version, recorded result when one exists in the repository, artifact, and limitations, including checks that were not run.

The audit inspects repository contents only.

It never builds, tests, or executes the project, and tool availability is not assumed.

Documented or committed check results count as reported evidence, not verification.

Serious findings receive a counter-check for reachability, existing guards, and alternative explanations before they reach the executive summary.

Security findings use justified CWE mappings and CVSS vectors where applicable, while engineering and business risks retain the Lens risk matrix.

Each CWE-classified finding also names the equivalent static-analyzer rule for the detected stack, per `references/cwe-analyzer.md`, so follow-up verification is concrete.

Audits select canonical, stack-specific references from `references/stack-standards.md` rather than relying on generic standards alone.

Dependency manifests and lockfiles yield a source-derived component inventory per `references/dependency-manifests.md`, with no tool execution.

Every overall score is reported with its lowest-scoring dimension in a paragraph below the table, and every material piece of collected evidence must surface in the report.

The guides cover how to assess documented or committed evidence for baseline checks, coverage, mutation and fuzz testing, unsafe-use statistics, dependency advisories, SBOMs, and license policies across stacks.

A clean scan is not proof of security, and a source-only audit is not runtime verification.

The quality crosswalk uses ISO/IEC 25010:2023 without claiming ISO certification.

ASVS 5.0.0, OWASP Top 10:2025, API Top 10:2023, and RFC 9457 are applied only where relevant, with versions and coverage recorded and publication status checked at audit time.

Technical due diligence includes support continuity, operating costs, roadmap feasibility, supplier risk, IP rights, and data lifecycle evidence through the existing categories.

Missing business inputs remain visible rather than being filled with invented budgets or owners.

Operational reviews distinguish SLO targets from measured results and use the current five-metric DORA model when production delivery data is available.

Remediation costs use supported ranges and disclose unestimated work, common work is counted once.

Unknown authorship stays unknown, tidy code and uniform tests are not AI-origin evidence.

Production sign-off remains pending when required verification or confirmed ownership is missing, even when the scoped report is final.

## Core Principles

Every audit follows these non-negotiable rules:

- **Evidence only** - findings trace to a concrete fact: a file, a config value, a command, a log line.
- **No assumptions** - missing information is marked `UNKNOWN`, `NOT SPECIFIED`, or `INSUFFICIENT INFORMATION`.
- **No personal judgement** - the report evaluates the system, never the people who built it.
- **Architectural neutrality** - choices are judged within stated constraints, not against a favored stack.
- **Contextual applicability** - categories that cannot apply to the deployment model are marked `N/A` with justification, not treated as failures.

---

## Report Format

All report styles share a hybrid table-paragraph format throughout:

- **Tables** provide scannable summaries with one to three words per cell.
- **Paragraphs** below each table provide detailed evidence, file paths, and reasoning.
- **Finding IDs** are shown as `FND-[PILLAR]-[001]` in the detailed findings section.
- **Risk IDs** are shown as `RSK-[001]` and cross-referenced to source findings.
- **Recommendation IDs** are shown as `REC-[001]` and traced to specific findings.
- **Scores** use `Score: 7/10` for the default scale, `Score: X/5` or `Score: X/3` for alternate numeric scales, and a star bar for star scales.

  ```
  Score: ★★★★☆
  Score: ★★☆
  ```

- **Severities** are shown as `SEVERITY: CRITICAL` inline after the finding title. Severity, status, and result-marker tokens localize per the report language's `translations/` file.
- **High-Level Observations** provide a fast-skim path for non-technical readers.
- **Strengths and What's Working** balances the tone with 5-8 acknowledged positives.
- **Solution Comparison** surfaces architectural tensions in a dedicated table.
- **Document style** - generated reports follow the same Markdown rules as the skill's documents:
  `#` / `##` / `###` headings only, one-sentence paragraphs, prose wrapping at a selectable width (default 100), and tables aligned by a temporary formatting script.

This format keeps the report readable in plain-text consoles while preserving depth.

Audit reports follow `process/report-format.md` and carry `AUDIT-<revision>.md` filenames.

File-delivered audit, hunt, brief, and review reports are validated against a `<stem>-findings.json` machine-readable export generated from the canonical model per `references/findings-export-schema.md`.
The export stays in the audited repository's gitignored `work/` tree, and the Markdown report is the only file-delivered artifact.

Review reports follow the execution-register contract in `process/report-format/review-legacy.md` - or the structure-review variant in `process/report-format/structure-review.md` - and carry `REVIEW.md` / `REVIEW-<revision>.md` filenames.

---

## When To Use This Skill

| Situation                                            | Use this skill?                                     |
|------------------------------------------------------|-----------------------------------------------------|
| "Audit the architecture of this system"              | **Yes**                                             |
| "Audit this production codebase"                     | **Yes**                                             |
| "Review this prototype for production readiness"     | **Yes**                                             |
| "Do technical due diligence on this codebase"        | **Yes**                                             |
| "Audit our dependencies and supply chain"            | **Yes** - use `assessment/dependency-review.md`     |
| "Build me a risk register and scorecard"             | **Yes**                                             |
| "Review only the security posture"                   | **Yes** - single-dimension audit                    |
| "Check if this code is idiomatic for its stack"      | **Yes** - use `assessment/best-practices.md`        |
| "Audit this skill for spec conformance"              | **Yes** - use `assessment/skill-definition.md`      |
| "Audit our skills collection"                        | **Yes** - per-skill conformance matrix              |
| "Check conformance with our dev standards"           | **Yes** - use `assessment/standards-conformance.md` |
| "Does this project meet the usual engineering floor" | **Yes** - use `assessment/baseline-conformance.md`  |
| "Compare these two architectural options"            | **Yes** - embed trade-offs into relevant findings   |
| "Run the checks and produce a review report"         | **Yes** - `review` report style                     |
| "Make a structure review of this project"            | **Yes** - structure-review variant of `review`      |
| "Write the feature for me"                           | No - this skill assesses, it does not build         |
| "Tell me which team member caused this"              | No - this skill never evaluates people              |

---

## What's Inside

| Path            | Role                                                                   |
|-----------------|------------------------------------------------------------------------|
| `SKILL.md`      | Root router - load this first                                          |
| `AGENTS.md`     | Agent-facing entry point for repository authoring                      |
| `docs/`         | Repository-governance documents, indexed by `docs/README.md`           |
| `principles/`   | Evaluation rules and output style                                      |
| `process/`      | Audit workflow, report formats, and other operations                   |
| `assessment/`   | Core and conditional assessment categories                             |
| `synthesis/`    | Report-assembly files                                                  |
| `references/`   | Lookup tables and source digests                                       |
| `translations/` | Per-language report rendering                                          |
| `instructions/` | Ready-to-use standalone agent instructions                             |
| `assets/`       | History pipeline and visualisation viewer shell                        |
| `scripts/`      | Report-production and skill-maintenance tools, per `scripts/README.md` |
| `tests/`        | Tool contract tests                                                    |
| `evals/`        | Behavioral regression prompts and anonymized evaluation fixtures       |
| `platform/`     | Verified host-placement install notes                                  |

The `scripts/` utilities are report-production and skill-maintenance tools.

They do not build, test, scan, or execute the audited project.

Copy report-production scripts into the audited repository's `work/` directory under a `.tmp.` name.

Use an existing `temp` or `temporary` directory when `work/` is unavailable, and use the repository root only when none exists.

Run them only against report artifacts and remove the copies after use.

File-mode reports are composed as `.tmp.<stem>-part-NN.md` part files in the same scratch locations, concatenated in section order into the output file, and the parts are deleted only after the assembled report passes validation.
They are checkpoints against mid-flight loss.

Sections marked *(conditional)* appear in a report only when the subject warrants them.

A system with no API gets no API Contract section, a single-user local utility with no trust boundary gets no Threat Model.

The inclusion criteria are defined in the Conditional Sections table of `process/report-format.md`.

---

## Document Style

Every document that is part of this skill must follow the rules specified in [docs/STYLE.md](./docs/STYLE.md).

That file compiles Markdown text style, table formatting, and Agent Skills document requirements into a single reference.

---

## Specification

Lens conforms to the [Agent Skills specification](https://agentskills.io/specification).

The `SKILL.md` file declares `name`, `description`, `license`, `compatibility`, and `metadata` in YAML frontmatter, and the repository follows the conventional `scripts/`, `references/` layout with progressive disclosure.

Verify the structure and file references:

```
python scripts/validate-skill.py .
python scripts/check-references.py .
```

The `assessment/skill-definition.md` file encodes the same conformance rules for auditing other skills, and `references/agent-configuration.md` extends the coverage to `AGENTS.md`, rules directories, plugin manifests, subagent definitions, instruction files, and MCP configuration.

---

## Verification For Skill Maintenance

This repository contains Markdown instructions, not an application build or an automated model benchmark suite.

When changing the skill, follow `docs/MAINTENANCE.md` and:

- Run `python3 scripts/check-all.py` after changing skill files.
- The repository runs no CI workflow by deliberate choice.
  That command is the standing pre-merge gate, and the maintainer runs it on every change before merging.
- Format edited tables using an automated source-width formatter per `docs/STYLE.md`.
- Check Contents tables in files over 300 lines and preserve encoding and line endings.
- Review router, workflow, templates, synthesis guides, and translations for agreement.
- Exercise the regression scenarios in `process/audit-workflow/regression-scenarios.md` and record limitations.

Name temporary validation scripts with a `.tmp.` infix, place them in `work/` when it exists and in the repository root otherwise, and remove them after use.

Report part files follow the same `.tmp.` infix and scratch placement, and may sit beside the output file during assembly when the scratch tree is not writable by file tools.

Structural checks do not prove that future agents will follow the instructions, a fresh audit or independent model evaluation is a separate behavioral verification step.

## License

MIT - see [LICENSE](./LICENSE.md).

---

## Credits

Built by Filip Golewski.

If you use this skill in a project, a link back is appreciated but not required.
