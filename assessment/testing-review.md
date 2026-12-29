# Testing and Testability

## Purpose

> **Scope:** Test pyramid (unit, integration, end-to-end), TDD practice, coverage, CI automation, design-for-testability

> **Key items:** test layers, test-driven development, coverage evidence, automated execution, seams and injectability

This file guides assessment of how the system verifies its own behavior and how amenable the code is to testing.

Apply `principles/evaluation-rules.md` throughout.

Presence of a test directory is not evidence of effective testing, inspect content.

Design-level testability overlaps with the Dependency Inversion principle in `assessment/design-principles.md`.

## Contents

| Section                        | Line |
|--------------------------------|------|
| What To Evaluate               | 31   |
| Evidence To Look For           | 43   |
| Evidence Of Test Effectiveness | 58   |
| Status Criteria                | 182  |
| Common Risks                   | 189  |
| What Raises Confidence         | 199  |
| Testability Checklist          | 212  |

Read only the sections relevant to the task.

## What To Evaluate

- Unit tests: isolated tests of functions, classes, or modules.
- Integration tests: tests across module or service boundaries, including data stores.
- End-to-end tests: tests that exercise the system through its external interfaces.
- Test pyramid balance: whether the mix is weighted toward fast unit tests with fewer, targeted integration and e2e tests, rather than inverted.
- Test-driven development: whether there are signals that tests are written alongside or before code, such as commit interleaving, red-green history, or a documented TDD practice.
- Design-for-testability: whether the code exposes seams - dependency injection, interfaces, pure functions - that make units testable without heavy mocking.
- CI automation: whether tests run automatically on change, and whether failures block merge or release.
- Coverage depth: whether tests verify edge cases, boundary conditions, error paths, and negative cases, not just happy-path execution.
  Counting test lines or test files is not evidence of semantic coverage.

## Evidence To Look For

| Signal             | Where It Appears                                                         |
|--------------------|--------------------------------------------------------------------------|
| Unit test files    | Test directories, files named for test frameworks                        |
| Integration tests  | Tests that spin up databases, services, or mocks                         |
| End-to-end tests   | Browser, API, or workflow test suites                                    |
| Test pyramid shape | Ratio of unit to integration to e2e tests                                |
| TDD signals        | Test-and-code commits interleaved, red-green history, contributing guide |
| Testability seams  | Injected dependencies, interfaces, pure functions                        |
| Coverage data      | Coverage reports, badges, config thresholds                              |
| Coverage depth     | Edge-case assertions, boundary tests, error-path coverage                |
| CI configuration   | Pipeline files, workflow definitions                                     |
| Gate on failure    | Required checks, branch protection, pipeline gates                       |

## Evidence Of Test Effectiveness

Inventory tests per project and distinguish declared, discovered, and documented result counts.

Under `source-only` evidence mode the audit never executes the suite.

Executed, passed, failed, and ignored counts exist only when a committed report or documentation records them, cited as `Reported` evidence, or when a commissioned run under `executed-commands` produced them, classified per `references/topics/execution-isolation.md`.

Classify test layers by the boundaries exercised, not just the directory or test name.

Identify the checks the project documents, for Rust typically `cargo build --locked`, `cargo test --locked`, `cargo clippy --locked -- -D warnings`, and `cargo fmt --check`, from build scripts, CI configuration, or contributor documentation.

Do not run them.

Judge whether tests run automatically on change and whether failures block merge or release from pipeline definitions, not from execution.

The intake automation signal census bounds this judgement:
under `signals` evaluate the gate on failure from the pipeline definitions, under `external` record the pointer as `Reported` evidence and judge only in-tree aspects, and under `none` record a single observation without evaluating gate detail - the Deployment Strategy assessment owns the absence classification.

When no pipeline definitions exist and the census is not `none`, record the finding and classify the absence per `principles/evaluation-rules.md`, reusing the CI/CD signal guidance in `assessment/deployment-review.md`.

Keep compilation claims, inspected test counts, and documented passing results separate.

**Coverage**

Treat coverage as evidence only when a committed report, badge source, or documented run supplies it.

Inspect the report's covered/total counts, line/region/branch metric, exclusions, and critical modules separately from the project aggregate.

Branch and line coverage measure different things, do not infer one from the other.

Undocumented coverage is `UNKNOWN`, not zero and not a percentage derived from test counts.

**Mutation testing**

Assess mutation testing from committed configuration, harnesses, and reports.

Do not run [cargo-mutants](https://mutants.rs/) or a stack equivalent.

When a mutation score is documented, check whether its numerator, denominator, and excluded outcomes are defined.

A documented survivor is a review candidate, not automatically proof of a missing assertion, because equivalent mutations and harness limitations can occur.

Do not infer mutation scores or repository-wide weakness from a selected sample.

**Fuzz and property testing**

Prioritize parsers, path resolution, protocol framing, and serialization boundaries when judging whether fuzz coverage is warranted.

Assess fuzzing from harness presence, declared scope, invariants, corpus, and committed results.

Do not run fuzzers.

A documented bounded run without crashes is not proof of safety.

**Assertion quality**

When reporting stub or construction-only tests, cite examples and report the reviewed sample size.

Describe what behavior is not checked, recognizing that schema/default-value tests can be useful.

Do not invent a universal behavioral-to-struct-test ratio or coverage target.

Derive acceptance criteria from required behavior, including unauthorized rejection, permitted success, no unintended side effects, failure handling, and regression coverage.

**Reconciliation checks**

Apply three mechanical checks before judging coverage.

The include-pattern census lists the test-selection patterns the project declares - framework config (`testMatch`, `testpaths`, `include`), CI step filters, and script invocations - and compares them against the test tree on disk.

A test file that no include pattern selects never runs, whatever its content.

The harness-versus-specs check compares declared frameworks and harnesses in manifests and CI against the imports and runners the test files actually use - a declared harness with no consuming test is configuration drift, and a used harness with no declaration is an undocumented dependency.

The verification-coverage row maps each enumerated dispatch entry point.
HTTP routes, CLI commands, consumers, scheduled jobs, per `references/topics/evidence-recipes.md` - to the tests that name it.

An entry point no test references is a coverage gap to report, not to assume tested.

Apply the stub-detection recipe from `references/topics/evidence-recipes.md` to the suite:
tests that only re-assert a stub's fixed output evidence nothing about the subject.

**Target matrix and harness coherence**

When the subject declares multiple build targets, compare the test project's executed target list against the library's declared target list - every declared target with no test evidence bounds the coverage claim, even when the suite passes on the one target it runs.

Compare the test source's framework API surface against the declared framework version - test code calling members absent from the declared or locally resolvable version indicates the declared version never compiled the suite, which is version drift, not coverage.

**Test-double adequacy**

Inventory the test doubles and fixtures - fake repositories, in-memory stores, stub transports, hand-built responses - and map which production boundary each one replaces.

A journey whose tests exercise only doubles never saw production behavior:
record which advertised workflows from `references/domain-profiles.md` have real-backend coverage versus double-only coverage, and which components no test touches.

Test quantity is a census figure, not an adequacy statement.

**Composition Verdict**

A passing suite is positive evidence for exactly the compositions it exercises, and the assessment states the negative space explicitly: which production compositions no test reaches.

Derive the negative space from the double map - each boundary replaced by a double everywhere it appears in tests is a composition the suite cannot detect defects in, and the report names it rather than letting a green suite imply it.

The circularity rule: a project's own suite is written from the project's own assumptions, so its passing can never falsify those assumptions - executed green corroborates what inspection established, and never upgrades a correctness, reliability, or security grade by itself.

For destructive or irreversible compositions - an automated trigger that can delete, overwrite, corrupt, or publish user data or shared state - check whether any test composes the real chain end to end (the real event source, the real store or transport, the real backend).

Where no test composes the real destructive chain, record the gap as a named coverage finding input, feed the composition to the seam census in `process/audit-workflow/evidence-gathering.md`, and never grade the operation's safety criteria on the suite's green - the green is silent about exactly the path that destroys.

**Design versus count**

Report test adequacy from design signals, and name which of these measures the assessment applied - a count of test functions or files never stands in for any of them.

| Measure            | What it samples                                                |
|--------------------|----------------------------------------------------------------|
| Behavioral map     | Test names and assertions mapped to required behaviors         |
| Failure-path index | Error branches in production code versus tests exercising them |
| Assertion depth    | Sampled tests scoring assertions versus trivial or stub checks |
| Fixture realism    | Doubles and fixtures versus the production boundary they mock  |

A count belongs in the census only.
Report it beside these measures as scale context, never as their substitute, per the `Test adequacy` row in `references/evidence-schema.md`.

## Status Criteria

- `PASS`: Tests exist across the layers the system needs in a balanced pyramid, the code is structured for testability, CI configuration runs tests on change, and failures block release, with evidence.
- `PARTIAL`: Some layers, automation, or testability seams exist but coverage is uneven, the pyramid is inverted, gates are missing, or evidence is incomplete.
- `FAIL`: No meaningful tests where the system clearly requires them, with evidence of absence.
- `UNKNOWN`: Testing artifacts were not provided or cannot be inspected.

## Common Risks

- Regressions ship undetected because no automated gate blocks failing changes.
- An inverted pyramid (many slow e2e, few units) makes the suite slow and flaky.
- Tightly coupled code without seams forces brittle, mock-heavy tests or blocks unit testing entirely.
- Coverage numbers exist without assertions of behavior, giving false confidence.
- Large test counts mask shallow coverage: edge cases, boundary conditions, and error paths are untested.
- Integration paths are untested while units pass in isolation.
- Tests exist but are not run in CI, so they decay.

## What Raises Confidence

- A balanced test pyramid matching the system architecture.
- Evidence of TDD or test-first discipline, such as tests landing with the code that satisfies them.
- Code with injectable dependencies and pure functions that are testable in isolation.
- A CI configuration that runs the suite on every change with an enforced quality gate.
- Tests that assert behavior and outcomes, not just that code executes.
- Tests that cover edge cases, boundary conditions, error paths, and negative cases, evidenced by assertion variety.

Mark each missing signal explicitly rather than inferring its presence.

Do not infer TDD from the mere existence of tests, cite a concrete signal.

## Testability Checklist

When the request is a testability assessment rather than a full audit, work this ordered checklist and report each item with its evidence status.

1. **Inventory and census** - count test functions and files as scale context only, and classify each layer by the boundaries it exercises, not its directory or name.
2. **Behavioral map** - map required behaviors to the tests asserting them, and map every dispatch entry point - routes, commands, tools, jobs - to the tests naming it. An entry point no test references is a reported gap.
3. **Failure-path index** - compare error and negative branches in production code against the tests exercising them, and give each trust boundary its missing-credential, foreign-credential, malformed-input, and oversized-input negatives.
4. **Assertion depth** - sample tests for stub or construction-only assertions and cite the reviewed sample size.
5. **Double adequacy** - inventory test doubles and fixtures, map the production boundary each replaces, and name the negative space: every boundary a double covers everywhere is a composition the suite cannot detect defects in.
6. **Composition verdict** - for destructive or irreversible compositions, verify a test composes the real chain end to end or record the gap. A passing suite corroborates inspection and never upgrades a grade alone.
7. **Ordering evidence** - confirm defect fixes carry failing-test-first evidence in version history or change records. Never infer the practice from the existence of tests.
8. **Determinism** - audit dependence on wall clock, randomness, ordering, shared state, and live services, and check flaky-test handling.
9. **Pyramid and gate** - weigh the layer mix against the system's needs and judge the gate on failure from pipeline definitions, classifying an absent pipeline per `principles/evaluation-rules.md`.
10. **Coverage** - use only committed reports or documented runs, separate per-module from aggregate, and record undocumented coverage as `UNKNOWN`.
11. **Mutation and fuzz** - assess from committed configuration and results only, and judge whether parsers, protocol framing, and path-resolution boundaries warrant fuzz coverage.
12. **Non-functional targets** - hand stated-versus-measured NFR evaluation to `assessment/nfr-review.md`. Unstated targets are `NOT SPECIFIED`.
13. **Documentation drift** - compare documented test locations, runners, and commands against the tree on disk.
