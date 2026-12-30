# Lens Tooling

## Purpose

> **Scope:** Report-production and skill-maintenance scripts

> **Key items:** table formatting, report validation, skill validation, reference integrity, self-update check

`check-all.py` runs the local skill-maintenance validation suite in one compact PASS/FAIL report. File-scoped editorial tools still run per edited file.
`check-all.json` declares the suite steps and timeouts, while `tooling.json` holds member-specific validator and scan policy.

These scripts support deterministic maintenance of Lens and production of audit reports.

They do not build, test, scan, install dependencies for, or execute the audited project.

All scripts require Python 3.10 or later.

## Contents

| Section                   | Line |
|---------------------------|------|
| Tool Classes              | 30   |
| Commands                  | 288  |
| Validation Order          | 329  |
| Limitations               | 342  |
| Document-Formatting Tools | 353  |

Read only the sections relevant to the task.

## Tool Classes

### Report-Production Tools

Copy `link-glossary.py`, `link-references.py`, `format-table.py`, `align-comments.py`, `validate-report.py`, `export-findings.py`, and - for Polish reports - `lint-polish.py`, `map-translation.py`, and `check-translation.py` into the audited repository's `work/` directory under a `.tmp.` name before use.

If `work/` does not exist, use an existing `temp` or `temporary` directory.

Use the repository root only when none of those directories exists.

Run the copied scripts only against the generated report and report-support artifacts.

The edit-format-validate cycle is: edit the report, run `link-glossary.py` to insert glossary body links, run `link-references.py` to link register identifiers (`EVD`, `FND`, `RSK`, `REC`, `TDR`, `PAR`) to their definitions, run `format-table.py`, then `validate-report.py`, repeating until the validator reports zero issues.

`finalize-report.py` runs that cycle's four steps in one command when copied alongside them under a `.tmp.` name, locating its siblings by filename.

When the copies are absent, pass `--skill-root <path>` (or set `LENS_SKILL_ROOT`) pointing at the skill repository so the tools resolve in its `scripts/` directory - running it straight from the skill tree needs no flag at all.

`new-report.py --style audit|audit-legacy|hunt|hunt-legacy|brief|review-legacy [--scope structure] [--projects a,b] [--params work/lens-params.json] [--model work/audit-model.json] [--output file]` emits a structurally valid report skeleton - required sections, table headers, and one field-labeled template block per register - and runs `format-table.py` on `--output` when the formatter resolves next to the script or under `LENS_SKILL_ROOT`.

`--params` reads the saved intake values from `work/lens-params.json`, so a second report style in the same session reuses the locked parameters.
`--scope structure` with `--style review-legacy` emits the structure-review variant contract.
Bare `review` or `check` resolves to `brief`.

For `--style review-legacy`, an `evidence-mode` of `executed-readonly` or `executed-commands` in the params file adds the Artifact Manifest section to the skeleton.

`validate-report.py --dump-contract` prints the mechanically enforced contract - required sections, field lists, token sets, hunt- and review-specific rules - as JSON generated from the live constants, for agents that want the contract without reading the documentation corpus.
`--model <audit-model.json>` adds the report-versus-model cross-check (scorecard cells, overall scores, register blocks, evidence citations, criteria outcomes), and `--state <audit-state.json>` validates the run-state artifact's shape, phase vocabulary, gates, and declared artifacts.
The validator's `claim language` check flags high-precision typed-claim defects - unsupported certainty, source-only pass claims, unlabelled long-period extrapolation, unsafe remediation promises, and undated currency claims - and reports them without rewriting prose.

`render-contract.py` regenerates the marked enumeration block in `process/report-contract.md` from that dump, and `--check` fails when the checked-in block has drifted from the live constants.

`extract-requirements.py <doc.md> ... [--json]` inventories requirement ids from spec documents - first table cell, heading start, or list item - with obligation hints, for the model's `requirements[]` registry.
It never decides obligations - the auditor freezes the list.

`render-tables.py <audit-model.json> --part scorecard|headline|criteria|requirements|findings|risks|roadmap|evidence|coverage|registers|all` renders the report's number-bearing tables mechanically from the canonical model, so scores and rows are never retyped by hand.
The `criteria` part renders score-channel rows first and conformance-channel rows after them, with conformance weights rendered as `-` because those rows never enter dimension scores.
The `coverage` part renders the `coverage.items[]` rollup and no-change, unresolved, and skipped item detail when the trust register is populated.
`findings`, `risks`, `roadmap`, and `evidence` render the register tables.
`registers` emits all four - `all` emits every part, omitting empty optional coverage.
`--project NAME` selects a project inside a multi-project model.
For a `combined` multi-project report the shared tables carry a leading `Project` column per `process/report-format/multi-project.md` - `render-tables.py` emits the per-project fragments (`--project`) and whole-model tables, and the combined assembly composes those rows under the contract's column rules.
`--splice REPORT.md` replaces the first table after the part's section marker inside the report in place, carrying `<title>` cells from the report's own `###` block headings - supported for `scorecard`, `criteria`, `requirements`, `findings`, `risks`, `roadmap`, and `evidence`.

`export-findings.py <report.md> --model <audit-model.json>` writes the `<stem>-findings.json` export beside the model in the audited repository's gitignored `work/` tree, in the schema owned by `references/findings-export-schema.md`.
The export carries criteria identity, severity, confidence, lifecycle status, evidence kind, evidence references, a non-fabricated file locator, and the finding message, never evidence excerpts or content hashes.
`--check` compares an existing export with a fresh derivation and fails on missing, stale, reordered, duplicated, or schema-incompatible records.
`finalize-report.py --gate` writes this export after `check-model.py` passes, so the validation artifact is fresh by construction.

`compare-models.py <model.json> <model.json> [...] [--json] [--anyway]` compares policy-3 audit models: headline records, per-dimension deltas, finding and requirement diffs, and a ranking line that names each side's flag state.
It refuses to rank across unpublished or mismatched-flag records and exits 2 when the inputs differ in catalogue version, scoring policy, scale, or (without `--anyway`) detail level.

`format-table.py` warns when a row begins with `||` or a column is empty in every row.

`--drop-empty-columns` removes columns that are empty in every row, and separator-shaped cells lacking hyphens are normalized on every run.

`lint-prose.py` lints draft report text before assembly for the prose rules the validator enforces:
heading depth, blank lines before and after headings, semicolons outside code spans, sentences split across a line break by a stray period, doubled end marks, `..` identifier ranges, sentences joined inside one paragraph, and the typographic characters the ASCII convention forbids.

The joined-sentence checks detect the flowing paragraph layout from the content itself, with `--no-sentence-breaks` as a manual override.

`align-comments.py` aligns trailing `#` comments inside untagged fenced blocks and shell-tagged blocks to one shared column per block - the established column when most comments already share one, otherwise the longest entry plus two spaces.

`--compact` moves the column to the minimum - `--check` reports misalignment without writing.

A block whose opening fence is preceded by `<!-- align-comments: off -->` - optionally with one blank line between the marker and the fence.
Is skipped entirely, so deliberate examples of misalignment stay untouched.

Run it on any document that contains directory trees, file listings, or commented plain-text blocks, including the skill's own files.

`link-glossary.py` never links glossary terms inside the value of a `- **Field:**` bullet (Pillar, Severity, Type, Security, Status, Change, Absence, Verified, Verification, Observation, Closure, Area, Blocks, Impact, Fix, Effort, Reason, Control, Review, Confidence, Class, Result, Priority, Likelihood, Residual, Owner, Exploitability), because those positions hold fixed-vocabulary tokens the validator compares literally.

`link-glossary.py --lang pl` reads a `## Słownik` index, links eligible terms to `#słownik` and its `###` subsections, applies the Polish field-label list and a Polish function-word set to the compound-name exemption, and matches capitalized neighbors with Unicode letters so `Zgodność API` stays a compound.

`--check` (either language) verifies coverage without writing:
it prints every eligible-but-unlinked term with its line number and exits `1` when any exist.

`link-references.py` links every register identifier cited outside its defining location: `FND`, `RSK`, `REC`, and `TDR` references point at their `### <ID>` heading anchors, while `EVD` and `PAR` references - defined as table rows - point at the anchor of the section holding the register table.

Defining locations (the `### <ID>` heading itself and the row whose first cell carries the identifier) stay unlinked, as do fenced code, inline code, headings, URLs, and existing links.

Existing `[ID](#anchor)` links whose anchor resolves to the wrong target are repaired in place - the pass rewrites the anchor to the computed slug and reports the repair count, so hand-written or stale anchors never survive to validation.

Undefined or project-ambiguous identifiers are left plain and warned about - `validate-report.py` then fails on them and on any unlinked defined identifier, so the pass must run before validation.

Table width measures every character of the source cell, including `[text](target)` and `![alt](src)` markup in full - brackets, text, and target together - so all `|` separators align vertically in the raw file.

When the report language is not English, `validate-report.py` detects the language row in Document Information (for example `| Język | Polski |`) and exits `2` with guidance instead of emitting false English-literal failures.

`map-translation.py` produces the English-mapped working copy for that validator:
it inverts the `English | Polish` contract tables of `translations/polish-language.md` (passed through `--rules`, the same convention as `lint-polish.py`), maps section headings, field labels, fixed-vocabulary values, and link anchors back to English, and - with `--en <canonical-en.md>` - pins headings positionally and verifies structural parity against the English sibling.

Mapping only field labels makes the validator skip the required-sections, glossary, and final-state checks instead of running them.

Anchor remapping changes cell widths, so run `format-table.py` on the working copy before validating it.

`check-translation.py` checks what mapping cannot see:
summary-table titles agree with their `### FND-` / `RSK-` / `REC-` / `TDR-` block headings, prose counts (`22 ustaleń`, `13 ryzyk`) equal the real register counts, no `##` / `###` heading stays verbatim in English, `- **Label:**` token-valued fields start uppercase - free-text labels keep their lowercase phrases - and values never wrap a governed English token in a code span, `TDD` never appears, and prose sentences stay within `--max-words` (warn-level).

On a language-pair file the pair-skeleton convention applies:
headings and field labels matching the English sibling stay English verbatim - `check-translation.py` takes the sibling through `--en` or auto-detects `<stem>-EN.md` beside the report, and `lint-polish.py` exempts headings, field labels, and table label cells on a pair file.

Spell checking stays external.

The full translated-report gate set is `lint-polish.py`, `lint-prose.py`, `link-glossary.py --lang pl --check`, the mapped-copy format+validate pair, and `check-translation.py`.

On Windows consoles, set `PYTHONIOENCODING=utf-8` when running the tools, so non-ASCII report text prints legibly.

`validate-report.py` also checks the report's location:
when the report sits inside a version-numbered or date-named subdirectory, it flags a mismatch against the dominant sibling pattern under the same parent.

It mechanically enforces the Observation/Concern tag rule:
every `| EVD-` ledger row must carry a tag cell, and every `### FND-` block's `Type` field must read `Observation` or `Concern`.

Its snapshot-identity check requires `Subject Revision`, `Report Style`, and `Evidence Mode` rows in Document Information, and its evidence-sections check requires `Operator Verification Handoff` for source-only reports or `Executed Evidence` for executed-readonly reports.

Its summary-verification check rejects a `Verified` or `Confirmed` cell in the findings summary when the finding block has no `Verification` field or lacks a `Runtime` field.

Its fresh-audit check rejects comparative claims against a previous report whenever the report has no `Changes Since Previous Audit` section.

Its roadmap check requires a `Breaking` column in every `Actionable Remediation Roadmap` table whenever finding blocks assess `Breaking`.

Its scorecard-mean check recomputes each `Scorecard Summary` table's overall from the displayed dimension scores and compares it to the stated `Overall score` at one decimal place.

Its references check requires the closing Reference Sources section to stay last and carry a source entry - an external `[title](url)` link, an unlinked title, or `No external sources consulted` - and it rejects repository-path rows in the reference table.

Pass `--repo-root <dir>` to also verify that `path:line` citations in finding `Targets` and `Evidence` fields resolve to real files whose recorded line numbers are within file length.

When the `Report Style` row reads `hunt`, `hunt (legacy)`, `brief`, or `review (legacy)`, it applies that style's section contract from `process/report-format/hunt-style.md`, `process/report-format/hunt-legacy.md`, `process/report-format/brief-style.md`, or `process/report-format/review-legacy.md` instead of the baseline section list.

A `review (legacy)` report also validates the Execution Register rows, check statuses, `Level` fields, and the Retest Register trigger.

`lint-polish.py` lints Polish report output for the calques listed in the `Calque And Style Replacements` table of `translations/polish-language.md`, plus comma splices, `tylko, gdy`, bare `per`, the `w.` abbreviation, semicolons, typographic characters that the ASCII convention forbids, and all-caps renderings of the title-case fixed vocabulary.

Phrases in the `Sanctioned Idioms` and `Canonical Names Kept Verbatim` tables of the rules file are masked before calque matching, so approved idioms (`pod względem`) and proper names (`Request for Comments`) never flag.

Every finding is an error - calque matches also cover inflected forms through a closed set of Polish suffixes, so `brama` flags `bramy` and `bramce` without touching `bramofon`.

Enumeration-aware splice suppression keeps legitimate noun lists quiet.

Run it on every Polish report before delivery - a pre-delivery gate, not a Validation Protocol row.

Like the other report tools it is copied into the audited repository under a `.tmp.` name before use.
A copy without `--rules` resolves the rules file relative to the skill tree, so a `.tmp.` copy must always pass `--rules <path to polish-language.md>` - the tool prints a hint when zero forbidden forms load, because silent zero coverage is the failure mode to avoid.

A `review (legacy)` report carrying a `Review Scope: Structure` row in Document Information selects the structure-variant contract from `process/report-format/structure-review.md`, which checks the eight canonical sections in order instead of the execution-register contract.

A file matching the removed amendment-review shape - a `Review and Amendment Instructions` title, a `Findings and Corrections` subsection, or an `Action Proposals` section.
Is classified `legacy` and fails with a pointer to the current contract.

A `REVIEW` -family filename with a custom suffix is classified `custom` and receives the shared mechanical checks only, since a user-supplied template overrides the canonical section contract - the canonical forms are `<STEM>`, `<STEM>-<LANG>`, `<STEM>-<revision>`, and `<STEM>-<revision>-<LANG>`, so a project that keeps revision-free names such as `BRIEF-EN.md` still gets the full brief contract.

`link-glossary.py` applies to audit reports and to `brief` reports that carry the optional trailing glossary - `review (legacy)` and `hunt` reports carry no Glossary.

The validator prints at most ten problems per check, so fix, re-run the formatter, and re-validate until it reports zero issues rather than stopping after the first batch.

Remove every copied script and every validation working copy after validation.

### Skill-Maintenance Tools

Run `validate-skill.py`, `check-references.py`, `check-contents.py`, and `check-update.py` from the Lens repository.

These tools inspect the skill itself and do not need to be copied into an audited project.

They honor the repository's root `.gitignore`, so the `work/` tree of audit artifacts and session documents is never scanned.

`validate-skill.py` checks `SKILL.md` frontmatter, router references, file budgets, and `evals/evals.json`.

`validate-intake.py` checks a JSON intake parameter document against the `process/json-exchange.md` emission contract - key order, types, menu shape, `when` references, and default rules.

It exempts report artifacts from the large-file Contents check:
files whose names begin with `AUDIT`, `AUDYT`, `REVIEW`, or `PRZEGLĄD`, or end in `-REVIEW` or `-PRZEGLĄD`, because reports follow `process/report-format.md` instead.

`check-references.py` validates the skill's own `SKILL.md` and `README.md` navigation documents.

It is never run on a report artifact or inside an audited repository.

`check-contents.py` verifies that `## Contents` tables in the skill's own documents still anchor to real `##` section headings.
The checker anchors on the first `## Contents` heading in the file - a document that carries a `## Contents` spec section about the report must therefore keep its own Contents index first, and `--fix` populates it.

Pass `--fix` to rewrite each row's recorded line to its section heading.
When rows and headings pair one-to-one they are re-anchored in order.

Run it whenever a document's sections move.

`check-update.py` reports the git upstream status of the skill repository for the explicit the update check in `process/skill-update.md`, and always exits `0` with a `STATUS` verdict line.

Its verdicts after upstream resolution carry `tip_sha` and `tip_date` details identifying the incoming tip commit.

`scan-standards.py` fingerprints a supplied engineering-standards directory - file names, sizes, declared versions, and heading skeletons - producing the manifest that scopes a digest refresh per `docs/MAINTENANCE.md`.

It treats the supplied directory as data: it reads Markdown files as text and never executes, installs, or sources anything it scans.

`scan-structure.py` enumerates an audited repository's files - classification, top-level areas, module hints, and a git snapshot when the tree is a repository - producing the `scan-structure.json` input to the responsibility inventory per `references/organization-model.md`.

It treats the audited tree as data: it reads file metadata and git index state and never executes, installs, or sources anything it scans.

`style-census.py` runs the identifier-shape census from `references/census-commands.md`:
it classifies every declaration it can see by identifier kind and casing shape per language and top-level-directory partition, reports each dominant shape's share with outlier examples, and excludes generated, vendored, and minified files.

Single-word identifiers carry no case signal, so they classify as `camelCase` - in a `snake_case` -dominant corpus the camelCase share overstates adoption, and the census reads as a floor for the real dominant shape, not a verdict.

It reads source files as data and never executes the subject, and two runs on the same tree produce identical output.

`score-seeded-defects.py <findings.json> --manifest <manifest.json>` scores a
`lens-findings/1` findings export against the seeded-defects fixture in
`evals/fixtures/seeded-defects/`. It matches exported findings to the planted
defects one-to-one and reports recall and precision for the hunt evaluation.
Pass `--json` to emit the measurement as machine-readable JSON. It reads the
export and manifest as data and never executes the fixture.

`check-model.py --fix` recomputes the mechanically derived records in place - criteria mastery, mechanical criteria, the requirements baseline, dimension scores with caps, and the `product` / `process` / `single` or `per_project` headline - then runs the check, so the model is authored by declaring outcomes rather than by hand-computing score records.

`check-model.py` verifies a `work/audit-model.json` before report generation - referential integrity across records, criteria-outcome validity, optional `coverage.items[]` trust-register shape and references, independently optional `calibration.self_consistency`, `calibration.multi_review`, and `calibration.reaudit_accuracy` shape and recomputation, and recomputation of each dimension's score, interval bounds, coverage, and eligibility per `process/readiness-scoring.md`.

It reads the model as data and treats a failed check as a reason not to generate from it.

`common-helpers.py` is a shared helper module imported by the skill-maintenance tools.

It is not a tool, it is never copied, and it must never be imported by report-production tools - those stay self-contained single files so the `.tmp.` copy contract keeps working.

They use the Python standard library and do not require PyYAML or a package manager.

The `tests/` directory at the repository root holds focused `unittest` contract tests for the scripts - run them with `python -m unittest discover -s tests` after changing a tool.

### History-Visualisation Tools

`validate-history.py` mechanically checks a produced `history.json` dataset against `references/history-schema.md`: schema and project fields, category registry integrity (unique ids and orders), event traceability (`sha` or `ref`), kind-specific stats/metrics presence, milestone detail shape and vocabulary, `eventCounts` consistency and key registration, `changelog` registration alongside `changelog_items`, `categoryDetail` key registration and internal consistency, date-grouping `era` rules, and the no-`null` contract.

Copy it into the history workspace under a `.tmp.` name per the report-production copy contract, and run it against `gathering/out/history.json` as part of the operation's verification gate.

It reads the dataset as data and exits non-zero listing every violation found.

`pack-visualisation.py` compiles a `history.json` dataset into one self-contained HTML visualisation - it reads the bundled viewer shell (`assets/visualisation-shell.html`), replaces the dataset anchor with a `window.HISTORY_DATA` payload built from the dataset, and writes a single file that opens over `file://` with no server and no siblings.

With `--split <directory>` it instead writes the split arrangement - the shell copied verbatim as `index.html` with its dataset anchor intact, plus `history.js` and `history.json` siblings - so later rebuilds refresh only the data files in place, and the mode combines with neither `--out` nor `--shim`.

The tool runs the sibling `validate-history.py` as its entry gate and refuses a dataset that fails the registry contract, pointing at `repair-history.py` - a missing validator warns and proceeds because `.tmp.` workspace copies run without siblings.

`--layout`, `--theme`, and `--palette` stamp resolved view overrides into the embedded copy only - the source dataset stays untouched.
`--shell` swaps the bundled asset, `--shim <path>` additionally emits the file:// JavaScript twin, and `--check` verifies the shell anchor and dataset without writing.

Copy it into the history workspace under a `.tmp.` name per the report-production copy contract - the copy then needs `--shell` pointed back at the skill's asset, or run it from the skill tree.

`extract-visualisation.py` runs the pack in reverse - it reads a packed single-file visualisation, recovers the embedded `window.HISTORY_DATA` payload, and writes it back as a pretty-printed `history.json` dataset.

`--out <path>` picks the output file (default `history.json`) and `--check` reports the embedded dataset - project, version count, and schema - without writing.

`continue-history.py` continues a dataset from a prior visualisation.
The `plan` subcommand reads a packed HTML, a `history.json`, or a `history.js` shim with the repository and reports the anchor version, the kept versions, the gather range, which prior commits still resolve, and the carried settings.
The `merge` subcommand splices a dataset gathered from the anchor onward onto the kept prior versions, re-bases `commit_span`, and carries the prior view, project identity, and category registry.
Passing `--plan` with the recorded plan output warns when `--prior` resolves a different anchor, head, or generation stamp than the plan recorded - the signal that a workspace-cached dataset drifted from the named artifact.
It reads the repository through `git` only and never writes to it or to the prior artifact.

`repair-history.py` mechanically repairs a dataset's `categories` registry against the canonical contract in `references/history-schema.md` - family bases with tens-compacted member orders, canonical colors, and registration of every kind the interface draws, including `changelog` satellites from `changelog_items`. `--check` lists the proposed changes and exits non-zero when any are needed. Otherwise the repaired dataset is written in place or to `--out`. Only the `categories` array is touched - rerun `validate-history.py` after a repair.

Copy it into the history workspace under a `.tmp.` name per the report-production copy contract, or run it from the skill tree.

## Commands

```
python scripts/validate-skill.py .
python scripts/check-references.py .
python scripts/check-contents.py .
python scripts/check-update.py
python scripts/scan-standards.py path/to/standards-dir [--json]
python scripts/scan-structure.py path/to/repo [--json] [--no-git] [--output path/to/file]
python scripts/style-census.py path/to/repo [--json]
python scripts/check-model.py path/to/work/audit-model.json [--json]
python scripts/export-findings.py path/to/AUDIT.md --model path/to/work/audit-model.json [--check]
python scripts/lint-prose.py path/to/draft.md [--no-sentence-breaks]
python scripts/link-references.py path/to/AUDIT.md
python scripts/format-table.py path/to/AUDIT.md [--check] [--drop-empty-columns]
python scripts/align-comments.py path/to/AUDIT.md [--check]
python scripts/validate-report.py path/to/AUDIT.md [--repo-root path/to/repo] [--model path/to/audit-model.json] [--state path/to/audit-state.json]
python scripts/validate-report.py --dump-contract
python scripts/render-contract.py [--check] [process/report-contract.md]
python scripts/new-report.py --style hunt --projects api,cli --output path/to/HUNT.md
python scripts/new-report.py --style review-legacy --scope structure --output path/to/REVIEW.md
python scripts/lint-polish.py path/to/AUDYT.md --rules translations/polish-language.md
python scripts/link-glossary.py path/to/AUDYT.md --lang pl [--check]
python scripts/map-translation.py path/to/AUDYT.md --rules translations/polish-language.md [--en path/to/AUDIT-EN.md]
python scripts/check-translation.py path/to/AUDYT.md [--max-words 40] [--rules translations/polish-language.md]
python scripts/finalize-report.py [--polish] [--skill-root path/to/lens-skill] path/to/AUDIT.md
python scripts/pack-visualisation.py --history path/to/history.json [--out path/to/out.html] [--layout id] [--theme id] [--palette id] [--shim path/to/history.js] [--check]
python scripts/pack-visualisation.py --history path/to/history.json --split path/to/docs/history [--layout id] [--theme id] [--palette id] [--check]
python scripts/extract-visualisation.py --html path/to/city.html [--out path/to/history.json] [--check]
python scripts/repair-history.py path/to/history.json [--out path/to/fixed.json] [--check]
python scripts/continue-history.py plan --prior path/to/old.html --repo path/to/repo [--ref HEAD] [--out plan.json]
python scripts/continue-history.py merge --prior path/to/old.html --update tail.json --out history.json [--plan plan.json] [--provenance prov.json]
python -m unittest discover -s tests
```

Exit code `0` means all checks passed.

Exit code `1` means one or more checks failed.

Exit code `2` from `validate-report.py` means the report declares a non-English language and needs the translated-report gates instead of the English contract.

## Validation Order

`python3 scripts/check-all.py` is the canonical skill-maintenance validation command.

Run individual checks in this order:

1. Validate skill metadata and file references.
2. Check Contents tables with `check-contents.py` when document sections moved.
3. Format edited tables with `format-table.py`.
4. Validate generated reports with `validate-report.py`.
5. Run `git diff --check`.
6. Remove temporary copies from the audited repository.

## Limitations

The format and report validators are mechanical checks, not behavioral verification.

A passing validator does not prove that a report's technical findings are correct.
A passing skill validator does not prove that an agent will follow the skill instructions.

Use the evaluation prompts in `evals/evals.json` for behavioral regression checks.

Never treat a configured scanner, formatter, test command, or build command as executed evidence unless the audit scope explicitly records a committed or supplied result as `Reported`.

## Document-Formatting Tools

The document-formatting battery lives in this directory and loads only for document-formatting tasks: `detect-encoding.py`, `census-document.py`, `normalize-chars.py`, `split-sentences.py`, `reflow-prose.py`, `wrap-prose.py`, `format-table.py`, `align-comments.py`, `validate-document.py`, `check-document.py`, `diff-content.py`, `renumber-sections.py`.

Layout handling: `reflow-prose.py` refuses `--wrap` or `--justify` on a document that reads as unwrapped - over-width lines that open their own prose units rather than continuing wrapped text.
Pass `--convert` for an intentional layout conversion.
`--loose` reflows only multi-line blocks that contain an over-width line and leaves unwrapped sentences alone.
`reflow-prose.py` and `format-table.py` accept a directory as well as a file and skip `work/`, `.git/`, and every `--exclude NAME` component - produced documents under `assets/`, `examples/`, and `templates/` keep their own conventions and stay excluded from format sweeps.
