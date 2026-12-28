# Evidence Schema

## Purpose

> **Scope:** The canonical evidence kinds, outcome states, record fields, sufficiency rules, advisory states, and coverage labels used by the audit model

> **Key items:** `DECLARED`, `INSPECTED`, `STATICALLY_DERIVED`, `EXECUTED`, `MEASURED`, `CORROBORATED`, outcome vocabulary, claim sufficiency, advisory states, coverage labels

This file defines the evidence vocabulary the audit model uses, per `process/audit-model.md`.

It answers two questions for every claim: what kind of observation supports it, and what that kind can and cannot establish.

Apply `principles/evaluation-rules.md` throughout.

The report-level `Basis` vocabulary (`inspected`, `reported`, `inferred`, `executed`) and the ledger `Observation` / `Concern` tags stay unchanged - the kinds below are the analytic layer recorded in the audit model and cited in finding `Evidence` fields, with the mapping defined here.

## Contents

| Section                          | Line |
|----------------------------------|------|
| Evidence Kinds                   | 33   |
| Outcome States                   | 65   |
| Evidence Records                 | 86   |
| Supplied And Historical Evidence | 148  |
| Coverage And Collection          | 156  |
| Claim Sufficiency                | 170  |
| Closure Rules                    | 189  |
| Advisory States                  | 201  |
| Coverage Labels                  | 226  |

Read only the sections relevant to the task.

## Evidence Kinds

| Kind                 | What it can establish                                              | What it cannot establish by itself           |
|----------------------|--------------------------------------------------------------------|----------------------------------------------|
| `DECLARED`           | A document, maintainer, or artifact states an intention or result  | Implementation or successful operation       |
| `INSPECTED`          | A specific source or configuration property was observed           | Runtime behavior outside the traced scope    |
| `STATICALLY_DERIVED` | A property derived from a sufficiently resolved graph or code path | Behavior involving unresolved dynamic paths  |
| `EXECUTED`           | A commissioned procedure produced a recorded result                | Properties not exercised by that procedure   |
| `MEASURED`           | A property measured under stated conditions                        | Performance outside those conditions         |
| `CORROBORATED`       | Multiple relevant, sufficiently independent observations agree     | Universal correctness or exhaustive coverage |

The kinds are not one universal ranking.

Full source and module inspection may satisfy a structural claim, while a performance claim normally needs measurement.

Two statements copied from one source are not independent corroboration.

### Mapping To The Report Vocabulary

| Kind                 | Report `Basis` | Report tag  | Notes                                              |
|----------------------|----------------|-------------|----------------------------------------------------|
| `DECLARED`           | `reported`     | Observation | Intent or stated result, never the current control |
| `INSPECTED`          | `inspected`    | Observation | Direct source/config observation                   |
| `STATICALLY_DERIVED` | `inferred`     | Observation | Derivation path and unresolved edges recorded      |
| `EXECUTED`           | `executed`     | Observation | Commissioned run under an executed evidence mode   |
| `MEASURED`           | `executed`     | Observation | `EXECUTED` with workload and condition fields      |
| `CORROBORATED`       | `inferred`     | Concern     | Names the independent observations combined        |

Under `source-only` evidence mode only `DECLARED`, `INSPECTED`, `STATICALLY_DERIVED`, and `CORROBORATED` may appear.

`EXECUTED` and `MEASURED` require `executed-readonly` or `executed-commands` per the evidence mode rules, or they arrive as `DECLARED` / `Reported` artifacts produced outside the audit.

## Outcome States

Every criteria result uses exactly one of these states:

| State            | Meaning                                                                  |
|------------------|--------------------------------------------------------------------------|
| `PASS`           | The criteria entry is satisfied within the assessed scope, with evidence |
| `FAIL`           | The criteria entry applies and is violated, with evidence of violation   |
| `PARTIAL`        | A known, demonstrated subset satisfies the criteria entry                |
| `UNKNOWN`        | Evidence exists but cannot decide the criteria entry                     |
| `NOT_ASSESSED`   | The criteria entry applies but no method ran against it                  |
| `NOT_APPLICABLE` | The criteria entry cannot apply to this subject's deployment model       |

`PARTIAL` always names the demonstrated subset - it never means "a test was not executed".

`NOT_ASSESSED` and `NOT_APPLICABLE` both require a recorded reason.

The mapping to report markers is `PASS` / `FAIL` / `PARTIAL` / `UNKNOWN` / `N/A` unchanged, with `NOT_ASSESSED` rendered as `Not assessed` and `NOT_APPLICABLE` rendered as `N/A` where the report vocabulary requires it - the underscored model token never appears in report tables.

Executed-procedure rows keep their own runner vocabulary (`PASS`, `FAIL`, `ERROR`, `BLOCKED`, `SKIPPED`, `NOT RUN`) per `principles/evaluation-rules.md` - a runner status is not a criteria-entry outcome, and `NOT RUN` never counts toward `PASS`.

## Evidence Records

Every material observation or procedure in `audit-model.json` carries a record with these fields:

| Field         | Required content                                                        |
|---------------|-------------------------------------------------------------------------|
| `id`          | `EVD-NNN`, unique within the audit                                      |
| `audit`       | The audit identity and report revision                                  |
| `subject`     | Full subject revision or content identity                               |
| `kind`        | One of the six evidence kinds                                           |
| `collector`   | The stage or agent that produced the record                             |
| `method`      | How the observation was produced                                        |
| `timestamp`   | Collection time, ISO 8601                                               |
| `tool`        | Tool and version where applicable, `null` for manual inspection         |
| `locator`     | For `INSPECTED`: path, symbol, line range, optional concise or redacted |
|               | excerpt, and optional content digest                                    |
| `procedure`   | For `EXECUTED`/`MEASURED`: the literal command or procedure exactly     |
|               | as invoked, declared scope (suite selector, glob, directory argument),  |
|               | working directory, environment profile, features/target,                |
|               | exit status, artifact digest, isolation root,                           |
|               | and audit-created harness disclosure                                    |
| `result`      | What was observed - for a failed `EXECUTED` result, the triage class    |
|               | (`subject`, `harness`, `environment`, `inconclusive`) and its basis     |
| `claims`      | Claim or criteria IDs the record supports                               |
| `limits`      | What the record cannot establish                                        |
| `sampling`    | Sampling depth and selection rule, `full` for complete review           |
| `counter`     | Counter-evidence examined                                               |
| `redaction`   | `none`, `redacted`, or `withheld` with reason                           |
| `unavailable` | Reason when expected evidence could not be produced, `null` otherwise   |

Method is recorded separately from outcome - a recorded command is not a passed check.

A repository-relative path without an excerpt, symbol, or recorded observation is a locator, not sufficient evidence.

Any evidence record may carry optional `locator.excerpt`, a short quoted symbol or snippet of at most 300 characters, redacted when necessary.

When present, `scripts/check-model.py` verifies that the excerpt occurs inside the cited line range, with line endings normalized.

`locator.content_sha256` may supplement the excerpt but never replaces it.

Apply the candidate filter in `references/topics/false-positive-patterns.md` before accepting a vulnerability claim as confirmed.

Favorable claims carry the same record discipline as unfavorable ones.

### Redaction

Never retain raw credentials, tokens, passwords, or keys in records, snippets, or logs.

A redacted example still demonstrates the mechanism - record `[REDACTED]` in place of the value per `principles/evaluation-rules.md`.

Secret-exposure census evidence carries a stricter rule because even fragments can replay or narrow a credential.

Omit `locator.excerpt` and `locator.content_sha256` for those rows and record `redaction` as `withheld` with the reason.

Never retain the value, a substring, a decoded form, a digest, a prefix or suffix, or a redacted line that preserves entropy, length, or character-position information.

The sufficient locator is the exposure class, path, line range, tracked or working-tree state, and confirmation rationale.

A variable, setting, or connection key may be named only when it carries no credential material or account-identifying value embedded in the secret.

A file or directory name that carries credential material is likewise withheld to the nearest safe parent path.

## Supplied And Historical Evidence

A committed or supplied artifact (CI output, scan result, prior report, coverage export) keeps its original revision and environment in the record.

Reuse it only after checking it remains relevant to the current claim.

It is `DECLARED` / `Reported` evidence regardless of who produced it, and it is never relabeled as executed during the current audit.

## Coverage And Collection

Inventory all in-scope source files before sampling.

Classify each file as production code, unit or integration test, test support, generated code, vendored code, example, or script - `scripts/scan-structure.py` additionally separates the non-code classes doc, config, asset, and other inside the same `inventory[]` records.

Record excluded and unread files explicitly in `inventory[]` and the Scope Exclusions section.

Security-critical and data-integrity paths target full path review.

Lower-risk areas may use risk-directed sampling, which records its limits in `sampling`.

A failed parse or unavailable tool creates a collection limitation recorded in `limits`, never a silent hole in coverage figures.

## Claim Sufficiency

Each claim class names the verification that is sufficient and the substitutes that are not.

| Claim or risk                   | Sufficient verification                                                                  | Insufficient substitute                                   |
|---------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| No secret in process arguments  | All supported invocation paths avoid secret-bearing argv, inspected or executed          | A warning while the secret path remains accepted          |
| Automated merge verification    | Configured enforcement plus a recorded run on the applicable branch and targets          | One local test run                                        |
| License-policy conformance      | Complete applicable inventory plus scan or manual obligation review                      | Policy file presence                                      |
| Native dependency provisioning  | Recorded acquisition, version, integrity, and successful provisioning or build           | A dependency-policy check passing                         |
| Concurrency or latency target   | Defined workload, environment, warmup, duration, error budget, percentile target         | A mechanism description with no defined load              |
| Authorization isolation         | Per-entry-point negative cases over permitted and denied resources                       | Existence of one permission helper                        |
| Test adequacy                   | Exercised critical behaviors and failure paths, with results                             | Counted test functions                                    |
| Deployability                   | Recorded build or provisioning on the intended target                                    | A Dockerfile or compose file being present                |
| Feature shipped on a branch     | Marker greps and path reads at the target ref (`git grep`, `git show`, `git ls-tree`)    | The change-record or spec document existing on that ref   |
| Runtime or fidelity equivalence | Executed or measured result on the surface the clause names (hardware, timing, platform) | Source presence, unit tests, or a similar-surface harness |

Extend this table in the criteria catalogue when a subject needs a claim class it lacks.

## Closure Rules

A criteria entry closes only on evidence that establishes its intended postcondition.

A warning can close a visibility criteria entry, such as "the risk is disclosed to the operator".

A warning cannot close a prevention criteria entry, such as "no secret reaches the process argument list", unless an authorized owner explicitly accepts it as a compensating control - and the residual exposure is then recorded, not erased.

A "not run" control never appears as successful verification.

Formal acceptance changes a risk's disposition, not its technical effectiveness, and never earns remediation credit.

## Advisory States

Dependency-advisory cells and records use exactly these states:

| State                              | Meaning                                                              |
|------------------------------------|----------------------------------------------------------------------|
| `KNOWN_APPLICABLE`                 | An advisory covers the component and the vulnerable path applies     |
| `KNOWN_MITIGATED`                  | An advisory applies but a recorded control removes the exposure      |
| `KNOWN_NOT_APPLICABLE`             | An advisory exists but the vulnerable path is disabled or absent     |
| `UNDER_INVESTIGATION`              | Advisory analysis has started but applicability remains undetermined |
| `NONE_IDENTIFIED_BY_RECORDED_SCAN` | A recorded scan or check found no advisory for the component         |
| `NOT_CHECKED`                      | No advisory source was consulted for the component                   |

The SBOM `Advisory` column renders the compact forms `Applicable`, `Mitigated`, `Not applicable`, `Under investigation`, `None identified`, and `Not checked`.

`UNDER_INVESTIGATION` corresponds to the OpenVEX `under_investigation` status and means the answer is not yet known.

When VEX alignment is claimed, a `Not applicable` cell names the OpenVEX justification `component_not_present`, `vulnerable_code_not_present`, `vulnerable_code_not_in_execute_path`, or `vulnerable_code_cannot_be_controlled_by_adversary`.

A `Mitigated` cell claiming OpenVEX `not_affected` semantics names `inline_mitigations_already_exist`. Other mitigations remain Lens-specific mitigation evidence rather than a VEX equivalence claim.

Every non- `NOT_CHECKED` state records its provenance - which scan, advisory artifact, or inspection established it - and `KNOWN_MITIGATED` / `KNOWN_NOT_APPLICABLE` carry the mitigation or disabling evidence.

`NOT_CHECKED` is a disclosed gap, never silently upgraded to `NONE_IDENTIFIED_BY_RECORDED_SCAN`.

## Coverage Labels

Criteria-coverage reporting uses exactly these labels:

| Label                         | Meaning                                                |
|-------------------------------|--------------------------------------------------------|
| `COMPLETE_FOR_DECLARED_SCOPE` | Every applicable criteria entry has a resolved outcome |
| `PARTIAL`                     | Some applicable criteria are resolved, gaps recorded   |
| `NOT_ASSESSED`                | The criteria family or method was not exercised        |
| `NOT_APPLICABLE`              | The family cannot apply to this subject                |

Broad engagement labels always disclose the evidence mode beside them.

A static source review is not a penetration test, and an embedding-component review is not an organizational AI-governance assessment.

The Audit Coverage matrix keeps its own type-level vocabulary per `references/audit-taxonomy.md` - these labels describe criteria coverage, not engagement coverage.
