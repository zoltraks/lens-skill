# Change-Set Review

## Purpose

> **Scope:** Read-only review method for a commit range, pull or merge request, or branch diff

> **Key items:** risk-first triage, caller blast radius, regression reintroduction, test delta, project-pattern comparison

Use this procedure when intake resolves a change-set-scoped `brief` report.

It adapts public differential-review practice to Lens's source-only boundary.

Git commands are read-only inspection only.

Never check out another revision, mutate the working tree, execute the subject, or apply a fix.

## Method

### Establish The Diff

Record base and head revisions, the compared refs, the command or supplied patch used, and the audit timestamp.

Enumerate changed files and classify each as high, medium, or low review risk.

High risk includes authorization, authentication, cryptography, validation removal, external input, filesystem or command boundaries, value transfer, deployment configuration, and dependency or agent-instruction changes.

Medium risk includes business logic, state transitions, public interfaces, persistence, and concurrency.

Low risk includes comments, tests, formatting, documentation, and mechanical renames.

### Inspect Each Change

For every material hunk, record the before behavior, after behavior, security or correctness consequence, and evidence anchor.

When validation, authorization, error handling, or a security control disappears, inspect read-only history with `git log -S` and `git blame` where available.

A removal originating in a security fix, regression fix, or recent hardening change elevates priority.

When added code resembles code previously removed for a fix, treat possible reintroduction as a regression candidate and cite both revisions when evidence exists.

### Measure Blast Radius

Count callers or uses of each changed externally reachable function, endpoint, configuration key, schema field, or shared utility with read-only search.

Use the count to prioritize review depth rather than as a severity by itself.

A high-risk change with broad caller reach receives full caller and trust-boundary tracing.

A high-risk change with narrow reach still receives the same counter-evidence and false-positive checks.

### Check The Test Delta

Compare production-code changes with test changes.

A new or modified high-risk behavior without a matching negative or regression test is a coverage finding or verification gap, depending on the evidence.

Unchanged tests after modified validation are a risk elevation signal, never proof of defect or safety.

### Compare Project Patterns

Compare the change with established project validation, authorization, error-handling, transaction, logging, and test patterns.

A departure is a finding only after tracing whether the change intentionally establishes a new pattern or another control covers the path.

Record unresolved reachability or intent as `Needs verification` under the confidence rules in `assessment/security-review.md`.

## Output

The resulting `brief` report scopes every finding, risk, recommendation, and coverage statement to the reviewed change set.

It does not claim whole-project audit coverage.

The Auditing Methodology section records the compared revisions, files triaged, caller-count method, history checks, test-delta result, and skipped or unavailable evidence.
