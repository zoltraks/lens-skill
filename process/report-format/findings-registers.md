# Findings And Registers

## Purpose

> **Scope:** Strengths, detailed findings, the debt, risk, and roadmap registers, and the recommendation classification

> **Key items:** finding blocks, TDR items, RSK items, REC items, severity and priority vocabularies, recommendation classes

## Contents

| Section                       | Line | What it covers                      |
|-------------------------------|------|-------------------------------------|
| Strengths and What's Working  | 22   | Evidence-based positive baselines   |
| Technical Findings            | 61   | Finding summary and detail blocks   |
| Technical Debt Register       | 329  | Distinct accumulated debt           |
| Risk Register                 | 371  | Cross-referenced risks              |
| Remediation Roadmap           | 470  | Prioritized recommendations, once   |
| Recommendation Classification | 556  | Roadmap-closing disposition classes |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Strengths and What's Working

Add a short section with 5-8 bullet points acknowledging what the system does well.

This balances the tone of the report and anchors the scorecard with positive baselines.

Use a bullet list.

When a strength requires more than one sentence, start the bullet with a bold heading on its own line, then add an empty line, then the body.

Anchor every claim to a concrete file, pattern, or decision.

Examples:

```markdown
- **TypeScript strict mode is enabled in both backend and frontend**.

`backend/tsconfig.json` and `frontend/tsconfig.app.json` both set `"strict": true`.

This catches a broad class of type errors at compile time.
```

For single-sentence strengths, keep them as plain bullets:

- Dependency injection is consistently applied in `Program.cs`, enabling testable service registration.
- Nullable reference types are enabled project-wide, reducing null-reference defects.
- SQL database connection pooling is configured with sensible `MinPoolSize` and `MaxPoolSize` values.
- JWT bearer authentication is implemented with standard ASP.NET Core middleware.

Do not invent strengths.

Only list what is evidenced in the provided files.

A strength that credits a control or a pattern claims the property the control exists to provide, so the control-verification discipline in `principles/evaluation-rules.md` applies before listing it: an unprobed control is presented as what it is - the mechanism's presence - never as the property achieved.

A mechanism that belongs to an ungraded seam per `references/topics/seam-composition.md` is never a strength at all: debounce, throttle, retry, cache, and watcher mechanisms are composition participants whose benefit the seam verdict decides.

Use fewer than the suggested count when evidence is thin and state the limitation.

## Technical Findings

Present all findings grouped under seven pillars, plus the conditional API Compatibility & Versioning Discipline pillar when the subject is a reusable library or package.

Each finding receives a unique deterministic index.

Every register family numbers globally across the whole report - `EVD`, `RSK`, `REC`, `TDR`, and `PAR` run as single sequences, and `FND` numbers contiguously within each pillar across projects, so `FND-SEC-001` occurs once report-wide and the next SEC finding in any project continues the sequence.

The `(<project>)` heading suffix stays for clarity, per `process/report-format/multi-project.md` - citations use the bare identifier alone (`FND-SEC-001`), since every register family numbers report-globally.

When multiple evidence passes surface the same defect - parallel scouts per `process/parallel-execution.md`, or overlapping criteria - the register carries one row with the merged evidence references, never a second finding under another pillar.

Every confirmed distinct defect gets its own register entry.

Merging is reserved for genuinely identical defects seen through different paths - a finding that covers a class of defects names every member of the class, and distinct mechanisms, locations, or consequences stay distinct findings.

**Summary table:**

When the report language is not English, apply the heading translation from the matching `translations/` file.

Under the `audit` style the summary is a compact index - `| Finding | Severity | Title | Result |`, a leading `Project` column in a multi-project report, and `Status`, `Change`, or `Verification` columns only when values differ across rows - followed by the complete detail blocks that carry every field.

The `Finding` cell links to the detail block and the `Title` column copies the finding's `### FND-...` heading verbatim - the summary never rephrases a heading.

Under `audit (legacy)` the summary may keep the wider column set:

| Finding     | Pillar                                    | Severity   | Title   | Result   | Status | Change |
|-------------|-------------------------------------------|------------|---------|----------|--------|--------|
| FND-ARC-001 | Architecture & Design                     | <severity> | <title> | <result> | Open   | New    |
| FND-STR-001 | Structure & Organization                  | <severity> | <title> | <result> | Open   | New    |
| FND-CQY-001 | Code Quality                              | <severity> | <title> | <result> | Open   | New    |
| FND-SEC-001 | Security & Compliance                     | <severity> | <title> | <result> | Open   | New    |
| FND-INF-001 | Infrastructure & CI/CD                    | <severity> | <title> | <result> | Open   | New    |
| FND-AIP-001 | AI Provenance & Code Origin               | <severity> | <title> | <result> | Open   | New    |
| FND-CPR-001 | Copyrights & Originality                  | <severity> | <title> | <result> | Open   | New    |
| FND-API-001 | API Compatibility & Versioning Discipline | <severity> | <title> | <result> | Open   | New    |

A `Result`, `Status`, or `Change` column is omitted when every row would carry the same value - a fresh audit whose findings are all `Open` / `New` renders neither column, and the columns return the moment a re-audit mixes provenance or lifecycle states.

A cell drawn from any fixed vocabulary in this file - Status, Change, Verification, Result, Severity, Impact, Effort, Complexity, Absence, Breaking, Provenance, Level, or the debt, risk, and classification vocabularies - renders the token in the form the report language defines:
English cells render the natural forms (`Open`, `New`, `Pass`, `High`, `Verified`), while the uppercase forms in the vocabulary lists below are the canonical token names, not the rendered cells.

The rendered-forms table in `principles/output-style.md` is the single source of truth for every fixed vocabulary, and a token followed by a qualifier inside a `- **Field:**`
value joins with a comma.

Languages that decline tokens render the agreed form per the matching `translations/` file, per `principles/multilingual-output.md`.

Established phrase tokens such as `IN PROGRESS` or `NOT APPLICABLE` stay phrases.

Title and description columns are prose, not tokens.
They keep natural casing.

Column meanings:

- **Finding**: the `FND-XXX` identifier.
- **Result**: the assessment status of the evaluated control - `Pass`, `Partial`, `Fail`, `Unknown`, or `N/A`.
- **Status**: the finding lifecycle state - English cells render `Open`, `Closed`, or `Pass` for a re-verified passing control.
- **Change**: how the finding moved since the previous audit - English cells render `New`, `Unchanged`, `Reopened`, or `Closed` - first-audit findings always carry `New`.
- **Verification**: an optional trailing column carrying the evidence qualifier - English cells render `Verified`, `Confirmed`, or `Reported`.
  Omit the whole column when no finding was verified this run. The validator tolerates both forms.

When the report language is not English, apply the column header translations from the matching `translations/` file.

Pillar abbreviations for IDs:

- `ARC` - Architecture & Design
- `STR` - Structure & Organization
- `CQY` - Code Quality
- `SEC` - Security & Compliance
- `INF` - Infrastructure & CI/CD
- `AIP` - AI Provenance & Code Origin
- `CPR` - Copyrights & Originality
- `API` - API Compatibility & Versioning Discipline (conditional, libraries and packages only)

When the report language is not English, apply the pillar name translations from the matching `translations/` file.

Severity values: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW` - rendered `Critical`, `High`, `Medium`, `Low` in English cells.

Result values: `PASS`, `PARTIAL`, `FAIL`, `UNKNOWN`, `N/A` - rendered `Pass`, `Partial`, `Fail`, `Unknown`, `N/A` in English cells.

Status values: `OPEN`, `CLOSED`, `PASS` - rendered `Open`, `Closed`, `Pass` in English cells.

Change values: `NEW`, `UNCHANGED`, `REOPENED`, `CLOSED` - rendered `New`, `Unchanged`, `Reopened`, `Closed` in English cells.

Verification values: `VERIFIED`, `CONFIRMED`, `REPORTED` - rendered `Verified`, `Confirmed`, `Reported` in English cells.

When the report language is not English, these tokens render in the localized forms defined by the matching `translations/` file, along with result markers such as `NOT RUN`, `NOT ASSESSED`, `NOT INSPECTED`, `EXCLUDED BY SCOPE`, and `INSUFFICIENT INFORMATION`.

`- **Field:**` bullet values in the detailed blocks render title case too - the canonical uppercase forms name the vocabulary, they are not the rendered form.

**Detailed findings**

After the summary table, write one block per finding in the same order.

Use this exact markdown block pattern:

```markdown
### FND-[PILLAR]-[NUMBER] [Clear, Concise Title of Finding]

[Description - one sentence per line, each line starting with a capital letter or digit
and ending with a period, no sentence over 20 words]

- **Pillar:** [Architecture & Design | Structure & Organization | Code Quality | Security &
  Compliance | Infrastructure & CI/CD | AI Provenance & Code Origin | Copyrights &
  Originality | API Compatibility & Versioning Discipline]
- **Severity:** [Critical | High | Medium | Low]
- **Type:** [Observation | Concern]
- **Security:** [CWE and rationale, CVSS version/vector/score or gap] *(omit when N/A)*
- **Targets:** [Exact paths or components evaluated]
- **Basis:** [Applicable requirement or explicitly optional improvement]
- **Criteria:** [Criteria ID from the report's criteria table] - [the violated or
  uncertain property the finding establishes]
- **Absence:** [No documented rationale | Deliberate - recorded decision | Undetermined],
  [one-line evidence basis] *(omit when no capability is absent)*
- **Impact:** [Concrete operational, business, or security consequence if left unremediated]
- **Method:** [Specific test, command, or process to confirm the fix is successful]
- **Scenario:** [Initial conditions; reproduction steps; expected result; observed
  result; confirmation level] *(required on High/Critical findings under `Report Style:
  audit` and `Report Style: hunt (legacy)`, optional otherwise)*
- **Verification:** [Yes | No, with a short qualifier]
- **Confirmation:** [Yes | No - execution-confirmation basis] *(required on every finding
  under `executed-readonly` and `executed-commands`, omitted under `source-only`)*
- **Level:** [Source | Model | App | Deployed | Unknown] *(required under
  `Report Style: review`, optional otherwise)*
- **Provenance:** [Declared | Attested | Supplied | Indicated | Undetermined],
  [one-line artifact basis] *(required on `FND-AIP-` findings, omitted elsewhere)*
- **Breaking:** [None | Internal | Public API, surfaces and migration note]
  *(omit when N/A)*
- **Applicability:** [applicable | conditional | inapplicable | unverified, reachability
  basis] *(dependency-advisory findings only)*
- **Confidence:** [High | Medium | Low, with rationale]
- **Mitigation:** [Refuting evidence examined and remaining uncertainty]
- **Exploitability:** [Tier + attack-path reasoning] *(omit when N/A)*
- **Evidence:** [EVD IDs, `path:line` ranges, and Inspected/Reported/Inferred/Executed basis]
- **Recommendation:** [Step-by-step technical guidance to resolve the finding]
```

The validator parses only the literal `- **Field:**` form - an asterisk bullet, a bold field name matching the list below exactly (capitalized like `Confidence`, not `CONFIDENCE`), a colon outside the bold, then the value.

Bold-only lines without the bullet, trailing punctuation inside the bold, or renamed fields are not seen as fields at all and fail as missing.

Field labels are single words - a compound concept reduces to its head noun.

The required fields, in template order: `Pillar`, `Severity`, `Type`, `Targets`, `Basis`, `Criteria`, `Impact`, `Method`, `Confidence`, `Mitigation`, `Evidence`, `Recommendation` - `Status`, `Change`, `Verification`, and `Confirmation` are conditional and appear only when they differ from their default or apply.

Every finding identifier must match `FND-<pillar>-NNN` with a pillar abbreviation from the list above - a stem like `FND-PERF-001` parses but is not a legal pillar.

When the report language is not English, apply the bullet label translations from the matching `translations/` file.

Omit a field line entirely when its value would be `N/A` or an unspecified token: `Security`, `Exploitability`, `Absence`, and `Provenance` render only when they carry information, and the same applies in every report language.

`Provenance` is the inverse conditional:
it is required on `FND-AIP-` blocks and omitted on every other pillar.

Each finding must cite concrete evidence: file paths, config keys, commands, or direct quotes.

Do not crowd the bullet list with long prose.

Use short sentences separated by blank lines, each sentence stands on its own line with an empty line between consecutive sentences.

Each sentence after the first in a multi-sentence field value renders as an indented continuation:
an empty line, then the sentence indented to the bullet's content column.

The indentation keeps the continuation inside the list item, so a stricter Markdown linter reads it as list content rather than a list break.

The same rule applies to every register block - `RSK`, `REC`, `TDR`, and any other `- **Field:**` run.

Every finding carries a description paragraph under its heading, plus Impact, Recommendation, and Method.

A finding with only a title and status is incomplete.

The same rule applies to `RSK`, `REC`, and `TDR` register blocks - each `###` register heading is followed by its own description paragraph before the field list, never straight into `- **Field:**` lines.

Every finding resolves to a remediation entry or an `Accepted - no action` disposition - an unmapped finding is a report defect.

The `Criteria` field names exactly one declared criteria row, never a comma-joined list.

The description paragraph must explain what the discovered state is, where it is located (citing file paths and line numbers), and why it constitutes a finding.

The Impact must state the concrete consequence.

The Recommendation must provide step-by-step technical guidance.

The Method must specify a test or command to confirm the fix.

The `Verification` field states whether the current audit verified the claim:
`Yes` for a re-derived or confirmed observation, `No` for pending verification, each with a short qualifier such as `Yes, observed in source`.

`Verification` covers source-level re-derivation only.

The re-audit lifecycle fields `Change` and `Verification` appear on `### FND-` blocks only - `### RSK-`, `### REC-`, and `### TDR-` blocks never carry them, and a bulk insert anchored on a shared field such as `- **Confidence:**` leaks them into risk blocks.

The `Confirmation` field records whether execution confirmed the claimed behavior - `Yes` with a title-cased qualifier when commissioned evidence exercised it, `No` with the reason it did not.
It is required on every finding under `executed-readonly` and `executed-commands` and omitted under `source-only`.

Every execution-claiming summary must match this field - a finding without `Confirmation: Yes` never appears as execution-confirmed in a summary table.

The `Criteria` field names the declared criteria entry the finding bears on, from the criteria table in Auditing Methodology per `process/report-format/methodology-scoring.md`, followed by the violated or uncertain property the finding establishes.

A finding without a declared criteria entry has no seat in the score model - declare or extend a criteria entry first, per `references/criteria-catalogue.md`.

Every count the report states - of sites, files, tests, or findings - derives from the classified records in `audit-model.json`, and narrative numbers agree with the register rows they summarize.

A `REC-XXX` or `RSK-XXX` reference must identify the same responsibility or problem its `FND-XXX` describes - identifier existence is necessary, not sufficient, and a mismatched semantic link is a publication stop per `process/audit-model.md`.

The `Breaking` field records the remediation's compatibility impact: `None`, `Internal` (callers inside the codebase adapt), or `Public API` (consumers, wire protocol, configuration, stored data, credentials, or deployment prerequisites change), with the affected surfaces and any migration note.

The `Applicability` field is required on dependency-advisory findings and states whether the vulnerable code path is `applicable`, `conditional` on a named feature or configuration, `inapplicable` with the disabling evidence cited, or `unverified`.

Advisory presence in a lockfile is not exploitability.

The `Scenario` field turns a defect into a scenario another person can run:
initial conditions, the reproduction steps, the expected result, the observed result, and the confirmation level reached (`Source`, `Model`, `App`, `Deployed`, or `Unknown`).

It is required on every `High` or `Critical` finding under `Report Style: audit` and `Report Style: hunt (legacy)` - a source-only report still supplies a precise operator scenario, and `Source` -level confirmation satisfies it - and optional elsewhere.

The `Level` field records the strongest level the cited evidence reaches:
`Source` (read in code or configuration), `Model` (an isolated reproduction or harness), `App` (the real application running locally), `Deployed` (a deployed environment), or `Unknown`.

It is required on every finding under `Report Style: review` - the validator rejects a review finding without it - and optional elsewhere.

A `Model` reproduction demonstrates a mechanism - it never upgrades application-wide reachability claims.

The `Status` field carries the lifecycle state: `Open`, `Closed`, or `Pass` for a re-verified passing control.

The `Change` field carries the movement since the previous audit: `New`, `Unchanged`, `Reopened`, or `Closed` - it records provenance, never a lifecycle state.

The `Type` field separates fact from judgment per `principles/evaluation-rules.md`:
`Observation` for a finding stating an independently re-derivable fact, `Concern` for a risk judgment built on observations.

The `Absence` field carries the token from `principles/evaluation-rules.md` on every finding that records an absent capability: `No documented rationale`, `Deliberate - recorded decision`, or `Undetermined`, each followed by a one-line evidence basis.

Assert intent only when a documented decision or an equivalent record exists - absence evidence alone never earns the `Deliberate` token.

On every other finding the field is omitted.

Most findings are `Concern`.

The `Exploitability` field is required on every `High` or `Critical` Security & Compliance finding whose target sits on a network-facing surface, where it carries the tier and attack-path reasoning per `references/exploitability-narrative.md`.

On every other finding the field is omitted.

When referencing secrets, credentials, or keys in the description paragraph or Impact field, replace exact values with `[REDACTED]` or generic descriptions such as "plaintext database credentials found in tracking file".

Keep trade-offs in the standalone section and embed relevant reasoning in the finding.

Every `Critical` or `High` finding needs an explicit counter-check.

For applicable security findings, place full CWE/CVSS rationale and versioned OWASP/ASVS mappings below the summary table, following `assessment/security-review.md`.

Do not assign a CVSS score or adverse severity to an ordinary positive observation.

Place strengths in Strengths and What's Working rather than using `Pass` as a severity.

Shared sections use bare identifiers - the ID alone is unambiguous because every register family numbers report-globally.

Every identifier is a compound token written whole and plainly: `FND-SEC-001`, `REC-003`, `PAR-10`.

The compound is never split, partially linked, or abbreviated to a bare prefix in prose.

Every occurrence outside the identifier's defining location links to the definition, per Register Reference Links in `process/report-format.md` - the summary `Finding` cell, `Source`, `Resolves`, `Evidence`, and traceability columns all carry `[ID](#anchor)` forms, Glossary identifier headings carry no parenthesized expansion - `### EVD Evidence identifier`, never `### EVD (Evidence identifier)` - and while the `### <ID>` heading and the `EVD` / `PAR` register row that declares the identifier stay plain.

A recommendation block's description paragraph never restates `Resolves FND-XXX` - the `- **Finding:**` field below the paragraph already carries that link, so the sentence adds nothing.

Description paragraphs are direct prose: they never open on a meta label such as `The defect:`, and they are never truncated with an ellipsis - every sentence runs complete.

A metric or status row whose value is a bare `0`, `None`, or `-` records nothing and is omitted from Field/Value and metric tables, per `principles/output-style.md`.

## Technical Debt Register

Include this section only when the assessment surfaces structural debt distinct from risks, per `synthesis/debt-register.md`.

Omit it when no such debt exists.

This register is distinct from the Risk Register: risks describe what could go wrong, debt describes accumulated cost that is already present.

Use the CISQ categories and SQALE-inspired cost guidance in `synthesis/debt-register.md`, claiming full method application only when its models were used.

Use this column order:

| Debt    | Item        | Category         | Source   |
|---------|-------------|------------------|----------|
| TDR-001 | <debt item> | <characteristic> | <FND ID> |

`Cost` and `Delay` columns appear only when at least one row carries an estimate - never an `Insufficient information` cell (leave the cell empty instead), and a column whose rows are all empty is dropped entirely.
`Status` appears only when at least one row differs from `Open`.

When the report language is not English, apply the column header translations from the matching `translations/` file.

Category is one of the CISQ characteristics: `Reliability`, `Performance Efficiency`, `Security`, `Maintainability`.

Every item must trace to a `FND-XXX` or be marked `Direct observation` with a cited file.

Do not duplicate security risks here, those belong in the Risk Register.

After the table, write one block per debt item in the same order.

Use this exact markdown block pattern:

```markdown
### TDR-[NUMBER] [Clear, Concise Title of Debt Item]

[Description paragraph - what the debt is, where it is located, and why it is costly]

- **Category:** [Reliability | Performance Efficiency | Security | Maintainability]
- **Source:** [FND-XXX or Direct observation]
```

When the report language is not English, apply the bullet label translations from the matching `translations/` file.

## Risk Register

This section builds a cross-referenced risk table from the risks surfaced during assessment.

Every risk must trace back to a specific finding.

**Table format:**

| Risk    | Description     | Source  | Impact        | Likelihood    | Severity   | Mitigation |
|---------|-----------------|---------|---------------|---------------|------------|------------|
| RSK-001 | <concrete risk> | FND-XXX | <consequence> | <probability> | <severity> | <action>   |

When the report language is not English, apply the column header translations from the matching `translations/` file.

Column meanings:

- **Risk**: `RSK-[001]` ascending across the whole report - one sequence, never reset per project.
- **Description**: a concrete technical risk, stated neutrally.
- **Source**: the `FND-XXX` identifier that produced this risk.
- **Impact**: the consequence if the risk is realized.
- **Likelihood**: how probable the risk is given the evidence.
- **Severity**: one of `Low`, `Medium`, `High`, `Critical`.
- **Mitigation**: a neutral, optional action that would reduce the risk.

A summary row's **Description** cell carries the block's full title verbatim - a shortened or paraphrased title breaks the index check that pairs each `### RSK-` block with its summary row.

**Rating guidance**

Rate impact and likelihood from evidence, not intuition.

Impact bands - the canonical tokens are `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`, rendered `Low`, `Medium`, `High`, `Critical` in cells per `principles/output-style.md`:

- `LOW`: limited or cosmetic effect.
- `MEDIUM`: degraded function or contained outage.
- `HIGH`: major function loss or data integrity concern.
- `CRITICAL`: data loss, breach, or full outage.

Likelihood bands:

- `LOW`: would require an unusual combination of conditions.
- `MEDIUM`: plausible under normal operation.
- `HIGH`: expected to occur without intervention.

**Severity matrix**

| Impact \ Likelihood | Low    | Medium   | High     |
|---------------------|--------|----------|----------|
| Critical            | High   | Critical | Critical |
| High                | Medium | High     | Critical |
| Medium              | Low    | Medium   | High     |
| Low                 | Low    | Low      | Medium   |

When the report language is not English, apply the axis label translations from the matching `translations/` file.

**Rules**

- One row per distinct risk. Do not merge unrelated risks.
- Every `RSK-XXX` entry must reference its source `FND-XXX`.
- State each risk as a property of the system, never as a fault of a person.
- When a rating is unsupported, use `Unknown`, state the missing evidence, and omit it from numeric aggregation and risk-map placement, per `synthesis/risk-register.md`.
- Mitigations are options, not directives.
  Do not phrase them as commands unless the user asked for directives.
- Do not output plaintext secrets, passwords, or cryptographic keys in the Risk column.

After the table, write one block per risk in the same order.

Use this exact markdown block pattern:

```markdown
### RSK-[NUMBER] [Clear, Concise Title of Risk]

Register titles are terse nominal phrases - typically eight words or fewer.
A title is the anchor slug for every `[ID](#anchor)` link in the report and the
verbatim cell text of its summary row, so a sentence-length title widens every
table that links the register. The narrative belongs in the block's description
paragraph, never in the title.

[Description paragraph - what could go wrong, and under what conditions]

- **Severity:** [Low | Medium | High | Critical]
- **Likelihood:** [How probable the risk is given the evidence, with justification]
- **Residual:** [Remaining risk after the proposed mitigation, or `Unknown`]
- **Owner:** [Role] *(omit when unspecified)*
- **Impact:** [Concrete consequence if the risk is realized]
- **Scope:** [Components, users, or data the realization affects] *(omit when it is the whole
  subject)*
- **Trigger:** [Threat, failure event, or predisposing condition]
- **Controls:** [Present controls and verification state]
- **Closure:** [Evidence or event that starts re-verification]
- **Source:** [FND-XXX]
- **Confidence:** [High | Medium | Low, with rationale]
- **Mitigation:** [Neutral, optional action that would reduce the risk]
```

When the report language is not English, apply the bullet label translations from the matching `translations/` file.

Omit `Owner` when the input establishes no responsible role.
The field never renders `Not specified` or an empty value.

## Remediation Roadmap

This section transforms recommendations into a prioritized, traceable remediation plan.

Every recommendation must resolve a specific finding.

The section renders once per report - a single-project report carries it after the Risk Register, and a multi-project report renders it as a shared level-2 section after the combined Solution Comparison, merging every project's recommendations into one matrix and one block set per `process/report-format/multi-project.md`.

**Prioritized matrix**

Present recommendations as a table.

One row per recommendation.

Under the `audit` style the matrix is a compact overview sorted deterministically by priority, then project, then identifier - `| Rec | Priority | Project | Recommendation | Effort |`, omitting `Project` in a single-project report - and every other field (`Finding`, `Impact`, `Complexity`, `Verification`, `Residual`, `Breaking`, classification) stays in the `### REC-` detail records below.

The `Rec` cell links to the detail block, and the sort changes no identifier or priority.

Under `audit (legacy)` the matrix may keep the consolidated column order:

| Rec     | Priority | Finding | Recommendation | Impact            | Effort            | Complexity        | Verification        |
|---------|----------|---------|----------------|-------------------|-------------------|-------------------|---------------------|
| REC-001 | <P1-P4>  | FND-XXX | <action>       | <High/Medium/Low> | <High/Medium/Low> | <High/Medium/Low> | <verification step> |

When the report language is not English, apply the column header translations from the matching `translations/` file.

Column meanings:

- **Rec**: `REC-[001]` ascending across the whole report - one sequence, never reset per project.
- **Project**: the owning project identifier - a leading column present only in a multi-project report's merged matrix.
- **Priority**: `P1` (immediate), `P2` (short-term), `P3` (medium-term), `P4` (long-term).
- **Finding**: the `FND-XXX` identifier this recommendation resolves.
- **Recommendation**: a concise, actionable technical step.
- **Impact**: the business or technical impact of applying this fix (`High`, `Medium`, `Low`).
- **Effort**: the estimated engineering effort to implement (`High`, `Medium`, `Low`).
- **Complexity**: the architectural or organizational complexity of the change (`High`, `Medium`, `Low`).
- **Verification**: a specific test, command, or process to confirm the fix is successful.

**Rules**

- Every `REC-XXX` entry must resolve a specific `FND-XXX`.
- Do not introduce new findings in this section.
  Recommendations must trace back to gaps in the Technical Findings.
- Keep language neutral and free of blame.
- Do not rank or select a single option unless the user explicitly asks for a recommendation.
- When the user does ask for a single recommendation, state the chosen option, the reason anchored to evidence, and the residual risk.
- When a recommendation would require information that was never provided, state the missing information rather than assuming it.

After the table, write one block per recommendation in the same order.

Use this exact markdown block pattern:

```markdown
### REC-[NUMBER] [Clear, Concise Title of Recommendation]

[Description paragraph - what the action changes and how it resolves the finding]

- **Priority:** [P1 | P2 | P3 | P4]
- **Finding:** [FND-XXX]
- **Condition:** [Verifiable end state the action must establish]
- **Impact:** [Business or technical impact of applying this fix]
- **Effort:** [Estimated engineering effort with one-line justification]
- **Complexity:** [Architectural or organizational complexity with one-line justification]
- **Verification:** [Specific test, command, or process to confirm the fix is successful, with
  its measurable pass criteria]
- **Residual:** [Expected residual risk after the action, and any acceptance action needed]
  *(omit when the action fully retires the finding)*
- **Owner:** [Role or Unassigned] *(omit when the report does not assign ownership)*
- **Alternatives:** [Options considered and why they were rejected] *(omit when the action is
  the only reasonable one)*
- **Confidence:** [High | Medium | Low, basis for the Effort estimate] *(omit when the
  estimate is well-founded)*
- **Depends:** [REC-XXX or `none`] *(omit when the action stands alone)*
- **Milestone:** [Milestone or gate the fix feeds] *(omit when none is set)*
- **Proof:** [Artifact that proves the action landed] *(omit when Verification
  already names it)*
```

When the report language is not English, apply the bullet label translations from the matching `translations/` file.

For readiness or due diligence, include the supported cost rollup and dependency ordering from `synthesis/remediation-roadmap.md`, counting shared work only once.

Numeric totals require evidence-based compatible units, unknown work remains visible beside any known subtotal.

The section closes with the `### Recommendation Classification` subsection at `Standard` and `Detailed` detail levels and with the `### Follow-up Plan` subsection when the roadmap carries a P1 or P2 recommendation - neither renders as a standalone level-2 section.

## Recommendation Classification

Include this subsection at the bottom of the Remediation Roadmap when the detail level is `Standard` or `Detailed` and the roadmap is present.

Omit it at `Brief`, or when improvement suggestions are disabled, and record the omission in Scope Exclusions.

The subsection follows the recommendation detail blocks inside the Remediation Roadmap and precedes the `### Follow-up Plan` subsection.

It assigns every recommendation a disposition class so the report can serve directly as a basis for change documents.

Not every accurate finding warrants action at the current moment, the class records that judgment.

Use this fixed column order:

| Rec     | Recommendation | Class   | Basis          |
|---------|----------------|---------|----------------|
| REC-001 | <action>       | <class> | <short reason> |

When the report language is not English, apply the column header translations from the matching `translations/` file.

Column meanings:

- **Rec**: the `REC-[001]` identifier from the Remediation Roadmap.
- **Recommendation**: the recommendation summary from the roadmap row.
- **Class**: one of `Recommended`, `Optional`, or `Not recommended` - the validator rejects every other casing, the uppercase forms elsewhere in this file name the canonical tokens.
- **Basis**: a short reason for the classification, such as `blocks readiness gate`, `optional improvement`, or `intent undetermined`.

**Rules**

- Every `REC-XXX` in the roadmap appears exactly once in this table.
- The class complements the P1-P4 priority: priority orders urgency, class records whether the report advises acting now given current evidence.
- A `Not recommended` row keeps its priority for the moment its blocking uncertainty resolves.
- After the table, write one paragraph per `Not recommended` entry naming the evidence or decision that would reclassify it, using the bold-heading paragraph pattern.
- The paragraph's `REC-XXX` appears once, in the bold heading.
  Its body cites the `FND-XXX` the recommendation resolves, never the `REC-XXX` again - the classification table owns the `REC-XXX` occurrence count.
- The subsection introduces no new findings and no new recommendations.
- In a multi-project report the single merged table gains a leading `Project` column - per-project classification blocks do not render.
