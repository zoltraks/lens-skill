# Census Commands

## Purpose

> **Scope:** Canonical counting methods for recurring audit censuses

> **Key items:** git history, author concentration, conditional directives, catch clauses, test inventory, tracked artifacts

This file defines the standard measurement for each recurring census an audit reports.

Apply the method named here and record the counting rule beside the figure in the evidence ledger, so a re-audit can reproduce the number instead of re-inventing the method.

A census figure without its counting rule is not comparable across reports.

## Contents

| Section                 | Line |
|-------------------------|------|
| Recording Rule          | 36   |
| Snapshot Identity       | 42   |
| Git History             | 55   |
| Conditional Directives  | 77   |
| Catch Clauses           | 90   |
| Test Inventory          | 107  |
| Declaration Census      | 117  |
| Marker Census           | 125  |
| Identifier Shape Census | 131  |
| Tracked Artifacts       | 149  |
| Source Probes           | 159  |
| Secrets Exposure Census | 198  |
| Attribution Census      | 286  |
| Anchor Precision        | 300  |

Read only the sections relevant to the task.

## Recording Rule

For every census number in a report, the ledger note names the command or pattern and the denominator.

When the previous report used a different method, restate the figure under the canonical method and record the change as an evidence correction per `synthesis/report-comparison.md`.

## Snapshot Identity

| Measurement  | Method                                                   |
|--------------|----------------------------------------------------------|
| Commit       | `git rev-parse HEAD` per audited repository root         |
| Branch       | `git branch --show-current`, or detached-HEAD state      |
| Dirty tree   | `git status --porcelain` - clean, or the dirty path list |
| Capture time | The clock reading at intake when no VCS metadata exists  |

These values feed Document Information.

Every claim in the report binds to this snapshot, and a re-audit on a different snapshot is a different tree until proven otherwise.

## Git History

| Measurement            | Method                                                                                        |
|------------------------|-----------------------------------------------------------------------------------------------|
| Commit count           | `git rev-list --count HEAD` total and `--no-merges` non-merge, report both                    |
| Author concentration   | `git log --no-merges --format="%an"` grouped by name, share of the non-merge total            |
| Tag history            | `git tag` list                                                                                |
| History span           | First and last commit dates                                                                   |
| Revert or fix pairs    | Commit subjects and file stats from `git log` and `git show`                                  |
| Branch topology        | `git merge-base a b`, `git rev-list --count a..b`, `git diff --name-status a b`               |
| Ref-only tree census   | `git ls-tree -r --name-only <ref>`, `git show <ref>:<path>` - no checkout needed              |
| Commit-subject quality | `git log --format="%s"` - share of subjects under a stated word threshold, name the threshold |
| Commit-size outliers   | `git log --name-only` or `git show --shortstat` - files per commit, report the top entries    |
| Branch divergence      | `git rev-list --count a..b` and `b..a` ahead/behind, plus the last-commit date per branch     |
| Merge-noise share      | `git log --format="%s"` - share of self-merge subjects such as `merge remote-tracking`        |

Author concentration uses the non-merge denominator.

State which count a figure uses wherever it appears, the total includes merges.

The subject-quality, commit-size, divergence, and merge-noise censuses feed the History Hygiene block in `references/delivery-practice.md`.

## Conditional Directives

Count `#if`-family directives with a stated inclusion rule.

| Directive | Include rule                      |
|-----------|-----------------------------------|
| `#if`     | Always counted                    |
| `#elif`   | State whether counted             |
| `#else`   | State whether counted             |
| `#endif`  | Never counted as a directive site |

The reported figure names the directives included, for example "167 `#if` plus 19 `#elif`/`#else`".

## Catch Clauses

Keep these distinct counts separate.

| Count               | Definition                                  |
|---------------------|---------------------------------------------|
| Keyword occurrences | Every `catch` keyword, including comments   |
| Clauses             | `catch` clauses with a body block           |
| Empty bodies        | Clauses whose body contains only whitespace |
| Comment-only bodies | Clauses whose body contains only comments   |

An "empty catch" means a whitespace-only body.

Comment-only bodies are counted separately and checked for a documented justification such as an intentional-swallow note or a refactoring record.

A keyword count is not a clause count, never substitute one for the other.

## Test Inventory

| Measurement       | Method                                                             |
|-------------------|--------------------------------------------------------------------|
| Test classes      | Files or classes carrying the framework's test-class attribute     |
| Test methods      | Members carrying the test-method attribute, name the attribute     |
| Test source files | All source files under the test project excluding generated output |

Distinguish attributed test classes from all source files, they are different counts.

## Declaration Census

Count declarations, not keyword mentions.

A keyword such as `interface`, `class`, or `public` appears in comments, strings, and member names besides declarations.

Use a declaration-shaped pattern or an explicit enumeration of declaring lines.

## Marker Census

Marker scans (`TODO`, `FIXME`, `HACK`, `XXX` and equivalents) match word-boundary patterns, never bare substrings - `HACK` inside `shack` or `TODO` inside `todoist` is a false hit.

Record the exact pattern beside the count, and record the recount when an initial loose scan is corrected.

## Identifier Shape Census

The code-style census classifies every declaration in a partition by casing shape, per `assessment/code-style.md`.

| Step            | Method                                                                                                                                             |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Partitioning    | Group `git ls-files` source paths by language and layer. Drop generated, vendored, minified, and excluded trees                                    |
| Kind patterns   | One declaration-shaped pattern per identifier kind, for example `^\s*(?:export\s+)?(?:async\s+)?function\s+([A-Za-z_$][\w$]*)` for JS/TS functions |
| Shape classes   | `PascalCase`, `camelCase`, `snake_case`, `SCREAMING_SNAKE`, `kebab-case`, prefixed, suffixed, other                                                |
| Dominant share  | Largest shape count over the kind's denominator, reported as n/N and %                                                                             |
| Forced names    | Identifiers mirroring external contracts are excluded from the denominator and disclosed                                                           |
| Trend           | Repeat the dominant-share count on files modified in the last N commits versus the rest, when Git is in scope                                      |
| Mechanical tool | `scripts/style-census.py` produces the same per-partition counts deterministically                                                                 |

Record the exact pattern per kind in the ledger note.

A repeated run on the same snapshot produces identical counts.

## Tracked Artifacts

| Measurement     | Method                                                                 |
|-----------------|------------------------------------------------------------------------|
| Tracked files   | `git ls-files`, not a working-tree listing                             |
| Tracked binary  | `git ls-files` filtered by extension or binary check                   |
| Ignored content | `.gitignore` patterns plus `git check-ignore`, not filesystem presence |

A directory present on disk is not committed content until `git ls-files` or `git check-ignore` says otherwise.

## Source Probes

These read-only probes answer recurring audit questions.

Each is a search pattern or file enumeration, never an executed build or test.

| Probe                  | Method                                                                                                                                                                                    | What it bounds                                                                          |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| Import census          | Enumerate `import`/`require`/`use`/`using`/`#include` statements per file, dedupe to the external-module set                                                                              | Which declared dependencies are actually used, and which imports lack a manifest entry  |
| Engines drift          | Compare `engines`, `requires-*`, `go`, or `<TargetFramework>` floors against syntax features used                                                                                         | Whether code can run at the declared floor                                              |
| Secret-shape scan      | Search credential-shaped patterns (`AKIA`, `BEGIN.*PRIVATE KEY`, `password\s*=`, `api[_-]?key\s*[:=]`) across every `git ls-files` path. Count and locate matches, never reproduce values | Candidate secret locations for tracing                                                  |
| Secrets census         | Run the Secrets Exposure Census over every tracked path plus referenced credential files. Confirm candidates by context, and record only redacted class, path, and line evidence          | Committed or referenced credential exposure                                             |
| Unimplemented-surface  | Declaration-shaped patterns for unimplemented throws (`NotImplementedException`, `NotImplementedError`, `unimplemented!()`, `todo!()`) and empty public type declarations                 | Completeness of the shipped public surface                                              |
| Missing-file checklist | Enumerate expected files per stack (`LICENSE.md` or `LICENSE`, `README`, lockfile, CI config, `.gitignore`) against `git ls-files`                                                        | Absent baseline artifacts                                                               |
| Lockfile census        | Count resolved entries per lockfile (`package-lock.json` `packages` keys, `Cargo.lock` `[[package]]`, `go.sum` module lines)                                                              | Component totals, direct/transitive split                                               |
| Compose-env parity     | Diff `environment`/`env_file` keys in `compose.*` against env vars read by the code                                                                                                       | Undeclared or dead configuration                                                        |
| Dockerfile surface     | Enumerate `FROM`, `USER`, `EXPOSE`, `HEALTHCHECK`, `ADD`/`COPY` sources, and `ENV`/`ARG` literals                                                                                         | Image provenance, privilege, exposed surface                                            |
| Annotation floor       | Count framework attributes/decorators (`@Controller`, `[Route]`, `@app.route`) vs handler declarations                                                                                    | Whether declared surface matches registered surface                                     |
| Workflow pin census    | List every `uses:` ref in workflow files and its pin form (SHA, tag, branch)                                                                                                              | Mutable third-party action references                                                   |
| Registration diff      | Diff shipped files on disk against files registered in `SKILL.md`, manifests, or index files                                                                                              | Unregistered or dangling resources                                                      |
| Derived-literal census | Search literals that duplicate declared configuration (URLs, timeouts, limits hardcoded where a config key exists)                                                                        | Configuration drift candidates                                                          |
| Attribution census     | `git log --no-merges --format="%an <%ae>%n%b"` scanned for the signatures in `references/methodology/ai-provenance.md`                                                                    | Per-tool attributed-commit count and share of the non-merge total                       |
| Dead-comment share     | Count lines inside block comments (`/* */`, `<!-- -->`, `'''`/`"""`) and wholly commented-out files against production line totals                                                        | Share of shipped source that is dead commentary                                         |
| DOM-sink census        | Search markup/execution sinks (`innerHTML`, `outerHTML`, `insertAdjacentHTML`, `dangerouslySetInnerHTML`, `document.write`, `eval(`) in client source                                     | Client-side injection surface, per `references/topics/frontend-security.md`             |
| Accessibility markers  | Count `aria-`, `role=`, `tabIndex`, `htmlFor`, `onKeyDown`, `Escape`, `autoFocus` occurrences in UI source                                                                                | Accessibility implementation density, per `references/topics/accessibility-baseline.md` |
| Accessibility census   | Enumerate production non-text content, form controls, interactive and custom widgets, and author-specified color pairs in UI source per `references/topics/accessibility-baseline.md`     | Denominators for the conditional `ACC` criteria family                                  |
| Client-storage census  | Enumerate `localStorage`/`sessionStorage` keys written and the keys cleared at logout                                                                                                     | Sensitive residue surviving logout                                                      |
| Storage-vs-writes diff | Diff the repository's `findById`-style read accessors against entities carrying tombstone flags                                                                                           | Read paths that can serve deleted rows                                                  |

Count what the probe counts and record the pattern beside the figure.

A probe pattern that matches tests, comments, or documentation of the pattern itself produces a meaningless total.
Count production, test, and documentation regions separately - the file classes in the inventory already separate them - and refine the pattern before citing the figure.
Where the subject's own lint or compiler configuration enforces the property (a denied lint, a compiler error level, a banned-API list), that enforcement configuration is stronger control evidence than any occurrence count - record it first, and let the probe confirm rather than establish.

The secret-shape scan sweeps the whole tracked tree regardless of which projects the inclusion gate selected - exposure in an excluded example, test, or docs directory is still a finding in the audited tree.

A probe result is a candidate set - each candidate is confirmed by reading the file before it becomes a finding.

## Secrets Exposure Census

The secrets-exposure census is the dedicated source-only sweep for committed or referenced credential material.

It uses file listing, read-only search, and direct inspection only.

It never executes a secret scanner, never uses a candidate value, and never tests a credential against a live system.

A separately commissioned scanner belongs to an executed evidence mode and never replaces this census's redaction or candidate-disposition rules.

Committed scanner output is reported evidence only, and every secret-shaped row in it still follows candidate confirmation and strict redaction.

### Exposure Classes

| Class                   | Shape family                                                                    | Confirmation question                                                                |
|-------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Credential assignment   | Credential-named keys assigned to literals                                      | Is the literal reusable secret material rather than a placeholder or public example? |
| Provider token          | Vendor-prefix or high-entropy token shape                                       | Does the surrounding context treat the value as an issued credential or token?       |
| JWT-shaped string       | Three base64url segments carrying a signature-shaped final segment              | Is the value an issued token rather than a documented fixture or public example?     |
| Private-key material    | PEM, OpenSSH, PGP, or key-file private-key material                             | Does the file or block contain private-key material, even in encrypted form?         |
| Connection string       | URI userinfo or credential-bearing database, cloud, or service connection value | Does the connection value embed reusable credential material?                        |
| Secret-bearing artifact | Credential file, key store, private key, or environment-file path               | Does the artifact hold private credential material or a credential store?            |

Canonical seed patterns are shape families, not proof:

- Credential assignments use one case-insensitive probe per key name, with an optional closing quote before the separator: `\bpassword\b\s*["']?\s*[:=]`, `\bpasswd\b\s*["']?\s*[:=]`, `\bpwd\b\s*["']?\s*[:=]`, `\bsecret\b\s*["']?\s*[:=]`, `\btoken\b\s*["']?\s*[:=]`, `\bapi_key\b\s*["']?\s*[:=]`, `\bapikey\b\s*["']?\s*[:=]`, `\bsecret_key\b\s*["']?\s*[:=]`, `\bsecretkey\b\s*["']?\s*[:=]`, `\bclient_secret\b\s*["']?\s*[:=]`, `\bclientsecret\b\s*["']?\s*[:=]`, `\baccess_key\b\s*["']?\s*[:=]`, `\baccesskey\b\s*["']?\s*[:=]`, `\bprivate_key\b\s*["']?\s*[:=]`, `\bprivatekey\b\s*["']?\s*[:=]`, `\baccess_token\b\s*["']?\s*[:=]`, `\baccesstoken\b\s*["']?\s*[:=]`, `\brefresh_token\b\s*["']?\s*[:=]`, and `\brefreshtoken\b\s*["']?\s*[:=]`.
  Add subject-specific credential key names discovered in the configuration schema as one probe per key.
- Provider-token probes cover vendor-documented prefixes and high-entropy shapes such as `AKIA[0-9A-Z]{16}`, `ASIA[0-9A-Z]{16}`, `ghp_[A-Za-z0-9_]{20,}`, `github_pat_[A-Za-z0-9_]{20,}`, `glpat-[A-Za-z0-9_-]{20,}`, `xox[baprs]-[A-Za-z0-9-]{10,}`, `AIza[0-9A-Za-z_-]{20,}`, `sk-proj-[A-Za-z0-9_-]{20,}`, `sk-ant-[A-Za-z0-9_-]{20,}`, and `sk-[A-Za-z0-9]{20,}`.
- Generic key-shaped probes cover `[A-Za-z0-9_-]{32,}` and `[A-Fa-f0-9]{32,}` only in files or lines already tied to credential context, because a raw entropy sweep across all source is dominated by hashes and ordinary identifiers.
- JWT-shaped probes cover three base64url segments separated by dots, with a non-empty final segment.
- Private-key probes cover the literal headers `-----BEGIN PRIVATE KEY-----`, `-----BEGIN RSA PRIVATE KEY-----`, `-----BEGIN EC PRIVATE KEY-----`, `-----BEGIN OPENSSH PRIVATE KEY-----`, `-----BEGIN PGP PRIVATE KEY BLOCK-----`, and `-----BEGIN ENCRYPTED PRIVATE KEY-----`.
- Connection-string probes cover URI userinfo shaped as `[A-Za-z][A-Za-z0-9+.-]*://[^/@\s]+:[^/@\s]+@` plus one probe per credential key used by the subject's connection formats, such as `Password=`, `Pwd=`, `secret=`, `access_key=`, and `private_key=`.
- Artifact paths cover `.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.keystore`, `*.jks`, `id_rsa`, `id_ed25519`, `credentials`, `credentials.*`, `secrets.*`, `.netrc`, `.npmrc`, `.pypirc`, `kubeconfig`, and `kubeconfig.*`.

A probe pattern that matches a public key, certificate without private-key material, documented placeholder, or non-secret random identifier produces a candidate, never a finding by itself.

### Census Method

1. Build the denominator from `git ls-files` for the audited revision.
   The denominator is the audited repository tree once, never a subset chosen by the project-inclusion gate.
   When no Git metadata exists, use the inventory file list and label the denominator a filesystem census rather than a tracked-tree census.
2. Search every denominator path for every exposure class, using output modes that print paths or counts rather than matching lines.
   Duplicate hits for one path and exposure class collapse into one candidate before counting.
   The whole tracked tree stays in scope, including examples, tests, documentation, generated files, and vendored files.
3. Add untracked or ignored working-tree credential files referenced by tracked source, marked as working-tree evidence rather than tracked content.
4. Inspect each candidate with enough surrounding context to classify it as confirmed exposure, placeholder-or-public value, or unresolved.
   Record the class, path, line range, tracked or working-tree state, and confirmation rationale.
5. Record the exact probe patterns, denominator, candidate count, confirmed count, rejected count, and unresolved count in the evidence ledger.
   A clean sweep is evidence, not silence.
6. Confirm findings through the fallback-chain and lifecycle tracing in `assessment/security-review.md`.
   A committed value does not need proof of current validity to count as exposure when revocation, rotation, expiry, or placeholder status is not evidenced.

Binary and archive paths count as artifact-path candidates from their filenames and metadata alone.

Do not decode, decompress, or extract them to hunt for secrets during a source-only audit.

### Candidate Confirmation

Placeholder and fixture status needs surrounding evidence, such as a documented example, a test fixture with no deployment path, or a value deliberately published as nonfunctional.

A generic word such as `test`, `example`, or `dummy` inside the value is not sufficient by itself.

Public keys, certificates without private keys, and documented sample values are rejected candidates when their public or non-secret purpose is clear.

Rejecting a placeholder as secret exposure never erases a separate committed-credential-file hygiene finding, such as a tracked `.env` file that policy forbids regardless of its values.

A candidate whose status cannot be resolved stays unresolved and becomes a limitation or `needs-evidence` coverage item, never a silent pass.

When candidates are carried in `coverage.items[]`, the item question names the exposure class and file without reproducing the value, and investigation stays within that file plus its resolution chain.

### Strict Redaction

Secret evidence never reproduces the candidate value.

Do not record the value, a substring, a prefix or suffix, a decoded form, a digest, or a redacted line that preserves entropy, length, or character-position information.

Omit `locator.excerpt` and `locator.content_sha256` for secret-exposure evidence rows and record `redaction: "withheld"` with the reason.

The report, model, ledger, findings, validation notes, and copied console output may carry only the class, path, line range, tracked or working-tree state, and confirmation rationale.

Name the variable, setting, or connection key only when that name itself carries no credential material or account-identifying value embedded in the secret.

When a file or directory name embeds credential material, withhold that name as well and cite the nearest safe parent path with the line range where one exists.

Never validate a credential by using it, and never connect it to a live system.

A recommendation may require rotation or revocation without repeating the exposed value.

## Attribution Census

The attribution census counts agent-attributed commits, not agent-written code.

Scan author names, author emails, and trailer lines against the signature table in `references/methodology/ai-provenance.md`, count matches per tool, and report each count beside the non-merge total.

Merge commits carrying a bot author identity are counted separately - a bot-authored merge is an attributed integration, not an attributed change.

Author and committer identities outrank trailers when the two disagree.

Squash merges and history rewrites erase trailers, and attribution is opt-out, so the census is a floor: report attributed counts, never a "percentage human" remainder.

The figure feeds the provenance assessment in `assessment/generated-code.md` and excludes automation identities (`github-actions[bot]`, `dependabot[bot]`, release bots) that mark machine-driven changes rather than generative authorship.

## Anchor Precision

Anchor every observation to a file and line range.

When no single line carries the defect, describe the mechanism and give the nearest anchor, an honest range beats a fabricated line.
