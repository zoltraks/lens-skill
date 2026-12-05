# Multi-Project Audit

## Purpose

> **Scope:** The workflow for an audit covering more than one project, and for one request naming more than one report type

> **Key items:** per-project independence, combined synthesis, shared parameters, output location, per-type reports

This file is a conditional part of the audit workflow indexed by `process/audit-workflow.md`.

Load it when intake keeps more than one project in scope, or when the request names more than one report type.

## Multi-Project Audits

When the Project Identification step in `process/audit-workflow/audit-intake.md` detects more than one project in the repository or directory, the project-inclusion question confirms which ones are in scope, and the audit runs independently for each included project.

**Per-project independence**

Each project is assessed as a self-contained subject.

Findings, risks, scorecard scores, and recommendations for one project must not reference or depend on another project unless the user explicitly states that cross-project interactions are in scope.

Finding IDs use the standard pillar abbreviations and number globally across the whole report - `FND` runs contiguously within each pillar, and `EVD`, `RSK`, `REC`, `TDR`, and `PAR` each run as a single report-wide sequence.

No register resets per project: `FND-SEC-001` occurs once, and the next SEC finding in any project continues the sequence.

Inside a project block, the short identifier is sufficient.

In shared sections, qualify every finding heading with the stable project identifier as a trailing parenthetical, so the reader can locate the project within the report.
Register cells keep the bare identifier - `FND-SEC-001`, `RSK-001`, `REC-001` number report-globally, so they are unambiguous on their own.

Never use ambiguous labels such as `both`, `either`, or `the projects` as an identifier.

See `process/report-format/multi-project.md` for the multi-project report structure.

**Workflow for multiple projects**

Run the assessment workflow (Scope Definition through Category Assessment) once per project, in sequence or in parallel as the agent's capabilities allow - delegated evidence gathering follows `process/parallel-execution.md`.

After all per-project assessments are complete, run a single Synthesis phase that combines all projects into one report:

1. For each project, run Scope Definition, Evidence Gathering, and Category Assessment.
2. After all projects are assessed, build the combined report per `process/report-format/multi-project.md`.
3. Each project gets its own complete set of sections: Executive Summary, System Context (with the Technology Stack subsection), Health Dashboard, High-Level Observations, Auditing Methodology, Scoring Rubrics, Architectural Assessment, Solution Comparison, conditional sections, Strengths, Technical Findings, and Risk Register.
4. Finding IDs, risk IDs, and recommendation IDs number globally across the whole report.
   Use the project identifier as a trailing parenthetical in the finding heading so the reader can navigate. For example, `### FND-ARC-001 Missing input validation (api-service)`.
5. The Document Information section appears once at the top of the report and lists all audited projects.
6. A Project Inventory table immediately after Document Information lists each project with its path, version, and a one-line description.
7. A condensed combined Executive Summary and, when a previous report exists, a combined Changes Since Previous Audit follow the Project Inventory, before the per-project blocks.
8. The combined Solution Comparison, Scope Exclusions, Known Limitations, Further Verification, Validation Protocol, consolidated Remediation Roadmap, and Reference Sources are shared sections at the end of the report, covering all projects.
   The combined Solution Comparison holds only cross-project trade-offs per `synthesis/solution-comparison.md`, and the consolidated Remediation Roadmap merges every project's recommendations, classification rows, and follow-up rows into one shared section immediately before Reference Sources per `process/report-format/multi-project.md`.

Then run the Validation phase once on the combined report per `process/audit-workflow/report-validation.md`.

**Parameter Configuration for multiple projects**

The Parameter Configuration phase (`process/audit-workflow/parameter-phase.md`) runs once.

The chosen parameters (detail level, evaluation scale, language, delivery mode, improvement suggestions, trade-off analysis) apply uniformly to all projects in the report.

Do not re-ask parameters per project.

**Output location for multiple projects**

The report is a single file.

Resolve the output directory once using the rules in the Delivery And Output File section of `process/audit-workflow/parameter-phase.md`.

When version-numbered subdirectories exist under an `audit/` or `report/` documentation directory, use the repository's primary version if one can be determined.

The primary version is the deployable service or application project's version.

When several projects qualify, prefer the project whose version sequence continues the existing subdirectory names, and disclose the choice.

When date-named subdirectories exist under an `audit/` or `report/` documentation directory, use the current date in ISO `YYYY-MM-DD` format.

When no single primary version applies and no date pattern exists, use the root of the resolved directory without a subdirectory.

## Multiple Report Types

When one request names more than one report type over the same subject snapshot - an `audit` and a `hunt`, an `audit` and a `review` - the run produces one report file per named type, each resolved to its own style during Intake.

Intake, Scope Definition, Evidence Gathering, and Category Assessment run once for the whole set.

Parameters that bind to a report type - its style, review scope, delivery, and output file - resolve per type, and the rest resolve once for the set.

Evidence Gathering takes a single pass extended to the union of every requested type's evidence inputs, per `process/audit-workflow/evidence-gathering.md`.

Synthesis, Validation, Final Adjustments, and delivery run once per report type.

Each type composes, validates, and writes its own file - one type's defect never blocks, rewrites, or renumbers another type's report.

When the host supports delegation, each type's generation may run in a reporting subagent per `process/parallel-execution.md`, while the parent keeps sole ownership of `work/audit-model.json`.
