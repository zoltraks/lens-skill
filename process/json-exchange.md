# JSON Exchange

## Purpose

> **Scope:** The machine-readable parameter document for Lens pending questions, and how a returned document is consumed.

> **Key items:** when to emit, document shape, parameter catalog, returned document, autonomous surfaces, authority.

## Contents

| Section             | Line |
|---------------------|------|
| When To Emit        | 24   |
| JSON Mode Output    | 29   |
| Emitted Document    | 36   |
| Parameter Catalog   | 115  |
| Returned Document   | 148  |
| Autonomous Surfaces | 159  |
| Authority           | 165  |
| What Does Not Apply | 172  |

Read only the sections relevant to the task.

## When To Emit

Emit only for `json` mode ("json", "JSON mode", "work in json mode"), `diagnostic` or `debugging` mode (`verbose` plus this document), or an explicit request for the questions, settings, or parameters as JSON or another machine-readable format. `verbose`, `timing`, `context usage`, and `informational` never trigger it.
Detection and default resolution run first. The document covers only pending surfaces and never creates one. With no pending surface, nothing emits.

## JSON Mode Output

Order: the fenced `json` document (inline unless the request says where), a short text description of the pending decisions, then the questions themselves per `process/decision-modes.md`.
The document never replaces the question flow or changes the decision mode: interactive mode still asks, and a required approval still needs its own answer. No closing element suppresses a pending question.
Answers may arrive as menu selections, natural language, or a returned document.
While the exchange is in use, a malformed returned document, an unresolved parameter conflict, or an intake validation failure re-emits the document with the failure named in a text note, then presents the pending decision in the current mode.

## Emitted Document

Top level: `description`, `target` (the audited subject or directory name), `task` (`audit`, `hunt`, or `review`, per the report style resolved at intake), `date` (`YYYY-MM-DD`, the current day), `time` (local `hh:mm:ss` plus timezone offset, for example `13:45:21 GMT+2`), and `intake`, an array of parameters.
A key without a value is omitted, never emitted empty, `null`, or as a placeholder. The one exception is `answer`.

Parameter keys, in this order, `default` always last:

| Key           | Meaning                                                                                                                                                                                                                |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `id`          | Stable kebab-case identifier                                                                                                                                                                                           |
| `question`    | The literal question wording                                                                                                                                                                                           |
| `answer`      | Empty reply slot: `""`, or `[]` for `selection`                                                                                                                                                                        |
| `description` | What the parameter controls and the evidence behind its default                                                                                                                                                        |
| `when`        | Optional condition over earlier parameters (`a is X`, `and`, `or`, parentheses). Unsatisfied: not asked, no default, returned answer ignored                                                                           |
| `type`        | `choice`, `selection`, or `text`                                                                                                                                                                                       |
| `menu`        | Letter-keyed options for `choice` and `selection` - sequential `A`, `B`, `C` by default, surface-owned meaningful letters allowed - recommended one marked `(recommended)`, every candidate listed; omitted for `text` |
| `open`        | Whether free text is accepted beyond the menu                                                                                                                                                                          |
| `default`     | Letter or text applied when the answer is empty (array of pre-checked letters for `selection`), never the cancel entry                                                                                                 |

The question limits in `process/decision-modes.md` (candidate limit, paging, `Proceed`) govern prompts - the document always carries the full menu.
A decisive gate - approval, permission, or operation-shaping choice - ends its menu with a cancel-class entry (`Cancel - abort the operation` or a surface-owned label), and a parameter-collection question whose empty answer applies meaningful defaults may omit it.
Routine prompts' trailing `Use default: <value>` and `Use defaults for all remaining questions` options are not `menu` entries - the `default` key and the returned document's "use defaults" cover them.

Where the host can execute scripts, validate the document with `python3 scripts/validate-intake.py` before presenting it, and correct and re-validate a failing document rather than presenting it as-is.

```json
{
    "description": "Intake parameters for <project>",
    "target": "<name>",
    "task": "audit",
    "date": "2026-09-30",
    "time": "13:45:21 GMT+2",
    "intake": [
        {
            "id": "audit-mode",
            "question": "A previous report AUDIT-1.0.md was found - which audit mode should this run use?",
            "answer": "",
            "description": "Controls baseline comparison and identifier continuity; the found report appears to cover the same subject.",
            "type": "choice",
            "menu": {
                "A": "Re-audit - compare against AUDIT-1.0.md (recommended)",
                "B": "Re-audit with changed parameters - compare but reconfigure",
                "C": "Fresh audit - ignore the previous report's content"
            },
            "open": false,
            "default": "A"
        },
        {
            "id": "project-inclusion",
            "question": "Multiple projects were found - which should the audit include?",
            "answer": [],
            "description": "One option per discovered project; installed or external entries are listed but unchecked by default.",
            "type": "selection",
            "menu": {
                "A": "`src/service/` - application",
                "B": "`skills/search/` - authored skill",
                "C": "`.claude/skills/vendor-tool/` - skill (installed/external)"
            },
            "open": false,
            "default": ["A", "B"]
        },
        {
            "id": "detail-level",
            "question": "Which detail level should the report use?",
            "answer": "",
            "description": "Controls section breadth; Detailed is the recommended default.",
            "type": "choice",
            "menu": {
                "A": "Brief",
                "B": "Standard",
                "C": "Detailed (recommended)"
            },
            "open": false,
            "default": "C"
        }
    ]
}
```

## Parameter Catalog

Every pending question surface emits with a stable kebab-case `id`:

| Parameter                     | Type        | Surface in `process/audit-workflow/`                                                                                                                                                                                              |
|-------------------------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `audit-mode`                  | `choice`    | Re-audit, changed-parameters, or fresh-audit gate and its confirm variants                                                                                                                                                        |
| `skills-scope`                | `choice`    | Assess embedded skills as components or independent projects                                                                                                                                                                      |
| `project-inclusion`           | `selection` | Checkbox list of discovered projects, recommended set pre-checked                                                                                                                                                                 |
| `cancel-confirmation`         | `choice`    | Emitted only when a returned or selected all-unchecked answer cancels                                                                                                                                                             |
| `parameters-acceptance`       | `choice`    | Accept default parameters, configure options, or specify the operation to run                                                                                                                                                     |
| `parameters-to-change`        | `selection` | Re-audit-with-changed-parameters follow-up naming core parameters                                                                                                                                                                 |
| `operation-selection`         | `choice`    | Specify-operation follow-up - `Full audit` (default), `List all operations`, or `Custom operation` - emitted only when `parameters-acceptance` resolves to `Specify operation`                                                    |
| `operation-description`       | `text`      | Free-text operation description - emitted only when `operation-selection` resolves to `Custom operation`                                                                                                                          |
| `report-delivery`             | `choice`    | Delivery and output-file prompt - a `pair` language output names both report files in every file option                                                                                                                           |
| `language-output`             | `choice`    | `pair` (default under a non-English report language) or `single` - resolved from the request wording, never prompted, a returned document may override it                                                                         |
| `project-layout`              | `choice`    | `combined` (default) or `separate` register grouping - emitted only when multiple projects are included                                                                                                                           |
| `report-style`                | `choice`    | `audit` (default), `hunt`, `hunt (legacy)`, `brief`, or `review (legacy)` - `review` and `check` accepted as aliases for `brief`, `hunt-legacy` and `review-legacy` accepted as aliases for `hunt (legacy)` and `review (legacy)` |
| `review-scope`                | `choice`    | `full` (default) or `structure` - resolves the structure-review variant, emitted only under `review` or `review (legacy)` style                                                                                                   |
| `known-horizon`               | `choice`    | `Next milestone` (default), `90-day cap`, or a custom value - the `Known` review-by horizon under `brief` style                                                                                                                   |
| `detail-level`                | `choice`    | Brief, Standard, or Detailed                                                                                                                                                                                                      |
| `evaluation-scale`            | `choice`    | Four options in fixed order: `1-10`, `1-5`, `1-3`, `Stars`                                                                                                                                                                        |
| `star-count`                  | `choice`    | Star count follow-up (`5 stars` default, `3 stars`) - applies only when `evaluation-scale` resolves to `Stars`, ignored otherwise                                                                                                 |
| `evidence-mode`               | `choice`    | `source-only` (default), `executed-readonly`, or `executed-commands` - routine prompt under `Configure options`, resolved from the request otherwise                                                                              |
| `commissioned-commands`       | `text`      | Commissioned analyzer or command list - emitted only when `evidence-mode` resolves to `executed-readonly` or `executed-commands`                                                                                                  |
| `prompt-shape`                | `choice`    | `Generic` (default) or `Configured` audit-request prompt shape - `process/audit-request.md`                                                                                                                                       |
| `prompt-delivery`             | `choice`    | `Inline blockquote` (default) or `File` audit-request prompt delivery - `process/audit-request.md`                                                                                                                                |
| `session-review-approval`     | `choice`    | Approve the session-review findings report before applying changes - `process/session-review.md`, not `audit-workflow.md`                                                                                                         |
| `knowledge-transfer-approval` | `choice`    | Approve the knowledge-transfer adoption plan before applying changes - `process/knowledge-transfer.md`, not `audit-workflow.md`                                                                                                   |
| `change-specification`        | `choice`    | Development-mode specification ask per `process/skill-development.md` - `Develop new feature` offered, standby option last before `Cancel` (`Improve on the fly` under `improvement`, `Do nothing yet` otherwise)                 |

Thin-input clarifications emit as `text` or `choice` parameters as they arise, with `open: true` when free input is appropriate.

## Returned Document

Accept either the emitted document with `answer` filled, or a `response` key holding an array of `{id, answer}` entries or an object keyed by `id`, standalone or inside a natural-language reply. Surrounding prose is context, not an answer.
The document is accepted whenever it appears, on any question surface.
Array entries require only `id` and `answer`, and other keys may be echoed or omitted.
A catalog form from an interoperating tool - the full parameter surface with a `pending` marker and prefilled `answer` per entry - is tolerated, not malformed. Lens itself emits only pending questions with empty `answer` fields, except under Autonomous Surfaces.
A `choice` answer is a menu letter, `selection` an array of letters, `text` literal text.
An empty or missing answer, or "use defaults", applies routine defaults. A required approval stays pending until explicitly answered or resolved by a governing autonomous procedure.
Unknown ids and answers to unsatisfied `when` parameters are ignored. An empty `selection` never advances the surface, and one mixing a no-answer entry with content entries is re-asked.
A document resolving every pending surface is applied without re-asking.

## Autonomous Surfaces

In an autonomous run the document carries each resolved value in `answer`, and the reply reports the resolution like an answered question. `verbose` adds the full menu and rationale.
This applies to a procedure that defines its own autonomous mode, such as the session review.
An automated audit run per `process/audit-workflow/audit-intake.md` neither emits nor asks its surfaces - each resolves to its discovered or `default` answer directly.

## Authority

The document is the run's single intake surface: a parameter shown in it is not asked again in prose, and a parameter not yet pending does not appear.
Answers override defaults but never the governing rule files. Answering in prose instead is always valid.
JSON only formats the question surface: the decision mode, required approvals, and the gates of `process/audit-workflow/` still apply.
An orchestrating agent may emit and consume these documents without human interaction, and every automated decision is still recorded as answered through the exchange.

## What Does Not Apply

- No document without a pending surface.
- The operation catalog (`process/operation-catalog.md`) is not a parameter surface: it answers inline and never emits JSON.
