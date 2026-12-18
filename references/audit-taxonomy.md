# Audit Type Taxonomy

## Purpose

> **Scope:** Canonical software audit types, the fixed coverage-status vocabulary, and the verified source corpus the taxonomy and related methodology draw on

> **Key items:** audit-type table, coverage statuses, source corpus, coverage matrix rules

This file names the audit types a synthesis report distinguishes and defines the fixed status vocabulary used by the Audit Coverage table in `process/report-format/report-opening.md`.

It also registers the external sources the skill's audit-type rules were derived from, so the report's References section can cite them the same way it cites standards.

Apply `principles/evaluation-rules.md` throughout.

## Contents

| Section               | Line |
|-----------------------|------|
| Status Vocabulary     | 27   |
| Canonical Audit Types | 48   |
| Per-Type Rationale    | 74   |
| Consistency Rules     | 132  |
| Source Corpus         | 141  |

Read only the sections relevant to the task.

## Status Vocabulary

The Coverage Matrix uses exactly these statuses, and no others:

| Status           | Meaning                                                                                   |
|------------------|-------------------------------------------------------------------------------------------|
| `COVERED`        | The report answers this audit type's core questions within the source-only evidence model |
| `PARTIALLY`      | Some of this type's dimensions are answered, and the named limits remain explicit         |
| `NOT DONE`       | This is a distinct engagement type the audit deliberately does not run                    |
| `NOT APPLICABLE` | This audit type does not apply to the subject under audit, the row is omitted             |

`NOT DONE` declares a scope decision about an engagement kind, never a defect of the subject.

The taxonomy vocabulary is uppercase, but Status cells render title case like every other report vocabulary - `Covered`, `Partially`, `Not done` - and `NOT APPLICABLE` rows are omitted entirely.

`NOT APPLICABLE` differs: the type's trigger condition is absent entirely, for example an AI Governance Audit for a project with no AI dependency, and a row carrying it is never rendered.

This is the engagement-level vocabulary.

Per-criteria outcome and coverage states are a separate vocabulary in `references/evidence-schema.md` and never appear in this matrix.

## Canonical Audit Types

Render one row per canonical type whose status is not `NOT APPLICABLE`.

The default status applies unless the audit's evidence or the subject justifies a different one, and the Rationale column always states why.

| Report type                          | Answered by                                                        | Default status |
|--------------------------------------|--------------------------------------------------------------------|----------------|
| Software Architecture Review         | Architectural Assessment, Structure Review, Solution Comparison    | COVERED        |
| Code Quality Audit                   | Code Quality pillar findings, Technical Debt Register              | COVERED        |
| Security Vulnerability Assessment    | Security pillar findings, Threat Model, CWE mappings               | COVERED        |
| Open Source License Compliance       | License Compliance, SBOM license pass                              | COVERED        |
| Penetration Test                     | Nothing equivalent, Exploitability Narratives are theoretical only | NOT DONE       |
| Performance Audit                    | NFR review of stated targets and design, no load measurement       | PARTIALLY      |
| Cloud Infrastructure Audit           | Deployment and IaC inspection, no live environment state           | PARTIALLY      |
| AI Governance Audit                  | AI System Assessment when applicable                               | COVERED or N/A |
| Technical Due Diligence              | Engineering dimensions plus Delivery Practice                      | PARTIALLY      |
| SBOM / Software Composition Analysis | Software Bill of Materials section, manifest-derived               | COVERED        |
| Requirements Conformance Review      | Requirements Conformance when a requirements document exists       | COVERED or N/A |
| ISO/IEC 27001 Certification          | Standard used as a scoring rubric only                             | NOT DONE       |
| SOC 2 Attestation Examination        | Framework used as a coverage checklist only                        | NOT DONE       |

The AI Governance Audit row takes `COVERED` when the AI System Assessment applies per `assessment/ai-system.md`, and is omitted when it does not.

The Requirements Conformance Review row takes `COVERED` when the subject carries a requirements or acceptance-criteria document per `assessment/requirements-conformance.md`, and is omitted when it does not.

## Per-Type Rationale

These defaults keep the matrix honest about what a source-only audit is.

**Software Architecture Review.** Source inspection covers structure, coupling, layering, data flow, and recorded decisions.

The audit cannot validate behavior under real load or organizational ownership, both of which stay visible in Known Limitations.

**Code Quality Audit.** The report reviews code by inspection and reasons about complexity, duplication, and standards adherence.

No metric tooling runs, so figures such as cyclomatic complexity appear only when committed reports supply them, labeled `REPORTED`.

**Security Vulnerability Assessment.** Manual source review plus threat modeling maps to the SAST-equivalent tier of a vulnerability assessment.

No scanner executes, and CWE-to-analyzer mappings from `references/cwe-analyzer.md` name checks that would run, not checks that ran.

**Open Source License Compliance.** License inspection over manifests, notices, and vendored code answers the core license-compliance question.

Undeterminable dependency licenses are recorded as `Unknown` and assessed as a gap, per `references/license-compliance.md`.

**Penetration Test.** A penetration test validates exploitability against a running target.

Source-only audits never execute the subject, so this row is always `NOT DONE` unless the engagement scope explicitly lifts the no-execution constraint.

Exploitability Narratives carry the attack-path reasoning habit at `Theoretical` confidence only.

**Performance Audit.** Stated performance targets, NFR evidence, and design-level scalability are reviewable in source.

Throughput, latency, and resource consumption are not measurable without execution, so the row stays `PARTIALLY`.

**Cloud Infrastructure Audit.** Committed IaC, deployment configuration, and pipeline files are inspectable.

Live console state, IAM effective permissions, and runtime configuration drift are not, keeping the row `PARTIALLY`.

**AI Governance Audit.** The conditional AI System Assessment covers model, data, and risk-control evidence present in source.

Certification-grade governance review remains outside scope.

**Technical Due Diligence.** The report covers the engineering pillars of a due diligence engagement: architecture, code, security, licensing, and delivery-practice proxies.

Interviews, team assessment, business fit, and commercial analysis are not performed, so the row stays `PARTIALLY`.

**SBOM / Software Composition Analysis.** The manifest-derived inventory answers the inventory question.

It is not a shipped-artifact SBOM and performs no advisory-database lookups, per `references/sbom-schema.md`.

**Requirements Conformance Review.** When the subject declares product requirements or acceptance criteria, the Requirements Conformance section grades each stated requirement against code and configuration evidence.

When no requirements document exists the row is omitted, and assurance beyond the declared spec stays outside scope.

**ISO/IEC 27001 Certification.** The standard's requirements are used as a scoring rubric and coverage checklist.

The report makes no certification claim - certification of an information-security management system is a separate accredited process.

**SOC 2 Attestation Examination.** The framework's criteria are used as a coverage checklist.

The report makes no attestation claim - a SOC 2 report is an examination performed by a CPA firm, not a certification.

## Consistency Rules

- Do not add or rename rows inside a report, and omit the row when the status is `NOT APPLICABLE`.
- A status other than the default carries a one-line justification in the Rationale column.
- The matrix must agree with Scope Exclusions: no `COVERED` row may be disclaimed later, and no exclusion may contradict a `COVERED` status. PAR-11 enforces this.
- `NOT DONE` rows reference the corresponding exclusion bullet in Scope Exclusions.
- In a multi-project report the matrix appears once, before the Project Inventory, and statuses reflect the engagement as a whole.
  Per-project differences go in the Rationale column.

## Source Corpus

These are the external sources the taxonomy, the coverage model, and the borrowed report structures derive from.

Cite an entry in the report's References section only when its methodology was actually applied, per `process/report-format/report-closing.md`.

| Source                                                             | Publisher       | What it grounds                                                                 |
|--------------------------------------------------------------------|-----------------|---------------------------------------------------------------------------------|
| Software Audit Services: What They Cover and When You Need One     | Netguru         | The canonical audit-type taxonomy and remediation-roadmap sequencing            |
| What You Really Get From a Software Audit and When It Matters Most | Okoone (Spark)  | Cross-check of the audit-type taxonomy and per-type purpose statements          |
| Code Auditing                                                      | Wiz Academy     | Code-audit vs penetration-test timing and method distinction                    |
| Penetration Testing Report guides                                  | Simpa Labs      | Pentest report structure: executive summary, scope, findings, remediation       |
| PentestReports.com report collection                               | PentestReports  | Real-world pentest report conventions for the Exploitability Narrative          |
| Code Quality Audit service page                                    | FossID          | Code-quality metric set: cyclomatic complexity, maintainability index, Halstead |
| SBOM Reports: What to Include and How to Use Them                  | Kiuwan          | SBOM definition and field expectations for the SBOM section                     |
| What's in a Technical Due Diligence Report                         | Made with Love  | Observations-vs-concerns discipline and key-person risk framing                 |
| Technical Due Diligence in 2026                                    | Papermark       | The nine-area TDD scope and delivery-practice measurement                       |
| Technical Audit & Due Diligence                                    | Orange & Bronze | Code, architecture, security, and process audits as a bundled engagement        |
| M&A Software Due Diligence                                         | Black Duck      | Combined architecture, quality, and open-source audit precedent                 |
| What Is a Code Audit                                               | reinteractive   | Code-audit practice and CISQ cost-of-poor-quality context                       |
| 2026 Minimum Elements for a Software Bill of Materials             | CISA et al.     | SBOM completeness touchstone, including the Component License element           |
| Cost of Poor Software Quality in the US, 2022 report               | CISQ            | Macro-context figures only, never a scoring input                               |
| DORA software delivery performance metrics                         | DORA (dora.dev) | The five-metric delivery model behind Delivery Practice                         |

The corpus lists methodology sources, not scoring inputs.

Prefer primary standards for report citations per `references/stack-standards.md`, while these entries ground the report's structure and terminology choices.

Several rows now have bundled digests that carry the distilled rules - consult them before the live source: `references/methodology/delivery-metrics.md` for the DORA row, `references/methodology/sbom-licensing.md` for the CISA SBOM row, `references/methodology/versioning-release.md` for release documentation sources, and `references/methodology/quality-models.md` for the CISQ row.

`references/source-catalog.md` records each source's consolidation status.
