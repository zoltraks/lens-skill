# Operations Catalog

## Purpose

> **Scope:** Response contract for requests that ask what the skill can do - the complete operations list or one slice of it

> **Key items:** catalog triggers, partial questions, canonical operations table, inline delivery

Follow this file for "list all operations", "show all capabilities", "what operations can this skill perform", "list everything this skill can do", or an equivalent.

## When This Applies

The request names the skill and asks for the complete list of its operations.
A partial question is not a catalog request: answer it per Partial Questions, without the table.
The catalog is a query surface, not an audit - no intake classification, parameter resolution, or subject discovery runs, no file is written, and no target is surveyed.
When it follows an activation or another task, the update check is not repeated.

## The Catalog

Answer with the operations table below, reproduced inline and re-aligned to source width when the request's language changes the cell text.

| Operation             | Family      | What it covers                                                                  |
|-----------------------|-------------|---------------------------------------------------------------------------------|
| audit                 | Report      | full governance report across the assessment categories                         |
| hunt                  | Report      | defect and health register over the same evidence base                          |
| hunt (legacy)         | Report      | preserved pre-redesign verdict/domain hunt layout                               |
| brief                 | Report      | compact status-driven decision brief over the same evidence base                |
| review (legacy)       | Report      | preserved execution-register review layout                                      |
| structure review      | Report      | the structure-review variant                                                    |
| re-audit              | Report      | revisioned report compared against a previous baseline                          |
| security review       | Focused     | vulnerability and control-verification assessment                               |
| dependency audit      | Focused     | supply chain, SBOM, and license review                                          |
| code quality review   | Focused     | quality, style, naming, and design-principle assessment                         |
| testing review        | Focused     | TDD, coverage, and testability assessment                                       |
| operational readiness | Focused     | observability, rollback, and deployment-strategy review                         |
| maintainability       | Focused     | maintainability and documentation assessment                                    |
| standards conformance | Focused     | coding-standards and convention conformance review                              |
| skill audit           | Skill       | Agent Skill spec and agent-guidance conformance                                 |
| inline analysis       | Descriptive | evidence-based description, no report artifact                                  |
| audit request         | Generate    | generalized prompt commissioning an external-agent audit                        |
| instruction list      | Enable      | on-demand inventory of the ready-to-use agent instruction sets                  |
| history visualisation | Generate    | development-history `history.json` dataset for lifecycle interfaces, named-only |
| visualisation build   | Generate    | single-file HTML visualisation packing the dataset into the bundled viewer      |
| enablement            | Enable      | bare-activation standby with version and operations table                       |
| self-update check     | Enable      | upstream check on working modes or explicit request                             |
| operations catalog    | Enable      | this table                                                                      |
| skill maintenance     | Maintain    | changes to this skill repository                                                |
| session review        | Maintain    | session or completed-engagement lessons harvested into the rule corpus          |
| report benchmark      | Maintain    | external-report comparison feeding skill improvement                            |
| knowledge transfer    | Maintain    | bounded external-source extraction, verification, and adoption into owned files |
| stack feed            | Maintain    | external standards-source intake extending the corpus                           |

## The Families

An operation takes exactly one family, chosen by its primary deliverable:

- **Report** - a full or revisioned audit report artifact over the shared evidence base.
- **Focused** - report-grade assessment narrowed to one dimension or concern.
- **Skill** - conformance review of an Agent Skills package.
- **Descriptive** - an evidence-based inline answer with no report artifact.
- **Generate** - a standalone artifact other than a report: a prompt, a dataset, a visualisation.
- **Enable** - information about the skill itself: capabilities, inventories, update status, activation.
- **Maintain** - changes to this skill's own repository or rule corpus, including comparisons and intake that feed improvement.

## Response

Deliver the catalog inline in the language of the request - family and operation names render in that language while the `Family` column keeps its canonical grouping.
The table is canonical: no rule files beyond the router and this file load, and it is not rebuilt by rescanning the repository.
Close with one line inviting a task request.

## Partial Questions

A partial question asks about one slice of the skill - "can lens audit dependencies", "what report types does lens produce".
Answer it briefly, in the language of the request, from the loaded router and this file with no further rule-file loads.
Open with a one- or two-sentence summary.
When the answer enumerates a fixed set - report styles, detail levels, or operation families - render it as a compact source-width-aligned table, one row per item.
A parameter shared by every item, such as a detail-level or language list, follows the table in one line.
Add no audit framing, section walkthrough, or prose restatement of the table.

## What Does Not Apply

- No task execution - the catalog answers the query and writes nothing.
- No rescan of the repository - the table above is canonical.
