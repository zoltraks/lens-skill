# Technical Debt Register

## Purpose

> **Scope:** A formal inventory of technical debt items, distinct from the risk register

> **Key items:** `TDR-[001]` indexing, debt category, remediation cost, cost of delay, `FND-XXX` traceability

This file defines the Technical Debt Register (TDR), a structured inventory of debt items that are not security risks but compound over time.

It is distinct from the Risk Register: risks describe what could go wrong, debt describes accumulated cost that is already present and invisible.

Use CISQ characteristics to organize structural debt and a SQALE-inspired distinction between remediation cost and the ongoing cost of leaving debt in place.

Claim use of the SQALE method only when its quality and estimation models were actually applied.

Apply `principles/evaluation-rules.md` throughout.

Every debt item must trace to a concrete finding or a concrete observation in the code.

## Contents

| Section                   | Line |
|---------------------------|------|
| When This Applies         | 35   |
| Table Format              | 44   |
| What Belongs Here         | 64   |
| What Does Not Belong Here | 75   |
| Cost Model                | 81   |
| Rules                     | 105  |
| Example Row               | 113  |

Read only the sections relevant to the task.

## When This Applies

Include the TDR when the assessment surfaces structural debt items that are not captured as risks:
dead code, duplicated logic, low-value tests, hardcoded values that should be configurable, advisory-only checks, or shortcuts.

When no such items exist, omit this conditional section and note the reason in Scope Exclusions.

Do not duplicate the risk register here.

## Table Format

Use this fixed column order:

| Debt | Item | Category | Source |
|------|------|----------|--------|

When the report language is not English, apply the column header translations from the matching `translations/` file.

Column meanings:

- **Debt**: `TDR-[001]` ascending sequentially in one report-global sequence.
- **Item**: a concrete, neutrally stated debt, anchored to a file or pattern.
- **Category**: one of the CISQ characteristics the debt degrades: `Reliability`, `Performance Efficiency`, `Security`, `Maintainability`.
- **Source**: the `FND-XXX` identifier that produced this item, or `Direct observation` when it stems from code review without a standalone finding.
  When the producing finding is closed and carries no `###` block in the current revision, a resolved item marks the source `Direct observation` and cites the retired identifier inside a code span.
- **Cost**: evidence-based person-hour/day range or a qualitative note, never `Insufficient information`, and the field is omitted entirely when nothing is estimable.
- **Delay**: quantified ongoing cost over a stated horizon or a qualitative note, never `Insufficient information`, and the field is omitted entirely when nothing is estimable.
- **Status**: `Open` by default.

## What Belongs Here

- Dead code and suppressed-warning annotations that mask unused code.
- Low-value or structure-only tests that assert no real behavior.
- Duplicated logic that should be a shared abstraction.
- Hardcoded values that should be named constants or configuration.
- Non-security validation checks whose result is computed but discarded.
- Workarounds and shortcuts documented as such.

Discarded authorization results belong in security findings and the risk register, not this list.

## What Does Not Belong Here

- Security risks. Those belong in the Risk Register.
- Missing features. The TDR records debt in existing code, not absent functionality.
- Subjective style preferences with no maintainability cost.

## Cost Model

Use a declared estimation basis rather than converting `Low`, `Medium`, and `High` into arbitrary hours.

Qualitative ratings may remain when numeric inputs are unavailable, but are not summable costs.

For each numeric range, record the estimator or model, assumptions, confidence, unit, and included work: implementation, tests, review, migration, rollout, and verification.

Define hours per person-day if converting units, and keep engineering effort separate from elapsed delivery time.

For cost of delay, use evidenced change frequency, extra effort per change, incident impact, or operating expense over a specified horizon.

Do not invent incident probabilities or monetary losses from source inspection.

Label scenario estimates as estimates, not measured values or commitments.

Describe the approach as SQALE-inspired unless an actual SQALE quality and estimation model was used.

[SQALE's author explains](https://www.cutter.com/article/managing-technical-debt-sqale-method-490726) remediation cost and non-remediation cost as distinct calibrated models, not severity labels.

Link overlapping work to one canonical recommendation and count its cost once across registers and projects.

Do not double-count a security remediation as both risk work and structural debt.

## Rules

- One row per distinct debt item. Do not merge unrelated items.
- Every item must trace to a `FND-XXX` or be marked `Direct observation` with a cited file.
- State each item as a property of the code, never as a fault of a person.
- Keep remediation cost and cost of delay anchored to evidence, not intuition.
- A debt item may also be a recommendation target, reference it from the roadmap by its source finding, not by `TDR-XXX`.

## Example Row

```
| TDR-001 | Unused code | Maintainability | FND-CQY-002 | Insufficient information | Insufficient information | Open |
```
