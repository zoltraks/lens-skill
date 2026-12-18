# Opening Sections

## Purpose

> **Scope:** Document information, audit-type coverage, and glossary at the top of the report

> **Key items:** document information, coverage matrix, glossary, descriptive-mode gate

## Contents

| Section              | Line | What it covers                       |
|----------------------|------|--------------------------------------|
| Document Information | 20   | Report metadata and revisions        |
| Contents             | 142  | Linked navigation of report sections |
| Audit Coverage       | 156  | Coverage of canonical audit types    |
| Glossary             | 204  | Abbreviation and acronym definitions |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Document Information

Open the report with a document title as a level-1 markdown heading (`#`).
The `## Document Information` section follows the title directly, under the default `audit` style and under `audit (legacy)` alike.
The title is always `<System Name> Audit Report`, for software and non-software subjects alike.
Do not append a skill name, report type, or separator - `Lens audit report`, `- audit`, and similar suffixes are never part of the title.

Present the document metadata as a two-column table with an empty header row and no column names:

```markdown
# <System Name> Audit Report

## Document Information

|                  |                                              |
|------------------|----------------------------------------------|
| Report Revision  | 1.2                                          |
| Report Date      | 2026-09-17                                   |
| Detail Level     | Detailed                                     |
| Evaluation Scale | 1-10                                         |
| Time taken       | 47:32                                        |
| Previous Report  | docs/audit/26.7.0/AUDIT-1.1.md, revision 1.1 |
```

Pad the empty header cells to the column width like any other cell.

The empty header row is load-bearing - replacing it with a second separator row breaks the table contract, and the row is rebuilt by `scripts/format-table.py`, never padded by hand.

Rows appear in this order, each label in the first column and its value in the second:

- `Report Revision` - the report document revision, assigned per the report revision rules below.
- `Report Date` - the audit date.
- `Report Style` - `Audit`, `Audit (legacy)`, `Hunt`, `Hunt (legacy)`, `Brief`, or `Review (legacy)`, per `process/report-format/audit-legacy.md`, `process/report-format/hunt-style.md`, `process/report-format/hunt-legacy.md`, `process/report-format/brief-style.md`, and `process/report-format/review-legacy.md`.
  Bare `Review` appears only on reports recovered from or reproducing the pre-rename form and on the structure-review variant.
- `Review Scope` - `Structure`, written only when a `Review` report renders the structure-review variant per `process/report-format/structure-review.md`, and omit the row on a full-scope review.
- `Detail Level` - `Standard`, `Detailed`, or `Brief`.
- `Evaluation Scale` - `1-10`, `1-5`, `1-3`, `5 stars`, or `3 stars`.

- `Language` - the report language, required on every report - an English report writes `English`, a translation writes its own language name.
- `Translations` - the sibling language renderings of the same report, written only when the run ships a language pair per `principles/multilingual-output.md`:
  names each sibling file and its language, for example `AUDIT-1.4-PL.md (Polish)` in the English report and `AUDIT-1.4-EN.md (English - canonical)` in the translation.
  Omit the row on a single-language report.
- `Audit Purpose` - engineering improvement, production readiness, or technical due diligence.
  The cell carries the purpose value only. A re-audit is marked by `Report Revision`, `Previous Report`, and the Changes section, never prefixed into `Audit Purpose`.
- `Target Environment` - where the software runs or ships.
- `Verification Scope` - `Static repository analysis - no execution` for `Source-only`, `Static repository analysis - non-mutating analyzers executed` under `executed-readonly`, or `Static repository analysis - non-mutating commands executed` under `executed-commands` - the short token `Source-only` may stand when a previous revision already established it.
- `Evidence Mode` - `Source-only`, `Executed read-only`, or `Executed commands`.
- `Subject Revision` - the audited revision of the subject:
  the commit SHA with branch or detached state in parentheses when VCS metadata exists, or `unversioned working tree` with the capture timestamp when it does not.
  This row is never omitted - a report without a snapshot anchor cannot be reconciled against another audit.
- `Subject Version` - the version of the audited software exactly as the subject itself reports it, resolved from the same source the running product uses - a version endpoint, a `--version` output, a build constant, or the project's own derivation rule from release tags.
  A tree on a clean release tag records that tag.
  A tree beyond it - commits after the tag, uncommitted changes, a local build - records the full derived string, such as `v1.4.0+local.6.1a2b3c4.dirty`, because it is a different build than the release, and never a guessed next version number.
  Write the row whenever the subject has a version source and omit it only when none exists.
- `Dirty-Tree State` - the working tree state at audit time, optional and written only when the tree is dirty and snapshot integrity matters to the operator.
  Omit the row otherwise - a dirty tree lists its paths in the evidence ledger regardless.
- `Skill Version` - the version of the audit skill that produced the report, written as the bare version string (for example `2.0.2`), never prefixed with the skill name.
- `Time taken` - elapsed audit time in `MM:SS`, measured from the start timestamp recorded the moment parameter questions were resolved.
  Before the remaining skill rule documents are loaded - to the final clock reading before report delivery. The window spans document familiarization, evidence gathering, report part composition, concatenation, formatting, and validation, and an interrupted or re-done assembly does not reset the start timestamp.
- `Previous Report` - the previous report path and revision, only on a confirmed re-audit.
  Omit the row on a fresh audit.
  The cell names a report file that exists in the delivery tree - never cite a title or filename for a document that was not produced. When the revision's evidence is restated without a produced predecessor, the cell records `None` and names the sibling reports sharing the evidence instead.
- `Projects` - the audited project names rendered as links to their `##` sections, multi-project reports only - `[api-service](#api-service)`.

Omit a row entirely when the input does not establish its value.

Descriptive value cells share one casing convention:
each descriptive value's first letter starts uppercase - `Audit`, `Source-only`, `Static repository analysis`.

Literal values - versions, dates, paths, revisions, identifiers, links, and code - stay verbatim.

Never write an empty value cell or a `Not specified` token in this table.

Do not include a `Delivery Mode` or `Report Delivery` row.

Whether the report was delivered as a file or an inline response is evident from the delivery itself.

Do not include a `Descriptive Mode` row.

The setting is evident from the presence or absence of the Glossary section, and a re-audit recovers it that way.

The word `revision` refers to the report document.

The word `version` refers to the audited software, a project, a library, or the skill itself, as in `Subject Revision` for the audited commit and `Skill Version` for the skill.

Resolve `<System Name>` from the subject's declared human-readable name - a project specification heading such as `docs/PROJECT.md`, a manifest `name` field, or a README title - and fall back to the repository or directory name only when no declared name exists.

For a multi-project audit, use the declared collection or repository name as the system name in the title and include the `Projects` row.

These fields support reproducible re-audits and prevent historical tool results being attributed to a different tree.

A generated report is a final artifact by construction - it carries no in-progress marker, and a later modification is that modification's own responsibility, not a state the report records.

A completed report does not mean the system is approved for production.

This distinction is audit-internal semantics.
The report itself never carries a sentence disclaiming production acceptance.

**Report revision**

The first audit of a subject is revision `1.0`.

When a previous audit report exists, read the `Report Revision` value from its Document Information table, increment the minor component up to 9 (for example, `1.0` to `1.1`, `1.9` to `2.0`, `9.9` to `10.0`), and write the incremented revision into the new report.

This applies to both a confirmed re-audit and a fresh audit.

When the previous report records no revision, treat it as `1.0` and assign `1.1`.

Earlier reports may record the document revision differently: a bold-label `Version` field, or a `Field` / `Value` table with a `Version` row.

Read any of these forms as the report revision.

The previous report file is never overwritten.

A bare `<stem>.md` previous report may be renamed to its revisioned name per `synthesis/report-comparison.md` - its content is never changed.

The new report is written to a separate file carrying the new revision in its name, for example `AUDIT-1.1.md`, per `synthesis/report-comparison.md`.

When the report language is not English, apply the label translations from the matching `translations/` file.

Descriptive values such as `State`, `Detail Level`, `Evaluation Scale`, `Audit Purpose`, and `Verification Scope` are rendered per the same file.

## Contents

Under the default `audit` style a `## Contents` section is required and sits immediately after `## Document Information`, linking every H2 section of the report except the document-information section itself - the reader has already passed it, so the list never links `Document Information`, `Report Overview`, or its translation.

Group its entries under the bold reader-task labels `**Scope and context**`, `**Overview and decisions**`, `**Dependencies and conformance**`, `**Methodology and evidence**`, `**Engineering assessment**`, `**Findings and action**`, and `**Glossary and sources**` - navigation grouping only, never extra heading levels.

The groups link every substantive section plus direct links to the `### Scorecard Summary` and `### Immediate Actions` subsections. They never list individual `###` register records.

Under `audit (legacy)` a `## Contents` is optional and flat, following Document Information.

Each entry is a `- [Section Name](#anchor)` bullet with the section's own heading anchor - a link list for human navigation, never a line-number table.

The section name is `## Contents` exactly - `## Table of Contents` is never written.

## Audit Coverage

State at a glance which canonical audit types this report answers and which it deliberately does not run.

The table makes the report's coverage explicit so it cannot be mistaken for a penetration test, a certifying audit, or a full technical due diligence.

The section appears once per report, immediately after `## Contents` and before `## Project Inventory` in a multi-project report, or before `## Executive Summary` in a single-project report.

Present the fixed table from `references/audit-taxonomy.md`, one row per canonical audit type whose status is not `Not applicable`.

A type classified `Not applicable` produces no row.
The table never mentions audit types that do not apply to the subject.

| Report type                          | Status   | Rationale                              |
|--------------------------------------|----------|----------------------------------------|
| Software Architecture Review         | <status> | <why this status holds for this audit> |
| Code Quality Audit                   | <status> | <why this status holds for this audit> |
| Security Vulnerability Assessment    | <status> | <why this status holds for this audit> |
| Open Source License Compliance       | <status> | <why this status holds for this audit> |
| Penetration Test                     | <status> | <why this status holds for this audit> |
| Performance Audit                    | <status> | <why this status holds for this audit> |
| Cloud Infrastructure Audit           | <status> | <why this status holds for this audit> |
| AI Governance Audit                  | <status> | <why this status holds for this audit> |
| Technical Due Diligence              | <status> | <why this status holds for this audit> |
| SBOM / Software Composition Analysis | <status> | <why this status holds for this audit> |
| ISO/IEC 27001 Certification          | <status> | <why this status holds for this audit> |
| SOC 2 Attestation Examination        | <status> | <why this status holds for this audit> |

Status values come from the fixed vocabulary in `references/audit-taxonomy.md`: `COVERED`, `PARTIALLY`, `NOT DONE`, `NOT APPLICABLE`.

The uppercase forms are the canonical token names - English cells render the natural forms `Covered`, `Partially`, and `Not done` per the rendered-forms table in `principles/output-style.md`.

A `NOT APPLICABLE` status is decided per type but never rendered as a row.

Default statuses and per-type rationale are defined there.

A status other than the default carries its reason in the Rationale column.

A rationale names covered artifacts directly - `threat model, CWE` - not nominalized wrappers that hang off the term.

A `Not done` rationale stays minimal, for example `Separate engagement type` - the matching Scope Exclusions bullet carries the caveat, not the cell.

When the report language is not English, apply the column header, report-type, and status translations from the matching `translations/` file.

The matrix must agree with Scope Exclusions: every `Not done` row has a matching exclusion bullet, and no `Covered` row is later disclaimed.

PAR-11 checks this consistency.

## Glossary Index

The Glossary Index defines every abbreviation and acronym used in the report.

It is present when Descriptive mode is `Enabled` (the default) and omitted when Descriptive mode is `Disabled`.

When omitted, record the deliberate omission with a one-line justification in Scope Exclusions.

The section appears immediately after `## Audit Coverage`, or after `## Project Inventory` in a multi-project report, and always before `## Executive Summary`.

A multi-project report carries one shared Glossary Index covering terms used in every project block.

**Index table**

Present the terms as a two-column table, one row per term, sorted alphabetically ignoring case.

The Term cell holds the acronym in plain form, or a markdown link when the term carries a long description below the table.

The Definition cell gives the expansion plus one clause of plain-language meaning or role in context.

```markdown
## Glossary Index

| Term                                 | Definition                                                        |
|--------------------------------------|-------------------------------------------------------------------|
| API                                  | Application Programming Interface - the frontend-backend contract |
| [RPO](#rpo-recovery-point-objective) | Recovery Point Objective - tolerable data loss measured as time   |
| [SLO](#slo-service-level-objective)  | Service Level Objective - measurable service-quality target       |
```

**Identifier triplets table (Detailed level)**

At the `Detailed` detail level, follow the alphabetical index table (before the `###` long-description subsections) with a dedicated `**Identifier triplets**` table listing every three-letter code used in findings, evidences, registers, and criteria identifiers across the report:

```markdown
**Identifier triplets**

| Triplet | Scope     | Description                                                    |
|---------|-----------|----------------------------------------------------------------|
| FND     | Findings  | Technical Findings identifier prefix (`FND-SEC-001`)  |
| EVD     | Evidence  | Evidence List identifier prefix (`EVD-001`) |
| TDR     | Debt      | Technical Debt Register identifier prefix (`TDR-001`)          |
| RSK     | Risks     | Risk Register identifier prefix (`RSK-001`)            |
| REC     | Roadmap   | Remediation Roadmap identifier prefix (`REC-001`)   |
| PAR     | Checklist | Protocol Audit Requirement identifier prefix (`PAR-1`)         |
| TST     | Criteria  | Testing, test isolation, pipeline coverage, suite execution    |
| ARC     | Criteria  | Architecture & Design criteria and `FND-ARC-NNN` findings      |
| SEC     | Criteria  | Security & Compliance criteria and `FND-SEC-NNN` findings      |
```

Order the rows as follows:

1. `FND` first, then `EVD` second.
2. Any remaining register identifier triplets used in the report (`TDR`, `RSK`, `REC`, `PAR`).
3. Every three-letter criteria prefix (from `**Criteria table**`) and finding-pillar code (`FND-<PILLAR>-NNN`) used in the report, in the order they appear in the Criteria table and findings.

The `**Identifier triplets**` table documents internal identifier structure and is not an acronym-linking index - `scripts/link-glossary.py` links body acronyms from the first (`Term | Definition`) table only.

Every register family numbers globally across the whole report - `EVD`, `TDR`, `RSK`, `REC`, and `PAR` run as single sequences, and `FND` numbers contiguously within each pillar across projects, so a bare identifier occurs once report-wide and the `project::ID` qualifier is clarity, not disambiguation.

**Long descriptions**

Terms that need more than an expansion get a `###` subsection below the index table, still inside `## Glossary`, sorted alphabetically by term ignoring case, matching the index table's ordering rule.

A term serving as a fixed identifier prefix throughout the report - `EVD`, `FND`, `RSK`, `REC`, `TDR`, `PAR` - carries a `###` description in addition to its index-table row, never instead of it, since the reader meets it in every register and finding block.

The index-table row for such a term renders as a link to the `###` anchor - `[EVD](#evd)` - and the `###` heading carries the bare term so its slug matches.

Name each subsection `### TERM (Expansion)` when the expansion is established, or `### TERM` when it is not.

A term with a subsection links its table cell to that subsection's anchor, for example `[SLO](#slo-service-level-objective)`.

Derive the anchor from the heading text: lowercase it, remove punctuation, and replace spaces with hyphens.

Choose the subset deliberately.

Good candidates are operational objectives such as `SLO`, `RPO`, and `RTO`, report-internal identifier prefixes such as `EVD`, `FND`, `RSK`, `REC`, `TDR`, and `PAR`, and subject-specific terms whose role needs explanation.

Most terms stay index-only.

```markdown
### SLO (Service Level Objective)

A measurable target for service quality, for example "99.9% of API requests succeed" or "p95
latency under 300ms". SLOs tell operators, and an audit, what "healthy" means quantitatively.
Without them there is no agreed threshold for when the platform is failing its users.
```

**Body linking**

Every occurrence of a glossary term in the report body is a markdown link.

When the term has a long-description subsection, link to that subsection's anchor, for example `[SLO](#slo-service-level-objective)`.

Otherwise link to the index table at `#glossary-index`, for example `[API](#glossary-index)`.

Apply the rule to prose and table cells.

Exempt:

- The Glossary section itself, including its index table and `###` descriptions.
- Headings, fenced code blocks, inline code, existing link text, and URLs.
- Occurrences inside a longer hyphenated or slashed identifier, such as `FND` inside `FND-SEC-001`, `REC` inside `REC-BE-01`, or `PAR` inside `PAR-10`, and occurrences inside a longer word, such as `SQL` inside `SQLite` or `API` inside `OpenAPI`.
  Link the whole compound instead when the compound itself is a glossary term, such as `[SI-API](#si-api)` or `[ISO/IEC](#glossary-index)`.
- Acronyms that are part of a capitalized compound name:
  an acronym adjacent by whitespace to a word starting with an uppercase letter on either side, for example `AI` in `AI Provenance`, `API` in `API Compatibility & Versioning Discipline`, `UI` in `Material UI`, or `RMF` in `NIST RMF`. Adjacent acronym pairs count as compounds too, so `the REST API` and `NIST RMF` stay fully unlinked.
  Sentence-initial function words such as `The`, `A`, `Every`, and `No` do not create compounds - `The PWA` still links.
- Inflected forms keep the suffix inside the link text, for example `[SLOs](#slo-service-level-objective)`.

Apply body linking with a scripted pass rather than by hand.

A report can hold hundreds of standalone acronym occurrences, and the reliable procedure is to walk the body once with the report's own index table and `###` anchors, skipping the exemptions above, and to rerun the pass after any late content edit.

Hand-linking a long report reliably leaves misses that PAR-10 and `validate-report.py` then surface one by one.

Three discipline notes keep new prose from reintroducing failures the pass just cleared:

- Prose added after the first pass reintroduces unlinked occurrences, so any new section or edited paragraph triggers a rerun of the whole pass, not a spot check.
- An acronym first introduced by new content must exist in the index table before it is linked in the body. Adding `SPDX` to a new section, for example, requires a matching index row first.
- `N/A` is itself a glossary term, so a bare `N/A` in prose fails the same check.
  Prefer the words `Not applicable` in sentences where no status token is required.
- The compound-name exemption fails in both directions:
  a standalone acronym left unlinked is flagged, and a linked acronym adjacent to a capitalized compound word is flagged too, so `the [VPS](#glossary-index) deployment` passes while `Traefik [VPS](#glossary-index)` does not.

**Mechanical traps**

The validator enforces these additional rules that routine drafting tends to violate.

State them here so the prose contract and the mechanical check agree.

- `SLO`, `RPO`, and `RTO` are always indexed.
  The index table must carry a row for each even when the report body never uses them, for example a subject with no service-level vocabulary.
- A spaced slash does not form a compound.
  `SBOM / Software` still requires `[SBOM](#glossary-index)` on the acronym, only the adjacent form `SBOM/Software` is exempt.
- Machine-readable `- **Field:**` value positions are exempt from linking when the field carries a fixed-vocabulary token. The exempt labels are `Pillar`, `Severity`, `Type`, `Security`, `Status`, `Change`, `Absence`, `Verification`, `Confidence`, `Class`, `Result`, `Priority`, `Likelihood`, `Residual`, `Owner`, and `Exploitability`.
  The value of such a line stays literal even when the token is a glossary term, so `- **Priority:**P2` keeps a bare `P2` and `***Absence:** N/A` keeps a bare `N/A`.
  A `- **Field:**` label not on this list still links normally.
- The status tokens that populate those fields - `N/A`, `PASS`, `FAIL`, `UNKNOWN`, `NOT RUN`, `NOT PERFORMED`, `NOT SPECIFIED`, `INSUFFICIENT INFORMATION`, `NO BASELINE`, `NO GAPS` are a fixed vocabulary. They may be indexed as terms when the report uses them in prose, but inside the exempt field values above they are data, not glossary terms.
- Parenthesized terms such as `HTTP(S)` cannot carry a `###` description, the term is parsed before the parenthesis, keep them index-only.
- A link must point at the term's own anchor: `[SLO](#slo...)` when the term has a `###` subsection, `[API](#glossary-index)` when it does not. Linking a described term to `#glossary-index`, or an index-only term to a `###` slug, both fail.
- Reference Sources tables are not exempt:
  standalone publisher cells such as `| ISO |` and `| NIST |` link like any other occurrence.
- Link text must be the term or a known variant exactly: `[EVD](#glossary-index)` passes, `[EVD-001](#glossary-index)` fails because `EVD-001` is not a term - a numbered register identifier links to its own definition instead, per Register Reference Links in `process/report-format.md`, for example `[EVD-001](#evidence-list)`.

**Coverage**

Include every abbreviation and acronym used anywhere in the report body:

- Report-internal identifier prefixes such as `EVD`, `FND`, `RSK`, `REC`, `TDR`, and `PAR`.
- Priority tiers `P1`-`P4` and abbreviation-shaped tokens such as `N/A`.
- Technology and standard names such as `API`, `CWE`, `CVSS`, `OWASP`, `STRIDE`, `SBOM`, `SLO`, `RPO`, `RTO`, `PWA`, `SPA`, `CI/CD`, `TOTP`, `HMAC`, `CSP`, and `i18n`.
- Subject-specific terms established by the audited project, such as product or protocol names.

Each definition expands the abbreviation and adds one clause of plain-language meaning or role in context, as in the SLO, RPO, and RTO examples above.

Do not list ordinary words, brand or product names that are not abbreviations, file extensions, command names, or fixed vocabulary tokens that are complete words such as `PASS`, `FAIL`, `UNKNOWN`, or `NOT SPECIFIED`.

Do not invent expansions for product names the audited source does not establish, describe the term's role instead.

When the report language is not English, keep each term in its original form and write the definition in the report language, per the matching `translations/` file.
