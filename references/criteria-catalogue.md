# Criteria Catalogue

## Purpose

> **Scope:** The criteria record schema, minimum criteria families, applicability rules, and the freeze discipline that anchors every audit score and verdict

> **Key items:** criteria records, families, applicability freeze, crosswalk integrity, criticality and weight

This file defines how an audit declares the criteria it evaluates before it reads the evidence.

A criteria entry is an evaluable requirement with an identifier, a method, and a sufficiency rule - not a folder name, a section heading, or a checklist of presence.

Apply `principles/evaluation-rules.md` throughout.

The catalogue is per-audit: the criteria planner stage of `process/audit-model.md` selects, adapts, and freezes it for the subject, and `references/evidence-schema.md` defines the outcome states each criteria entry resolves to.

Under scoring policy 3 the planner starts from the fixed catalogue in `references/criteria-catalogue.json` - the canonical dimension order and tiers, fixed criteria ids, weights, criticality, declared level anchors, `na_rules`, and severity anchors - and the model's completeness, membership, level, and census/history decisions are checked mechanically against it per `process/readiness-scoring.md`.

## Contents

| Section                | Line |
|------------------------|------|
| Criteria Records       | 32   |
| Applicability Freeze   | 61   |
| Criteria Families      | 81   |
| Criticality And Weight | 131  |
| Catalogue Cardinality  | 139  |
| Crosswalk Integrity    | 147  |

Read only the sections relevant to the task.

## Criteria Records

Every criteria entry in `audit-model.json` `criteria[]` carries these fields:

| Field           | Required content                                                               |
|-----------------|--------------------------------------------------------------------------------|
| `id`            | Three-letter family-prefixed identifier, for example `SEC-AUTHZ`               |
| `source`        | Requirement origin: stakeholder requirement, adopted standard with             |
|                 | version, auditor-proposed criteria entry, or reconstructed assumption          |
| `applicability` | `applicable`, `conditional`, or `not applicable` with a one-line reason        |
| `criticality`   | `critical`, `high`, `medium`, or `low` - a `critical` criteria entry gates the |
|                 | headline score                                                                 |
| `weight`        | Relative weight inside its dimension                                           |
| `expected`      | The outcome that satisfies the criteria entry                                  |
| `method`        | The collection and analysis method required                                    |
| `sufficiency`   | What evidence suffices, per `references/evidence-schema.md`                    |
| `dimension`     | The product dimension it feeds, or `process` for a non-product family          |

Criteria identifier rules:

- Every criteria-entry `id` starts with a **three-letter uppercase prefix** (`<FAM>-<SUBJ>`, such as `TST-UNIT`, `MNT-COHES`, `DEP-BUILD`, `SCA-POOL`, `COM-DATA`, `DLY-HIST`, `SKL-PRES`)
  - never a four-or-more-letter prefix (`TEST-`, `MAINT-`, `DEPLOY-`, `SCALE-`, `COMP-`,
  `DELIV-`, `SKILL-`).
- Omit numeric suffixes (`-01`, `-1`) when only one criteria entry uses a given `<FAM>-<SUBJ>` stem, and append `-01`, `-02` only when multiple distinct criteria in the same report share the same `<FAM>-<SUBJ>` stem.

Distinguish stakeholder requirements from auditor-proposed criteria and reconstructed assumptions in `source` - the reader must see which requirements the subject actually made.

Record the product profile the catalogue was tuned to: product type, intended users, deployment topology, data sensitivity, operating scale, critical functions, external contracts, and the release purpose, distinguishing supplied facts from auditor reconstructions.

## Applicability Freeze

Freeze the applicable criteria set - the denominator - before reading favorable or unfavorable findings.

Deciding a criteria entry is inapplicable after its evidence turned out unfavorable is denominator gaming.

Every post-freeze applicability change carries a recorded reason in `audit-model.json` and a visible justification in the report.

`NOT_APPLICABLE` means the criteria entry cannot apply to the deployment model, with the contextual-applicability justification from `principles/evaluation-rules.md` - never "not checked" or "evidence was missing".

## Grading Against Anchors

A criteria entry's `level` comes only from the anchor set its catalogue record declares - never from a graduated intuition about how well the subject did.
Read the entry's anchors in `references/criteria-catalogue.json` before assigning the level - `scripts/check-model.py --anchors <id>` prints one entry's declared set.
Coarse anchor sets force honest binary grading: when the underlying reality sits between two anchors, grade the lower one and carry the nuance in the entry's notes rather than inventing a level the catalogue does not declare.

Some anchor sets assume a team topology the subject does not have - a review-practice criterion whose anchors presuppose merge commits or committed review artifacts has no anchor whose precondition fires on a trunk-only single-author history, even when that history is strictly worse than the worst anchored case.
When no anchor's precondition fires, grade against the nearest anchor by direction - a case worse than the `FAIL` anchor's precondition still grades `FAIL` - and record the topology mismatch in the entry's notes: the absent artifacts are usually a continuity or bus-factor signal, and it belongs to the criteria that measure those rather than to an invented anchor here.
A recurring topology mismatch across audits is catalogue-gap evidence - report it through the skill's session review instead of adapting anchors mid-audit, because anchor changes are scoring-policy changes.

## Criteria Families

These families are the minimum set the planner starts from.

Add or adapt families when the product profile justifies it, and record the adaptation.

| Prefix | Family / Dimension                                                                |
|--------|-----------------------------------------------------------------------------------|
| `FNC`  | Functional completeness and correctness, including negative and boundary cases    |
| `TST`  | Testing, test isolation, pipeline coverage, and suite execution                   |
| `ARC`  | Architecture, layering, abstractions, session/state isolation, dependency edges   |
| `CQY`  | Code quality, static analysis, dead code, duplication, error-path hygiene         |
| `STK`  | Stack alignment, idiomatic framework and runtime conventions                      |
| `DEP`  | Dependencies, supply chain, build, container, and deployment pipeline signals     |
| `MNT`  | Maintainability, cohesion, readability, and change management                     |
| `STR`  | Physical directory layout, file naming, and code division                         |
| `STY`  | In-code identifier naming, style consistency, readability, convention enforcement |
| `SCA`  | Scalability, resource bounds, state scaling, and non-functional targets           |
| `SEC`  | Authorization paths, secret lifecycle, configuration exposure, misuse resistance  |
| `COM`  | Compliance, data retention, audit trail, and governance documentation             |
| `REL`  | Data integrity, transaction consistency, recovery, failure handling               |
| `PRF`  | Performance and latency under the stated intended workload                        |
| `OBS`  | Observability, logging, correlation, health checks, metrics, and alerting         |
| `OPS`  | Operational readiness, rollback, backup, monitoring, and failure recovery         |
| `DOC`  | Documentation presence, currency, operator coverage, and interface reference      |
| `CMP`  | Interface and version compatibility across contracts and stored data              |
| `INT`  | Product-appropriate interaction: CLI scripting, errors, or UI behavior            |
| `ACC`  | Conditional conformance: source-inspectable accessibility of UI-bearing subjects  |
| `DLY`  | Process: delivery practice, commit history, bus factor, release cadence           |
| `CPR`  | Process: copyright, originality, and license declarations                         |
| `SKL`  | Process/conformance: Agent Skill and agent-guidance artifacts                     |
| `SAF`  | Conditional: hazards, fail-safe behavior where consequences warrant               |
| `MDL`  | Conditional: model/retrieval quality where the product depends on it              |

The `ACC` family is a conditional conformance family defined in `references/topics/accessibility-baseline.md`, not a score-channel addition to the canonical catalogue.

Its entries use `channel: "conformance"` and `catalogue_id: null`, so the fixed scoring-policy-3 catalogue remains at 99 entries and dimension scores stay unchanged.

`FNC` criteria are planned and evidenced per `assessment/correctness-review.md`, which owns the defect-pattern and shipped-surface completeness censuses.

Compatibility criteria cover every external contract the subject exposes - service protocols, CLI flags and exit behavior, configuration schemas, persisted data, and supported version combinations - not only libraries.

Deployable binaries carry breaking-change surface the same as packages.

Deployment-pipeline criteria inside `DEP` resolve `not applicable` at planning when the intake automation signal census records `none` for the project, with the census cited as the recorded reason - the census precedes the applicability freeze, so this is not denominator gaming.

Under an `external` census the pipeline criteria stay applicable only for what the external pointer establishes.

Assess delivery practice, team continuity, and license obligations in separate process families marked `process` - their results remain release gates where applicable but never enter the product-quality aggregate.

## Criticality And Weight

A `critical` criteria entry is one whose `FAIL` state prevents safe release, operation, or maintenance of the subject as scoped - a non-compensatory gate.

Weight reflects the criteria entry's contribution inside its dimension and is frozen with the catalogue.

New weights, criteria, or applicability decisions after publication require a scoring-policy version bump recorded in the audit model.

## Catalogue Cardinality

The canonical catalogue in `references/criteria-catalogue.json` is frozen at 99 criteria entries.

A change that adds a criteria entry must remove or merge an existing entry in the same change set, so the count stays 99 - the catalogue grows by replacement, never by accretion.

Every cardinality change bumps `catalogue_version` and is recorded like any other catalogue change.

## Crosswalk Integrity

A standards crosswalk - such as the ISO/IEC 25010:2023 map in `synthesis/project-scorecard.md` - points at actual evaluated criteria and names unresolved gaps.

Listing nine characteristic names does not demonstrate nine-characteristic coverage.

Each mapped row cites the criteria that produced its evidence, and unmapped or unresolved characteristics are named, not implied.
