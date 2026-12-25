# Execution Isolation

## Purpose

> **Scope:** Session-proven procedure for commissioned non-mutating execution under the `executed-readonly` and `executed-commands` evidence modes

> **Key items:** environment census, isolation recipe, isolation semantics, loopback network recipe, run orchestration, interference invalidation, artifact existence, bounded inputs, proxy labeling, adaptation harnesses, failure-output mining, result triage

This file defines how commissioned checks run without touching the audited tree and how their results become reliable evidence.

## Contents

| Section                       | Line |
|-------------------------------|------|
| Pre-Flight Environment Census | 42   |
| Isolation Recipe              | 58   |
| Isolation Semantics           | 68   |
| Loopback Network Recipe       | 76   |
| Run Orchestration             | 85   |
| Interference Invalidation     | 98   |
| Artifact Existence Checks     | 106  |
| Bounded Inputs                | 113  |
| Proxy-Verification Labeling   | 121  |
| Adaptation Harnesses          | 130  |
| Failure-Output Mining         | 140  |
| Result Triage                 | 148  |
| Executed-Record Fidelity      | 166  |
| Live Check                    | 176  |

Read only the sections relevant to the task.

Snapshot date: 2026-12-24.

No external sources.

The rules are distilled from audit sessions that ran commissioned builds and test suites.

Feeds the evidence-mode paragraphs in `process/audit-workflow/parameter-phase.md` and the Verification Plan in `process/audit-workflow/evidence-gathering.md`, and the `EXECUTED` record fields in `references/evidence-schema.md`, and is extended by `references/check-surface.md`.

Every rule keeps the evidence-mode contract: the subject is never deployed, mutated, or connected to live systems, and nothing runs that the user did not commission.

## Pre-Flight Environment Census

Before the verification matrix is built, record what the environment can actually run.

- Enumerate the relevant toolchains: SDK and runtime listings (`dotnet --list-sdks`, `java -version`, `node --version`, `rustc --version`), compiler and analyzer versions, package-manager caches, and whether the network is reachable.
- The verification matrix selects only checks the census says can run.
- A toolchain the subject declares but the environment lacks is recorded in `limits` or `unavailable` on the evidence record - it is an audit limitation, never a subject defect.
- Record the host platform when it differs from the subject's declared targets, since platform differences shape which results are meaningful.
- Measure capacity headroom before commissioning:
  free disk against the expected build and test footprint (a compiled `target/` tree runs to several gigabytes on a compiled-language subject), memory, and writable cache space - a run the host cannot complete is recorded before it starts, not after it dies.
- Inspect the dependency set for build-time input fetching before the first isolated build.
  `-sys` crates, build scripts, code generators, and embedded-archive packages that download prebuilt binaries into a user cache fail under an isolated `HOME` or offline sandbox, and the failure surfaces only at link or codegen time - late enough to cost a full build cycle per attempt.
- Provision each discovered input deliberately: expose the specific cache directory into the isolation, prefetch the input into the copy, or set the dependency's documented path variable.
  A targeted package clean may be required before the build picks up the newly visible input.
- Record every provisioned input on the evidence record's `procedure` block - a build that links because a cache was shared is harness-shaped evidence, not a hermetic build.

## Isolation Recipe

Commissioned commands run against a copy, never against the audited tree.

- Copy the audited tree into the audit's work or scratch area and run every commissioned command inside the copy.
- When ignored generated inputs feed the commissioned checks, expose them into the copy read-only - a symlink or read-only mount - instead of copying the bulk, and record the exposure on the evidence record's `procedure` block.
- Redirect tool caches, package downloads, build output, and test artifacts into the copy so nothing writes back into the audited tree.
- Record the isolation root in the evidence record's `procedure` block.
- When the audit finishes, the audited tree's `git status --porcelain` output must match the intake snapshot - any delta beyond audit artifacts is reported.

## Isolation Semantics

An isolation wrapper can invalidate the property a scenario tests.

- Capabilities retained inside a user namespace override file permission bits - a scenario that tests read-only-directory behavior, permission enforcement, or ownership checks must run outside such a wrapper, or its result is meaningless.
- Record the required execution context per scenario on the evidence record: which wrapper, which capabilities, and why the result is valid there.
- When a scenario errors inside the wrapper in a way the subject's semantics cannot explain, suspect the wrapper before suspecting the subject, and re-run the scenario outside it before classifying the result.

## Loopback Network Recipe

Client-server subjects can be exercised without any network egress.

- A user namespace with a private network namespace and loopback brought up (`unshare -U --map-current-user -n` with `ip link set lo up` inside) isolates the run from every external network while local client-server traffic still works.
- Builds that need no network run in the same recipe without loopback.
  Tests, servers, and reproduction harnesses need loopback up.
- Where the host forbids user namespaces, record the limitation - do not silently substitute an unisolated run.

## Run Orchestration

Long commissioned commands run one at a time per shared build target, under a single tracked run identity.

- Before starting a run, enumerate live processes for stragglers from earlier runs.
  Two runs sharing one build target or one output artifact corrupt each other's results, and the corruption is invisible in the output.
- Terminate stragglers by recorded process ID, never by a command-line pattern: a pattern match can hit the killing command's own shell, which ends the new run before it starts.
- Write every run's logs and summaries to artifacts unique to that run - a shared summary file written by two runs is evidence for neither.
- Serialize ecosystem tools that share versioned state - advisory-database scanners, package-manager caches, lockfile writers - fetching the shared input once up front and running one manifest at a time.
- A background run may overlap independent reading or analysis work.
  It never overlaps a second mutating run, and the operator tracks exactly one active run identity at a time.
- Honor the subject's own documented execution constraints - a testing document that demands serial compiler invocations or a provisioning order binds the audit's own runs exactly as it binds the project's.

## Interference Invalidation

When a run overlapped another process writing to the same target directory or output artifact, the run's results are void.

- Discard the entire run - never interpret it, partially reuse it, or average it with a later clean run.
- Re-run clean after the interference source is gone, and record the invalidation in the tool execution log.
- A failure observed only inside the interference window is unresolved evidence, not a subject defect and not a pass.

## Artifact Existence Checks

A step that consumes a build product verifies the artifact before running.

- Check existence and freshness of the expected binary, archive, or generated file before invoking the dependent step - a harness that starts against a missing artifact fails mid-scenario and costs the cycle.
- Copy long-lived artifacts to a stable path outside the build tree when later steps reference them, so an incremental rebuild cannot remove them mid-scenario.

## Bounded Inputs

Respect the environment's limits instead of working around them.

- No tool, package, or dependency is installed or fetched unless the user commissioned it.
- When a restore or resolution fails because packages are unavailable offline, record the missing inputs as an environment limitation on the evidence record, not as a defect of the subject.
- A partially completed run still produces `EXECUTED` evidence: the record carries what ran, what failed to provision, and the `limits` of what the result can establish.

## Proxy-Verification Labeling

A check that runs against a substitute target proves less than the declared target.

- When the declared toolchain is unavailable, a commissioned check may run against an available substitute - a different framework profile, SDK band, or analyzer set - but the result is labeled proxy evidence.
- The evidence record states what the proxy cannot establish:
  compiling under a modern framework profile never verifies the legacy targets the subject also declares.
- Findings resting on proxy evidence name the proxy in their evidence and `limits`, so a reader cannot mistake a substitute verification for a target one.

## Adaptation Harnesses

An audit-created shim is audit tooling, never subject source.

- A compatibility shim, adapter, or stripped fixture that makes a commissioned check run against available dependencies is an audit artifact - for example a bridge that maps a test framework's assertion surface onto a locally available version.
- The harness and its delta from subject source are disclosed in the evidence record.
- Results produced through a harness are labeled harness-assisted:
  they verify behavior under the adaptation, never the subject's unmodified build.
- Harness files live in the isolation copy or the audit work area and never land in the audited tree.

## Failure-Output Mining

A non-zero exit status still produces evidence.

- Capture the emitted diagnostic set - compiler warnings, analyzer diagnostics, failed test names - as retained output with a sanitized artifact path or digest.
- A build that fails still yields its warning inventory a suite that fails still yields its per-test results.
- `FAIL` and `ERROR` describe the runner outcome per `principles/evaluation-rules.md` - the mined diagnostics become `Observation` rows that feed findings on their own evidence.

## Result Triage

Every failing executed result is classified before it becomes a finding or a limitation.

A result from a run invalidated through interference is never triaged - see Interference Invalidation.

| Class                    | Meaning                                                                                               | Lands as                                |
|--------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------|
| `subject defect`         | The product code produced the failure                                                                 | A `FND-XXX` finding                     |
| `harness defect`         | Test, fixture, or harness code produced the failure                                                   | A test-quality finding or a suite note  |
| `environment limitation` | Toolchain, platform, package availability, or capacity exhaustion (disk, memory) produced the failure | A `limits` entry and a Limitations row  |
| `inconclusive`           | The failure cannot be attributed from the output                                                      | An `UNKNOWN` and a verification request |

Record the classification basis - the diagnostic text or reproduced mechanism - in the evidence record.

The class decides where the result lands:
an environment failure is never reported as a subject defect, and a subject defect is never dismissed as an environment quirk.

## Executed-Record Fidelity

What the record says is what ran - never what was intended to run.

- The `procedure` field carries the literal command exactly as invoked.
  A script name copied from the manifest but never invoked - or invoked differently - is a report defect, not evidence.
- The record names the command's declared scope (suite selector, glob, directory argument), and the claim it supports never outgrows that scope - a `Pass` on a configured subset is a subset pass, never a whole-tree one.
- The commissioned set is enumerated before it runs per `references/check-surface.md`, so a check the census declared but the commission dropped is a visible `Not run` entry, not an invisible gap.
- `Not run` and `Not checked` are honest ledger states - they mark missing evidence the verdict must price, never claim a result.

## Live Check

These rules are session-derived and not backed by a live source.

No live check applies.

The file updates when audit sessions produce new execution-isolation patterns.
