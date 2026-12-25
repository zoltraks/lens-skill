# Report Parity

## Purpose

> **Scope:** The mandatory core checklist applied to every audit report and the consistency gate that runs before a report is marked final

> **Key items:** core checklist, capability set, consistency gate, applicability justifications, cross-report discovery

This file defines what a complete audit report must contain regardless of subject, language, or detail level.

The checklist and gate bind `audit`, `hunt`, and full-scope `review` reports.

A structure-variant review report per `process/report-format/structure-review.md` is validated by its own contract instead, and no report style serves as a parity baseline for another.

Check the list explicitly before finalizing any report.

Do not rely on per-run memory of what a previous report happened to include.

## Contents

| Section                         | Line |
|---------------------------------|------|
| Mandatory Core Checklist        | 32   |
| Capability Set                  | 95   |
| Consistency Gate                | 105  |
| Applicability And Justification | 129  |
| Discovery Scope                 | 139  |
| Rules                           | 154  |

Read only the sections relevant to the task.

## Mandatory Core Checklist

| Item   | Requirement                                                                                                                                                                                                               | Governing file                                                        |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| PAR-1  | Every security finding carries a CWE ID, `Unknown`, or a justified `N/A`                                                                                                                                                  | `assessment/security-review.md`                                       |
| PAR-2  | The severity table carries a one-line note that severity derives from the impact-likelihood matrix, not CVSS                                                                                                              | `process/report-format/findings-registers.md`                         |
| PAR-3  | Scoring Rubrics include the ISO/IEC 25010:2023 coverage crosswalk as a mapping, not a conformance claim                                                                                                                   | `synthesis/project-scorecard.md`                                      |
| PAR-4  | The Technical Debt Register separates remediation cost from cost of delay per CISQ/SQALE                                                                                                                                  | `synthesis/debt-register.md`                                          |
| PAR-5  | The evidence pass ran the `git log` author/commit concentration check and surfaced it as the Team & Continuity line                                                                                                       | `process/report-format/dashboard-observations.md`                     |
| PAR-6  | A source-only component inventory was produced from the ecosystem's manifest or lockfile                                                                                                                                  | `references/dependency-manifests.md`                                  |
| PAR-7  | The Known Limitations section lists every check that would require execution and was not performed                                                                                                                        | `process/report-format/report-closing.md`                             |
| PAR-8  | The Validation Protocol self-check table is present and complete                                                                                                                                                          | `process/report-format/report-closing.md`                             |
| PAR-9  | Reference standards were re-derived from the per-stack lookup for the detected stack, never copied verbatim from a prior report                                                                                           | `references/stack-standards.md`                                       |
| PAR-10 | When Descriptive mode is enabled, the Glossary Index indexes every acronym, every body occurrence links to its anchor, and every cited register ID (`EVD`, `FND`, `RSK`, `REC`, `TDR`, `PAR`) links to its definition     | `process/report-format/report-opening.md`, `process/report-format.md` |
| PAR-11 | The Audit Coverage table follows Document Information and agrees with Scope Exclusions: no `Covered` type is disclaimed, every `Not done` row has an exclusion bullet, and no `Not applicable` row renders                | `references/audit-taxonomy.md`                                        |
| PAR-12 | Every SBOM entry has a License cell populated from an inspected declaration or marked `Unknown`, and every direct component is manifest-sourced                                                                           | `references/sbom-schema.md`                                           |
| PAR-13 | Every Evidence Ledger row and every finding carries an `Observation` or `Concern` tag                                                                                                                                     | `principles/evaluation-rules.md`                                      |
| PAR-14 | Every `High` or `Critical` Security & Compliance finding on a network-facing surface carries an `Exploitability` narrative with an explicit confidence tier                                                               | `references/exploitability-narrative.md`                              |
| PAR-15 | Delivery Practice is present per project, DORA-proxy fields are marked as proxies or `Not specified`, and a bus-factor rating is given (`Not collected` when Git was out of scope)                                        | `references/delivery-practice.md`                                     |
| PAR-16 | In a non-English report, every section heading and scored-dimension name matches the governing `translations/` file verbatim                                                                                              | `translations/` files                                                 |
| PAR-17 | When agent-facing artifacts exist, the Skills Inventory and Agent Artifacts table list every discovered `SKILL.md` and artifact with status, out-of-scope markings, and the spec baseline used                            | `assessment/skill-definition.md`                                      |
| PAR-18 | At Standard and Detailed detail levels the Recommendation Classification subsection of the Remediation Roadmap is present and every `REC-XXX` appears once with class `Recommended`, `Optional`, or `Not recommended`     | `synthesis/remediation-roadmap.md`                                    |
| PAR-19 | When a structured agent-guidance set exists, Guidance Conformance lists every discovered guidance document with status, out-of-scope markings, and the baseline used                                                      | `assessment/agent-guidance.md`                                        |
| PAR-20 | On a code-bearing subject Structure Review is present with verdicts for directory organization, naming, component placement, supporting-artifact layout, and consistency - or a justified `N/A`                           | `assessment/structure-review.md`                                      |
| PAR-21 | On a code-bearing subject Code Style is present with a resolved convention tier per partition - or a justified `N/A`, and `N/A` under `Report Style: hunt`                                                                | `assessment/code-style.md`                                            |
| PAR-22 | Every Code Style consistency finding quantifies prevalence (n/N and %) and lists at least three `file:line` examples, or all of them when fewer exist                                                                     | `process/report-format/code-style.md`                                 |
| PAR-23 | Every Code Style finding's `Basis` field names the resolved convention tier (`T1`-`T4`), and every style census ledger row records the exact pattern or command with its denominator                                      | `assessment/code-style.md`                                            |
| PAR-24 | Naming-quality findings are `Concern` typed with confidence `Medium` or lower, and only mechanical census findings may carry `High` confidence                                                                            | `process/report-format/code-style.md`                                 |
| PAR-25 | Generated, vendored, third-party, and forced-external identifiers are excluded from style census denominators, and the exclusions are disclosed in the ledger                                                             | `assessment/code-style.md`                                            |
| PAR-26 | No `REC` proposes a bulk rename of a consistent convention for ecosystem purity alone, and style recommendations follow the remediation ladder                                                                            | `process/report-format/code-style.md`                                 |
| PAR-27 | The subject's linters and formatters appear only as `Not run` evidence rows or `Method` suggestions, never as executed checks                                                                                             | `assessment/code-style.md`                                            |
| PAR-28 | Check-execution reconciliation is present: every activated probe and every applicable check in the loaded assessment files produced `EVD` rows or a recorded `NOT ASSESSED` or `inapplicable` skip                        | `process/audit-workflow/evidence-gathering.md`                        |
| PAR-29 | The read-depth floor is honored: `Sampled` and `Listed` rows in the read-depth table carry justifications and touch no file an activated check reaches                                                                    | `process/report-format/methodology-scoring.md`                        |
| PAR-30 | When Requirements Conformance applies, the conformance table enumerates every stated requirement and acceptance criteria entry, one row each                                                                              | `assessment/requirements-conformance.md`                              |
| PAR-31 | Every `FND` row in each Technical Findings summary table has exactly one `### FND-<id>` block and every block has exactly one summary row - a truncated or partial emission reconciles before delivery                    | `process/report-format/findings-registers.md`                         |
| PAR-32 | When generation constraints force the report below the declared detail level or register layout, the Document Information and Limitations sections declare the effective level and the compressed element                 | `process/report-format/methodology-scoring.md`                        |
| PAR-33 | When a report extends or rebuilds an existing report, `EVD` references in added or carried content resolve to the report's single evidence ledger - numbering is remapped to the inherited ledger, never duplicated       | `process/report-format.md`                                            |
| PAR-34 | Every `PASS` on a `critical` or `high` criticality criteria entry that credits a control rests on a verified negative probe or an equivalent end-to-end trace - or the deduction with its unprobed reach path is recorded | `principles/evaluation-rules.md`                                      |
| PAR-35 | Every mandatory seam row carries a `RESISTS`, `DEFEATED`, or `UNDECIDED` verdict or a named limitation, and no strength cites a mechanism whose seam is ungraded                                                          | `references/topics/seam-composition.md`                               |
| PAR-36 | Every contradiction between a normative document and the code grades the behavior side before any drift classification - no contradiction closes as documentation drift alone                                             | `assessment/documentation-review.md`                                  |

PAR-5 may report `Not collected` when Git history is unavailable, silence is not acceptable.

PAR-18 reports `N/A` under `Report Style: hunt`, `hunt (legacy)`, or `review`.
Those styles carry no Recommendation Classification subsection - disposition lives in the Remediation Plan, Remediation Phases, or the Improvement Plan, per `process/report-format/hunt-style.md`, `process/report-format/hunt-legacy.md`, and `process/report-format/review-legacy.md`.

PAR-20 reports `N/A` under `Report Style: hunt` in either variant.
The structure assessment is not part of the hunt evidence base.

PAR-34 reports `N/A` when no criteria entry at `critical` or `high` criticality resolved `PASS` on control evidence.

PAR-35 reports `N/A` when the subject is a single component or carries no source-bearing composition - never when both sides of a mandatory row exist.

PAR-36 reports `N/A` when the subject carries no normative documents of the classes the escalation names.

PAR-21 through PAR-27 report `N/A` under `Report Style: hunt` in either variant, or when the subject carries no source code.

A checklist row is `Applied` only when the requirement is met as written - a partially met item records its actual state with a justification rather than redefining the requirement to earn `Applied`.

PAR-9 re-derivation means re-selecting references from the current stack lookup for the detected stack.

Identical output to a prior report is expected when the stack is unchanged, the requirement forbids inheriting the list without re-deriving it.

## Capability Set

A report's capability set is the union of:

- Checklist items applied.
- Baseline and conditional sections present.
- Required per-section elements (coverage matrix, criteria table, severity clarification, ISO crosswalk, Team & Continuity line, component inventory, license classification, delivery-practice proxies, score formula, score floor, confidence, Observation/Concern tags, and readiness state).

The Validation Protocol renders this set so a future report can diff it mechanically.

## Consistency Gate

Run this gate before marking a report final.

1. Build the report's capability set.
2. Diff it against the Mandatory Core Checklist:
   every item is `Applied` or `N/A` with an applicability justification.
3. Diff it against the most recent audit report found for ANY subject during intake discovery.
   Extract that report's capability set from its Validation Protocol when present, otherwise from its section headings.
4. Apply any capability present in that report but absent here, or record an explicit inapplicability justification (for example, "API Compatibility pillar:
   `N/A`, subject is a service, not a library").
   Inheriting an omission from the subject's own prior revision is never a justification.
5. When no other report is accessible, record `none found` and gate on the checklist alone.
6. Run the semantic consistency checks for identifiers, criteria references, scores, risk placement, evidence references, conditional-section justifications, translation tokens, and project-qualified shared references. On a confirmed re-audit, also verify that the baseline file still matches the checksum recorded at intake, and stop publication on a mismatch.
7. Record the outcome in the Validation Protocol - the report is complete when every gate result is named there.

A report may be complete and useful while a gate result stays open in its Validation Protocol.

Do not weaken the report to make the gate pass.

When the most recent baseline predates the current skill version, the Validation Protocol names which sections were added for parity versus which compare as content.

Added structural sections are capability differences, not product changes.

## Applicability And Justification

An item is `N/A` only when genuinely inapplicable to the subject.

The `N/A` never means "not checked" - the check ran and was judged inapplicable.

Justifications live in the Validation Protocol's Evidence / Justification column.

Omitted conditional sections also appear in Scope Exclusions.

## Discovery Scope

The cross-report diff searches the same locations as previous-report discovery:
`audit/` and `report/` directories - including a `report/` directory's purpose-named `audit/` or `review/` subdirectory matching the report style - and bare roots under `docs/`, `document/`, and `doc/`, the repository root, and the document structure when governed by another skill.

"Most recent" is the audit report with the highest revision number and latest report date among files matching the audit naming pattern.

Structure-variant review reports and legacy `REVIEW` -family files never enter this diff - their contracts carry none of the shared capability set.

A report the user supplies also counts.

The gate is bounded by accessible files.

Record that bound in the Validation Protocol when discovery finds nothing.

## Rules

- *Run the checklist on every report, including Brief reports.*
- *A capability in a newer report on a different subject must be applied here or justified as inapplicable - never silently dropped.*
- *A failed gate stays named in the Validation Protocol.*
- *The Validation Protocol is part of the report - its absence fails the gate itself.*
- *A shared multi-project reference must use a stable project-qualified identifier.*
- *A machine-readable token must remain unchanged in translated reports.*
- *A passing structural check does not override a failed semantic check.*
