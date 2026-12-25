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
| Installation                       | 129  | Clone and update instructions                       |
| Usage                              | 160  | Activation, parameters, and report delivery         |
| Working Modes                      | 189  | Interaction modes, report styles, evidence modes    |
| Example Prompts                    | 239  | Full and focused audit requests                     |
| Workflow Diagrams                  | 319  | ASCII and Mermaid audit pipelines                   |
| Evidence And Decision Quality      | 379  | Evidence strength and verification limits           |
| Core Principles                    | 423  | Evaluation constraints and status rules             |
| Report Format                      | 435  | Report structure, identifiers, and style            |
| When To Use This Skill             | 466  | Supported requests and exclusions                   |
| What's Inside                      | 490  | Documents, references, tools, and conditional files |
| Document Style                     | 721  | Pointer to the style rules file                     |
| Specification                      | 729  | Agent Skills specification conformance              |
| Verification For Skill Maintenance | 746  | Maintenance checks and regression scenarios         |
| License                            | 767  | License for the skill itself                        |
| Credits                            | 773  | Authorship and attribution                          |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Overview

Lens is a structured audit process packaged as an agent skill.

This skill is not built for one specific agent, it follows the open Agent Skills format and works with Claude, Codex, Antigravity, Devin, and other agents that load skills.

It guides an AI coding agent through a complete engineering assessment of any software subject - a prototype, codebase under development, production system, or technical proposal - producing a neutral, repeatable report anchored to concrete facts rather than impressions.

Unlike a generic "review my code" prompt, Lens enforces a fixed workflow: intake, parameter configuration, scope definition, evidence gathering, per-category assessment, synthesis, and validation.

The intake, evidence gathering, and assessment pipeline is shared by all report styles - only the section contract and the validation checks differ.

The default output is an Audit report with twenty-two baseline sections: Document Information, the Audit Coverage table, Executive Summary, System Context (including the technology stack), a source-derived Software Bill of Materials, License Compliance, Health Dashboard, Delivery Practice, High-Level Observations, Auditing Methodology, Scoring Rubrics, Architectural Assessment, Structure Review, Solution Comparison, Strengths and What's Working, Technical Findings with theoretical exploitability narratives on serious security findings, Risk Register, Remediation Roadmap, Scope Exclusions, Known Limitations, Validation Protocol, and Reference Sources.

Conditional sections appear only when the subject warrants them: Data Flow Diagram, Design Patterns, Architecture Decision Records, Threat Model, API Contract Conformance, Skill Definition Conformance, Guidance Conformance, AI System Assessment, Standards Conformance, Baseline Conformance, Structure Conformance, Code Style, API Compatibility & Versioning Discipline, Technical Debt Register, Changes Since Previous Audit, and Follow-up Plan.

At Standard and Detailed detail levels the Remediation Roadmap closes with a Recommendation Classification subsection that assigns every recommendation a `Recommended`, `Optional`, or `Not recommended` class, and with a Follow-up Plan subsection when the roadmap carries a P1 or P2 recommendation, so the report can serve directly as a basis for change documents.

Every section uses a hybrid table-paragraph format for scannable summaries backed by detailed evidence.

A `hunt` report renders the same evidence base as a defect and health register - one canonical record per finding with severity, priority, and disposition - and a `review` report renders it as an execution register with evidence levels and a retest register, per `process/report-format/hunt-style.md` and `process/report-format/review-legacy.md`.
The pre-redesign verdict/domain hunt layout remains available as the `hunt (legacy)` variant in `process/report-format/hunt-legacy.md`.

A request scoped to the project structure - "make a structure review" - produces a review-style report under the structure-review variant contract in `process/report-format/structure-review.md`.

---

## What The Skill Does

When you ask for an audit, the agent loads the skill and performs the following:

**Checks for updates**

On request, the agent checks the skill's own Git upstream and offers to merge incoming commits before starting, when the skill lives in a git clone.

**Reads everything you supplied**

Code, configuration, documentation, logs, and prior reports.

It identifies the artifact type (prototype, codebase, production system, or proposal) and records the source format.

**Configures parameters**

Asks whether to accept default parameters or configure the core report parameters.

An automated or unattended request resolves it to discovered or default answers.
A non-interactive request presents the choices and waits for a reply without opening a host prompt.

Detail level defaults to `Detailed`, improvement suggestions default to a prioritized roadmap, trade-off analysis defaults to a standalone section with embedded reasoning, and descriptive mode defaults to enabled, adding a `Glossary` section that indexes every abbreviation used, describes selected terms in depth, and is linked from every acronym occurrence in the report.

Advanced parameters can still be changed when explicitly specified.

When the request asks for machine-readable parameters, every pending intake question emits as a JSON parameter document per `process/json-exchange.md` - under a `json` or `diagnostic` request the document is emitted first, then the question menus still run, and `verbose` alone never emits it.

**Defines scope explicitly**

Lists what is in scope and what is excluded.

When several projects are found, intake asks a confirmation question listing every project, with authored work checked by default and externally installed directories such as vendored skills listed unchecked.

Marks unstated constraints as `NOT SPECIFIED` rather than assuming industry norms.

**Gathers evidence before judging**

Collects concrete anchors - file paths, config keys, documented commands, pipeline steps - before forming conclusions.

Separates collection from judgment to avoid confirmation bias.

The analysis never builds, tests, or executes the project.

**Assesses across 19 categories**

Testing, design principles, code quality, stack best practices, dependencies, deployment, rollback, maintainability, structure and organization, change management, documentation, non-functional requirements, security, compliance, observability, error handling, operational readiness, AI-generated code detection and provenance, and copyrights and originality.

Each category receives one of five statuses: `PASS`, `PARTIAL`, `FAIL`, `UNKNOWN`, or `N/A`.

A conditional eighth pillar, API Compatibility & Versioning Discipline, applies when the subject is a reusable library or package.

**Synthesizes findings**

Builds a unified risk register with bidirectional cross-referencing to findings, a 1-10 scorecard from category findings, and an actionable remediation roadmap with prioritized impact-vs-effort tracking.

Optional scales are `1-5`, `1-3`, `5 stars`, and `3 stars`.

**Produces a validated report**

Re-checks every finding against the evaluation rules: no assumptions, no personal judgment, no emotional language, every claim anchored to a concrete fact.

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

| Mode                  | Request words                                        | Effect                                                                                                      |
|-----------------------|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Interactive (default) | -                                                    | Recommendations shown, material decisions ask                                                               |
| Non-interactive       | `non-interactive`                                    | Presents pending decisions in prose or JSON and awaits a reply without opening a host prompt                |
| Autonomous            | `autonomous`, `automatic`, `unattended`, `automated` | Gates resolve to the discovered or default answer, recorded in a `Decisions:` list                          |
| Verbose               | `verbose`                                            | Full option menus and rationale reported, evidence-gated context report, operations table, no JSON document |
| Diagnostic            | `diagnostic`, `debugging`                            | Same as verbose, plus the JSON parameter document on pending surfaces                                       |
| JSON                  | `json`, `JSON mode`                                  | Formats pending decisions as JSON. Interactive prompts still run                                            |
| Timing                | `timing`                                             | The operations table, without the JSON parameter document                                                   |
| Context usage         | `context usage`                                      | Evidence-gated context-in-use line and summary table, without the JSON parameter document                   |
| Informational         | `informational`                                      | The elapsed-time report alone                                                                               |
| Timing opt-out        | `no timing`                                          | Disarms the timing report for that request                                                                  |

Timing is armed by default on every operation, and a `verbose`, `diagnostic`, or `timing` request closes with an operations table.

The `context usage`, `verbose`, and `diagnostic` modes and development mode evaluate the context evidence and print any qualifying context-in-use line and context summary table, per `process/context-usage.md`.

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

### ASCII Workflow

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

### Mermaid Workflow

```mermaid
flowchart TD
    A[User request] --> B[Use the installed skill]
    B --> C[Intake: classify report style, subject, boundaries, and prior reports]
    C --> D[Resolve prior-report mode or baseline when applicable]
    D --> E[Configure parameters or reuse confirmed re-audit settings]
    E --> F[Define scope]
    F --> G[Gather source-only evidence]
    G --> H[Assess applicable categories]
    H --> I[Synthesize findings, risks, scorecard, and roadmap]
    I --> J[Run report parity and validation checks]
    J --> K[Deliver inline or to a file]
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

```
lens-skill/
├── SKILL.md                                  # Root router - load this first
├── AGENTS.md                                 # Agent-facing entry point for repository authoring
├── docs/
│   ├── README.md                             # Index of the repository-governance documents
│   ├── STYLE.md                              # Document style rules for all files in this skill
│   ├── MAINTENANCE.md                        # Repository structure, registration, and validation policy
│   ├── VERSIONING.md                         # Skill versioning policy
│   ├── CONTRIBUTING.md                       # Maintainer model and pre-merge validation expectations
│   └── SECURITY.md                           # Private vulnerability reporting path
├── evals/
│   └── evals.json                            # Skill-creator behavioral regression prompts
├── principles/
│   ├── README.md                             # Evaluation-rules index
│   ├── evaluation-rules.md                   # Evidence-only, no assumptions, neutrality, status markers, constraints
│   ├── multilingual-output.md                # Non-English reports and language pairs, loaded only when needed
│   └── output-style.md                       # Tone, fixed vocabularies, consistency, determinism
├── process/
│   ├── README.md                             # Process index: procedures, contracts, lifecycle operations
│   ├── audit-workflow.md                     # Workflow index: phase order, checklists, variants
│   ├── audit-workflow/                       # Per-phase audit workflow files
│   │   ├── audit-intake.md                   # Intake phase: input reading, project census, audit mode
│   │   ├── parameter-phase.md                # Parameter Configuration phase: gates, delivery, modes
│   │   ├── scope-definition.md               # Scope Definition phase: scope, domain profile, criteria
│   │   ├── evidence-gathering.md             # Evidence Gathering phase: sweeps, Verification Plan, ledger
│   │   ├── category-assessment.md            # Category Assessment phase: per-category checklists
│   │   ├── report-synthesis.md               # Synthesis phase: drafting, assembly, counter-evidence
│   │   ├── report-validation.md              # Validation phase: mechanical gates, decision checks
│   │   ├── final-adjustments.md              # Final Adjustments phase: confirmation, corrections, delivery
│   │   ├── re-audit.md                       # Conditional: audit-mode gate and re-audit procedure
│   │   ├── multi-project-audit.md            # Conditional: several projects or several report types
│   │   ├── change-set-review.md              # Conditional: read-only diff, caller, regression, and test-delta review
│   │   └── regression-scenarios.md           # Skill-maintenance regression scenario table
│   ├── audit-model.md                        # Evidence-to-finding pipeline and canonical audit-model.json
│   ├── evidence-contract.md                  # Evidence, execution, confidence, and decision rules
│   ├── audit-request.md                      # External-agent audit-request prompt generation
│   ├── audit-calibration.md                  # Paired-run reproducibility procedure and tolerances
│   ├── decision-modes.md                     # Interactive, non-interactive, and autonomous decision modes
│   ├── skill-development.md                  # Standby-for-specification development mode
│   ├── skill-update.md                       # Once-per-session upstream check and update
│   ├── skill-housekeeping.md                 # Self-repository upkeep routine
│   ├── history-visualisation.md              # Named lifecycle operation producing history.json
│   ├── visualisation-build.md                # Named build operation packing the dataset into one HTML file
│   ├── json-exchange.md                      # Machine-readable parameter documents for intake questions
│   ├── navigation-rules.md                   # File-selection and section-placement rules for every report
│   ├── operation-timing.md                   # Elapsed-time report for named operations
│   ├── context-usage.md                      # Evidence-gated context line and context summary table
│   ├── agent-common.md                       # Executing-agent profile selection
│   ├── agent-portable.md                     # Portable fallback executing-agent behavior
│   ├── agent-codex.md                        # Codex executing-agent mechanics
│   ├── agent-claude.md                       # Claude Code executing-agent mechanics
│   ├── agent-devin.md                        # Devin executing-agent mechanics
│   ├── operation-catalog.md                  # Canonical operations table for "list all operations"
│   ├── parallel-execution.md                 # Delegated scout and reporter model for evidence and reports
│   ├── parameter-configuration.md            # Parameter surfaces, defaults, and resolution rules
│   ├── report-format.md                      # Audit report format index: rules, section order, spec map
│   ├── report-format/                        # Per-section report specifications
│   │   ├── report-opening.md                 # Document Information, coverage matrix, Glossary
│   │   ├── multi-project.md                  # Combined multi-project report structure
│   │   ├── summary-changes.md                # Executive Summary, Changes Since Previous Audit
│   │   ├── context-compliance.md             # System Context, SBOM, License Compliance review
│   │   ├── dashboard-observations.md         # Health Dashboard, delivery, observations
│   │   ├── methodology-scoring.md            # Auditing Methodology, Scoring Rubrics
│   │   ├── architectural-assessment.md       # Architectural Assessment and subsections
│   │   ├── report-analysis.md                # Solution Comparison, Threat Model
│   │   ├── conditional-conformance.md        # Conditional conformance sections
│   │   ├── code-style.md                     # Code Style section spec
│   │   ├── findings-registers.md             # Findings, debt, risk, roadmap, and classification
│   │   ├── hunt-style.md                     # `hunt` report style: defect and health register
│   │   ├── hunt-legacy.md                    # `hunt (legacy)` variant: verdict, journeys, domain findings
│   │   ├── audit-legacy.md                   # `audit (legacy)` variant: metadata-first audit layout
│   │   ├── brief-style.md                    # `brief` report style: compact status-driven decision brief
│   │   ├── review-legacy.md                  # `review (legacy)` variant: execution register, evidence levels, retests
│   │   ├── structure-review.md               # Structure Review section and structure-variant contract
│   │   └── report-closing.md                 # Exclusions, limitations, handoff, validation, references
│   ├── report-contract.md                    # One-page mechanically enforced report contract
│   ├── report-reformat.md                    # `reformat report` operation: mechanical pass + pipeline
│   ├── report-benchmark.md                   # External-report comparison benchmark and skill-gap extraction
│   ├── knowledge-transfer.md                 # External-source knowledge extraction and gated adoption
│   ├── report-parity.md                      # Audit parity checklist and consistency gate before final
│   ├── readiness-scoring.md                  # Deterministic scores, confidence, maturity, and readiness gates
│   ├── run-state.md                          # Run-state artifact: phase and gate record, resume, reconciliation
│   ├── self-healing.md                       # Evidence-gated self-repair loop for this skill
│   ├── skill-activation.md                   # Enable-mode intake, enablement response, and standby
│   ├── session-review.md                     # Session review: findings, approval gate, review modes
│   └── stack-feed.md                         # External standards intake into references/ digests, gated
├── assessment/
│   ├── README.md                             # Assessment-file index: core files, conditional files
│   ├── testing-review.md                     # Test pyramid (unit/integration/e2e), TDD, coverage, testability
│   ├── design-principles.md                  # SOLID, cohesion and coupling, DRY, separation of concerns
│   ├── code-quality.md                       # Static analysis, type safety, complexity, duplication, dead code
│   ├── correctness-review.md                 # Functional correctness: defect-pattern census, shipped-surface completeness
│   ├── best-practices.md                     # Stack idioms, framework conventions, ecosystem layout, deprecated APIs
│   ├── dependency-review.md                  # Dependency freshness, vulnerabilities, licenses, lockfiles, SBOM
│   ├── deployment-review.md                  # Build pipeline, release process, frequency, absent-automation assessment
│   ├── rollback-review.md                    # Rollback mechanism, deploy safety, versioning
│   ├── maintainability-review.md             # Modularity, coupling, structure, technical debt
│   ├── structure-review.md                   # Directory layout, file placement, naming, component boundaries
│   ├── code-style.md                         # In-code naming, style consistency, readability, conventions
│   ├── change-management.md                  # Feature flags, ADRs, release governance
│   ├── documentation-review.md               # Entry, API, inline docs, onboarding, knowledge transfer
│   ├── nfr-review.md                         # Performance, scalability, availability, reliability, resilience
│   ├── security-review.md                    # Auth, authorization, input validation, OWASP, data exposure
│   ├── compliance-review.md                  # Data protection, privacy, regulatory scope, licensing, audit trail
│   ├── observability-review.md               # Logging, metrics, tracing, alerting
│   ├── error-handling.md                     # Exceptions, retries, fallbacks, user-facing errors
│   ├── frontend-review.md                    # Client injection, storage residue, a11y, dead features
│   ├── operational-readiness.md              # Runbooks, on-call, capacity, backups, incident response
│   ├── generated-code.md                     # Explicit provenance, generated-artifact validation, SDLC evidence
│   ├── ai-system.md                          # (conditional) AI lifecycle, evaluation, safety, and provenance
│   ├── copyright-review.md                   # Code originality, license compliance, attribution
│   ├── data-flow.md                          # (conditional) DFD, trust boundaries, inter-process flows
│   ├── design-patterns.md                    # (conditional) GoF/POSA pattern fitness and anti-patterns
│   ├── threat-model.md                       # (conditional) STRIDE threat enumeration per trust boundary
│   ├── api-contract.md                       # (conditional) API spec conformance, RFC 9457, OWASP API Top 10
│   ├── skill-definition.md                   # (conditional) Agent Skills spec conformance
│   ├── agent-guidance.md                     # (conditional) Agent-guidance set topology and authority
│   ├── standards-conformance.md              # (conditional) Project development standards conformance and quality
│   ├── requirements-conformance.md           # (conditional) Declared product requirements and acceptance criteria
│   ├── baseline-conformance.md               # (conditional) Engineering floor against bundled stack/purpose baselines
│   └── api-compatibility.md                  # (conditional) API compat gates, versioning, breaking-change tracking
├── synthesis/
│   ├── README.md                             # Synthesis index: report-assembly files
│   ├── risk-register.md                      # Unified risk register with FND cross-referencing
│   ├── project-scorecard.md                  # Project scorecard, rubric, and scale display rules
│   ├── solution-comparison.md                # Engineering trade-offs in standalone table and embedded findings
│   ├── remediation-roadmap.md                # Actionable remediation roadmap with priority matrix and classification
│   ├── report-triangulation.md               # Contradiction register and external-report reconciliation
│   ├── debt-register.md                      # (conditional) TDR inventory with CISQ/SQALE cost model
│   ├── reaudit-plan.md                       # (conditional) Verification ownership, sign-off gates, re-audit triggers
│   └── report-comparison.md                  # (conditional) Previous report discovery, revisions, comparison
├── references/
│   ├── README.md                             # Lookup-table index
│   ├── stack-standards.md                    # Stack, supply-chain, and AI reference sources
│   ├── cwe-analyzer.md                       # CWE to static-analyzer-rule cross-reference per ecosystem
│   ├── dependency-manifests.md               # Text-only manifest readers, source-derived component inventory
│   ├── census-commands.md                    # Canonical reproducible census methods
│   ├── check-surface.md                      # Declared check census, commission proposal, verification passes
│   ├── domain-profiles.md                    # Project-nature classification and mandatory stack/purpose checks
│   ├── audit-taxonomy.md                     # Canonical audit types, coverage statuses, source corpus
│   ├── evidence-schema.md                    # Evidence kinds, outcome states, sufficiency, coverage labels
│   ├── criteria-catalogue.md                 # Criteria records, families, applicability freeze
│   ├── criteria-catalogue.json               # Fixed policy-3 criteria catalogue and severity anchors
│   ├── organization-model.md                 # Area map and responsibility inventory method
│   ├── naming-and-layout.md                  # Cross-stack naming matrices, code-division rules, 11-stack fixtures
│   ├── language-conventions.md               # Per-ecosystem style yardstick snapshot for code style
│   ├── sbom-schema.md                        # Report-level source-derived component inventory schema
│   ├── history-schema.md                     # Canonical history.json dataset schema for lifecycle interfaces
│   ├── license-compliance.md                 # License classes, copyleft, notices, ownership checks
│   ├── delivery-checklist.md                 # Authored-side delivery checklist and gate contract
│   ├── delivery-practice.md                  # DORA proxies, bus-factor rubric, continuity evidence
│   ├── exploitability-narrative.md           # Theoretical attack-path narrative format and tiers
│   ├── agent-skills.md                       # Agent Skills specification corpus, live-check baseline
│   ├── agent-configuration.md                # AGENTS.md, rules, plugin, subagent, MCP, guidance-set baselines
│   ├── source-catalog.md                     # Authoritative source registry and corpus index
│   ├── stacks/                               # Per-stack offline baselines, indexed in source-catalog.md
│   ├── methodology/                          # Methodology digests, indexed in source-catalog.md
│   └── topics/                               # Domain digests, indexed in source-catalog.md
├── instructions/
│   ├── README.md                             # Instruction-set index, availability and application contract
│   └── Software-Audit-Agent-Instructions.md  # Independent blind software-engineering audit instructions
├── assets/
│   ├── history-pipeline/                     # Reference dataset pipeline copied into history workspaces
│   │   ├── README.md                         # Stages, configuration, continuation, adaptation
│   │   ├── common.py                         # Shared configuration, buckets, modules, commit classifier
│   │   ├── extract_git.py                    # Commits, version eras, boundary stats, dependency and tag-milestone events
│   │   ├── extract_docs.py                   # Development and milestone records, report fields, changelog items
│   │   └── build_history.py                  # Merge into history.json, the shim, and the manifest
│   └── visualisation-shell.html              # Bundled single-file visualisation viewer shell (no dataset)
├── scripts/
│   ├── format-table.py                       # Source-width Markdown table formatter
│   ├── align-comments.py                     # Plain-text `#` comment column aligner
│   ├── link-glossary.py                      # Glossary body-link inserter, run before the linker
│   ├── link-references.py                    # Register-identifier linker and anchor repairer
│   ├── validate-report.py                    # Audit and Review report validator (`--dump-contract` JSON)
│   ├── render-contract.py                    # Regenerates the report-contract enumeration block
│   ├── reformat-report.py                    # Mechanical report reformatter (`--check` dry run)
│   ├── render-tables.py                      # Renders score, criteria, requirements, and register tables
│   ├── extract-requirements.py               # Requirement-id inventory extractor
│   ├── compare-models.py                     # Side-by-side policy-3 model comparison
│   ├── new-report.py                         # Report skeleton generator (audit, hunt, or review)
│   ├── finalize-report.py                    # Runs links, format, and validate in order on a report
│   ├── validate-skill.py                     # Dependency-light Agent Skill validator
│   ├── check-references.py                   # Relative-reference integrity checker
│   ├── check-contents.py                     # Contents-table versus heading drift checker
│   ├── check-update.py                       # Git upstream self-update checker for the skill repo
│   ├── scan-standards.py                     # Supplied-standards corpus manifest for digest refresh
│   ├── scan-structure.py                     # Audited-tree file census for the responsibility inventory
│   ├── style-census.py                       # Identifier-shape census for the code-style assessment
│   ├── check-model.py                        # Audit-model checker with --fix record recompute
│   ├── lint-polish.py                        # Polish report linter for calques and typography
│   ├── map-translation.py                    # English-mapped copy of a translated report for validation
│   ├── check-translation.py                  # Polish-report checker: titles, counts, sentence length
│   ├── lint-prose.py                         # Pre-assembly prose linter for report drafts
│   ├── validate-history.py                   # history.json dataset validator (schema 2 contract)
│   ├── pack-visualisation.py                 # Packs history.json into the viewer shell as one HTML file
│   ├── extract-visualisation.py              # Extracts history.json back out of a packed HTML file
│   ├── repair-history.py                     # Repairs a dataset's category registry to the canonical contract
│   ├── continue-history.py                   # Continues a dataset from a prior visualisation
│   ├── common-helpers.py                     # Shared helpers for skill-maintenance tools
│   └── README.md                             # Tool usage, safety, and cleanup rules
├── tests/                                    # Focused `unittest` contract tests for the tools
└── translations/
    ├── README.md                             # Report-language index
    └── polish-language.md                    # Polish rendering: vocabulary and style rules
```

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

The `SKILL.md` file declares `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools` in YAML frontmatter, and the repository follows the conventional `scripts/`, `references/` layout with progressive disclosure.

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

- Run `python scripts/validate-skill.py .`, `python scripts/check-references.py .`, `python scripts/check-contents.py .`, and the `tests/` suite (`python -m unittest discover -s tests`) after changing skill files.
- The repository runs no CI workflow by deliberate choice.
  The checklist above is the standing pre-merge gate, and the maintainer runs it on every change before merging.
- Run `git diff --check` to detect whitespace errors.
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
