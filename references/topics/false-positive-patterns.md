# False-Positive Patterns

## Purpose

> **Scope:** Checklist for verifying suspected vulnerabilities before they become findings

> **Key items:** validation chain, conditional reachability, trust context, bounds arithmetic, API contracts, concurrency, impact, defense in depth, dismissal records

This file independently distills the Trail of Bits `fp-check` reference listed in `references/source-catalog.md`.

The upstream material is CC-BY-SA-4.0. This baseline is paraphrased rather than copied.

Snapshot date: 2026-12-07.

Feeds `process/audit-model.md` and `assessment/security-review.md`.

## Candidate Checklist

Apply every applicable item to each vulnerability candidate before assigning a finding identifier.

1. Trace the complete validation chain backward from the dangerous operation, including validation in callers and earlier branches.
2. Reconstruct the conditional path that reaches the candidate and test whether arithmetic or state constraints make the claimed condition impossible.
3. Separate defensive assertions, guards, and cleanup code from exploitable operations.
4. Confirm the complete data path from an attacker-influenced source to the operation instead of inferring reachability from a suspicious pattern.
5. Identify the actual data source and trust level, distinguishing external input, server-controlled values, configuration, constants, and installation-time data.
6. Compare validation arithmetic with later allocation, indexing, subtraction, loop bounds, and size calculations.
7. For a time-of-check-to-time-of-use claim, prove which actor or concurrent operation can change the checked object between check and use.
8. Read the API, framework, or language contract before claiming memory corruption, overflow, injection, or unsafe behavior.
9. Verify the threading and ownership model before reporting a race condition.
10. Distinguish production paths from tests, debug paths, setup-only code, unreachable modules, and examples.
11. Establish concrete security impact rather than reporting theoretical or operational degradation as a vulnerability.
12. Distinguish failure of a defense-in-depth layer from failure of the primary control.
13. Record the counter-check result and residual uncertainty for every retained candidate, and discard or downgrade candidates the checklist refutes.

## False-Positive Red Flags

Treat these as prompts for deeper verification, never as automatic innocence:

- A fragment was reviewed without its callers, guards, feature flags, registration, or deployment path.
- The claim assumes attacker control without a stepwise source-to-sink trace.
- The arithmetic claim lacks a concrete input range or counterexample.
- A race claim lacks a possible concurrent interleaving.
- An API is treated as unsafe although its contract already bounds, validates, owns, or normalizes the operation.
- Internal, trusted, test-only, debug-only, generated, or installation-time input is treated as attacker-controlled.
- A defense-in-depth weakness is reported as though the primary control had already failed.
- The claim quotes a scanner or pattern but cannot cite the exact inspected content that grounds it.

## Dismissal Records

A dismissed candidate remains in the coverage or candidate register with its dismissal reason and evidence.

Aggressive filtering can suppress true positives, so dismissal is never silent deletion.

A candidate retained as a finding cites the checklist counter-check in its `counter` field.

## Live Check

When web fetch is available, spot-check the upstream Trail of Bits reference for material additions or changed licensing.

Record whichever baseline - this snapshot or the live page - the audit used, and note drift in Known Limitations.

The check is best-effort, never blocks the audit, and never executes the audited project.
