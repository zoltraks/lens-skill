# Decision Modes

## Purpose

> **Scope:** The interaction-mode contract for every Lens operation.

> **Key items:** mode selection, gate semantics, resolution precedence, reporting flags, permission boundary.

This file is the authoritative definition of the interaction modes named in `SKILL.md` and `process/audit-workflow/`.

Every procedure resolves its question surfaces through this matrix.

The session review applies these decision modes and the shared `verbose` reporting flag per `process/session-review.md`.

## Contents

| Section               | Line |
|-----------------------|------|
| Mode Selection        | 29   |
| The Matrix            | 42   |
| Gate Semantics        | 52   |
| Resolution Precedence | 96   |
| Autonomous Recording  | 108  |
| Reporting Flags       | 114  |
| Permission Boundary   | 122  |

Read only the sections relevant to the task.

## Mode Selection

Classify the request first, then record the interaction mode once at intake and carry it through the run, including a re-audit.

- Interactive mode is the default.
- An explicit `non-interactive` request presents pending questions in prose or requested JSON and waits for a reply.
- `automated`, `autonomous`, `automatic`, `unattended`, `fully autonomous`, or "without asking" wording records the run as `automated` before any gate resolves.
  `Autonomous` is the canonical shared name for the tier Lens records as `automated`.
  `Fully autonomous` resolves to the same tier.
- `verbose`, `informational`, `diagnostic`, `json`, and `timing` are reporting flags that change what the run emits, never what it decides or is permitted to do, per `process/json-exchange.md`, `process/operation-timing.md`, and `process/context-usage.md`.
- Explicit parameter statements in the request outrank every detected or default resolution.
- A bare activation with no task stays informational standby in every mode - no question surfaces exist to resolve.

## The Matrix

| Mode                  | Blocking gates and routine prompts                         | Missing inputs                       | Separately gated actions            |
|-----------------------|------------------------------------------------------------|--------------------------------------|-------------------------------------|
| Interactive (default) | Ask at every gate per `process/audit-workflow/`.           | Ask before dependent work.           | Seek the required permission.       |
| Non-interactive       | Present decisions in prose or JSON and await a reply.      | Present and await the missing input. | Await explicit permission.          |
| Automated             | Resolve to the discovered or default answer, no questions. | Record `UNKNOWN` or `NOT SPECIFIED`. | Seek permission or skip and report. |

A gate is a point where the run cannot proceed without an answer - audit mode, project inclusion, parameter acceptance, report delivery - not every routine sub-step.

## Gate Semantics

The interaction mode is classified once at intake and never re-litigated at a later gate.

A surface whose answer the request already supplies is resolved, not asked - asking anyway is ceremony, not a gate, unless the operation's own contract records the surface as required.

Host signals urging fewer questions apply to the agent's own discretionary prompts, never to the workflow's blocking gates, and a user who answered several gates in a row was being patient, not setting policy - each gate is a fresh surface.

A gate or phase is recorded as resolved only after the answer arrives - `run.phase` and `completed_phases` in `work/audit-state.json` never advance ahead of the response, per `process/run-state.md`.

Every pending surface is presented - before a gate fires, the agent confirms no pending surface was omitted, because a gate that skips a surface is a protocol defect, not a shortcut.

Each decision is its own question with its own option set - flattening several decisions' options into one list lets an answer select conflicting options or none at all.

In interactive mode, ask pending questions through the host's question mechanism, including when a prose plan, summary report, JSON document, or verbose output already lists the options.
Ask directly if the host cannot deliver a prompt.
In non-interactive mode, present each pending decision and its choices in prose or JSON and wait for a reply without opening a host prompt.

A response that ends on unapplied proposals, such as evaluation, audit, or review findings with recommended changes, is a pending decision.

In interactive mode, close it through the host's question mechanism when available, or directly otherwise, by asking whether to proceed and with which part, never with a passive offer.

In non-interactive mode, present the same proceed decision and choices in prose or JSON and wait for the reply.
Include the recommendation in prose and give each option's rationale and consequences under `verbose`.
Reissue the pending decision in the current mode when the user asks to see it again.

An interactive question lists at most four entries and ends with a cancel-class entry - `Cancel`, `Pause`, `Skip`, `None`, `Break`, or `Stop` - which means no answer and pauses the operation for the next user prompt.
Five or more candidates page the question: non-final pages end with `Next`, the final page carries the cancel entry, and a page asks only after `Next` was selected.
A `Proceed` entry may replace the cancel entry and accept routine recommendations.
In either mode that awaits replies, `Proceed`, "use defaults", and blank or omitted answers leave required approvals pending until the user expressly answers the gate.
On `repeat`, present the last question in the current mode and wait for its answer.
A `selection` answer mixing a no-answer entry with content entries warns and re-asks.

Anti-patterns:

| Anti-pattern                                      | Why it is wrong                                                                             |
|---------------------------------------------------|---------------------------------------------------------------------------------------------|
| Proceeding past a gate without an answer          | The run loses the recorded decision downstream steps depend on                              |
| Announcing a pause without a blocking wait        | Words are not pauses - the surface must actually await the response                         |
| Marking a phase resolved before its gate answers  | State records a false completion and later phases act on it                                 |
| Re-classifying the mode at each gate              | Intake decided it once; re-opening it lets a "minimize questions" hint swallow a checkpoint |
| Flattening several decisions into one option list | The answer can select conflicting options or none at all                                    |
| Skipping the `gates` record under automated mode  | Automated resolutions record exactly like answered questions                                |

## Resolution Precedence

Resolve each surface in this order, and record which tier supplied the answer:

1. An explicit user choice or parameter statement.
2. The target's own rules and conventions.
3. Discovered evidence from the audited repository.
4. A documented Lens default.
5. `UNKNOWN` or `NOT SPECIFIED`.

Never manufacture a missing input or claim a verified state a source-only inspection cannot show.

## Autonomous Recording

Every automated resolution is recorded exactly like an answered question - the same working notes, the same `work/lens-params.json`, and the same completion-message disclosure, per `process/audit-workflow/audit-intake.md`.

An upstream check follows `process/skill-update.md`. Apply an update only with user approval.

## Reporting Flags

The `verbose` mode adds the offered options and rationale to every resolved surface and never changes a selection or a gate.

The `informational` mode arms the timing sentence alone, and `timing` and `verbose` add the operations table without loading `process/json-exchange.md`, while `diagnostic` and `json` mode also emit the parameter document for every pending surface.

The `context usage`, `verbose`, and `diagnostic` modes arm the evidence-gated context report of `process/context-usage.md`. Numeric context elements print only when that file's evidence contract is satisfied.

## Permission Boundary

No mode builds, tests, or executes the audited project, and no mode commits, pushes, or publishes.

An automated run still produces the bounded report on what the evidence shows rather than claiming the surfaces it skipped.
