# Findings Export Schema

## Purpose

> **Scope:** The canonical machine-readable findings export generated in a Lens work tree

> **Key items:** work placement, filename, top-level shape, finding fields, locator rules, freshness validation, CI use

This file defines the machine-readable JSON artifact produced from `work/audit-model.json` by `scripts/export-findings.py`.

The export lets continuous-integration systems consume the audit finding register inside the validation workspace without parsing report prose.

The model and the export remain scratch under the model-retention and `work/` retention rules, while the Markdown report is the only file-delivered artifact.
A consumer that needs the export after the run copies it onward explicitly.
Lens never writes it beside the report.

## Contents

| Section                  | Line |
|--------------------------|------|
| Canonical Artifact       | 32   |
| Top Level                | 48   |
| Report Metadata          | 73   |
| Finding Record           | 81   |
| Locator Record           | 125  |
| Population Rules         | 144  |
| Validation And Freshness | 158  |
| SARIF Relation           | 171  |

Read only the sections relevant to the task.

## Canonical Artifact

The export filename derives from the report stem as `<stem>-findings.json`.

For `AUDIT-1.0.md` the artifact is `AUDIT-1.0-findings.json`, and for a language pair such as `AUDIT-1.0-EN.md` and `AUDIT-1.0-PL.md` the shared artifact is still `AUDIT-1.0-findings.json`.

The language suffix is stripped because the model holds one finding register for the pair, not one register per rendering language.

The artifact is written as `work/<stem>-findings.json` beside `work/audit-model.json`, never beside the Markdown report.

It is overwritten only when the same report revision is corrected or regenerated.

A new report revision receives a new stem and therefore a new export.

The artifact carries no timestamp and uses the corresponding report's line-ending sequence, so a stable model, report stem, and report line ending produce byte-stable UTF-8 content.

## Top Level

```json
{
 "schema": "lens-findings/1",
 "report": {
  "stem": "AUDIT-1.0",
  "subject": "<subject>",
  "revision": "<full identity>",
  "evidence_mode": "source-only",
  "scoring_policy": 3,
  "catalogue_version": 4
 },
 "findings": []
}
```

| Field      | Type   | Contents                                         |
|------------|--------|--------------------------------------------------|
| `schema`   | string | Exactly `lens-findings/1`                        |
| `report`   | object | Report and model provenance, see Report Metadata |
| `findings` | array  | One object per model finding, in model order     |

No other top-level field is part of schema version 1.

## Report Metadata

`stem` is required and records the canonical report stem after the language suffix is removed.

The remaining metadata fields are copied from `scope` when present: `subject`, `revision`, `evidence_mode`, `scoring_policy`, and `catalogue_version`.

They are provenance for consumers and never replace the report's own Document Information rows.

## Finding Record

Each finding object carries this shape:

```json
{
 "id": "FND-SEC-001",
 "rule_id": "SEC-INJ",
 "criterion_id": "SEC-INJ",
 "project": "api",
 "severity": "HIGH",
 "confidence": "HIGH",
 "status": "Open",
 "claim_class": "confirmed defect",
 "locator": {"path": "src/db.py", "line": 12, "end_line": 18},
 "evidence_kind": "INSPECTED",
 "evidence": ["EVD-002"],
 "message": "User-controlled input reaches the query string."
}
```

| Field           | Type           | Contents                                                                   |
|-----------------|----------------|----------------------------------------------------------------------------|
| `id`            | string         | Finding identifier, `FND-<pillar>-NNN`                                     |
| `rule_id`       | string         | Stable catalogue criteria id when present, otherwise the model criteria id |
| `criterion_id`  | string         | Exact model criteria id the finding cites                                  |
| `project`       | string, opt.   | Owning project name in a multi-project model                               |
| `severity`      | string         | `CRITICAL`, `HIGH`, `MEDIUM`, or `LOW`                                     |
| `confidence`    | string         | `HIGH`, `MEDIUM`, or `LOW`                                                 |
| `status`        | string         | Finding lifecycle token in the resolved report style's vocabulary          |
| `claim_class`   | string         | Model claim class                                                          |
| `locator`       | object or null | Primary file locator, see Locator Record                                   |
| `evidence_kind` | string         | Kind of the primary evidence record                                        |
| `evidence`      | string array   | Every cited evidence id in the finding's citation order                    |
| `message`       | string         | The finding observation copied verbatim                                    |

`rule_id` is the stable rule identity a CI system uses for trend comparison.

`criterion_id` stays present because multi-project models can qualify catalogue entries while the catalogue id remains shared.

`project` is omitted for a single-project model rather than repeated on every row.

`status` is not collapsed across report styles because audit, hunt, brief, and review styles own different lifecycle vocabularies.

## Locator Record

`locator` is either `null` or an object with these fields:

| Field      | Type          | Contents                                                |
|------------|---------------|---------------------------------------------------------|
| `path`     | string        | Repository-relative source path as recorded in evidence |
| `line`     | integer       | One-based first line of the cited range                 |
| `end_line` | integer, opt. | One-based last line when the range spans multiple lines |

The primary evidence record is the first cited record carrying a repository path and a positive line locator.

When no cited record is code-local, the first cited record supplies `evidence_kind` and `locator` is `null`.

A line is never fabricated for an architectural, absence, process, or requirement finding that has no defensible file line.

The schema carries no fields for evidence excerpts, content hashes, commands, or working directories, and the exporter never derives those values into another field.
The model's redaction contract still governs the observation copied into `message`.

## Population Rules

Every record in the model's `findings[]` register exports, including closed and passing lifecycle records.

Coverage candidates, probes, and checks do not export until they become `FND` findings.

A model with no findings produces an export whose `findings` array is empty, because consumers still need the explicit empty result.

Finding order equals model order and never sorts by severity, so the artifact remains diff-stable against the report register.

The exporter copies only model fields and never repairs a missing severity, confidence, evidence citation, or message.

An incomplete or inconsistent model fails export instead of receiving invented values.

## Validation And Freshness

`python3 scripts/export-findings.py <report> --model <audit-model.json>` writes the canonical artifact after validating the fields it consumes.

`python3 scripts/export-findings.py <report> --model <audit-model.json> --check` parses the existing export and compares it with a fresh derivation from the same model and report stem.

The check reports missing, stale, reordered, duplicated, or schema-incompatible records and exits nonzero.

The delivery gate in `scripts/finalize-report.py` runs the write mode after the model check passes, so the validation artifact is fresh by construction.
The run state declares the expected path with artifact kind `findings` before that gate, and the gate reconciles both the written file and the declaration.

Manual edits to the export are not authoritative - edit the model, regenerate the report registers, and re-export.

## SARIF Relation

This JSON artifact is the canonical Lens machine-readable export because it preserves Lens claim classes, evidence kinds, status vocabulary, and criteria identity without loss.

The SARIF mapping in `references/topics/sarif-interchange.md` remains an optional downstream interoperability mapping for tools that already consume SARIF.

A SARIF translation must follow that mapping's locator, fingerprint, severity, and no-fabrication rules rather than treating this schema as a bag of scanner results.
