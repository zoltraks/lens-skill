# SARIF Interchange

## Purpose

> **Scope:** Reading committed SARIF as reported evidence and optionally mapping Lens findings to SARIF 2.1.0

> **Key items:** `kind`, `level`, `ruleId`, tool versions, suppressions, baseline state, rank, fingerprints

This note summarizes the SARIF 2.1.0 semantics needed by Lens audits.

Snapshot date: 2026-12-07.

Feeds `process/audit-workflow/evidence-gathering.md` and `assessment/security-review.md`.

## Part A - Reading Committed SARIF

A committed `.sarif` file is `Reported` evidence produced outside the audit unless the user explicitly commissioned a non-mutating analyzer under an executed evidence mode.

Record the producing tool name, version or semantic version, driver and relevant extensions, analysis timestamp when present, target revision or checkout root when present, and the file's own timestamp or content digest.

SARIF `result.kind` values are `fail`, `pass`, `review`, `open`, `informational`, and `notApplicable`.

A `pass` means the rule was evaluated and no problem was found.

An `open` means the tool could not decide whether a problem exists.

A `review` means the result requires human review.

An `informational` result does not itself indicate a problem.

A `notApplicable` result means the rule was not evaluated because it does not apply to the target.

Never count non-`fail` kinds as vulnerabilities.

`result.level` values are `none`, `note`, `warning`, and `error`, with tool-specific defaulting rules. Level is severity signaling, not Lens severity by itself.

`result.rank` is a 0.0-to-100.0 priority meaningful only for `kind: fail`, defaults to unknown when absent, and is not comparable across tools without calibration.

`baselineState` is relative to a baseline run: `new`, `unchanged`, `updated`, or `absent`.

A `suppressions` array describes suppression state: absent or null means suppression information is unavailable and consumers treat the result as not suppressed, an empty array means known-not-suppressed, and non-empty entries require reading their status and justification.

Record suppressions and baselines rather than silently dropping results.

GitHub code scanning consumes a SARIF subset, requires stable file paths and `ruleId`, and uses `partialFingerprints` to match logically identical results across runs. Its examples use keys such as `primaryLocationLineHash` and start-column fingerprints.

GitHub may attempt fingerprint generation when fingerprints are missing, but duplicate-alert avoidance is strongest when the producer emits stable fingerprints itself.

## Part B - Optional Lens Export Mapping

The canonical Lens delivery sidecar is the JSON artifact defined in `references/findings-export-schema.md`.

A downstream optional translator may map that export or the underlying model findings to SARIF without changing report generation.

The mapping is not part of the audit and never replaces the Markdown report or canonical JSON sidecar.

Use one deterministic `ruleId` per Lens defect class or criteria-backed finding type, never per report wording.

Map an open confirmed finding to `kind: fail`. Unresolved candidates are not exported as failures.

Map Lens severity to SARIF `level` only through an explicit documented table, because the vocabularies are not identical.

Use `rank` only if Lens defines a calibrated 0-to-100 priority. Otherwise omit it.

Put the primary `file:line` evidence in `physicalLocation` when the finding is code-local.

Non-code findings without a stable artifact location need a logical location or must be omitted rather than receiving a fabricated line.

Use `partialFingerprints` with a versioned key derived from stable rule, normalized path, symbol or line content, and finding identity inputs.

Do not include secrets or personal data in fingerprint input, messages, snippets, or artifact contents.

Mark baseline and suppression fields absent unless the export tool actually performs baseline comparison or suppression evaluation.

## Live Check

When web fetch is available, spot-check the OASIS SARIF 2.1.0 errata specification and GitHub's SARIF support reference for changed semantics.

Record whichever baseline - this snapshot or the live pages - the audit used, and note drift in Known Limitations.

The check is best-effort, never blocks the audit, and never executes the audited project.
