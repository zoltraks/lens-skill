# Methodology And Scoring

## Purpose

> **Scope:** Auditing methodology and scoring rubric sections

> **Key items:** method, standards, evidence ledger, score bands, ISO crosswalk

## Contents

| Section              | Line | What it covers                             |
|----------------------|------|--------------------------------------------|
| Auditing Methodology | 18   | Method, standards, criteria matrix, ledger |
| Scoring Rubrics      | 253  | Score bands, grouping, ISO crosswalk       |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Auditing Methodology

Define how the audit was conducted and the framework used to evaluate findings.

The earlier dashboard is a summary, its scores refer to the methodology and rubric here.

**Methodology overview**

When the report language is not English, apply the heading translation from the matching `translations/` file.

State that the audit uses evidence-based reasoning across 19 core assessment categories grouped into seven pillars, plus conditional assessments (data flow, design patterns, threat model, API contract, skill definition, agent guidance, AI system, standards conformance, engineering baseline, naming and layout) applied when the subject warrants them, and the conditional API Compatibility & Versioning Discipline pillar for libraries and packages.

List the pillars:

- **Architecture & Design** - Design principles, maintainability, change management, documentation, non-functional requirements
- **Structure & Organization** - Directory layout, file placement, naming conventions, component boundaries, supporting artifacts
- **Code Quality** - Testing, code quality, stack best practices
- **Security & Compliance** - Security, compliance and data protection
- **Infrastructure & CI/CD** - Dependencies, deployment, rollback, observability, error handling, operational readiness
- **AI Provenance & Code Origin** - Explicit attribution, generated-artifact validation, and SDLC evidence, without authorship inference from style
- **Copyrights & Originality** - Code originality, license compliance, attribution, dependency license compatibility
- **API Compatibility & Versioning Discipline** - Public API stability, versioning consistency, and breaking-change tracking. Conditional, applied only when the subject is a reusable library or package.

When the report language is not English, apply the pillar name translations from the matching `translations/` file.

**Reference standards**

When the report language is not English, apply the heading translation from the matching `translations/` file.

Name the external standards the audit aligns with, so the methodology is credible to an external reader.

Cite only the standards actually applied to the subject.

Typical references:

- **ISO/IEC 25010:2023** - nine-characteristic product quality coverage, using the explicit crosswalk in `synthesis/project-scorecard.md`, not an ISO scoring formula.
- **OWASP ASVS 5.0.0** - selected version-qualified security controls, with scope and level stated.
- **CWE and CVSS** - weakness classification and vulnerability severity where applicable.
- **SSDF and SAMM** - selected secure-development practices when process evidence is assessed.
- **OWASP Top 10 (2025)**and, for APIs,**OWASP API Security Top 10 (2023)** - for the security category coverage.
- **NIST SP 800-30** - risk assessment process, for the risk register and threat model.
- **STRIDE** - threat enumeration framework, when a threat model is included.
- **CISQ / SQALE** - structural quality and technical-debt cost model, when a technical debt register is included.
- **ISO 19011**and**NIST RMF** - audit follow-up and continuous monitoring, when a re-audit plan is included.

Beyond the generic standards above, name the stack-specific canonical sources applied, selected per `references/stack-standards.md`:
for example the Rust API Guidelines and the RustSec Advisory Database for Rust, or the Framework Design Guidelines and NuGet package authoring best practices for .NET.

Stack-specific sources are the primary reference set for the detected stack, not optional decoration.

Cite a standard only when its corresponding section or assessment is present in the report.

Do not list a standard that was not applied.

Every standard named here appears in the Reference Sources section with its canonical link.

**Criteria matrix**

For each quality attribute the audit scores, a short matrix binds the evaluation objective to its outcome, so the presence of a section or tool is never mistaken for the result:

| Attribute   | Criteria                   | Method                        | Evidence | Outcome  |
|-------------|----------------------------|-------------------------------|----------|----------|
| <attribute> | <what makes it acceptable> | <inspection or check applied> | EVD-XXX  | <result> |

This is an adaptation of the ISO/IEC 25040 evaluation objective/criteria/method chain - it traces the audit's own reasoning, it does not claim ISO conformity.

**Criteria table**

The frozen criteria set from `references/criteria-catalogue.md` renders as a table so every finding's `Criteria` field resolves to a declared row:

| Criteria      | Family   | Applicability                                                  | Criticality   | Method              | Sufficiency        |
|---------------|----------|----------------------------------------------------------------|---------------|---------------------|--------------------|
| <criteria id> | <family> | <scope qualifier, title-cased - drop the `applicable` keyword> | <Criticality> | <collection method> | <sufficiency rule> |

Every `<criteria id>` uses a three-letter uppercase prefix (`TST-UNIT`, `MNT-COHES`, `DEP-BUILD`, `SCA-POOL`, `COM-DATA`, `DLY-HIST`, `SKL-PRES`) and omits a trailing `-01` number unless multiple distinct criteria share the same `<FAM>-<SUBJ>` stem.

Cell values are title-cased. The `Applicability` column names the scope directly - `Data adapters`, `Session feature` - without an `applicable` prefix.

The table is the authoritative identifier source for the `Criteria` field on findings - the validator rejects a finding that names an undeclared criteria entry.

The same declared table carries conformance-channel rows such as `CNF-`, `REQ-`, and conditional `ACC-` entries after the score-channel rows.

Those rows declare the criterion and outcome but never enter dimension scores or make a dimension applicable for scoring.

Applicability decisions frozen at planning render their reasons inline, and any post-freeze change is marked in the table's note line.

**Audit evidence statement**

When the report language is not English, apply the heading translation from the matching `translations/` file.

Begin the Methodology section with 2-3 sentences stating exactly what was inspected.

Include:

- The number of source files, test files, and configuration files reviewed.
  State whether `.gitignore` exclusions were applied. If `.gitignore` was absent, record that fact without assuming a defect.
- Whether Git history was examined.
- Which documented check results, such as CI output, coverage reports, or scan artifacts, were supplied or committed.

Example: "This audit inspected 147 source files, 8 test files, and 4 configuration files from the repository root, excluding files listed in `.gitignore`.

Git commit history was reviewed for the last 15 commits.

No builds, tests, or tools were executed, all findings are based on static inspection of the repository contents."

**Read-depth table**

At `Standard` and `Detailed` detail levels, the Methodology section carries a read-depth table disclosing how deep each source area was examined, so a reader can tell what absence of a finding means:

| Area | Files | Read depth |
|------|-------|------------|

Read-depth values: `Full read` (every file read), `Sampled` (named subset read, the sampling rule stated), or `Listed` (counted but not read).

A `Listed` area supports no conformance claim.
Mark its categories `Unknown` where applicable.

A `Sampled` or `Listed` row on an area an activated probe or applicable check touches needs a one-line justification under the table - the floor rule in `process/audit-workflow/evidence-gathering.md` requires full reads on those files, so a non-full depth there is a disclosed limitation, and its justification names why the check's target was nonetheless covered or why it was not.

Group rows by module or directory so the table stays compact.

It is a coverage disclosure, not a per-file list.

**Candidate and check coverage**

When the model carries `coverage.items[]`, render `scripts/render-tables.py --part coverage` here or in Known Limitations when the coverage story is primarily a limitation.

The rendered buckets are exactly `Investigated`, `No change`, `Needs evidence`, and `Not investigated in this run`, followed by the no-change, unresolved, and skipped item detail the renderer emits.

This table discloses trust coverage only - it never duplicates the read-depth table, the candidate ledger prose, or the frozen-denominator reconciliation.

**Evidence List**

Include the per-project check summary and evidence records from `process/audit-workflow/evidence-gathering.md`.

| Evidence | Source              | Result   | Type          | Artifact      |
|----------|---------------------|----------|---------------|---------------|
| EVD-001  | <source or command> | <result> | <obs/concern> | <path or gap> |

The audit never executes checks, so there is no execution column:
a documented but unrun check writes `Not run, <what the check would establish>` in `Result`, and a source observation carries the observed result directly.

A `Result` cell carries a short verdict token rather than a repeated qualifier.

When every row would share the same qualifier - `verified in sources` on a source-only audit - the column keeps the bare token and one legend sentence under the table states what the token means.

A `Not run` row is its own ledger class:
the check is documented or was selected by the verification plan, and the audit recorded rather than executed it.

`Not run` bounds the verification claim - it never weakens a finding that rests on positive inspected evidence, and every such row feeds the Known Limitations table per `process/report-format/report-closing.md`.

The full convention is codified in `references/topics/evidence-recipes.md`.

**Key Measurements**

At `Standard` and `Detailed` detail levels, when the audit produced census figures, the Methodology section carries a consolidated headline table of the headline measurements - every figure already carries its own `EVD-XXX` row and counting rule in the ledger, this table only gathers them:

| Measurement | Value | Evidence |
|-------------|-------|----------|
| <metric>    | <n>   | EVD-XXX  |

Typical rows: source files and lines per project, test files and methods, route or endpoint counts, entity or migration counts, defect-pattern tallies, commit and contributor counts.

Omit the table at `Brief` level or when the audit produced no census figures.

**Reproducing The Census**

At `Standard` and `Detailed` detail levels, when the audit ran non-trivial census commands, a fenced block lists the exact commands or patterns behind the reported figures, so a re-audit or a reader can reproduce the numbers:

```
<command or pattern per reported figure, one per line>
```

Shell pipelines stay verbatim.
A figure produced by reading, not a command, is named by its method instead.
The block is the report-level view of the recording rule in `references/census-commands.md` - the ledger still carries the per-figure method.

Omit the block when no census commands ran or when the only figures are file reads.

A `Project` column follows `Evidence` only in a multi-project report.

The `Type` column carries `Observation` or `Concern` per `principles/evaluation-rules.md`:

`Observation` for a fact another auditor could re-derive from the same artifact, `Concern` for a risk judgment built on observations.

Most ledger rows are `Observation` - omit the `Type` column entirely when every row carries the same tag.

The tag is enforced mechanically: `scripts/validate-report.py` flags every `| EVD-` row and every finding block whose `Type` cell or field is missing or carries another value, so the Validation Protocol attestation is backed by a check rather than memory.

Place documented commands, source locations, revisions, declared tool or report versions, exclusions, and limitations below the table rather than abbreviating away traceability.

An anchor may be a line range or a mechanism description when no single line carries the defect, an honest range beats a fabricated line.

Include documented checks that were not run, and label supplied or committed results as reported.

For dependencies, summarize inventory/SBOM scope, schema version, license policy, advisory triage, and artifact paths, not just direct manifest versions.

When no SBOM exists, record the source-derived component inventory produced per `references/dependency-manifests.md`, labeled as manifest-derived rather than shipped content.

For testing, distinguish inspected test counts from documented coverage and mutation outcomes.

Link every finding to supporting `EVD-XXX` records.

Identifiers apply only within a single report and may be reassigned in later revisions.

Cite a previous report's evidence as `EVD-XXX` plus the report name, for example `EVD-017 in AUDIT-1.2`.

**Severity definitions**

When the report language is not English, apply the heading translation from the matching `translations/` file.

Add a 4-row rubric defining each qualitative severity band.

These definitions anchor the severity values used in findings and risks.

| Severity | Meaning                  | Treatment                 |
|----------|--------------------------|---------------------------|
| Critical | Critical contextual risk | Gate resolution           |
| High     | Major contextual risk    | Gate resolution           |
| Medium   | Material contained risk  | Track and plan            |
| Low      | Limited contextual risk  | Proportionate improvement |

Derive these bands from the impact/likelihood matrix in `synthesis/risk-register.md`.

Print one line of clarification under the severity table in every report:
severity derives from the impact/likelihood matrix, not CVSS.

Do not assign a fixed likelihood to each severity band or confuse CVSS with this matrix.

Use `Unknown` for an unsupported rating and list unrated risks separately from the risk map.

When the report language is not English, apply the column header and severity description translations from the matching `translations/` file.

Use these definitions consistently across the Technical Findings and the Risk Register.

## Scoring Rubrics

Present the scoring framework after Auditing Methodology and before detailed finding assessments.

Apply `process/readiness-scoring.md` for deterministic status-to-score mapping, confidence, score caps, maturity, readiness gates, and multi-project aggregation.

The earlier dashboard summarizes these scores and should reference this rubric.

**Scoring rubric**

Present the rubric matrix that defines what constitutes each score band.

Use the default `1-10` scale unless the user requested `1-5`, `1-3`, `5 stars`, or `3 stars`.

For the `1-10` scale:

| Band      | Score Range | Definition                                                   |
|-----------|-------------|--------------------------------------------------------------|
| Excellent | 9-10        | Capability is comprehensive and verified by strong evidence  |
| Good      | 7-8         | Capability is solid overall, minor or noticeable gaps exist  |
| Average   | 4-6         | Capability is present but uneven, limited, or inconsistent   |
| Poor      | 1-3         | Capability is minimal, fragmentary, or absent where required |

When the report language is not English, apply the band name and definition translations from the matching `translations/` file.

For the `1-5` and `5 stars` scales:

| Band      | Score Range | Definition                                                  |
|-----------|-------------|-------------------------------------------------------------|
| Excellent | 5           | Capability is comprehensive and verified by strong evidence |
| Good      | 4           | Capability is solid with minor gaps                         |
| Average   | 3           | Capability is adequate but uneven                           |
| Poor      | 2           | Capability is minimal or fragmentary where required         |
| Bad       | 1           | Capability is absent or negligible where required           |

For the `1-3` and `3 stars` scales:

| Band      | Score | Definition                                                  |
|-----------|-------|-------------------------------------------------------------|
| Excellent | 3     | Capability is comprehensive and verified by strong evidence |
| Average   | 2     | Capability is adequate but uneven                           |
| Poor      | 1     | Capability is minimal, limited, or absent where required    |

When the report language is not English, apply the same band translations from the matching `translations/` file.

For `5 stars`, render each score as a five-position star bar using `★` for filled positions and `☆` for empty positions, such as `★★★☆☆` for `3`.

For `3 stars`, use three positions, such as `★★☆` for `2`.

Render `Unknown` as text, not as a star bar.
`N/A` rows are omitted from the table entirely.

**Zero is not a score.** The value `0` is reserved and never used.

When a dimension cannot apply, mark it `N/A`.

Apply the ISO/IEC 25010:2023 crosswalk in `synthesis/project-scorecard.md` and show coverage gaps.

The scorecard distinguishes three groups when the subject warrants it:
product quality (code and architecture dimensions), process maturity (delivery, testing, dependency hygiene), and governance (documentation, licensing, continuity).

Strong governance or agent tooling never lifts a product-quality or security score on its own.
Each group is aggregated and reported separately before any combined mean.

Static test-structure assessment is separated from effectiveness:
the count and organization of test files is inspectable evidence, while pass/fail and coverage are `Reported` or `Not run` until executed.

For every numeric or star score, include evidence references and confidence in its supporting paragraph.

If an overall score is shown, disclose its formula, weights, rounding, and coverage denominator.

State the lowest-scoring applicable dimension and its score in a paragraph below the table, per `synthesis/project-scorecard.md`.

The Scorecard Summary table carries exactly two columns - `Dimension` and `Score` - except a multi-project `audit` report, which pivots to `Dimension` plus one column per project per `process/report-format/dashboard-observations.md`.
No `Notes`, `Justification`, or commentary column exists:
dimension narrative belongs in the prose under the table or in the finding blocks it cites.

Never close the Scorecard Summary table with an overall row - the `Overall score` row and the headline score table live in the Executive Summary only, and a numeric row inside the table corrupts the validator's score recompute.

The overall statement names the mean formula, the coverage denominator, and the lowest-scoring applicable dimension with its score - the validator checks a six-line window after every numeric headline value for the word `lowest`.
