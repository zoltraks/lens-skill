# Decision Modes

## Purpose

> **Scope:** How every Lens operation resolves questions, gates, and gated actions in each interaction mode.

> **Key items:** mode selection, matrix, question delivery, gate semantics, resolution precedence, autonomous recording, reporting flags, permission boundary.

## Contents

| Section               | Line |
|-----------------------|------|
| Mode Selection        | 23   |
| The Matrix            | 34   |
| Gate Semantics        | 53   |
| Resolution Precedence | 69   |
| Autonomous Recording  | 81   |
| Reporting Flags       | 88   |
| Permission Boundary   | 94   |

Read only the sections relevant to the task.

## Mode Selection

Classify the request first, record the interaction mode once at intake, and carry it through the run, including a re-audit.

- Interactive is the default.
- `non-interactive` selects reply-based decisions. It keeps every required approval and is not autonomy.
- `autonomous`, `automatic`, `unattended`, `automated`, or `fully autonomous` selects the single autonomous tier.
  Wording such as "without asking" selects it too.
  The run records it as `automated` before any gate resolves. `Autonomous` is the canonical shared name for this tier.
- A bare activation with no task stays informational standby in every mode - no question surface exists to resolve.

## The Matrix

| Mode                  | Routine decision                                        | Required approval or missing input    | Gated action (network, install, overwrite, delete) |
|-----------------------|---------------------------------------------------------|---------------------------------------|----------------------------------------------------|
| Interactive (default) | Ask at every material surface the procedure names.      | Ask before dependent work.            | Seek the required permission.                      |
| Non-interactive       | Present the decision and choices without a host prompt. | Await a prose or JSON reply.          | Seek the required permission.                      |
| Autonomous            | Take the recommended option and report it inline.       | Ask only when no safe default exists. | Seek permission, or skip and report.               |

### Question Delivery

Interactive questions go through the host's question mechanism whenever it has one, even when the options also appear in a plan, report, JSON document, or verbose output. Ask directly when the host cannot deliver a prompt, reissue the pending question on request, and wait for the answer - a prompt acknowledgment is not one.
Non-interactive mode presents the pending decision and choices in prose or JSON and waits for the reply.
A response ending on unapplied proposals (evaluation, audit, or review findings) is a pending decision: close it by asking whether to proceed and with which part, delivered per the current mode, never as a passive offer.

A question lists at most four entries, the last a cancel-class entry (`Cancel`, or `Pause`, `Skip`, `None`, `Break`, `Stop`). A cancel-class answer means no answer: the operation pauses for the next prompt, and a later `repeat` re-asks the last question and continues.
With five or more candidates the question pages: non-final pages end with `Next`, the final page carries the cancel entry, and a page is asked only after `Next` was selected.
A `Proceed` entry may replace the cancel entry where skipping is meaningful. It accepts routine recommendations and leaves separately required approvals pending.
A selection answer mixing a no-answer entry with content entries is re-asked.

## Gate Semantics

A gate is a point where the run cannot proceed without an answer - audit mode, project inclusion, parameter acceptance, report delivery - not every routine sub-step. Lens places its gates per `process/audit-workflow/`.

- The mode is never re-classified at a later gate, so a "minimize questions" hint cannot swallow a checkpoint.
- A surface whose answer the request already supplies is resolved, not asked, unless the operation's own contract records the surface as required.
- Host signals urging fewer questions apply to the agent's discretionary prompts, never to blocking gates, and a user who answered several gates in a row was being patient, not setting policy.
- Announcing a pause is not a pause: the surface must actually await the response.
- A gate or phase is recorded as resolved only after its answer arrives - `run.phase` and `completed_phases` in `work/audit-state.json` never advance ahead of it, per `process/run-state.md`.
- Before a gate fires, confirm that no pending surface was omitted - a skipped surface is a protocol defect.
- Each decision is its own question with its own option set - a flattened list lets an answer select conflicting options or none.
- A pending-proposal question carries the recommendation in prose, and each option's rationale and consequences under `verbose`.
- In both reply-awaiting modes, `Proceed`, "use defaults", and blank or omitted answers leave required approvals pending until the user expressly answers the gate.
- `repeat` presents the last question in the current mode in both reply-awaiting modes.
- A `selection` answer re-asked for mixing entries carries a warning.

## Resolution Precedence

Resolve each surface in this order and record which tier supplied the answer:

1. An explicit user choice or parameter statement.
2. The target's own rules and conventions.
3. Discovered evidence from the audited repository.
4. A documented Lens default.
5. `UNKNOWN` or `NOT SPECIFIED`.

Never manufacture a missing input or claim a verified state a source-only inspection cannot show.

## Autonomous Recording

Report every autonomous resolution inline with its surface name and supplying tier, as an answered question would be recorded.
An audit run records it in the same working notes, `work/lens-params.json`, the `gates` map, and completion-message disclosure as an answer, per `process/audit-workflow/audit-intake.md`.

An upstream check follows `process/skill-update.md`. Apply an update only with user approval.

## Reporting Flags

`verbose`, `diagnostic`, `json`, `timing`, `context usage`, and `informational` change what a task reports, never what it selects or which gates apply.
`verbose` adds offered options and rationale, the context evaluation of `process/context-usage.md`, and the operations table, with no parameter document. `timing`, `context usage`, and `informational` follow `process/operation-timing.md` and `process/context-usage.md`.
Only `json`, `diagnostic` (`verbose` plus the document), or an explicit JSON request emit the `process/json-exchange.md` document.

## Permission Boundary

No mode grants network access, installation, credential use, overwrite, deletion, commit, or publication, and no mode writes a file the request did not name - files the governing procedure names, such as the report and `work/` state, count as named.
An autonomous run that skips a surface or action reports partial coverage.
No interaction mode builds, tests, or executes the audited project - the opt-in evidence modes are separate.
No mode commits, pushes, or publishes.
An automated run still produces the bounded report on what the evidence shows.
