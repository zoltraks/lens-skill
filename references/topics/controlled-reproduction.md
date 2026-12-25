# Controlled Reproduction

## Purpose

> **Scope:** Session-proven methodology for commissioned local reproduction of suspected defects and behaviors under the `executed-commands` evidence mode

> **Key items:** scenario design, timing windows, counter-hypothesis tests, schema-level probes, synthetic data, harness-as-evidence

This file defines how a reproduction harness is designed so its results become reliable evidence for or against a candidate finding.

## Contents

| Section                      | Line |
|------------------------------|------|
| Applicability                | 36   |
| Scenario Design              | 44   |
| Timing-Sensitive Defects     | 54   |
| Counter-Hypothesis Scenarios | 64   |
| Schema-Level Probes          | 72   |
| Synthetic Data               | 80   |
| Harness As Evidence          | 89   |
| Live Check                   | 98   |

Read only the sections relevant to the task.

Snapshot date: 2026-12-24.

No external sources.

The rules are distilled from audit sessions that ran commissioned reproduction harnesses.

Extends `references/topics/execution-isolation.md`, which owns how commissioned commands run, their isolation, and their result triage.

Every rule keeps the evidence-mode contract: the subject is never deployed, mutated, or connected to live systems, and nothing runs that the user did not commission.

## Applicability

Reproduction is commissioned work inside the `executed-commands` evidence mode, never an audit default.

A reproduction is warranted when static evidence strongly suggests a defect or behavior but the claim depends on runtime mechanics - event ordering, timing, lifecycle, concurrency, protocol interaction, or store behavior that source reading alone cannot settle.

A reproduction never expands the attack surface: it proves the mechanism with synthetic inputs on isolated infrastructure, it does not exploit live systems.

## Scenario Design

Design the harness as composable single-hypothesis scenarios.

- One hypothesis per scenario, each with a stable identifier (`R1` through `Rn`) the evidence register and findings cite directly.
- Each scenario prints one verdict line carrying facts - counts, status codes, exit states, file listings - never interpretations, so the raw log is citable verbatim.
- Scenarios share one fixture builder so a later reader can see exactly what varied between them.
- Include the control case: a scenario the design expects to pass, so a harness defect shows up as a control failure rather than a false subject verdict.
- Verify the harness itself before trusting verdicts - a harness that cannot find the subject binary or fixture it just built is unproven tooling, and Artifact Existence Checks in `references/topics/execution-isolation.md` apply.

## Timing-Sensitive Defects

A negative result at one observation window refutes nothing for race, lifecycle, or event-ordering candidates.

- Vary the observation window across at least an order of magnitude - a defect invisible at a short window may be certain at a longer one, because the mechanism depends on backlog or timing accumulation.
- Repeat trials, three or more, and report the distribution rather than one run.
- Report the boundary behavior with both observations: the window at which the effect appears and the window at which it does not.
- Timing dependence is itself evidence about the mechanism - record it in the finding's observed condition.
- Never report a single-window negative as a refutation, and never report a single positive as certain without repetition.

## Counter-Hypothesis Scenarios

Design scenarios that attack the control being assessed.

- A bypass attempt that fails is strength evidence: the resisted attack, its exact inputs, and its rejection behavior belong in the report with the same locator precision as a finding.
- A successful bypass attempt is finding evidence with demonstrated reachability - stronger than any static trace.
- A rejected candidate stays in the coverage register with its dismissal evidence, never silently dropped.

## Schema-Level Probes

When the full runtime dependency is unavailable, verify data-model hypotheses at the store layer.

- Replicate the schema in an in-memory or scratch instance of the embedded store and demonstrate the row-level behavior directly - constraint collisions, join multiplicity, cascade effects.
- A schema probe establishes store mechanics only: label it proxy evidence, since it never demonstrates end-to-end behavior through the running subject.
- The probe uses the subject's own schema definition file as input, never a retyped copy, so schema drift invalidates the probe visibly.

## Synthetic Data

All reproduction inputs are synthetic and recognizably fake.

- Credentials, tokens, and secrets use placeholder-shaped values no reader can mistake for a live secret - obvious fake tokens, zeroed or trivial digests, reserved-invalid domain names.
- Host names use reserved invalid TLDs so a misconfiguration can never reach a real service.
- Personal data, customer-shaped content, and real infrastructure identifiers never appear, even in fixtures.
- The rule exists so that no log, evidence bundle, or report excerpt can carry a plausible secret or live target.

## Harness As Evidence

The harness and its raw output ship with the report.

- Copy the harness script and raw scenario logs into the evidence bundle beside the report - the report's reproduction claims stay verifiable without access to the audit session.
- Record the harness usage line, the exact scenario selection, and the artifact paths in the tool execution register.
- The harness is audit tooling, never subject source: it lives in the audit scratch area, follows Adaptation Harnesses in `references/topics/execution-isolation.md`, and nothing from it lands in the audited tree.
- Where a scenario required a specific execution context - outside a capability-retaining namespace, with loopback networking, with a provisioned cache - the bundle or register records that context, per Isolation Semantics in `references/topics/execution-isolation.md`.

## Live Check

These rules are session-derived and not backed by a live source.

No live check applies.

The file updates when audit sessions produce new reproduction patterns.
