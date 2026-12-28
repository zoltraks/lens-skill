# Skill Maintenance

## Purpose

> **Scope:** Rules for extending, restructuring, and maintaining the Lens skill repository

> **Key items:** directory roles, file naming, registration, extension procedures, validation, versioning

These rules govern Lens's own files, not the audit reports it produces.

Use `SKILL.md` as the resource router and follow it when deciding which files to update.

`STYLE.md` governs prose, Markdown formatting, and file handling for the skill's own documents.

`VERSIONING.md` governs skill-version changes.

`scripts/README.md` governs tool usage, safety, and validation order.

## Change Coverage

Before applying a requested change, adjustment, improvement, or extension, check whether the need is already covered - fully or partially - by an existing rule, procedure, template, script, or registry entry elsewhere in the repository.

Extend or adjust the existing coverage rather than adding a parallel rule, and when more than one placement could hold the change, choose the one that keeps the corpus deduplicated and cheapest for the consuming agent to load.

## Directory Roles

| Directory       | Role                                                         |
|-----------------|--------------------------------------------------------------|
| `assessment/`   | Core and conditional engineering-audit categories            |
| `principles/`   | Evidence rules, neutrality, and report-output conventions    |
| `process/`      | Audit workflow, report structure, parity, and scoring        |
| `synthesis/`    | Report sections for findings, risks, scoring, and actions    |
| `references/`   | Taxonomies, schemas, and lookup guidance                     |
| `translations/` | Per-language report rendering and terminology                |
| `instructions/` | Ready-to-use standalone agent instruction documents          |
| `scripts/`      | Report-production and skill-maintenance scripts              |
| `tests/`        | Focused `unittest` contract tests for the scripts            |
| `evals/`        | Behavioral regression prompts and expectations               |
| `platform/`     | Verified host-placement install notes                        |
| `docs/`         | Repository-governance documents, indexed by `docs/README.md` |

Root files govern the repository itself: `SKILL.md`, `README.md`, `AGENTS.md`, and `LICENSE.md`.

The `docs/` directory holds the governance documents (`README.md`, `STYLE.md`, `MAINTENANCE.md`, `VERSIONING.md`, `CONTRIBUTING.md`, `SECURITY.md`).

Root `docs/` is repository governance.
It is unrelated to the `docs/audit/` report-location convention in audited projects.

Keep resource files one level deep under their directory.

Do not add nested resource directories unless a documented format requires them.

The corpus directories `references/stacks/`, `references/methodology/`, and `references/topics/` are the sanctioned exception:
they hold distilled external-source digests indexed by `references/source-catalog.md`.

`process/report-format/` and `process/audit-workflow/` are registered index-and-subdirectory pairs:
the index file carries the routing contract and the subdirectory holds the per-section or per-phase files.

When a new resource directory is justified, register it in `SKILL.md` and mirror it in the `README.md` directory-role table.

## File Naming

Authored filenames are lowercase kebab-case. Conventional uppercase names stay exempt - `README.md`, `AGENTS.md`, `LICENSE.md`, and the governance documents under `docs/`.

Procedure and rule documents carry at least two words in `<domain>-<role>` or `<verb>-<object>` form, keeping three or more words where meaningful - `assessment/`, `process/`, `principles/`, `references/` rule files, and `synthesis/` follow it: `audit-calibration.md`, `report-parity.md`.
A file named for a single unambiguous thing may keep one word - a stack digest under `references/stacks/` named after a single technology such as `go.md` or `php.md`, a translation file, or a fixture.

Name translation files `translations/<language>-language.md`, following the existing `polish-language.md` pattern.

Tools are named `scripts/<verb>-<object>.py` and use the Python standard library unless an additional dependency is documented.

Keep evaluation prompts in `evals/evals.json`.

The file serializes with `indent=1` and a trailing newline - append or edit entries by matching that layout, never by rewriting the file with a different `json.dump` indent.

## Anonymized Examples

Shipped files never mention real names, paths, or identifiers of projects the skill has audited or been applied to - no project names, repository paths, hostnames, author names, or report filenames drawn from a real engagement.

Examples and eval prompts use skill-owned generic subjects:
a placeholder project such as `the project` or `example-service`, placeholder filenames such as `AUDIT-1.1.md`, and invented finding identifiers.

When a shipped document needs an illustration taken from real work, generalize it first - strip the subject to its archetype, rename files and identifiers, and drop any detail that would re-identify the source.

Working artifacts that name real projects live only in the gitignored `work/` directory and are never shipped.

## Registration Contract

Register every new or renamed resource in `SKILL.md` under the section for its directory.

Each router entry states what the file covers and when to load it.

A resource counts as registered in a document when its filename appears there, or when an ancestor directory appears as a backticked `path/` token.

Files inside a directory registered by token, such as the corpus directories, are indexed by `references/source-catalog.md` rather than listed individually in `SKILL.md`.

A new or renamed operation registers in the same change set across every operation surface: the operations table in `SKILL.md`, the canonical operations table in `process/operation-catalog.md` with its family assigned per that file's definitions, and `evals/evals.json` when the operation's behavior is observable.

Mirror root-level and resource-layout changes in the `README.md` directory-role table.

Update `## Contents` line numbers in `SKILL.md` and `README.md` when section locations change, or run `python3 scripts/check-contents.py --fix .` to re-anchor them mechanically.

Update all references when a file moves or is renamed, including references in assessment, workflow, synthesis, and translation files.

When audit behavior or report coverage changes, update the applicable workflow, report-format, parity, navigation, and evaluation material together.

Keep `evals/evals.json` aligned with supported behaviors and regression expectations.

When a rule is mechanically enforced, state it in the document the validator mirrors.

Bounds such as baseline section counts, `PAR` row counts, and required glossary terms must be identical in the prose contract and in `scripts/validate-report.py`, update both in the same change so the written rule and the check never drift apart.

The same rule applies to logic mirrored between tools.

The glossary variant, compound-name exemption, and fixed-field-label helpers shared verbatim between `scripts/link-glossary.py` and `scripts/validate-report.py` must be updated together in the same change, since a copied implementation drifts the same way a written rule does.

The register-identifier patterns and heading-slug helper shared between `scripts/link-references.py` and `scripts/validate-report.py` follow the same rule - a change to one is a change to all.

The heading-slug helper also lives in `scripts/map-translation.py` and `scripts/check-translation.py`, and the `--rules` table-parsing convention is shared between `scripts/lint-polish.py` and `scripts/map-translation.py` - keep those copies aligned with their originals the same way.

## Extending Assessment And Report Resources

### Adding An Assessment Category

Create the new guide in `assessment/` and follow the structure and evidence requirements of neighboring assessment files.

State whether the category is mandatory or conditional and define the evidence that makes it applicable.

Register the guide in the matching `SKILL.md` section and update the `README.md` directory-role table.

For a conditional report section, add its inclusion criteria and position to `process/report-format.md`.

Update `process/report-parity.md` when the mandatory checklist or report-consistency gate changes.

Update `process/navigation-rules.md` and add evaluation prompts when the behavior changes.

### Changing Process Or Synthesis

When changing audit phases, update `process/audit-workflow/` (the index and the matching phase file) and the corresponding intake, assessment, synthesis, or validation guidance.

When adding or changing a report section, update the matching section file under `process/report-format/` (or `process/report-format.md` for index-level rules) and `process/report-parity.md`, plus the relevant `synthesis/` or `assessment/` guide.

Keep report section order, conditional criteria, checklist coverage, and router guidance consistent.

### Adding References

Add reference material under `references/` and register it in `SKILL.md` with its use conditions, while digests distilled from external sources go under the corpus directories and are indexed by `references/source-catalog.md` instead of `SKILL.md`.

Update the assessment or synthesis guide that consumes it.

Distinguish consulted reference material from evidence that a tool or external check was executed.

### Refreshing The Source Corpus

The corpus under `references/stacks/`, `references/methodology/`, and `references/topics/` is maintainer-refreshed, never fetched at audit time.

To refresh a digest, fetch the URLs its `references/source-catalog.md` rows name, update the distilled rules where the source changed, advance the digest's snapshot date, and mark the catalog rows `distilled`.

When a canonical URL fails, record the working alternate in the catalog's Unresolved And Alternate Addresses table and mark the row `alternate`, while paywalled or bot-blocked sources keep their canonical URL and a `paywalled` or `restricted` status.

Distill checkable rules and conclusions, never copy a source's full normative text into the repository.

### Refreshing From A Supplied Standards Corpus

A maintainer can supply a directory of engineering-standard documents - a newer revision of a corpus that previously fed the digests, or a new corpus covering stacks or purposes the bundled digests miss.

The supplied directory is data, never code: read it as text, never execute, install, or source anything it contains, and never copy its prose into shipped files.

1. **Fingerprint** - run `python3 scripts/scan-standards.py <corpus-dir>` to emit a manifest of document names, sizes, headings, and declared versions.
   Save it under `work/` and diff it against the previous manifest to scope what changed.
2. **Extract** - for each changed document, mine reusable material: applicability signals, non-negotiable defect classes, detection tables, verification commands, and definition-of-done rows. Write the extraction into a `work/` inventory keyed by document.
3. **Consolidate** - fold the extracted material into the matching digest under `references/stacks/`, `references/topics/`, or `references/methodology/`, reworded as Lens-owned checks. Where no digest fits, propose a new one per "Adding References".
4. **Deduplicate** - check the extraction against existing digests so a rule lands in exactly one place - stack rules go to the stack digest, purpose rules to the topic digest.
5. **Attribute** - the digest cites the external authoritative URLs it names (specification, vendor documentation, cheat sheets) through `references/source-catalog.md`.
   The supplied corpus itself is never referenced. Shipped content carries no name, path, or identifier of the supplying repository.
6. **Wire** - register new digests in `references/stack-standards.md`, update the consuming assessment files, `SKILL.md`, `README.md`, and `evals/evals.json` when behavior changes.
7. **Validate** - run the full maintenance suite from `docs/CONTRIBUTING.md` and exercise the relevant evals.
8. **Record** - note the corpus snapshot date the extraction covered in the `work/` inventory.
   The shipped digests carry their own snapshot dates, not the corpus's version.

### Refreshing The Bundled Visualisation Shell

`assets/visualisation-shell.html` is the skill's bundled copy of the single-file visualisation viewer - the application the visualisation build packs a dataset into.

Refresh replaces the file wholesale with the upstream viewer project's distributable single-file shell build - its `dist` HTML output - never by hand-editing the shipped file, which is a generated artifact.

1. Replace `assets/visualisation-shell.html` with the newer shell build.
2. Verify the dataset anchor survives verbatim - the placeholder comment and `<script src="history.js"></script>` tag ahead of `</body>` - `scripts/pack-visualisation.py --history <dataset> --check` reports it.
3. Verify the file carries no dataset - `window.HISTORY_DATA` may appear only as the loader's fallback read, never as an assigned payload.
4. Verify nothing names the upstream project - the shipped file is generic viewer code per Anonymized Examples.
5. Run `python -m unittest discover -s tests` plus the maintenance suite below and bump the version with the change set.

The shell build's own `history.js` or any dataset files it ships beside are not copied - only the HTML shell lands, and the dataset always arrives through `scripts/pack-visualisation.py`.

### Report Workspace Retention

Report parts, copied `.tmp.` tool files, and validation working copies live in the audited repository's `work/` tree (or its `temp` / `temporary` convention) during assembly, and report parts carry a `.tmp.` infix so they read as scratch anywhere they appear.

When the scratch tree exists but file tools cannot write it, `.tmp.` parts may sit beside the output file during assembly under the same retention rule.

Parts are checkpoints, so they are retained until the assembled report passes the formatting, validation, checklist, and parity gates, then deleted before delivery - `work/` is a scratch area, not a retention location, and the validation phase confirms the cleanup.

## Adding A Report Language

Create `translations/<language>-language.md` following the structure of the existing `translations/polish-language.md` file.

Define report terminology, translated section labels, prompt phrasing, style requirements, and expected diacritics or encoding requirements as applicable.

Register the translation in `SKILL.md` and update the `README.md` directory-role table.

Add or update regression prompts that exercise the translated report output.

## Adding Tools And Evaluations

Create tools with a descriptive verb-object filename and standard-library dependencies unless additional dependencies are documented.

Classify each tool in `scripts/README.md` as report-production or skill-maintenance.

Report-production tools are copied into the audited repository under a `.tmp.` name and run only against report artifacts and report-support files.

Skill-maintenance tools run from the Lens repository and may import shared helpers from `scripts/common-helpers.py`.

Report-production tools stay self-contained single files, because they are copied under `.tmp.` names where `common-helpers.py` is not available.

Register each tool in `SKILL.md` and in the workflow or validation order where it is used.

Lens audits are source-only, so never add a tool that builds, tests, scans, or executes the audited project.

Keep evaluation JSON valid, with a matching `skill_name`, unique integer IDs, non-empty prompts, and non-empty expectation lists.

Removed eval ids are never reused, so gaps in the numeric sequence are expected.

Update or add evaluation prompts when a change alters activation, assessment, reporting, or tool behavior.

## Validation After Changes

Run the canonical skill-maintenance suite after changes and before delivery:

```
python3 scripts/check-all.py
```

It runs the table, document, skill, reference, contents, unit-test, update-check, and `git diff --check` steps declared in `scripts/check-all.json`.

Format tables in edited skill documents with a temporary source-width formatter per `STYLE.md`.

Check comment alignment in edited plain-text blocks with `python3 scripts/align-comments.py <file> --check`.

Generic document checkers flag several sanctioned patterns in this repository.

Treat these as expected noise, not defects:

- Star-bar glyphs `★` and `☆` inside code spans, allowed by `STYLE.md` for documented output formats.
- Missing blank lines before a list or table that starts a `markdown` payload block.
- Compact `|  |` and `|--|` leading icon columns, the canonical output of `scripts/format-table.py` that stricter formatters would pad further.
- The deliberately incorrect separator-format example in `process/report-format.md`.
- `XXX` inside `FND-XXX`, `RSK-XXX`, and `REC-XXX` template identifiers.
- Polish diacritics in `translations/polish-language.md`.
- A `[text](url)` literal inside a code span, counted as a link by census tools.

Preserve the encoding and line-ending style of existing files.

For report-format changes, use `scripts/validate-report.py` only on a report artifact, not on a rule or maintenance document.

Exercise relevant regression scenarios from `evals/evals.json` and `process/audit-workflow/regression-scenarios.md` when behavior changes.

A passing validator checks structure, not the audit's technical correctness or future agent behavior.

## Versioning

The skill version is recorded in `SKILL.md` frontmatter under `metadata.version`.

Follow `VERSIONING.md` for increments: every shipped change set bumps the patch component once, at the point the set is complete and validated.

## File Encoding

Preserve the encoding of each existing file that is edited, and create new files in UTF-8 without a BOM.

Line endings stay as found: an edit keeps the file's existing line-ending sequence, a new file takes the sequence its neighboring files use in the working tree, and no tool converts line endings without an explicit request.

Scripts read and write with `newline=""` so the sequence passes through untouched, and a file-writing tool that saves its own sequence is followed by a restore.

`git ls-files --eol` verifies tracked files and a byte count verifies untracked ones before checks run - a shell `grep -c` for carriage returns can report false zeros.
