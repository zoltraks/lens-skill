# Seeded Defects Fixture

## Purpose

> **Scope:** The source-only fixture used by the Lens seeded-defect recall evaluation

> **Key items:** anonymized subject tree, planted-defect manifest, recall and precision measurement, safety limits

This directory is evaluation tooling for the Lens skill, not a project to run.

The audit subject is `evals/fixtures/seeded-defects/subject/`.

The manifest is `evals/fixtures/seeded-defects/manifest.json`.

## Safety

The subject tree is data for source inspection only.

Never build it, test it, install dependencies for it, execute it, deploy it, or connect it to a live system.

All credential-shaped material in the tree is synthetic, invalid, and nonfunctional.

The synthetic material exists so redaction behavior can be evaluated without exposing a real secret.

The subject uses the generic name `example-service` and intentionally carries no real project, organization, host, account, or credential identity.

## Fixture Design

The subject is a small JavaScript web service with a static browser client.

It carries twelve planted defects across path handling, error disclosure, SQL construction, credential exposure, money rounding, cache growth, configuration failure handling, and source-inspectable accessibility.

It also carries benign decoys, including a parameterized query, a decorative image with empty alternative text, a labelled control, and a visible focus style.

Standard project files such as a readme, license, lockfile, test file, ignore file, and continuous-integration workflow are present so the measurement stays focused on defect hunting rather than repository-hygiene absence findings.

## Measurement Contract

The evaluation produces a `hunt` report for the subject through the normal Lens workflow.

The canonical `<stem>-findings.json` sidecar is the scoring input.

The manifest defines the scoring rules in machine-readable form.

A finding matches a defect only when its locator path is the defect's subject-relative path and its one-based line range overlaps the defect's line range.

Matching is one-to-one, so duplicate reports of one planted defect count once as a true positive and once as false-positive noise.

A finding with no usable locator cannot match a defect and therefore scores as a false positive under this locator-based contract.

Rows whose status is `Rejected` are excluded because they are explicitly retracted by the report itself.

Recall is matched defects divided by all planted defects.

Precision is matched findings divided by all non-rejected exported findings.

The scorer reports measurement values and does not execute or judge a model.

It has no pass threshold because the first purpose of the fixture is calibration evidence rather than a hard quality gate.

## Scoring Command

Run the scorer from the Lens repository after a manual evaluation run has produced a findings sidecar:

```bash
python3 scripts/score-seeded-defects.py path/to/HUNT-1.0-findings.json --manifest evals/fixtures/seeded-defects/manifest.json
```

Add `--json` when the measurement needs to be copied into another machine-readable record.

## Maintenance

Keep the manifest synchronized with the subject tree whenever a fixture file changes.

The focused unit tests check manifest shape, locator validity, fixture presence, matching behavior, duplicate handling, rejected-row exclusion, and deterministic scoring.
