# Re-Audit

## Purpose

> **Scope:** The audit-mode decision once a previous report is found, and the re-audit procedure after a confirmed re-audit

> **Key items:** audit-mode gate, parameter recovery, changed-parameter flow, fresh audit with a previous report, prior-finding mapping, accuracy calibration, capability delta

This file is a conditional part of the audit workflow indexed by `process/audit-workflow.md`.

Load it when intake finds a previous report or the request asks for a re-audit, and settle the audit mode here before Parameter Configuration.

## Audit Mode

The audit mode is a user decision, never an assumption from the file system.

When a previous report exists and the mode is not yet confirmed, ask the audit-mode question and wait for the answer before Parameter Configuration, because the answer decides whether parameters are recovered or asked.

**Gate** - `audit-mode`: a blocking decision gate per `process/decision-modes.md`:
it presents concrete options with one marked `(recommended)` and never carries the `Use default` trailing options of routine prompts.

Under an automated run the gate is not asked and the mode resolves per the Automated Run section of `process/audit-workflow/audit-intake.md`.
The confirmed-re-audit recovery below then applies as if the user had confirmed.

Under JSON exchange it emits as the `audit-mode` `choice` parameter per `process/json-exchange.md`.

- No audit mode was stated and a previous report was found: present the candidate file's path, revision, and report date, and ask which audit mode to run. Options:
  `Re-audit - compare against <filename>`, `Re-audit with changed parameters - compare but reconfigure`, and `Fresh audit - ignore the previous report's content`.
- The user asked for a re-audit and a previous report was found:
  confirm the baseline even when the found file looks correct. Present its path, revision, and report date and ask the user to confirm it is the intended baseline. Options:
  `Confirm - re-audit against <filename>`, `Re-audit with changed parameters`, and `Fresh audit instead`, plus any other answer the user gives.
- The user asked for a re-audit and no previous report was found: say so, naming the searched locations, and ask whether to proceed as a fresh audit at revision `1.0`.
  The user may also supply the report path in another answer.
- The user asked for a fresh audit: honor it without asking, whether or not a previous report exists.

Mark `(recommended)` on the re-audit option when the found report appears to cover the same subject, for example a matching system name or a file inside the subject's designated report directory, and on the fresh-audit option when it appears to cover a different subject.

When unsure, recommend re-audit so history stays comparable.

Mark the changed-parameters option recommended instead only when the user's request already signals a parameter change, for example "re-audit at a different scale".

On a confirmed re-audit, recover the previous report's detail level, scale, language, filename, report style, Descriptive mode, and language output.

Recover Descriptive mode from the previous report's Document Information row when present, otherwise from the presence or absence of its Glossary section.

Recover the language output from the sibling files themselves - `<stem>-<LANG>` files such as `AUDIT-1.4-EN.md` plus `AUDIT-1.4-PL.md` mean the previous run shipped a `pair`.

The recovered language output is proposed on every mode that exists alongside a discovered pair - re-audit, fresh audit, and style-family switch alike - and the pair survives the switch:
a `HUNT` pair followed by an `audit` -style report ships `AUDIT-<revision>-EN.md` plus the same second language.
Name the resolved set in the parameter summary, or in the decisions list on an automated run.

A report style named in the request always wins over the recovered style - a request for a general audit report proposes `audit` even when the previous report was a `hunt` or `review`.
The recovered style remains listed as a non-default alternative in the parameter summary, and a style switch starts the new family's revision track.
An unnamed style falls back to the recovered value.

Reuse the recovered parameters unless the user asks to change them, then proceed to Scope Definition without repeating answered questions.

On `Re-audit with changed parameters`, the audit keeps comparison semantics - identifier continuity, the Changes Since Previous Audit section, and the incremented revision - while any core parameter may change.

Recover the previous report's parameters as defaults, present them in a compact summary, and ask one follow-up question listing the core parameters:

`Which parameters should change?` The user names the parameters to reconfigure - the `parameters-to-change` `selection` parameter under JSON exchange.

Run the parameter prompts only for the named parameters, marking the recovered value `(previous, default)` on each option.

Parameters not named keep their recovered values.

Record every parameter that differs from the previous report in the Changes Since Previous Audit field table and classify deltas the change produces as capability changes per `synthesis/report-comparison.md`, never as product changes.

Record any missing parameters using defaults and disclose them, rather than claiming they were specified in the prior report.

On a fresh audit the previous report's content is ignored: no parameters are recovered, the full Parameter Configuration phase (`process/audit-workflow/parameter-phase.md`) runs, and no `FND-XXX`, `RSK-XXX`, or `REC-XXX` identifiers carry over.

The report revision still increments from the highest revision found, the previous file is never overwritten, and the new report omits the Changes Since Previous Audit section and the `Previous Report` row.

The cross-subject parity baseline in `process/report-parity.md` still applies.

On a confirmed re-audit, do not reuse old execution permissions, tool results, or readiness conclusions as current evidence.

The previous report is never overwritten.

On confirmation, record the previous report's checksum - or byte size and line count when hashing is unavailable - in working notes as the baseline-integrity record.

The new report is written to a new revision-numbered file and carries a Changes Since Previous Audit section, per `synthesis/report-comparison.md` and `process/report-format/summary-changes.md`.

## Re-Audit Procedure

This section applies only after the user confirmed a re-audit in the audit-mode question above.

When re-auditing after changes, keep the same categories, statuses vocabulary, scorecard dimensions, and finding IDs.

Re-read the governing contract files before composing: `process/report-format.md` and its sub-files, `synthesis/report-comparison.md`, and `process/report-parity.md`.

The baseline report encodes the format of the skill version that wrote it, not the current one.

Record what changed since the previous audit and which findings moved status, so progress is comparable over time.

Build a prior-finding mapping table in the working notes before synthesis:
one row per prior `FND-XXX` recording its current disposition (`carried`, `closed`, `superseded`, `dropped`), its accuracy verdict (`confirmed`, `retracted`, `unresolved`), the evidence that justifies both judgments, the resolution rationale, and the current identifier it maps to.

Accuracy verdicts follow `process/audit-model.md` - a still-reproducing defect can confirm the baseline claim, decisive baseline-focused evidence can retract it, and a verified closure without independent baseline evidence stays unresolved rather than confirming accuracy.

Freeze the mapping into `calibration.reaudit_accuracy` in `work/audit-model.json` before synthesis, with population, confirmed, retracted, and unresolved counts recomputed from the rows.

The Changes Since Previous Audit section is assembled from this table, not improvised from memory of the baseline, and its baseline-calibration note renders the model counts.

Verify remediation claims from current-tree evidence, never from changelogs, commit messages, or issue trackers alone.

A finding marked `Closed` requires inspected evidence that the remediation landed.

A claimed fix without current evidence keeps `Open` and records the unverified claim.

**Fresh-defect hunting is additive, never displaced**

A re-audit is a full audit plus a comparison, not a verification pass over the prior register.

The prior-finding mapping dispositions what the baseline found.
It never frames what the current audit looks for - fresh-defect hunting, the censuses, the seam sweep, and the control-verification probes run at fresh-audit depth regardless of whether the source tree changed.

Anchoring hazards to refuse:

- Probing only the mechanisms the baseline's findings name - the neighboring mechanism one question away stays unprobed, and a defect class the baseline never suspected remains structurally invisible revision after revision.
- Reading the baseline's strengths or passed criteria as established fact - they are re-derived claims, and a control the baseline credited without a probe gets probed now.
- Treating a small or empty source delta as evidence of stasis: an unchanged tree carries every defect the previous method could not see, so a narrow delta narrows only the comparison work, never the hunting depth.

When the running skill version adds assessment machinery the baseline predates - a new census, sweep, probe, or grading rule - that machinery runs in full on the current tree even when nothing else changed, and the capability-delta record names it.

Every evidence anchor is re-derived from the current tree.

When a previous report's anchor does not resolve and the tree is unchanged, record the correct anchor and flag the prior citation as an evidence correction per `synthesis/report-comparison.md`, never silently substitute it.

When the baseline's `Skill Version` row predates the running skill version, enumerate the capability delta before writing: new mandatory sections, new finding or ledger fields, new PAR rows, and new scorecard dimensions added between the two versions.

Apply the delta so the new report satisfies the current format, and classify every structural addition as a capability change in the Changes Since Previous Audit section and the Validation Protocol, not a product change.

When the scorecard dimension set differs between revisions, restate the mean formula:
an added or removed dimension changes the denominator, and the resulting score movement is a capability change recorded outside the score-delta table per `synthesis/report-comparison.md`.

Update the `Status` and `Verification` columns for findings that were closed since the previous audit.

Build the Changes Since Previous Audit section using `synthesis/report-comparison.md`, noting which `FND-XXX` findings changed from `Open` to `Closed`, which `RSK-XXX` risks were mitigated, and which findings are new.

Do not overwrite the previous report file.

Write the new report to a revision-numbered file such as `AUDIT-1.1.md` and record the previous report in the Document Information `Previous Report` row.

When `git diff` or the file inventory shows no source delta since the previous report, the mandatory reading narrows: format, comparison, parity, style, and evaluation files plus the synthesis files for sections the report carries.

Category assessment files load only for categories with new or changed findings - the narrowing governs document loading, never assessment depth: the fresh-defect hunting rule above still runs the censuses, the seam sweep, and the control-verification probes at full depth, because an unchanged tree carries every defect the previous method could not see.
