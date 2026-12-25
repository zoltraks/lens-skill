# History Visualisation

## Purpose

> **Scope:** The named lifecycle operation that produces a `history.json` dataset from a project's development record

> **Key items:** activation contract, workspace layout, ref selection, gathering sources, extraction pipeline, schema, verification

This document governs the `history visualisation` and `lifecycle visualisation` operation.

The operation turns a project's development history into a canonical JSON dataset (`history.json`) that a visualisation user interface consumes, and optionally produces the prototype interface itself.

It is not an audit and produces no report.

## Contents

| Section             | Line | Description                                        |
|---------------------|------|----------------------------------------------------|
| Activation Contract | 37   | When the operation runs and what it never does     |
| Intake              | 45   | Parameters resolved before gathering               |
| Ref Selection       | 93   | Fullest reachable history of the target branch     |
| Era Discovery       | 104  | How commits group into eras - version or date mode |
| Workspace Layout    | 123  | Workspace tree and its README contract             |
| Scout Delegation    | 147  | Read-only scouts for the evidence surface          |
| Gathering           | 154  | Source families and their collection order         |
| Extraction Pipeline | 175  | Staged scripts, dating, enrichment, merge          |
| Data Model          | 291  | Version kinds and their provenance                 |
| Bundled Shim        | 308  | The file:// twin of history.json                   |
| Prototype           | 319  | The commissioned interface contract                |
| Verification        | 327  | Mechanical checks before delivery                  |
| Incremental Reuse   | 348  | Ref-sha comparison and resume state                |
| Continuation        | 355  | Reuse a prior visualisation, re-gather the tail    |
| Boundaries          | 378  | Source-only limits of the operation                |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Activation Contract

The operation runs only when the request names it - phrases such as "create a history visualisation", "visualise the project lifecycle", or "generate the development history dataset".

The operation is never proposed by default.

It is never offered as a suggested follow-up to an audit, a review, or any other completed operation, and it never activates on its own after another task inside the same session.

## Intake

Every request to create the dataset runs a parameter pass before any gathering - each parameter resolves per `process/decision-modes.md`, explicit request statements first.

A request whose text resolves every parameter asks no confirmation question - the resolved set is reported once before gathering, then the run proceeds, and the report is the way to change a decision without blocking.
Only a parameter left unresolved surfaces a question. Present it in the current mode with a recommended option and a cancel-class entry per `process/decision-modes.md`.
Under the automated mode every unset parameter resolves to its default, nothing is asked, and each resolution is recorded like an answered question.
An answer of "defaults" or silence accepts the table as shown.
"change a decision" reopens the one parameter the user names.

| Parameter        | Default                                                                     |
|------------------|-----------------------------------------------------------------------------|
| **Mode**         | `continue` when a prior visualisation exists, else `full`                   |
| **Target**       | The repository named by the request, else the current directory             |
| **Workspace**    | `work/history/` inside the target, or its own `work`/`temporary` convention |
| **Ref**          | The upstream tip when it strictly contains `HEAD`, else `HEAD`              |
| **Grouping**     | `version`; falls back to `month` when no boundary exists                    |
| **Milestones**   | Evidence-assessed `moderate` inference                                      |
| **Depth**        | Full: commits, boundaries, dependencies, docs, metrics, aspects             |
| **Landing**      | The consumer's `src/` when a viewer exists, else the workspace `out/`       |
| **Dataset role** | Replace the consumer's default `history.json`                               |
| **file:// shim** | Landed beside `history.json` as the generic `js/history.js`                 |
| **View layout**  | `square`                                                                    |
| **View theme**   | `dark`                                                                      |
| **View palette** | `blue`                                                                      |

Notes on the parameters:

- **Mode** is detected before it is asked: a previously generated visualisation HTML, a `history.json`, or a `history.js` for the same subject makes `continue` the recommended, first-listed option, ahead of `full` - see Continuation.
  In modes that await user replies, include the prior artifact's version count, last version, and generation date with the choices. Record the chosen mode in `config.json`.
- **Sources** is confirmed, not asked: report once that version history and all documentation trees, including archives, are readable.
- **Dataset role** names the landing choice explicitly: replacing the consumer's active `history.json` + `js/history.js`, or landing only in the workspace `out/` without touching the consumer.
  The consumer's tree carries exactly one dataset - alternate datasets stay in their own workspace outputs, and a swap is a rebuild plus copy, never extra files beside `history.json`.
- **Grouping** selects the era strategy: `version` for manifest, tag, and changelog boundaries, or a date strategy - `month`, `quarter`, `year`, or `gap` (an activity split wherever consecutive commits sit at least 30 quiet days apart) - used directly or as the automatic fallback when boundary discovery finds nothing.
- **View \*** parameters feed the dataset's `view` block - the producer's `VIEW` constant takes the chosen values, and the viewer applies them only when no user preference exists.
  Resolve them like every parameter but with one extra evidence step before the question surface: an explicit request statement wins, then a previously generated visualisation HTML, an existing `history.json` or `history.js` for the same subject, or a project-documentation scheme already records the presentation - only when none of those answers does the surface offer the defaults alongside the other layouts, themes, and palettes rather than defaulting silently.
- **Milestones** resolves the inference mode before gathering.
  The preparation pass inspects the project's tags, release records, review records, milestone-named documents, and completion-record conventions, then presents three proposals with the most promising first: normally `moderate` (recommended), `broad`, and `off`, reordered when evidence favors another mode.
  Present the proposals per `process/decision-modes.md` in modes that await user replies.
  Automated runs accept the first recommended proposal.
  `moderate` emits only direct or corroborated checkpoints, `broad` additionally infers objective checkpoints from explicit completion language, and `off` disables milestone synthesis while preserving explicit milestone records.
- **Configuration** - the intake answers land in `gathering/config.json` inside the workspace: `repo`, `target_dir`, `ref`, `grouping`, `view`, `project` (`name`, `description`), and `milestone_inference`.
  `version_boundaries` supplies explicit closing `{version, sha}` boundaries when project evidence outside package manifests establishes the version each closing commit completes - archived snapshots matched byte-for-byte to historical source trees are one evidence shape.
  `open_version` overrides the label of the open era after the last boundary - it defaults to `current`, per Era Discovery.
  Every script resolves its subject, landing, and mode from this file - a reusable script never hardcodes a repository path or consumer directory, and its header comment names the actual target.
- **Prototype** - whether the request also commissions a visualisation prototype - resolves from the request text and, when a parameter question fires, is confirmed on the same surface.
  The dataset is always the primary deliverable.

## Ref Selection

Gather the fullest reachable history of the target branch.

- When the upstream tracking ref (`@{u}`) exists and strictly contains `HEAD` (`git merge-base --is-ancestor HEAD @{u}`), gather at the upstream tip and record the local checkout's lag.
- Otherwise gather at `HEAD`.
- The chosen ref, its sha, the local head sha, and the behind-count land in `gathering/out/ref.json` and the manifest - the dataset never silently covers less history than the repository already fetched.
- Probe for non-git systems once: `.svn`, `git-svn-id` commit markers.
  Absence is recorded.
  A real SVN checkout uses `svn log` as the commit source.

## Era Discovery

Boundary discovery runs before extraction and decides how commits group into eras - it is a first-class stage of the operation, never incidental.

1. Probe version signals at the chosen ref: version-manifest fields (package files, build descriptors, `version.go`-style constants), git tags, and changelog headings (`## Version x.y.z` or equivalent).
   A project version can move between manifests over time - from a `backend/` package to the root, for example - so the walk covers every manifest that ever carried the version and takes the running maximum, never only the manifest that holds it at the chosen ref.
2. When at least one boundary exists and grouping is `version`, boundaries order eras exactly as today - a bump commit ends the era it completes, and pre-first-boundary history folds into the first era.
   The version-signal walks run with `--full-history` so bumps living on a merged side-line are not pruned by path simplification, and a commit closes an era only when its version is strictly greater than the running version - rebased duplicates and parallel-line bumps otherwise mint duplicate eras.
3. When no boundary exists, or the intake asked for a date strategy, commits group by calendar period (`month`, `quarter`, `year`) or by activity gap (`gap` - a split wherever consecutive commits sit at least 30 quiet days apart, the same convention `gapDays` already reports).
   A period that holds no commits produces no boundary, so sparse spans yield few eras rather than many empty ones.
4. Date eras serialize as `kind: "era"` with the period label in the version field (`2026-04`, `2026-Q2`, `2026`, or the era's start date under `gap`).
   The era containing HEAD marks `developing`, `changelog`-only records keep `kind: "changelog"`, and `planned` keeps meaning "records, no code".
5. The effective strategy lands in `ref.json`, `manifest.json`, and the dataset's `project.grouping`, so a consumer can tell a versioned history from a date-sliced one.
6. The era that holds commits after the last release boundary is the open era.
   When the project's versions are release tags or release records (`version_boundaries`), or its own version source reports a build beyond a release - commits after the tag, a dirty tree, a local build - the open era is labelled `current` with `kind: "developing"`, never the next version number, because no release has established it.
   `open_version` overrides the label, and a project whose manifest declares the version under development keeps that declared version.
   A head that sits exactly on the last release boundary has no open era, and every released version keeps its own label.
   A label without digits marks an open era, sorts after every numbered version, appears at most once, and sits last before any planned records.

## Workspace Layout

Establish this tree inside the workspace before gathering:

```
<workspace>/README.md              # workspace identity contract
<workspace>/plan/                  # the recorded plan + steps log
<workspace>/gathering/config.json  # intake answers the scripts run under
<workspace>/gathering/scripts/     # extraction scripts
<workspace>/gathering/out/         # intermediate JSON per extractor
<workspace>/gathering/notes/       # findings, anomalies, unassigned records
<workspace>/temporary/             # scratch files and downloads
<workspace>/prototype/             # the visualisation, when commissioned
```

The workspace `README.md` marks the directory as a history-gathering workspace:
it states the layout, that contents are derived state reusable for incremental updates, that evidence passes may exclude the tree, and that deletion loses only resume capability.

Write the plan under `plan/` first.
The plan names the sources, the extraction stages, the dataset schema, and the verification steps before any gathering runs.

Keep a steps log (`plan/steps.md`) as the run proceeds: one row per stage - what ran, how, what it produced, and anomalies hit.
The log feeds session review and the next run's reuse decisions.

## Scout Delegation

Spawn read-only scout agents for the evidence surface when the host supports delegation, unless the request says otherwise.
Typical roles: document-field inventory, version-boundary facts, consumer-side contract (what the viewer reads).
Scouts never write.
The parent folds their reports into scripts and notes per `process/parallel-execution.md`.

## Gathering

Collect source families in this order.

1. **Commit history** - the full `git log` with subjects, hashes, dates, and insertion/deletion counts, oldest first, at the chosen ref.
   Merge commits stay in the stream, classified to a dedicated `merge` category - never a code-family bucket, so the commit-type mix stays honest - carrying `branch` (the merged ref) and `ticket` (the tracker id parsed from the subject or branch slug) when found.
   Other commit events carry `ticket` when the subject references one.
   Every commit that touches a dependency manifest (`Cargo.toml`, `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `pom.xml`, `*.csproj`, build descriptors) is diffed against its first parent - declared dependency additions, removals, and version bumps become `dependency` events carrying name, from/to versions, manifest path, and channel (prod/dev/build/indirect).
   Manifests are discovered by walking the tree at the chosen ref and parsed per format - lockfiles are excluded (resolved versions are not declarations), each manifest's own `version` field is a version signal, not a dependency, `FROM image:tag` lines in Dockerfiles and `image:` lines in CI and compose manifests (`.gitlab-ci.yml`, `azure-pipelines.yml`, `docker-compose*.yml`) feed the `build` channel, and `${VAR}/` prefixes normalize to the image name.
   Boundary commits emit them too - dependency changes on the commit that bumps the version still belong to the era that contains it.
2. **Version boundaries** - the commit at which each version began and ended:
   version-manifest bumps (package files, build descriptors), tags, and release-log headings.
   Versions found only in documentation, without a manifest bump, still enter the dataset as boundary-free records.
3. **Development records** - every documentation tree that records decisions, lessons, issues, bugs, changes, plans, refactorings, assessments, proposals, reviews, audits, hunts, reports, prompts, tests, standards, templates, preparations, and discards, plus any comparable record family the tree carries, including archived trees.
   Each record keeps its path and date so it stays traceable.
   A doc holding several dated entries under its own headings (a decision register, a lessons log) splits into one record per entry.
   Record kind resolves from the directory family before the filename, so a template-directory file never inherits its filename's apparent family (`<x>-assessment-template.md` stays a template, not an assessment).
   Report-family, change, plan, decision, refactoring, spec, and concept records also carry a content `summary` - the first prose paragraph under a summary-shaped heading (`Summary`, `Purpose`, `Overview`, `Analysis`), else the first prose paragraph after the title - emitted only when found and capped near 280 characters.
4. **Local scratch probe** - the subject's `work/` or scratch trees are inventoried into `gathering/notes/` only - never turned into events.
   Untracked or uncommitted doc-shaped files inside the documentation trees are inventoried the same way - extraction reads the chosen ref, so a file the ref cannot see produces no record, and the notes entry keeps an expected record from silently going missing.

## Extraction Pipeline

Run the pipeline as staged scripts under `gathering/scripts/` with intermediate output under `gathering/out/`.
Start from the reference pipeline in `assets/history-pipeline/` - copy its scripts into the workspace, set `gathering/config.json`, and adapt only what the configuration cannot express - rather than writing the stages from scratch:

| Stage        | Script shape       | Output                                                                                                            |
|--------------|--------------------|-------------------------------------------------------------------------------------------------------------------|
| Git extract  | `extract_git.py`   | commits, version boundaries, dependency changes, tag milestones, per-boundary stats, per-bucket churn, ref record |
| Docs extract | `extract_docs.py`  | categorized + enriched development records                                                                        |
| Merge        | `build_history.py` | `history.json`, the bundled shim, `manifest.json`                                                                 |

Per-version statistics are captured at the version's own boundary commit - line counts, file counts by category, dependency counts, commit count, and insertions/deletions - never measured at HEAD for a past version.

### Assessment Metrics

Beyond stats, each era carries a `metrics` block that lets the consumer assess the development process itself - problems surfaced and how engineering focus moved between releases:

- `days` - era duration from first to last commit date.
- `testRatio` - `loc.test / loc.src` at the boundary commit.
- `modules` - per top-level directory LOC at the boundary plus the era's insertions/deletions against it, so a multi-implementation project shows where the effort went.
- `hotspots` - the most-touched files of the era (top ~8 by commit count), from per-commit `--numstat`, not only `--shortstat`.
- `authors` - commit counts per author inside the era.
- `commitMix` - the classified commit-type distribution per era - computed at merge time from the same classifier that types events, so the interface can diff focus between consecutive versions.
- `files` - the era's largest source/test files (path, LOC, module), the landmark buildings of a zoomed single-version scope.
- `aspects` - quality telemetry per era: testability (ratio, files, case count), maintainability (avg/max file LOC, god-file count), security (schemes, auth-family deps), api surface (paths/operations parsed from contract manifests), documentation share, and problems (era findings + fix commits) folded at merge.
  Each aspect object may also carry a generated `summary` one-liner, produced by deterministic templates at merge time.

Component modules are the top-level directories, with `src/` splitting one level deeper, so each era's city sections match the project's real structure.
A module that first appears in an era is marked `added` so the scope can show the city growing.
Lockfiles never feed LOC or god-file metrics - generated artifacts are not maintainability evidence - and gitlinks (submodules) are skipped since their blob does not exist locally.

Commit extraction therefore records `%an` and `--numstat` per commit, and the merge folds per-era metrics onto each version record.

### Record Dating And Era Assignment

Each doc record carries two dates:

- `date` - the declared record date: dated path or filename segment, then document-comment date (`<!-- ... Date: YYYY-MM-DD -->`), then the commit date the file entered history.
- `committed` / `era_date` - the commit-era date used to place the record on a version era when it carries no explicit version directory.
  A version directory is `1.2.3` in older trees and `v1.2.3` in current ones, and a `-rc.N` suffix maps to its base version.

A declared date may legitimately predate the repository (preparation documents).
Era assignment always uses the commit-era date.

### Record Enrichment

Doc extraction pulls structured fields out of record content when the family supplies them: audit/hunt/review/report score, verdict or decision, findings count (unique finding-id occurrences, including prefixed forms like `FND-SEC-001`), report revision, the subject version a report assesses, and change-request subtype (Feature/Fix/Refactor/Chore) which overrides the record's event type.
Verdict extraction accepts only a bounded outcome vocabulary - pass, fail, verdict words - never arbitrary heading text.
Fields are emitted only when found - never invented.

### Milestone Detection

A milestone is a significant point or checkpoint, not a version era and not every task, commit, or version boundary.

The detector separates candidates from promoted milestones.

A bare manifest or version-anchor bump is only a candidate and remains an ordinary commit event until independent evidence promotes it.

Direct or corroborated evidence emits a `milestone` event:

- release evidence - a versioned or release tag, or changelog release evidence on a closed release era.
- explicit declaration - a milestone-named document or an explicitly named milestone/alpha/beta/release-candidate tag.
- review evidence - a review record with a positive bounded verdict, emitted as a medium-confidence review checkpoint alongside the original review event.
- objective evidence - only under `milestone_inference: "broad"`, a completion record by family, or explicit completion language on a feature, change, plan, decision, concept, or spec record, emitted as a medium-confidence objective checkpoint alongside the original record.

The milestone object records `kind`, `state`, `confidence`, `basis`, and optional `version` per `references/history-schema.md`.

Explicit milestone records default to `planned` unless their own title or summary states completion, since declaring a milestone is not evidence that the checkpoint was reached.

A tag or changelog checkpoint is `reached` because the evidence marks the checkpoint itself.

The mode is evidence-sensitive rather than project-specific: when uncertain, compare all three intake choices against the observed record conventions and choose the most promising evidence-safe mode instead of forcing one universal rule.

### Log Extraction

The generalized `log_items` field is the era's provenance-tagged change log. Extraction mines every visible release-history document (`CHANGELOG`, `CHANGES`, `HISTORY`, `NEWS`, `RELEASE`, `RELEASES`, `release-notes`, or versioned files under release-note directories) for versioned bullets, then the merge adds independent commit-log entries, completion-record entries, and tag entries. Each item carries its `source` plus `sha` or `ref` traceability. Commit and completion entries are evidence even when a project has no curated changelog. Curated entries never suppress the independent commit log.

New datasets emit `log_items`. `changelog_items` remains a legacy input/output shape for older artifacts.

### Merge

Doc record categories are normalized to the dataset's category registry at merge time, so `refactoring` records land on the `refactor` category and every event type has a known id.

The registry's `order` values place categories in their filter families - tens inside a family, a jump of 20 or more before the next family (releases/code first, then milestones, process, quality, documentation) - and a `log` entry joins the registry whenever the tree produced log items, since the interface draws log satellites from that entry. Legacy `changelog_items` keeps the legacy `changelog` registry requirement for older datasets.
Colors and family seats seed from the canonical registry table in `references/history-schema.md`, and `scripts/repair-history.py` applies the same contract mechanically when an existing dataset drifts from it.

When the run replaces an existing consumer dataset, the merge carries the consumer's current `categories` registry forward unchanged - ids, labels, colors, and orders are consumer-owned state once landed, and a regeneration appends only genuinely new categories, never reverting a consumer's re-skinning.

Commits are classified into event types by a subject-pattern rule bank - release markers, merge messages, audit/report additions, fixes, refactors, docs, tests, features, changes, chores - with an explicit fallback type, never a dropped commit.
Classification is a heuristic over subject text - `type` is approximate while `title` and `sha` stay truthful, so consumers treat the type as a hint, never an assertion.

Records that land on no version era are written to `notes/unassigned.json` - an empty file is the expected result, a non-empty one is an anomaly to review, not to hide.

Records whose declared version predates the first boundary attach to the first era - an archived pre-release plan is evidence of that era.

The merge stamps the intake's view answers into the dataset's `view` block (layout, theme, palette) - the consumer restores those values whenever its state is reset or the user has no stored preference.

The merge emits `gathering/out/manifest.json`: generation timestamp, chosen ref and sha, local head and behind count, commit/version/record totals, unassigned count, and landing paths.

### Category Detail

Each version record carries a `categoryDetail` block so the interface can render per-category sidebars with category-relevant evidence rather than the full version dump.

For every category with era activity the producer computes:

- `events`, `ins`, `del` - the category's own event count and churn.
- The `churn` and `modules` - the era's insertions and deletions restricted to the file buckets the category cares about, overall and per module:
  `docs` and `test` map to their own buckets, code categories (`feature`, `change`, `fix`, `refactor`, `chore`, `release`, `test`) map to `src` and `test`, and record-driven categories (plans, specs, audits, and similar) carry no bucket slice.
  A documentation building shows documentation churn, never unrelated code.
- `loc` - the boundary-measured LOC of the relevant buckets.
- `facts` - category-specific structured detail: dependency actions with names and versions, test cases/files/ratio, report scores, verdicts, findings and subject versions, milestone kinds/states/record counts, record counts with archived totals, spec requirement counts.
  `facts` is the extension point - new keys land additively without a schema change.
- `summary` - one generated sentence per category, produced from the gathered evidence by deterministic templates (counts, churn, module hotspots, names) - summaries describe what was gathered and never invent detail.

Per-bucket churn comes from the git extract's `churn.json` - per-commit per-module per-bucket insertions and deletions kept when the numstat pass runs - so a category slice aggregates without re-walking the tree.

## Data Model

Versions are ordered oldest to newest and each carries a `kind`:

| Kind         | Meaning                                                                                        |
|--------------|------------------------------------------------------------------------------------------------|
| `release`    | A released version with a boundary commit                                                      |
| `changelog`  | A version found only in changelog or docs, no boundary                                         |
| `developing` | The open era after the last release, labelled `current` unless a manifest declares its version |
| `planned`    | A future version that has records but no code                                                  |

The `gapDays` records quiet days between consecutive versions, `superseded` marks a version number later reused, and `eventCounts` precomputes per-category totals for the interface.

Milestone events are point-in-time checkpoints inside those version or era records, never replacements for the version boundary itself.

The canonical field contract lives in `references/history-schema.md`.

## Bundled Shim

The merge stage emits a second artifact beside `history.json`:
a JavaScript shim that assigns the same object to a global variable, so the interface can load the dataset from `file://` where `fetch` is unavailable.

Both artifacts emit from one data object in one build, so they can never diverge.

The shim's filename must be the path the consumer's own script tag loads (e.g. `js/history.js`) - a name the consumer does not reference silently breaks the `file://` fallback.
The shim is always the generic twin:
project-named shims never land in the consumer.

## Prototype

When a prototype is commissioned it is a static multi-file application (`index.html`, stylesheet, ordered scripts, no build step) that loads `history.json` first, falls back to the bundled shim, and offers a file picker as last resort.

The prototype visual language, layout, and interaction model belong to the commissioning request, not to this operation.

A request to compile the produced dataset into an HTML visualisation routes to `process/visualisation-build.md`, which packs the dataset into the bundled viewer shell or writes the split arrangement.

## Verification

Before delivery, confirm mechanically:

- The `history.json` file parses and conforms to `references/history-schema.md`.
- The shim exists, carries the identical dataset, and lands at the consumer's referenced path.
- Every released version appears once, in order, with stats present.
- Every stats-bearing version also carries its `metrics` block.
- Every event carries a traceable source - `sha` for commit-sourced events, `ref` for document paths - never neither.
- No record is fabricated: unknown fields are omitted, never invented.
- The `manifest.json` file records the covered ref and counts.
- The `notes/` carries both required inventories - the subject's scratch-tree listing and the doc-shaped files the chosen ref cannot see.
- The `view` carries the intake's layout, theme, and palette answers.
- The `categoryDetail` keys resolve to registry categories, its `events` counts match the version's per-type event totals, and its `churn` totals never exceed the era `delta`.
- Date-grouped datasets carry `kind: "era"` on period records and `project.grouping` naming the effective strategy.
- The `scripts/validate-history.py` tool runs clean on the produced dataset.
- Reproducibility: a second run at the same ref emits a byte-identical dataset apart from `project.generated` and `manifest.generated`.
- Script header comments name the actual target project - a comment left from an adapted pipeline misdocuments the run.
- Script header checks inspect the opening comment region rather than a fixed line number - pipeline docstrings have different lead-in lengths.
- When the run observes the consumer not rendering fields the dataset emits, record the consumption gaps under `plan/` for the consumer's own maintenance.

## Incremental Reuse

A re-run compares the recorded `manifest.json` ref sha against the repository's current chosen ref: equal means unchanged stages can be skipped and only the merge re-runs.
The `out/` intermediates are the resume state - keep them.
`config.json` pins the run's parameters, so a resume replays the same target, grouping, view, and landing without re-asking.
When the workspace is gone but a prior visualisation survives, the run continues from that artifact per Continuation.

## Continuation

A prior visualisation is evidence the repository may no longer hold - retention, archiving, or a history rewrite can truncate what a full gather sees.
Continuation keeps the prior eras and re-gathers only the last included version and later.

1. Recover the prior dataset - `scripts/continue-history.py plan --prior <file> --repo <target>` reads a packed HTML, a `history.json`, or a `history.js` shim and reports the anchor (the last prior version with a commit range, or the version before it when the last one is the open era `current`, because the next release tag renames the open era's commits), the kept versions, the gather range from the boundary before the anchor to the chosen ref, whether the prior head and first commit still resolve, and the carried settings.
   Pass the named packed artifact as `--prior`, not a workspace-cached dataset file - a `gathering/out/` dataset recovered for an earlier run can silently hold an older artifact's eras, and the plan then records a prior the splice never sees.
2. Present the plan with the mode question - continuation first and recommended, full regeneration second. A plan whose boundary before the anchor no longer resolves says so, and the anchor is re-gathered by its version signal instead of its sha.
3. Gather and extract from the gather range only - the reference pipeline does this when `config.json` sets `from_version` to the anchor - and merge into a dataset whose first version is the anchor.
4. Splice - `scripts/continue-history.py merge --prior <file> --update <dataset> --out <history.json> --provenance <file> [--plan <plan.json>]` keeps every prior version before the anchor verbatim, takes the anchor and later versions from the update, re-bases `commit_span` indices, recomputes the anchor's `gapDays`, and carries the prior `view`, project name, description, repository, and category registry - new categories append, prior ones never change.
   Hand the recorded plan to the splice with `--plan` - the merge warns when `--prior` resolves a different anchor, head, or generation stamp than the plan recorded.
   When a cached prior is used anyway, verify its `anchor` and `prior_head` against the plan output before splicing, and on a mismatch re-extract the dataset from the named artifact with `scripts/extract-visualisation.py` and rerun the plan against it.
5. Verify the spliced dataset like a full run, then pack it with the carried view.
   The provenance record lands in `gathering/out/` beside `manifest.json`.

The `from_version` continuation scope filters at three points, and a custom pipeline implements the same filters - the reference pipeline in `assets/history-pipeline/` is the source of truth:

- Era filter - `extract_git.py` drops every era whose version precedes the anchor, so the update's first version is the anchor itself.
- Record guards - `build_history.py` drops a record whose declared version directory precedes the anchor and a record whose add-commit index falls before the first kept era, while a record whose add-commit the gathered range never saw lands in `notes/unassigned.json`.
- Dependency guard - `build_history.py` folds dependency and milestone events into an era only when their commit sha belongs to a kept era, so pre-anchor events never leak into the update.

Continuation never edits the prior artifact, and a request for a full regeneration still carries the prior settings unless it names new ones.

## Boundaries

The operation is source-only like the audit:
it reads commit history and documentation, and never builds, tests, or executes the target project.

Extraction scripts are report-production tools operating on gathered text, run under the workspace, never against the subject's build.

The dataset may name the target project inside its own workspace output - shipped skill files never carry real project names or paths.
