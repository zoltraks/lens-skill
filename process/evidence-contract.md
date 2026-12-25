# Evidence Contract

## Purpose

> **Scope:** Evidence, execution, confidence, and decision rules for audit and review operations.

> **Key items:** lazy resource resolution

Use the verification plan and evidence ledger in `process/audit-workflow/evidence-gathering.md` for every audit and every review - the audit never builds, tests, or executes the project, while under the `executed-readonly` evidence mode it may additionally run commissioned non-mutating analyzers, and under `executed-commands` commissioned non-mutating commands run per `references/topics/execution-isolation.md` - reproduction harnesses per `references/topics/controlled-reproduction.md` - and are recorded in the Executed Evidence.

All evidence comes from inspected repository contents: source, configuration, build scripts, documentation, and committed artifacts.

Record documented but unrun checks and their effect on confidence rather than treating a source-only review as verified production readiness, keeping evidence basis, confidence, category status, vulnerability severity, and business risk distinct.

For security findings, use the CWE/CVSS and control-verification guidance in `assessment/security-review.md` - for full audits of executable projects, load `assessment/testing-review.md` and `assessment/dependency-review.md` for stack-aware verification, SBOM, and license review, and for technical due diligence, also load `assessment/operational-readiness.md`, `assessment/documentation-review.md`, `assessment/compliance-review.md`, and `synthesis/remediation-roadmap.md` for continuity, cost, data lifecycle, and roadmap evidence.

Use `synthesis/project-scorecard.md` for the ISO/IEC 25010:2023 crosswalk without changing Lens scores into purported ISO ratings, treat unknown authorship as unknown using `assessment/generated-code.md` rather than style heuristics, and validate summaries against evidence while running the regression scenarios in `process/audit-workflow/regression-scenarios.md` when maintaining the skill.
