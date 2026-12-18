# JSON Parameter Exchange

## Purpose

> **Scope:** Emit and consume machine-readable parameter documents in place of, or alongside, the question surfaces in `process/audit-workflow/`

> **Key items:** emission trigger, JSON mode output, emitted document, parameter catalog, returned document, authority

This file defines how Lens exposes its intake questions as JSON and how it consumes JSON answers.

## Contents

| Section             | Line |
|---------------------|------|
| When To Emit        | 26   |
| JSON Mode Output    | 35   |
| Emitted Document    | 55   |
| Parameter Catalog   | 145  |
| Returned Document   | 178  |
| Autonomous Surfaces | 242  |
| Authority           | 250  |
| What Does Not Apply | 260  |

Read only the sections relevant to the task.

## When To Emit

When the request asks for the questions, settings, or parameters "in JSON", "as JSON", or another machine-readable format, emit a parameter document for the pending decisions.

Repository discovery and the blocking-gate conditions still run first:
the document contains only the questions pending in this session.

Emit the document where the request directs - inline in the response by default.

## JSON Mode Output

When the request names `json` mode - "json", "JSON mode", "work in json mode", or an equivalent - or `diagnostic` mode, also `debugging`, emit the parameter document alongside the question menus.

Diagnostic mode is `verbose` plus this document.

JSON mode, diagnostic mode, and an explicit request for the questions in JSON are the only triggers of the document.

The `verbose`, `timing`, `context usage`, and `informational` modes never trigger this emission - they arm only their own reporting surfaces in `process/operation-timing.md` and `process/context-usage.md`.

Emit the JSON document first, then describe the pending decisions and deliver them in the current decision mode.

In interactive mode, the host question menus still run for pending questions.
Ask directly if the host cannot deliver a prompt.
In non-interactive mode, present the pending decisions and choices without opening a host prompt and wait for a reply.

Answers may still arrive as menu selections, natural-language responses, or a returned document.

While the exchange is in use, a malformed returned document, an unresolved parameter conflict, or an intake validation failure re-emits the parameter document with the failure named in a text note, then presents the pending decision in the current mode.

## Emitted Document

The document carries a `description`, context fields (`target`, `task`, `date`, `time`), and an `intake` array.

- `target` - the audited subject or directory name.
- `task` - `audit`, `hunt`, or `review`, per the report style resolved at intake.
- `date` - the current day in `YYYY-MM-DD` format.
- `time` - the local time in `hh:mm:ss` followed by the timezone offset, for example `13:45:21 GMT+2`.

A key without a value is omitted - never emitted as an empty string, `null`, or a placeholder such as an unread clock, so an unclassified `task` or an unavailable `time` drops out.

The one exception is `answer`, the reply placeholder described below.

Each parameter object keeps a fixed key order: `id`, `question`, `answer`, `description`, optional `when`, `type`, `menu`, `open`, `default` - the `default` key is always the last key of the object.

- `id` - a stable kebab-case identifier for the parameter.
- `question` - the literal question wording presented to the answering side.
- `answer` - the reply placeholder, always present and empty right after `question` - an empty string, or an empty array for `selection` - so the whole document can return with it filled.
  The answering side may strip the returned document down to `id` and `answer` pairs.
- `description` - what the parameter controls and the discovery evidence behind its default.
- `type` - `choice` for a single-option answer, `selection` when multiple options may be chosen, or `text` for free input.
- `menu` - required for `choice` and `selection` types and omitted for `text`, letter-keyed (`A`, `B`, `C`, ...), and the recommended option label carries "(recommended)".
  `Cancel - abort the operation` is the last entry of every `choice` and `selection` menu, and `Cancel` is never the `default`.
- `open` - whether the answer is open to free text beyond the listed options.
- `default` - the recommended option letter or suggested text. An unanswered routine parameter can use it, and a `selection` uses an array of pre-checked letters. Required approvals still need an explicit answer in modes that await replies.

Routine prompts' trailing `Use default: <value>` and `Use defaults for all remaining questions` options do not become `menu` entries - the `default` key and the returned document's "use defaults" semantics cover them.

The same menu rules apply to the emitted document and to interactive questions asked without JSON:

- A question lists at most four entries, ending with a cancel-class entry - `Cancel` or a member-owned label such as `Pause`, `Skip`, or `Stop`.
  A cancel-class answer means no answer - the operation pauses for the next user prompt, and a later `repeat` re-asks the last question and continues.
- Five or more candidates page the question - a non-final page ends with a `Next` continuation entry, the final page carries the cancel entry, and a page asks only after `Next` was selected.
  The emitted document still carries the full menu - paging is a prompt-side mechanism only.
- A `Proceed` entry may replace the cancel entry where skipping is meaningful. It accepts routine recommendations and leaves required approvals pending.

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

A returned JSON document answers the pending surfaces by `id`, in either of two forms.

The first form is the emitted document itself with `answer` fields filled.

The second form keeps a `response` key - either an array of entry objects or a condensed object keyed by parameter `id`.

Each array entry requires only `id` and `answer` - an option letter for `choice`, an array of letters for `selection`, or free text for `text`.

Other keys may be echoed or omitted.

Interoperating tools may emit a catalog form of the parameter document - the full parameter surface with a `pending` marker and a prefilled `answer` per entry rather than pending questions only.

A returned document carrying those keys is tolerated, not malformed.

Lens itself keeps emitting pending questions with empty `answer` fields only.

In the condensed form, each key is a parameter `id` and each value is its `answer`.

An empty or missing `answer`, including an `id` absent from the condensed object, applies the default for a routine parameter when that parameter allows an empty answer.

Entries or keys with an unknown `id` are ignored.

Answering "use defaults" applies routine defaults. In interactive and non-interactive modes, an empty or omitted answer, "use defaults", and `Proceed` leave required approvals pending.

A returned document is accepted whenever it appears - on any question surface, on its own or embedded inside a natural-language reply.

Answers are applied from the `response` value.
Natural language surrounding the document is treated as supplementary context, not as part of the answers.

A `selection` answer that mixes a no-answer entry (`None` or the cancel entry) with content entries warns and re-asks rather than resolving the mix, and an empty `selection` answer never advances the surface.

```json
{
    "response": [
        {
            "id": "audit-mode",
            "answer": "A"
        },
        {
            "id": "project-inclusion",
            "answer": ["A", "B"]
        },
        {
            "id": "detail-level",
            "answer": "C"
        }
    ]
}
```

The same answers in the condensed form:

```json
{
    "response": {
        "audit-mode": "A",
        "project-inclusion": ["A", "B"],
        "detail-level": "C"
    }
}
```

## Autonomous Surfaces

A procedure that defines an autonomous mode - such as the session review's autonomous flag in `process/session-review.md` - resolves each of its pending surfaces to the recommended option without waiting.

The document emits with the resolved value in `answer` instead of the empty string, and the resolution is reported in the reply like an answered question.

A verbose flag additionally reports the full `menu` and the rationale behind each resolved default.

## Authority

JSON formats the question surface. The governing decision mode and required approvals still apply.

Every gate still follows `process/audit-workflow/`: blocking gates still wait for an answer, and returned documents answer the same questions the menus would have asked.

An orchestrating agent may emit and consume these documents without human interaction, and every automated decision is still recorded as answered through the exchange.

Under an automated run per `process/audit-workflow/audit-intake.md` the pending surfaces are not emitted or asked at all - each resolves to its discovered or `default` answer directly.

## What Does Not Apply

- No parameter document emits while no question surface is pending.
- The catalog is not a parameter surface - `process/operation-catalog.md` answers inline and never emits JSON.
