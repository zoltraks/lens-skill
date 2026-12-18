# Stack Reference Standards

## Purpose

> **Scope:** Canonical standards, guidelines, and authoritative sources per detected stack

> **Key items:** stack detection, canonical citations, security advisories, compatibility tooling

This file maps detected languages and ecosystems to the canonical references the audit should consult and cite.

It turns "cite generic standards" into a stack-aware habit:
every audit names the authoritative guidance for the subject's actual stack, not only cross-cutting sources such as OWASP or CWE.

Apply `principles/evaluation-rules.md` throughout.

## Contents

| Section                  | Line |
|--------------------------|------|
| How To Use               | 28   |
| Stack Map                | 43   |
| Corpus Digests           | 85   |
| Cross-Cutting References | 144  |
| Extension Rules          | 171  |

Read only the sections relevant to the task.

## How To Use

- During Intake and Evidence Gathering, detect each stack from the signals in the table below.
- Load the matching row or rows and consult the listed references when assessing Stack Best Practices, Structure Review, Structure Conformance, Code Style, Security Posture, Dependency Review, Standards Conformance, and API Compatibility.
- Consult `references/naming-and-layout.md` alongside the stack row for component-role layout expectations, cross-language naming matrices, and code-division rules, and `references/language-conventions.md` for the code-style yardstick.
- Name the consulted sources in the Auditing Methodology's "Reference standards" step and in the References section, per `process/report-format/report-closing.md`.
- Cite only sources actually consulted. A row in this map is a pointer, not a citation.
- A bundled corpus digest counts as the consulted baseline when its snapshot answered the question - follow the consultation order in `principles/evaluation-rules.md` and record which baseline decided each judgement.
- When the detected stack has no row, research canonical sources and note the gap.
  Extend this map when a new stack is audited.
- Re-derive the applicable reference set from stack detection on every audit.
  Never copy a prior report's reference list verbatim, so a stack-specific standard adopted in one audit becomes available to every later audit of that stack.
- Prefer primary documentation, official specifications, and first-party guidance over blogs and secondary summaries.
- Per-ecosystem manifest and lockfile locations for the component inventory live in `references/dependency-manifests.md`, not in this map.

## Stack Map

| Stack                | Detection Signals                        | Canonical Guidance                                                    | Security And Advisory Sources                   | Versioning And Compatibility                                        |
|----------------------|------------------------------------------|-----------------------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------------------|
| Rust                 | `Cargo.toml`, `Cargo.lock`, `*.rs`       | Rust Book, Rust Reference, Rust API Guidelines, Rustonomicon, Edition | RustSec Advisory Database, Clippy lint list     | Cargo Book, Cargo SemVer, `cargo-semver-checks`, `cargo-public-api` |
| C# / .NET            | `*.csproj`, `*.sln`, `*.cs`, `*.nuspec`  | Framework Design Guidelines, C# conventions, .NET library, C# ref     | .NET security analysis rules, analysis overview | NuGet authoring, Package Validation/ApiCompat, PublicApiAnalyzers   |
| ASP.NET Core         | `Microsoft.NET.Sdk.Web`, `appsettings.*` | ASP.NET Core documentation                                            | ASP.NET Core security, .NET security rules      | C# / .NET row applies for library packages                          |
| Go                   | `go.mod`, `go.sum`, `*.go`               | Effective Go, Code Review Comments, standard library, clig.dev        | Go vulnerability DB, Go security policy, gosec  | Go modules reference, module version numbering, `gorelease`         |
| Java (Spring/Maven)  | `pom.xml`, `build.gradle`, `*.java`      | Java SE docs, Spring Framework, Spring Boot, JUnit 5 user guide       | Oracle Secure Coding Guidelines, FindSecBugs    | Maven guides, Gradle documentation, japicmp, Revapi                 |
| Kotlin / JVM         | `build.gradle.kts`, `*.kt`, `*.kts`      | Kotlin documentation, Kotlin coding conventions                       | Java row applies, FindSecBugs covers bytecode   | `binary-compatibility-validator`, Maven or Gradle references        |
| Python               | `pyproject.toml`, `requirements.*`       | Python documentation, PEP 8, PyPA packaging guide                     | Bandit documentation, OSV advisories for PyPI   | griffe for API breakage, PyPA versioning spec                       |
| TypeScript / JS      | `package.json`, `tsconfig.json`, `*.ts`  | TypeScript Handbook, TSConfig reference, Node.js API, MDN JS          | Node.js security best practices, eslint-plugin  | API Extractor, npm SemVer, `publint` and `arethetypeswrong`         |
| React                | `package.json` with React, `*.tsx`       | React documentation, Rules of Hooks                                   | TypeScript / JavaScript row applies             | API Extractor for published component libraries                     |
| Electron             | `package.json` with Electron, main files | Electron documentation                                                | Electron security: context isolation, sandbox   | Application packaging, not library compatibility                    |
| C++                  | `CMakeLists.txt`, `*.cpp`, `*.hpp`       | C++ Core Guidelines, cppreference, CMake documentation                | CERT C++ Coding Standard, clang-tidy `cert-*`   | libabigail `abidiff`, ABI Compliance Checker                        |
| C                    | `*.c`, `*.h`, `Makefile`, `CMakeLists.*` | CERT C Coding Standard, MISRA C for safety-critical scope             | CERT C, compiler warnings as baseline           | ABI checkers as in the C++ row                                      |
| Delphi / Pascal      | `*.dpr`, `*.dproj`, `*.lpr`, `*.pas`     | RAD Studio DocWiki, Object Pascal Style Guide, Free Pascal Guide      | Cross-cutting references, no ecosystem analyzer | No ecosystem tooling, manual API review                             |
| Zig                  | `build.zig`, `build.zig.zon`, `*.zig`    | Zig language docs, Zig standard library matched to pinned toolchain   | No ecosystem advisory DB, cross-cutting refs    | Pre-1.0 language, track release notes per pinned version            |
| HTML / CSS / web     | `*.html`, `*.css`, vanilla `*.js`        | MDN HTML, MDN CSS, WHATWG HTML, ARIA Authoring Practices, WCAG 2.2    | MDN web security, CSP documentation             | Not applicable to deployable pages                                  |
| Shell / PowerShell   | `*.sh`, `*.bat`, `*.cmd`, `*.ps1`        | ShellCheck wiki, Google Shell Style, Windows commands, PS verbs       | PSScriptAnalyzer, ShellCheck rule pages         | Not applicable                                                      |
| OpenAPI / REST       | `openapi.yaml`, `openapi.json`           | OpenAPI Specification, JSON Schema, RFC 9457                          | OWASP API Security Top 10                       | Spectral for linting, `oasdiff` for breaking-change review          |
| PHP                  | `composer.json`, `composer.lock`         | PHP documentation, Composer documentation, PHPUnit documentation      | PHP security manual, OWASP Cheat Sheet Series   | Composer SemVer constraints, `composer audit`                       |
| GitHub Actions / CI  | `.github/workflows/*.yml`, `*.gitlab-ci` | GitHub Actions documentation, workflow syntax, GitLab CI reference    | GitHub Actions security hardening, Scorecard    | Action pin conventions per `references/stacks/github-actions.md`    |
| Assembly             | `*.asm`, `*.s`, `*.inc`, `.S`, `.mac`    | Toolchain manual (DASM, ca65, sjasmplus), hardware data sheet         | Hardware errata, cross-cutting refs             | Toolchain version notes in the assembler manual                     |
| Agent-facing package | `SKILL.md`, `AGENTS.md`, `.mcp.json`     | Agent Skills spec, AGENTS.md convention, Anthropic best practices     | MCP specification                               | Agent Skills spec versioning follows the published spec revision    |

Canonical URLs for the stack rows above:

- **Rust**: [Rust Book](https://doc.rust-lang.org/book/), [Rust Reference](https://doc.rust-lang.org/reference/), [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/), [Rustonomicon](https://doc.rust-lang.org/nomicon/), [Edition Guide](https://doc.rust-lang.org/edition-guide/), [RustSec Advisory Database](https://rustsec.org/), [Clippy lint list](https://rust-lang.github.io/rust-clippy/master/), [Cargo Book](https://doc.rust-lang.org/cargo/), [Cargo SemVer rules](https://doc.rust-lang.org/cargo/reference/semver.html)
- **C# / .NET and ASP.NET Core**:
  [Framework Design Guidelines](https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/), [C# coding conventions](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions), [.NET library guidance](https://learn.microsoft.com/en-us/dotnet/standard/library-guidance/), [C# language reference](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/), [.NET security analysis rules](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/security-warnings), [code analysis overview](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/overview), [program organization](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure/program-organization), [identifier names](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names), [testing with the CLI](https://learn.microsoft.com/en-us/dotnet/core/tutorials/testing-with-cli), [NuGet authoring best practices](https://learn.microsoft.com/en-us/nuget/create-packages/package-authoring-best-practices), [Package Validation and ApiCompat](https://learn.microsoft.com/en-us/dotnet/fundamentals/apicompat/package-validation/overview), [PublicApiAnalyzers](https://github.com/dotnet/roslyn-analyzers/tree/main/src/PublicApiAnalyzers), [.NET breaking-change rules](https://learn.microsoft.com/en-us/dotnet/core/compatibility/), [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), [ASP.NET Core documentation](https://learn.microsoft.com/en-us/aspnet/core/), [ASP.NET Core security](https://learn.microsoft.com/en-us/aspnet/core/security/)
- **Go**: [Effective Go](https://go.dev/doc/effective_go), [Code Review Comments](https://go.dev/wiki/CodeReviewComments), [standard library](https://pkg.go.dev/std), [clig.dev](https://clig.dev/), [Go module layout](https://go.dev/doc/modules/layout), [Go vulnerability database](https://pkg.go.dev/vuln/), [Go security policy](https://go.dev/security), [gosec rules](https://github.com/securego/gosec/blob/master/RULES.md), [Go modules reference](https://go.dev/ref/mod), [module version numbering](https://go.dev/doc/modules/version-numbers)
- **Java and Kotlin**: [Java SE documentation](https://docs.oracle.com/en/java/javase/), [Spring Framework reference](https://docs.spring.io/spring-framework/reference/), [Spring Boot reference](https://docs.spring.io/spring-boot/reference/), [Spring Boot structuring your code](https://docs.spring.io/spring-boot/reference/using/structuring-your-code.html), [JUnit 5 user guide](https://junit.org/junit5/docs/current/user-guide/), [Oracle Secure Coding Guidelines for Java SE](https://www.oracle.com/java/technologies/javase/seccodeguide.html), [FindSecBugs patterns](https://find-sec-bugs.github.io/bugs.htm), [Maven guides](https://maven.apache.org/guides/), [Gradle documentation](https://docs.gradle.org/), [japicmp](https://github.com/siom79/japicmp), [Revapi](https://revapi.org/), [Kotlin documentation](https://kotlinlang.org/docs/home.html), [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html), [binary-compatibility-validator](https://github.com/Kotlin/binary-compatibility-validator)
- **Python**: [Python documentation](https://docs.python.org/3/), [PEP 8](https://peps.python.org/pep-0008/), [PyPA packaging guide](https://packaging.python.org/en/latest/), [Bandit documentation](https://bandit.readthedocs.io/), [OSV advisories](https://osv.dev/), [griffe](https://mkdocstrings.github.io/griffe/), [PyPA versioning spec](https://packaging.python.org/en/latest/specifications/version-specifiers/)
- **TypeScript, JavaScript, React, and Electron**:
  [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html), [TSConfig reference](https://www.typescriptlang.org/tsconfig), [Node.js API docs](https://nodejs.org/api/), [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript), [Node.js security best practices](https://nodejs.org/en/learn/getting-started/security-best-practices), [API Extractor](https://api-extractor.com/), [npm SemVer](https://docs.npmjs.com/about-semantic-versioning), [React documentation](https://react.dev/), [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks), [React file-structure guidance](https://legacy.reactjs.org/docs/faq-structure.html), [Vite guide](https://vite.dev/guide/), [electron-vite project structure](https://electron-vite.org/guide/dev.html), [Electron documentation](https://www.electronjs.org/docs/latest/), [Electron security guidance](https://www.electronjs.org/docs/latest/tutorial/security)
- **C++, C, Delphi, and Zig**:
  [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), [cppreference](https://en.cppreference.com/), [CMake documentation](https://cmake.org/documentation/), [CERT C++ Coding Standard](https://wiki.sei.cmu.edu/confluence/pages/viewpage.action?pageId=88046682), [libabigail `abidiff`](https://sourceware.org/libabigail/manual/abidiff.html), [ABI Compliance Checker](https://lvc.github.io/abi-compliance-checker/), [CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c), [RAD Studio DocWiki](https://docwiki.embarcadero.com/RADStudio/en/), [Object Pascal Style Guide](https://edn.embarcadero.com/article/10280), [Free Pascal Reference Guide](https://www.freepascal.org/docs-html/ref/ref.html), [Zig language documentation](https://ziglang.org/documentation/master/), [Zig style guide](https://ziglang.org/documentation/master/#style-guide), [Zig standard library](https://ziglang.org/documentation/master/std/)
- **Assembly**: [DASM user guide](https://dasm-assembler.github.io/), [DASM repository](https://github.com/dasm-assembler/dasm), [ca65 Users Guide](https://cc65.github.io/doc/ca65.html)
- **Web, Shell, OpenAPI, PHP, CI, and Agent packages**:
  [MDN HTML](https://developer.mozilla.org/en-US/docs/Web/HTML), [MDN CSS](https://developer.mozilla.org/en-US/docs/Web/CSS), [WHATWG HTML](https://html.spec.whatwg.org/multipage/), [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [MDN web security](https://developer.mozilla.org/en-US/docs/Web/Security), [ShellCheck wiki](https://www.shellcheck.net/wiki/), [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html), [Windows commands reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands), [PowerShell approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands), [PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer), [OpenAPI Specification](https://spec.openapis.org/oas/v3.2.0), [JSON Schema](https://json-schema.org/draft/2020-12/json-schema-validation), [RFC 9457](https://datatracker.ietf.org/doc/html/rfc9457), [OWASP API Security Top 10](https://owasp.org/API-Security/), [Spectral](https://docs.stoplight.io/docs/spectral/), [PHP documentation](https://www.php.net/docs.php), [Composer documentation](https://getcomposer.org/doc/), [PHPUnit documentation](https://docs.phpunit.de/), [PHP security manual](https://www.php.net/manual/en/security.php), [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/), [Composer SemVer constraints](https://getcomposer.org/doc/articles/versions.md), [GitHub Actions documentation](https://docs.github.com/en/actions), [workflow syntax](https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions), [GitLab CI reference](https://docs.gitlab.com/ee/ci/yaml/), [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions), [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md), [Agent Skills specification](https://agentskills.io/specification), [AGENTS.md convention](https://agents.md/), [Anthropic skill best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [MCP specification](https://modelcontextprotocol.io/specification)

## Corpus Digests

The bundled corpus under `references/stacks/`, `references/methodology/`, and `references/topics/` holds the offline distillation of these sources.

Consult the matching digest first - it records the snapshot date, the distilled checkable rules, and the live-check procedure.

| Detection signal                    | Digest                                         |
|-------------------------------------|------------------------------------------------|
| `package.json`, Node runtime        | `references/stacks/nodejs.md`                  |
| `tsconfig.json`, `*.ts`             | `references/stacks/typescript.md`              |
| `pyproject.toml`, `*.py`            | `references/stacks/python.md`                  |
| `composer.json`, `*.php`            | `references/stacks/php.md`                     |
| `go.mod`, `*.go`                    | `references/stacks/go.md`                      |
| `pom.xml`, `build.gradle`, `*.java` | `references/stacks/java-spring.md`             |
| `*.csproj`, `*.sln`, web SDK        | `references/stacks/dotnet-aspnet.md`           |
| `*.csproj`, `*.sln`, non-web        | `references/stacks/dotnet-app.md`              |
| `Cargo.toml`, `*.rs`                | `references/stacks/rust.md`                    |
| `*.c`, `*.cpp`, `CMakeLists.txt`    | `references/stacks/c-cpp.md`                   |
| `*.sh`, `*.ps1`, `*.bat`            | `references/stacks/shell.md`                   |
| `*.html`, `*.css`, vanilla `*.js`   | `references/stacks/web.md`                     |
| SPA framework manifests             | `references/stacks/spa.md`                     |
| Electron `package.json`             | `references/stacks/electron-desktop.md`        |
| `Dockerfile`, `compose.*`           | `references/stacks/docker.md`                  |
| `.github/workflows/`                | `references/stacks/github-actions.md`          |
| `openapi.yaml`, `swagger.*`         | `references/stacks/openapi-rest.md`            |
| `*.dpr`, `*.lpr`, `*.pas`           | `references/stacks/delphi.md`                  |
| `build.zig`, `*.zig`                | `references/stacks/zig.md`                     |
| `*.asm`, `*.s`, `*.inc`             | `references/stacks/assembly.md`                |
| Cross-stack naming and layout       | `references/naming-and-layout.md`              |
| Cross-stack clean-code defect floor | `references/topics/clean-code.md`              |
| OWASP and review methodology        | `references/methodology/owasp-baselines.md`    |
| Risk, threat modeling, CVSS         | `references/methodology/risk-modeling.md`      |
| Quality models, ISO 25010           | `references/methodology/quality-models.md`     |
| DORA, SLO, SSDF                     | `references/methodology/delivery-metrics.md`   |
| SLSA, Scorecard, provenance         | `references/methodology/supply-chain.md`       |
| SemVer, changelogs, commits         | `references/methodology/versioning-release.md` |
| SBOM, SPDX, licenses                | `references/methodology/sbom-licensing.md`     |
| Auth, crypto, secrets handling      | `references/methodology/crypto-auth.md`        |
| Accessibility checks                | `references/topics/accessibility-baseline.md`  |
| Frontend security surface           | `references/topics/frontend-security.md`       |
| Service workers, offline            | `references/topics/offline-cache.md`           |
| Project health files                | `references/topics/project-health.md`          |
| Signing and update integrity        | `references/topics/git-integrity.md`           |
| Documentation standards             | `references/topics/markdown-standards.md`      |
| Mechanical evidence patterns        | `references/topics/evidence-recipes.md`        |
| SSH deployment paths                | `references/topics/deployment-ssh.md`          |
| License declaration locations       | `references/topics/license-evidence.md`        |
| CLI output and exit contracts       | `references/topics/cli-contract.md`            |
| MCP server conformance              | `references/topics/mcp-server.md`              |
| UI/live-app automation              | `references/topics/ui-automation.md`           |
| Performance budget gates            | `references/topics/performance-budgets.md`     |
| `.bat`/`.ps1`/embedded scripts      | `references/topics/inline-scripting.md`        |
| Persistence and migration rules     | `references/topics/data-persistence.md`        |
| Subject's own standards anatomy     | `references/topics/standards-anatomy.md`       |

`references/source-catalog.md` maps every digest back to its authoritative URLs and records each source's consolidation status.

For vulnerability-candidate verification, load `references/topics/false-positive-patterns.md` before accepting confirmed findings into the model.

## Cross-Cutting References

These apply to every stack.

Use them alongside, never instead of, the stack-specific rows.

| Purpose                       | References                                                                                                                                      |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Versioning semantics          | [Semantic Versioning](https://semver.org/)                                                                                                      |
| Weakness classification       | [CWE](https://cwe.mitre.org/), [CVSS](https://www.first.org/cvss/), [NVD](https://nvd.nist.gov/)                                                |
| Application security baseline | [OWASP Top 10](https://owasp.org/www-project-top-ten/), [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) |
| Vulnerability intelligence    | [OSV](https://osv.dev/), [GitHub Advisory Database](https://github.com/advisories), ecosystem advisory databases per row                        |
| Component inventory formats   | [CycloneDX](https://ecma-tc54.github.io/ECMA-424/), [SPDX](https://spdx.dev/specifications/)                                                    |
| Supply-chain integrity        | [SLSA 1.2](https://slsa.dev/spec/v1.2/), [OpenSSF Scorecard](https://github.com/ossf/scorecard)                                                 |
| Release documentation         | [Keep a Changelog](https://keepachangelog.com/), [Conventional Commits](https://www.conventionalcommits.org/)                                   |
| Multi-language analysis       | [Semgrep](https://semgrep.dev/docs/) rules carry CWE metadata per rule                                                                          |

The cross-cutting references above are lookup sources, not evidence that a control or tool ran.

For software supply-chain audits, also record whether the repository provides a [CISA-aligned SBOM](https://www.cisa.gov/resources-tools/resources/2026-minimum-elements-software-bill-materials-sbom), artifact identity, vulnerability exchange or disposition data, and SLSA provenance.

Mark absent artifacts as gaps and unavailable external status as `UNKNOWN`.

For projects that train, serve, or materially depend on AI systems, consult the conditional AI-system assessment and select the relevant NIST AI RMF or ISO/IEC 42001 practices.

Do not apply those references to ordinary software that only has unknown code authorship.

## Extension Rules

- A stack that is audited but missing from the map is a skill gap, not a per-report improvisation.
  Add a row using official documentation only.
- Record the internal project standards (for example `docs/standard/` in the audited repository) separately in Standards Conformance. Internal standards complement canonical sources and never replace them in the References section.
- When a cited page could not be consulted during the audit, do not list it in References.
  List only consulted sources, per `process/report-format/report-closing.md`.
