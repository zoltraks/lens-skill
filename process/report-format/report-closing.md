# Closing Sections

## Purpose

> **Scope:** Scope exclusions, limitations, re-audit plan, validation record, and references

> **Key items:** exclusions, unknowns, closure evidence, validation record, consulted sources

## Contents

| Section              | Line | What it covers                                         |
|----------------------|------|--------------------------------------------------------|
| Scope Exclusions     | 23   | exclusion bullets, rationale, coverage alignment       |
| Known Limitations    | 89   | unresolved limits, unknowns, evidence gaps             |
| Further Verification | 113  | deferred checks, commands, pass criteria               |
| Executed Evidence    | 133  | executed-mode checks, commands, results                |
| Follow-up Plan       | 155  | roadmap-closing retest and re-audit plan               |
| Validation Protocol  | 186  | PAR-1 through PAR-27 rows, evidence basis              |
| Reference Sources    | 214  | external sources, link paragraphs, cached-source notes |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Scope Exclusions

Explicitly define the limits of the analysis.

List components or environments that were not inspected unless they were explicitly provided in the input scope.

Format each exclusion as a bullet with a bold label, followed by an empty line, then the explanation.

Example:

```markdown
- **SQL database schema and stored procedures**.

The database layer was assessed only from the API side. The actual tables, views, triggers, and
stored procedures were not provided.
```

Typical exclusions include:

- Operational runtime infrastructure (live servers, VMs, containers)
- Live network topologies and firewall rules
- Third-party authentication provider implementations
- Physical deployment environments
- End-user devices or browser clients
- Data backups or disaster-recovery procedures
- Penetration-test results or security audits performed by external firms

Mark each item as `Not inspected` or `Excluded by scope`.

If the user provided some of these, list them as `Included`.

State any extrapolations made from sampled code to the whole system.

**Standard engagement-type exclusions**

Every report carries these statements in the same register, matching the `Not done` rows of the Audit Coverage table:

- **Dynamic/runtime penetration testing** - `Not performed` by default.
  Security findings on network-facing surfaces carry a `Theoretical` -tier `Exploitability` narrative only. A scoped, live penetration test is a distinct, separately-commissioned engagement.
- **Organizational and team interviews, business-fit assessment** - `Not performed` by default.
  The report covers the engineering dimensions of a technical due diligence (architecture, code, security, licensing, delivery-practice proxies) but not the interview-based team, leadership, and problem-fit pillars a formal TDD engagement adds.
- **Compliance certification and attestation** - the report is not an ISO/IEC 27001 certification and not a SOC 2 attestation examination, nor a PCI-DSS conformance assessment.
  Referenced standards such as ISO/IEC 25010, OWASP ASVS, and NIST SP 800-30 are used as scoring rubrics and coverage checklists only.

When the engagement scope explicitly lifts one of these defaults, state that here and update the matrix status to match.

**Standard coverage statement**

When the audit referenced security standards, state which categories were in scope and which were not, so the reader does not assume full coverage.

For a web application, name the OWASP Top 10 (2025) categories (`A01` - `A10`) that were and were not assessed.

For an API, name the OWASP API Security Top 10 (2023) categories (`API1`-`API10`).

For a full audit, use the nine ISO/IEC 25010:2023 characteristics in the scorecard crosswalk to identify coverage and justify exclusions.

Do not present Lens dimension names such as Operational Safety as ISO characteristic names.

Mark categories that could not be assessed from the provided input as `Not assessed` with a one-line reason.

**Omitted conditional sections**

When a conditional section was omitted because it does not apply (for example, the API Contract Conformance section for a system with no API, or the Threat Model for a single-user local utility), state the omission here with a one-line justification so the reader knows it was deliberate.

The Changes Since Previous Audit section is the exception, a first audit has no previous report to compare and a fresh audit ignores it, so its absence needs no note in either case.

## Known Limitations

List every check that would require execution and was therefore not performed, plus every unresolved unknown the report carries.

This section exists because the audit is source-only.

An unrun check is a limitation of the report, never a defect of the subject.

Use a table:

| Item               | Reason                                 | Resolution                                |
|--------------------|----------------------------------------|-------------------------------------------|
| <check or unknown> | Requires execution, out of audit scope | <command or artifact that would run it>   |
| <check or unknown> | <why the evidence was unavailable>     | <input or artifact that would resolve it> |

Rows come from two sources:

- Every `Not run` row of the verification plan and evidence ledger in `process/audit-workflow/evidence-gathering.md`, with the verification method that would have run it.
- Every unresolved unknown or `Insufficient information` gap from the findings and registers, with the input that would resolve it.

Typical unresolved inputs include telemetry-dependent delivery metrics left blank, missing cost, support, ownership, or supplier-obligation evidence, underivable SBOM fields such as unlicensed components, and `Theoretical` attack paths that no live validation has confirmed.

For multi-project reports, qualify each row with the project identifier.

## Further Verification

This section turns the source-only boundary into an actionable follow-up.

It is always present under `source-only` evidence mode.

Under `executed-readonly` or `executed-commands` it lists only the checks outside the commissioned set - for a `review` -style report those deferred rows live in the Execution Register instead, so this section appears only when deferred checks need their own follow-up register.

Each row names one material claim the audit could not resolve from source, the exact check that resolves it, and the finding, risk, or rating the check would confirm or close:

| Claim              | Command / Procedure          | Pass Criteria               | Resolves         |
|--------------------|------------------------------|-----------------------------|------------------|
| <unresolved claim> | <exact command or procedure> | <observable pass condition> | FND-XXX / rating |

Commands come from the project's documented tooling where it exists.

The `Resolves` cell links each cited identifier to its definition in the finished report, per Register Reference Links in `process/report-format.md` - for example `[FND-SEC-001](#fnd-sec-001-hardcoded-jwt-signing-key)`.

A claim with no proposed check is a defect of the audit, not of the subject.

## Executed Evidence

Present under `executed-readonly` or `executed-commands` evidence mode in `audit` and `hunt` reports of either hunt variant.
A `review` report records the same provenance in its Execution Register instead.

One row per commissioned execution:

| Check | Tool & Version | Command | Result | Resolves |
|-------|----------------|---------|--------|----------|

Each row records the exact command, the tool and advisory-database or ruleset revision, the exit status or outcome, and a retained-output reference (sanitized artifact path or digest) when output exists.

Result cells take the check-status vocabulary - canonical tokens `PASS`, `FAIL`, `ERROR`, `BLOCKED`, `SKIPPED`, `NOT RUN`, `N/A`, rendered `Pass`, `Fail`, `Error`, `Blocked`, `Skipped`, `Not run`, `N/A` per `principles/output-style.md` - where `Error` and `Blocked` describe the runner, never the product.

Rows are `Executed` evidence.

Any table inside this section carrying a `Result` column is validated as executed-log rows against the check-status vocabulary - supplementary measurement tables name their value column differently (for example `Measured`) or live under a different section.

Under `executed-readonly` they describe analyzer output and never imply a build, test, or run of the subject occurred.

Under `executed-commands` they may describe commissioned non-mutating commands - tests, builds, isolated reproductions - and still never imply the subject was deployed, mutated, or connected to live systems.

## Follow-up Plan

Render the follow-up plan as a `### Follow-up Plan` subsection at the bottom of the Remediation Roadmap, and only when the roadmap contains at least one P1 or P2 recommendation, per `synthesis/reaudit-plan.md` - no standalone level-2 section renders, and the subsection is the last element of the roadmap.

This subsection makes the report actionable in a governance sense.

It borrows the follow-up-audit practice of ISO 19011:2026 (guidelines for auditing management systems, applied here as supporting principles only) and the monitor step of the NIST Risk Management Framework.

Present a table mapping findings to closure evidence and re-audit triggers.

An `Owner` column joins between `Priority` and `Evidence` only when at least one row names a concrete owner - omit the column when every owner is unspecified.

Include one row per P1 and P2 finding at minimum.

| Finding | Priority | Evidence              | Trigger              |
|---------|----------|-----------------------|----------------------|
| FND-XXX | P1       | <verifiable artifact> | <milestone or empty> |

When the report language is not English, apply the column header translations from the matching `translations/` file.

In a multi-project report the merged table gains a leading `Project` column.

After the table, state sign-off gates tied to project-qualified `RSK-XXX` IDs and an evidenced re-audit schedule.

Include the two standard triggers from `synthesis/reaudit-plan.md` when they apply:
an SBOM-drift re-audit on manifest or lockfile change, and a pentest-escalation trigger naming a scoped live penetration test when a `High` or `Critical` network-facing finding remains `Theoretical` after remediation planning.

Apply `synthesis/reaudit-plan.md` for confirmed ownership, revision-specific closure evidence, residual risk, and the separation of final-report state from production sign-off.

Unknown owners or missing required verification leave sign-off pending, proposed roles are not assignments.

## Validation Protocol

Run-internal by default: the protocol executes and is reported inline during the run and appears in the shipped report only when the request explicitly asks for it.

Close the analysis with a self-check table verifying the report's internal consistency.

This section renders the report's capability set so a future report can diff it mechanically, per `process/report-parity.md`.

Use a table:

| Check | Result  | Justification                     |
|-------|---------|-----------------------------------|
| PAR-1 | Applied | <evidence or `N/A` justification> |

Rows appear in this order:

1. One row per Mandatory Core Checklist item, `PAR-1` through `PAR-27`, in fixed order.
2. Internal consistency checks: `FND-XXX` / `RSK-XXX` / `REC-XXX` cross-referencing, every finding `Criteria` resolving to a declared criteria-table row, count reconciliation across summary tables and registers, evidence-coverage accounting per `process/audit-model.md` (every material observation surfaced or explicitly dropped), register-identifier link coverage, conditional-section evaluation, and formatting rules.
3. A `Parity baseline` row naming the report diffed against, or `none found`.

Result values are the canonical tokens `APPLIED`, `PASS`, or `N/A`, rendered `Applied`, `Pass`, or `N/A` per `principles/output-style.md`.

An `N/A` always carries a justification in the Justification column.

This record is completed and the consistency gate in `process/report-parity.md` is recorded before the final timestamp is written - gate outcomes live here, not in a report-state marker.

For multi-project reports, qualify per-project checks with the project identifier.

## Reference Sources

This section lists every external source referenced during the audit.

It is always the final section of the report.

Rows name external authoritative sources only: standards, specifications, official documentation, advisory databases, and consulted tool or vendor material.

Internal repository artifacts are never Reference Sources rows - inspected files, manifests, source paths, and directories belong to the evidence ledger and Auditing Methodology.

At the `Detailed` level the list is exhaustive:
every external source the audit drew on appears as a row.

Collect references from all sections of the report.

Sources include the standards named in Auditing Methodology, the external best practices cited in Standards Conformance, and any documentation consulted during any assessment category.

Present the references as a table:

| Reference | Publisher or Author   | Used In         |
|-----------|-----------------------|-----------------|
| <title>   | <publisher or author> | <section names> |

When the report language is not English, apply the column header translations from the matching `translations/` file.

Only list sources actually consulted during the audit.

Do not invent references.

For each source, record edition/version, publisher, access date, applied controls or claims, and any access limitation in the supporting paragraph.

Prefer primary standards and tool documentation over marketing summaries.

Canonical URLs for bundled digest sources come from `references/stack-standards.md` and `references/source-catalog.md`, and a source consulted live keeps the URL that was consulted.

Verify publication status at audit time, distinguishing released editions, drafts, and legacy baselines, and avoid claiming full conformance from sampled coverage.

Offline audits should identify dated cached sources and leave current advisory status unknown when it cannot be checked.

After the table, add one link paragraph per reference, formatted as a Markdown link: `[<title>](<url>)`.

Do not put URLs in the table itself, because long URLs make the table unreadable in plain text.

A consulted source with no public URL keeps its row and renders its title without a link paragraph - no marker text is used.

When no external source was consulted at all, replace the table with one sentence:
`No external sources consulted`.

Group rows by section when the same source is used in multiple sections, or list one row per source with all sections in the Used In column separated by commas.

Keep the order stable: methodology standards first, then standards-conformance best practices, then any other sources in the order they first appear in the report.
