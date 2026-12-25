# Visualisation Build

## Purpose

> **Scope:** The named operation that compiles a `history.json` dataset into one self-contained HTML visualisation.

> **Key items:** activation contract, dataset requirement, view resolution, pack procedure, verification, boundaries.

This document governs the `visualisation build` and `history visualisation build` operation.

The operation takes a canonical `history.json` dataset - produced by `process/history-visualisation.md` or supplied directly - and emits the visualisation in the resolved arrangement: a single HTML file that carries the viewer and the dataset together so it opens over `file://` with no server and no sibling files, or a split directory whose viewer shell loads the dataset externally, per Arrangement Resolution.

It is not an audit and produces no report.

## Activation Contract

The operation runs only when the request names it - phrases such as "create the visualisation", "build the history visualisation", "pack the history into one HTML", or "compile the dataset into a single file".

The operation is never proposed by default and never offered as a suggested follow-up to another completed operation.

A bare dataset request stays inside `process/history-visualisation.md` - this operation runs when the deliverable is the compiled HTML file, named directly or implied by phrasing such as "the visualisation app" or "the single-file build".

## Dataset Requirement

The operation requires a `history.json` before it packs - resolve the dataset in this order:

1. A dataset the request names or the conversation already established.
2. A dataset waiting in the workspace `out/` of a completed dataset run.
3. A continued dataset when a prior packed visualisation, `history.json`, or `history.js` exists but is stale - the Continuation section of `process/history-visualisation.md` keeps its eras and re-gathers the tail.
4. A fresh dataset run under `process/history-visualisation.md` when none of the above exists - the dataset build is a prerequisite stage of this operation, never a separate ask.

Every dataset packed here conforms to `references/history-schema.md` and carries the verification marks of the dataset operation - `scripts/validate-history.py` clean is the entry gate, not a repeat step.

## Intake

Each parameter resolves per `process/decision-modes.md`. Apply explicit request statements first and present unresolved decisions in the current mode.

| Parameter       | Default                                                                          |
|-----------------|----------------------------------------------------------------------------------|
| **Dataset**     | Resolved per Dataset Requirement - named, workspace `out/`, or fresh run         |
| **Output**      | `<project>-<version>.html` beside the dataset or in the workspace `out/`         |
| **Shell**       | The bundled `assets/visualisation-shell.html`                                    |
| **View**        | Resolved per View Resolution - layout, theme, and palette together               |
| **Shim**        | Not emitted unless the request or the landing contract asks for a twin           |
| **Arrangement** | `packed` single file, or `split` directory - resolved per Arrangement Resolution |

Notes on the parameters:

- **View** resolves as a set - layout, theme, and palette move together per the resolution ladder below, and the resolved values stamp into the embedded copy of the dataset so the artifact and the dataset never disagree.
- **Shim** names an optional sibling `history.js` emitted beside the output for shells that load a dataset file rather than an embedded payload - the packed single file needs no sibling.
- **Arrangement** chooses the artifact shape. `packed` embeds the dataset into one self-contained HTML file - portable, shareable, opening over `file://` with no siblings, and rebuilt wholesale when the data moves. `split` writes a directory carrying `index.html` (the untouched viewer shell), `history.js`, and `history.json` side by side - the viewer loads the dataset externally, so a rebuild refreshes only the data files in place while the shell stays put, which suits a committed documentation home such as `docs/history/`. The `split` arrangement carries its own `history.js`, so the Shim parameter does not apply to it.

## View Resolution

The viewer reads a `view` block (`layout`, `theme`, `palette`) from the dataset and applies it whenever the user holds no stored preference - the packed artifact's `view` is the default presentation, never a lock.

Resolve each view parameter in this order:

1. **The request** - an explicit layout, theme, or palette statement wins.
2. **Prior artifacts** - a previously generated visualisation HTML, an existing `history.json` or `history.js` for the same subject, or a project documentation scheme the subject declares - the recorded `view` values carry forward so a rebuild keeps the established presentation.
3. **A question** - unresolved parameters surface with the defaults `square` layout, `dark` theme, and `blue` palette, offering the viewer's layout and palette families for a non-default pick. Under the automated mode the defaults resolve silently.

Proposing alternatives is part of the surface - a request for a visualisation without a stated scheme is offered the other layouts, the light theme, and the named accent palettes rather than silently accepting the defaults.

## Arrangement Resolution

The arrangement decides whether the dataset travels inside the artifact or beside it - resolve it in this order:

1. **The request** - an explicit arrangement statement wins.
2. **Prior artifacts** - a previously generated packed visualisation keeps `packed`, and an existing split directory (an `index.html` beside a `history.js` for the same subject) keeps `split`, so a rebuild keeps the established arrangement.
3. **A question on a fresh build** - when no prior visualisation or dataset exists for the subject, the arrangement question surfaces alongside the view question, offering `packed` (the default) and `split` with their trade-offs: packed for a portable single file, split for a durable documentation home whose data files update in place. Under the automated mode `packed` resolves silently.

A continuation rebuild never re-asks a resolved arrangement - the prior artifact answers it, and switching arrangements is an explicit request, never a silent migration.

## Pack Procedure

1. Resolve the dataset per Dataset Requirement and verify it parses and conforms to `references/history-schema.md`.
2. Resolve every intake parameter, reporting the resolved set once before packing.
3. Run `scripts/pack-visualisation.py --history <dataset> --out <output>` from the skill tree, adding `--layout`, `--theme`, or `--palette` for each resolved override and `--shell` when the request names a different shell.
   Under the `split` arrangement run `--split <directory>` instead of `--out` - the packer writes `index.html`, `history.js`, and `history.json` into the target directory, stamping the resolved view into both data files.
4. Add `--shim <path>` when the landing contract asks for the file:// twin - never under `split`, which carries its own.
5. Verify per Verification below and deliver the output path with the resolved view values.

The packer reads the shipped single-file viewer shell, replaces its dataset anchor - the placeholder comment and `history.js` script tag - with the embedded `window.HISTORY_DATA` payload, and writes one artifact.

It never mutates the source dataset or the bundled shell.

A target-side run copies the script into the subject's workspace under a `.tmp.` name per the report-production copy contract, with `--shell` pointing back at the skill's asset when the copy cannot resolve it.

## Verification

Before delivery, confirm mechanically:

- The output is one file: no `<link>` stylesheet references and no `<script src>` tags survive - the anchor is the only external reference the shell carried, and the file picker is a DOM element, not a script.
- External-reference checks parse HTML tags rather than scanning raw text - viewer source comments may mention `<script src>` examples without producing external references.
- The `window.HISTORY_DATA` parses and carries the identical dataset - `scripts/pack-visualisation.py --check` reports the anchor and the resolved view before any write.
- The embedded `view` block equals the resolved intake values.
- The emitted shim, when produced, assigns the identical object - twin of the same build, never a divergent copy.
- The output filename follows `<project>-<version>.html` from the dataset's own identity.
- Under `split`: the written `index.html` is the shell verbatim - the `history.js` anchor tag survives and no embedded payload exists - the emitted `history.js` parses as a `window.HISTORY_DATA` assignment whose object equals the emitted `history.json`, and the resolved `view` block matches in both.

## Dataset Recovery

A packed visualisation yields its dataset back - `scripts/extract-visualisation.py --html <file> [--out <path>]` recovers the embedded `window.HISTORY_DATA` payload as a pretty-printed `history.json`, and `--check` reports the embedded dataset without writing.

Recovery serves dataset hand-offs - replacing a viewer's bundled dataset from a packed artifact, or confirming a packed file carries the intended dataset.

## Dataset Repair

An older or hand-produced dataset can violate the registry contract - flat orders with no family gaps, scattered colors, a missing `changelog` entry - which the interface renders as unfilterable gray buildings and one ungrouped filter row.

The `scripts/repair-history.py <file> [--out <path>] [--check]` rewrites the `categories` array to the canonical contract in `references/history-schema.md`: known ids take their canonical colors and family-compacted orders, unknown ids keep their fields inside the family their declared order falls into, and rendered kinds missing from the registry gain an entry - `changelog` included. `--check` lists the proposed changes and exits non-zero when any are needed.

Repairing a packed visualisation is the recovery pipeline plus a repack:
extract the dataset, run repair, confirm with `validate-history.py`, and pack the repaired dataset into a fresh single file with `pack-visualisation.py`. Only the `categories` array is touched - version records and view defaults pass through unchanged.

## Boundaries

The bundled shell ships without a dataset - it is viewer code only, and a shipped skill file never carries real project names, paths, or identifiers.

The operation is source-only like the dataset operation: it reads the dataset and the shell as data and never builds, tests, or executes the target project.

The shell refresh contract lives in `docs/MAINTENANCE.md` - the bundled asset is replaced wholesale from a newer upstream build, never edited by hand.
