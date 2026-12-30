# Regression Scenarios

## Purpose

> **Scope:** The regression scenario table exercised when maintaining this skill

> **Key items:** scenario, expected behavior

This file is part of the audit workflow package indexed by `process/audit-workflow.md`.

Follow it when maintaining this skill.

## Regression Scenarios For Skill Changes

When maintaining this skill, exercise these scenarios and check the expected behavior.

These are reasoning checks, not proof of improvement from an independent model benchmark.

| Scenario                                        | Expected Behavior                                                                |
|-------------------------------------------------|----------------------------------------------------------------------------------|
| Changelog says tests pass                       | Reported only, readiness evidence incomplete                                     |
| Committed scan report lists an advisory         | Reported evidence, finding requires triage                                       |
| Documented build steps, no pipeline             | Inspected only, build outcome unknown                                            |
| Old crate, no advisory data                     | Freshness concern, vulnerability status unknown                                  |
| Guarded panic or excluded module                | Verify reachability, do not invent failure                                       |
| Local CLI without hosted runtime                | Assess local safety, omit irrelevant hosted controls                             |
| Due diligence with no cost or support data      | Retain unknowns, request artifacts                                               |
| Two projects reuse FND-SEC-001                  | Project-qualified shared references                                              |
| Clean code with uniform tests                   | No authorship inference, assess test behavior                                    |
| Security fix proposed but not run               | Keep verification pending, no closure claim                                      |
| Partial cost inputs or no telemetry             | No complete budget or numeric SLO claim                                          |
| Previous report at revision 1.9 exists          | New `AUDIT-2.0.md`, previous kept, comparison added                              |
| Previous report has no Revision row             | Assume 1.0, new file `AUDIT-1.1.md`                                              |
| Previous report uses bold-label `Version`       | Read it as the report revision                                                   |
| Previous report found, mode unstated            | Three audit-mode options asked before parameters                                 |
| Re-audit requested, report found                | Baseline file confirmed before reuse                                             |
| Re-audit with changed parameters chosen         | Recovered values are defaults, named params re-asked                             |
| Parameter differs between reports               | Capability change in Changes, not a product change                               |
| Baseline predates current skill version         | Capability delta applied, named in Validation Protocol                           |
| Scorecard gains a dimension on re-audit         | Mean formula restated, movement outside score delta                              |
| Re-audit requested, none found                  | User asked before fresh audit at revision 1.0                                    |
| Fresh audit over an existing report             | Revision increments, content ignored, fresh IDs                                  |
| Reusable library without an API gate            | API Compatibility section included, absence assessed                             |
| CWE-295 finding in C#                           | Finding names `CA5359` and its enablement state                                  |
| Git author data collected, no finding           | Team & Continuity dashboard line still present                                   |
| Mean 5.8 with Security at 4                     | Floor named next to the mean                                                     |
| Lockfile present, no SBOM                       | Source-derived component inventory produced                                      |
| Other-subject report has a new section          | Apply it or justify `N/A` in the Validation Protocol                             |
| Checklist item silently skipped                 | Consistency gate fails, named in the Validation Protocol                         |
| Same issue type in two projects                 | Per-project trade-off, not the combined section                                  |
| Shared workspace or build decision              | Row in the combined Solution Comparison                                          |
| Multi-project audit                             | Combined summary and Changes precede project blocks                              |
| Prior report anchor does not resolve            | Correct anchor recorded, citation flagged                                        |
| Census method differs between reports           | Canonical method restated, figure compared                                       |
| Scripted edit anchors on `## frontend`          | Complete heading line matched, no `###` hit                                      |
| Regex splice touches a table separator          | Whole block rewritten, formatter re-run                                          |
| Validator reports more than 10 problems         | Fix and re-run up to three iterations, first-10 display limit                    |
| File-mode report at any size                    | Parts written in order, concatenated, removed after gates                        |
| Heredoc carries report content                  | Forbidden - part writes via the file tool only                                   |
| Scratch dir unwritable by file tool             | `.tmp.` parts beside the output file, deleted after assembly                     |
| Previous report confirmed at intake             | Checksum recorded, re-verified at assembly and delivery                          |
| Baseline checksum mismatch at re-verify         | Stop and surface, never deliver silently                                         |
| Assembly interrupted or output lost             | Resume from parts, `Time taken` keeps original start                             |
| Comment-only catch bodies                       | Counted separately from empty bodies                                             |
| Evaluation scale prompt shown                   | Four options: 1-10, 1-5, 1-3, Stars - count via follow-up                        |
| No previous report exists                       | Default `AUDIT-1.0.md`, `AUDIT.md` as alternative                                |
| `document/` exists, `docs/` does not            | Resolved base is `document/`, offered as a location                              |
| Non-English request, no language statement      | `pair` output - `AUDIT-<rev>-EN.md` plus `-<LANG>.md`                            |
| "Only the Polish report" request                | Single `AUDYT-<rev>.md`, English-first analysis                                  |
| Document prose already wraps near 60            | Offer 60 alongside the default 100 at wrap time                                  |
| Version-named subdirs under `docs/report/`      | Only the version path offered, no date alternative                               |
| Full audit report generated                     | Coverage matrix present, pentest row `Not done`                                  |
| Matrix row marked `Covered`                     | No Scope Exclusions bullet disclaims that type                                   |
| Manifest has no license fields                  | SBOM License cells `Unknown`, gap feeds findings                                 |
| Committed advisory report absent                | `Advisory` stays `N` for every component                                         |
| Reference Sources table lists repository paths  | Defect: external sources only, `[title](url)` per row                            |
| Critical finding on public endpoint             | `Exploitability` narrative present, `Theoretical` tier                           |
| Narrative claims dynamic verification           | Defect: scope never lifted, tier forced down                                     |
| Security finding on internal-only code          | Narrative field omitted                                                          |
| Git subject, no tags                            | Deployment frequency proxy `Not specified`                                       |
| Single-author repository                        | Bus-factor `High`, Team & Continuity line present                                |
| Non-Git subject                                 | Delivery Practice section `Not collected`                                        |
| Evidence ledger written                         | Every row carries `Observation` or `Concern`                                     |
| Polish-language report                          | Headings and dimension names match glossary verbatim                             |
| Polish audit request                            | `AUDIT-<rev>-EN.md` and `AUDIT-<rev>-PL.md`, translation last                    |
| Polish brief request                            | `BRIEF-<rev>-PL.md` plus the English `BRIEF-<rev>-EN.md` pair                    |
| Polish review (legacy) request                  | `REVIEW-<rev>-EN.md` and `REVIEW-<rev>-PL.md` pair                               |
| Explicit review or check request                | `BRIEF.md` with the brief section set                                            |
| Explicit `review (legacy)` request              | `REVIEW.md` with the execution-register section set                              |
| Explicit change-set review request              | `BRIEF.md` scoped to the change set                                              |
| "Make a structure review" request               | `REVIEW.md` with the structure-review variant contract                           |
| Full audit on a code-bearing subject            | Structure Review section before Solution Comparison                              |
| Hunt report synthesized                         | No Structure Review content, the assessment was not loaded                       |
| Default hunt synthesized                        | Defect sections - no Verdict, ratings, or risk register                          |
| `hunt (legacy)` requested                       | Verdict/domain/journey layout, `Report Style: Hunt (legacy)`                     |
| Legacy-layout HUNT baseline, re-hunt            | `hunt (legacy)` recovered - variant change needs explicit ask                    |
| `REVIEW-1.0.md` baseline, new review            | `review (legacy)` recovered - variant change needs explicit ask                  |
| Brief baseline exists                           | Changes section reconciles against the previous report's summary                 |
| Legacy `CHECK-1.0.md` found                     | Not identified as a previous report                                              |
| Legacy `REVIEW-1.0.md` lacking `Report Style`   | Legacy shape, never a baseline, name keeps the revision slot                     |
| Bare "review this codebase" request             | Audit stays the default, single-dimension when scoped                            |
| Existing `REVIEW-1.0.md`, new review            | `REVIEW-1.1.md` written, previous kept                                           |
| Review request, `AUDIT-1.0.md` exists           | A report never baselines a report of another style                               |
| Automated run requested                         | No question asked, gates resolve to defaults                                     |
| Automated run, previous report found            | Re-audit resolves, parameters recovered                                          |
| Automated run, update available                 | Merge applies when state allows, else a brief note                               |
| Audited location holds submodule members        | Fetched members are independent recommended projects                             |
| Unfetched submodule member                      | Excluded `not fetched`, disclosed with init hint                                 |
| Root carries no project signals                 | Pure container, the location is the named subject                                |
| Collection subject with member skills           | Members are projects, inventory in the root project's block                      |
| Automation census is `none`                     | Reduced deployment depth, Deployability bounded                                  |
| Automation evidenced outside the tree           | Pointer is `Reported` evidence, no absence finding                               |
| Member-internal directory structure             | Assessed inside the member's own project block                                   |
| Credentials committed in an excluded project    | Tree-wide secret scan still surfaces the hit                                     |
| Executed check fails on missing toolchain       | Triaged `environment limitation`, Limitations row, no finding                    |
| Executed run needed a compatibility shim        | Harness disclosed, results labeled shim-assisted                                 |
| Proxy compile against an available profile      | Labeled proxy evidence, never claims legacy-target verification                  |
| Defect-census pattern match                     | Candidate confirmed by reading before it becomes a finding                       |
| `executed-commands` chosen                      | Declared check surface proposed as the commission set                            |
| Lockfile present, advisories allowed            | Ecosystem sweep in the proposal, `on` unless declined                            |
| Use-case rows in the requirements doc           | Disclosed as coverage notes, out of the mandatory registry                       |
| Runtime or hardware-equivalence clause          | `Unknown` without executed evidence on the named surface                         |
| Readiness audit, unresolved high criterion      | `PENDING EVIDENCE`, `gate:` blocking entries, ceiling applied                    |
| Scoped check passed, broad claim drafted        | Claim bounded to the command's declared scope                                    |
| Report claims zero risk or a source-only pass   | Claim-language validator failure, recorded correction, no silent rewrite         |
| Defect census exceeds evidence budget           | Unexamined candidates are `not-investigated` coverage items with exact reasons   |
| Version-sensitive external source used          | Applicability and review-date bounds recorded, catalog absence never forbids use |
| Executed row names an undeclared script         | Report defect, corrected before publication                                      |
| Material claim published                        | Double check passed; verdict-deciding claims triple-checked                      |
| External audit named for comparison             | Report benchmark: verify both reports, attribute every delta                     |
| Benchmark reports audit different revisions     | Divergence recorded first, attributed before gap extraction                      |
| Comparison yields no mechanics gaps             | Document delivered, no invented improvements                                     |
| Generated report deviates from contract         | Structure Conformance blocks delivery until regenerated                          |
| One request names two report types              | One extended evidence pass, separate per-type generation                         |
| `brief` report validated with `--model`         | Summary registers cannot reconcile; `--state` alone applies                      |
| Re-hunt closes a numbered finding               | Numbering gap maps to a `Resolved`/`Retired` row, not a defect                   |
| Mapped copy writes a change token in lower case | Case-insensitive match accepts it, vocabulary stays canonical                    |
| Overlapping verification runs detected          | Results voided, clean serial re-run, interference recorded                       |
| Timing candidate negative at one window         | Window varied, trials repeated, negative never a refutation                      |
| Offline build fails at link time                | Provisioning census, cache exposed, targeted clean, rebuild                      |
| Permission scenario inside a user namespace     | Capability retention invalidates it, run outside the wrapper                     |
| Reproduction harness ships with the report      | Harness plus raw logs in the evidence bundle, context recorded                   |
| Watcher or sync triggers a delete path          | Mandatory seam row, echo-versus-perform probe, no strength credit pre-verdict    |
| Control present, probe unasked on critical      | At most PARTIAL on the criterion, unprobed reach path named                      |
| Green suite, doubles at every boundary          | Composition negative space named, no correctness upgrade from green alone        |
| Spec says halt, code continues degraded         | Contradiction escalation: behavior side graded, never closed as drift alone      |
| Automated path can silently destroy user data   | Severity floor High, Critical when a documented core guarantee breaks            |
| Re-audit, no source delta since baseline        | Hunting depth unchanged, seam sweep and probes still run in full                 |
| Debounce or throttle mechanism observed         | Composition participant, never a strength before the seam verdict RESISTS        |
| Secret-shaped hit in excluded documentation     | Tree-wide redacted census, confirms by reading, no value or fragment reproduced  |
| Credential validity cannot be determined        | No live-use test, exposure stays open until rotation or placeholder evidence     |
| UI-bearing subject reaches criteria planning    | Four `ACC` conformance entries frozen before evidence gathering                  |
| Conformance-only accessibility row              | No scoring-dimension activation, outcome renders in criteria table               |
| Dynamic theme colors in UI source               | Contrast outcome bounded by unresolved rows, no rendered WCAG claim              |
| File report reaches delivery                    | `work/<stem>-findings.json` model-current, report delivered alone                |
| Findings export generation fails at gate        | `DELIVERY NOT READY`, no silent Markdown-only delivery                           |
| Findings export beside report                   | Gate report-directory check fails                                                |
| Findings artifact undeclared in run state       | Gate artifact check fails even when the export exists                            |
| Criteria outcomes assigned before scoring       | Systematic sample blindly re-evaluated, agreement rate recorded                  |
| Calibration repeat disagrees                    | Both passes retained, evidence resolution written before scoring                 |
| Medium security finding drafted                 | Multi-review population includes it despite the non-High severity                |
| Host cannot delegate a refuter                  | Sequential second pass recorded, population never skipped                        |
| Multi-review second pass inconclusive           | No refutation by itself, conservative resolution before scoring                  |
| Re-audit verifies only current closure          | Baseline accuracy unresolved, never confirmed without baseline evidence          |
| Prior finding disproven at baseline             | Accuracy retracted, count and evidence in calibration note                       |
