# Seam Composition

## Purpose

> **Scope:** Session-proven methodology for assessing the component seams where independently correct parts compose into defects - ordering, reflection, partial failure, identity translation, privilege composition, and lifecycle hazards

> **Key items:** seam census, hazard classes, hostile interleaving trace, mandatory seam rows, strength inversion, seam verdicts

This file defines how an audit finds the defects that live between components rather than inside them.

## Contents

| Section             | Line |
|---------------------|------|
| Why Seams           | 34   |
| Seam Census         | 46   |
| Hazard Classes      | 56   |
| Echo Versus Perform | 92   |
| Mandatory Seam Rows | 103  |
| Seam Grading        | 115  |
| Strength Inversion  | 131  |
| Live Check          | 140  |

Read only the sections relevant to the task.

Snapshot date: 2026-12-24.

No external sources.

The rules are distilled from audit sessions in which every critical defect lived in a composition the per-component review had cleared.

Extends Cross-boundary Traces in `process/audit-workflow/evidence-gathering.md`, which owns representation tracing, and pairs with `references/topics/controlled-reproduction.md` when a seam verdict needs runtime evidence.

## Why Seams

Component-wise review verifies each unit against its own contract.

A defect class remains that no per-unit verdict can reach: two components, each correct against its own contract, compose into behavior neither contract describes.

The composition is unowned - each side's tests exercise it with a fake for the other side, so the defect is invisible to the subject's suite exactly where it lives.

An audit that grades criteria per component and never composes them structurally cannot see this class, and its scores reward the mechanisms the defect abuses.

Seam analysis is the counter: enumerate the compositions, grade each against a hostile or unlucky interleaving, and let no criterion claim the property a defeated seam was supposed to provide.

## Seam Census

Enumerate the seams before grading any of them.

- A seam is a boundary where one component's output, event, or shared state drives another component's action, or where two components mutate shared state.
- Enumeration sources: the data-flow model, the producer/consumer traces, the operation matrix's background jobs and scheduled work, event and watch registrations, notification and callback wiring, shared stores and caches.
- A pair qualifies as a seam row when one side can trigger the other's mutating, destructive, security-relevant, or lifecycle action - quality-risk pairs that only exchange read-only data stay in the producer/consumer trace.
- Record every enumerated seam in the evidence ledger with its pair, its trigger direction, and the shared state involved - an unexamined seam is a recorded limitation, never silence.
- Selection when the budget forces prioritization: destructive potential first, then security-boundary crossings, then lifecycle, then the rest.

## Hazard Classes

Grade each seam row against these classes - several can apply to one seam.

| Class                   | Question to ask at the seam                                                                                           |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Ordering and backlog    | Can events arrive faster than the consumer processes them, and does the consumer observe intermediate or final state? |
| Echo versus perform     | Does a path meant to reflect an external mutation re-perform the mutation itself?                                     |
| Partial failure split   | Can one side commit while the other rolls back, leaving the durable side ahead of the record?                         |
| Representation mismatch | Do producer and consumer disagree about the shape crossing the seam?                                                  |
| Identity translation    | Does a middle component rewrite or forward identity, scope, or client claims the consumer then trusts?                |
| Privilege composition   | Does the composition reach resources neither component's own contract permits?                                        |
| Lifecycle mismatch      | Can startup, shutdown, or restart ordering leave the system serving degraded state while reporting health?            |

**Ordering and backlog.**
A throttle, delay, or serial consumer is not a coalescing design: sleeping between events processes every intermediate state rather than the final one, and the backlog delay is what makes intermediate-state defects reliable instead of rare.
Ask what state the consumer acts on when events outpace it, and whether intermediate states are safe to act on.

**Echo versus perform** rates its own section below because it destroys data silently.

**Partial failure split.**
Where one side of the seam is durable and the other is volatile or transactional, enumerate the crash and error windows between the two commit points and state what each window leaves behind.

**Representation mismatch** is owned by Cross-boundary Traces in `process/audit-workflow/evidence-gathering.md` - the seam row cites the trace rather than repeating it.

**Identity translation.**
A proxy, middleware, or gateway that forwards client identity as a header or rewritten claim creates a seam where the translation itself is attacker-controlled input - the consumer's trust decision is only as strong as the discard logic in front of it, and first-value versus last-value parsing disagreements between the layers are the classic defeat.

**Privilege composition.**
Containment enforced at direct access does not extend to composed traversals: a tree walk, archive extraction, or recursive operation that follows a committed link or junction reaches targets the direct-access check would refuse.
Ask whether every traversal re-applies the containment verdict at each step, or only at the entry.

**Lifecycle mismatch.**
A dependency that fails at startup while the system continues to serve - empty, stale, or partial state behind a healthy status answer - converts a deployment fault into silent wrong answers.
The seam question is what the health and readiness surface reports while the degraded state persists, and whether the documented intent was to halt instead.

## Echo Versus Perform

Reflection paths are the highest-stakes seam class.

- A reflection path exists to record in the system's own state a mutation that already happened outside - an event announcing an external edit, removal, or move.
- The test: the reflection path must be read-only against the object it reflects.
  A handler answering a removal announcement by performing its own deletion re-creates the mutation instead of recording it, and every replayed, duplicated, or misattributed event becomes a real deletion.
- The safe-shape test: look for the non-destructive alternative in the same codebase - a component that already implements the read-only reflection for one event kind proves the shape exists, and its absence on the neighboring kinds is the defect, not a design choice.
- Distinguish the two operations in the underlying interface: when one method both reflects and performs, callers cannot express the difference, and the conflation is itself a finding about the interface.
- A defeated echo seam that touches user data grades severity by what it destroys, never by the mechanism's size - see the severity floors in `process/readiness-scoring.md`.

## Mandatory Seam Rows

Some compositions are mandatory rows on any subject that contains both sides - they are never skipped and never `N/A` when the parts exist:

- An automated trigger - filesystem watcher, upstream synchronization, scheduler, webhook, or queue consumer - composed with any mutating or destructive operation against user data or shared state.
- Externally controlled input reaching a filesystem operation through an indirection - a link, junction, archive member, or tree walk - rather than a direct path.
- Authentication or client-identity forwarding across a proxy, middleware, or gateway boundary, including the header-discard logic.
- Configuration write and configuration consume across a restart: input accepted silently at write time that surfaces as failure or misconfiguration at the next start.
- A caching, indexing, or denormalized representation composed with its source of truth: what invalidates, what regenerates, and what the system serves in between.

A mandatory row that the evidence budget leaves unexamined is a recorded limitation naming the seam - never an omission.

## Seam Grading

Each seam row ends in one verdict.

| Verdict     | Meaning                                                                                  |
|-------------|------------------------------------------------------------------------------------------|
| `RESISTS`   | The hostile or unlucky interleaving was traced end to end and the composition holds      |
| `DEFEATED`  | The trace demonstrates the defect - a finding with the seam evidence cited               |
| `UNDECIDED` | Source reading cannot settle the interleaving - a limitation or Further Verification row |

- The grading trace composes one hostile or unlucky interleaving end to end on paper: event ordering, partial failure, stale state, or attacker-shaped input, whichever the hazard class dictates.
- When the interleaving depends on runtime mechanics source reading cannot settle, and the evidence mode permits, the verdict comes from reproduction per `references/topics/controlled-reproduction.md` - otherwise the row is `UNDECIDED`, never assumed safe.
- A `RESISTS` verdict is strength evidence with the same locator precision as a finding - the resisted interleaving and its trace belong in the evidence ledger.
- A `DEFEATED` verdict disqualifies every criterion, requirement, and readiness gate that credited the composition: the finding's `Criteria` field carries the entry, and mastery bounding applies per `process/readiness-scoring.md`.
- The seam rows land in the model's `evidence[]` so a re-audit re-traces the same compositions instead of rediscovering them.

## Strength Inversion

A mechanism belonging to an ungraded seam is never cited as a strength.

- Debounce, throttle, retry, cache, queue, and watcher mechanisms are composition participants, not properties: citing them in What Works before their seam verdict is `RESISTS` inverts the evidence - the same mechanism is frequently what makes the defect reliable.
- The inversion pattern to refuse: a criterion or pattern catalogue matched by name - a debounce exists, a circuit breaker exists, a filter exists - scored as the pattern's benefit without the pattern's contract being verified.
  A pattern scores its benefit only when the contract the pattern exists to provide holds in the composition.
- Where the audit credits a control as a strength, the control-verification discipline in `principles/evaluation-rules.md` applies first: presence of the mechanism is never the property.

## Live Check

These rules are session-derived and not backed by a live source.

No live check applies.

The file updates when audit sessions produce new seam patterns.
