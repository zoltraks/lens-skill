# Lookup Tables

## Purpose

> **Scope:** Index of the lookup tables loaded when the stack or finding type requires

> **Key items:** standards, CWE, manifests, census, schemas, catalogs

Open this index when a phase needs a `references/` file the routed procedure does not name.

## Files

Load these during intake, assessment, and report writing when the stack or finding type requires.

- **`references/stack-standards.md`** - Canonical standards and advisories per detected stack.
- **`references/cwe-analyzer.md`** - CWE-to-analyzer-rule cross-reference per ecosystem.
- **`references/dependency-manifests.md`** - Text-only manifest readers, source-derived inventory.
- **`references/census-commands.md`** - Reproducible census and counting methods.
- **`references/check-surface.md`** - Declared check-surface census, commission proposal, scope-bounded claims, verification passes.
- **`references/audit-taxonomy.md`** - Audit types, coverage statuses, methodology corpus.
- **`references/evidence-schema.md`** - Evidence kinds, outcome states, sufficiency, coverage.
- **`references/findings-export-schema.md`** - Machine-readable findings export schema, work placement, and freshness contract.
- **`references/criteria-catalogue.md`** - Criteria records, families, applicability freeze.
- **`references/criteria-catalogue.json`** - Fixed scoring-policy-3 criteria catalogue (levels, dimension order/tiers, criteria weights, severity anchors).
- **`references/organization-model.md`** - Area map and responsibility inventory method.
- **`references/naming-and-layout.md`** - Naming matrices, code-division rules, 11-stack fixtures
  - load only the matrix matching the detected stack.
- **`references/language-conventions.md`** - Per-ecosystem style yardstick snapshot (T3 tier).
- **`references/sbom-schema.md`** - Source-derived inventory report schema.
- **`references/history-schema.md`** - Canonical `history.json` field contract for lifecycle datasets.
- **`references/license-compliance.md`** - License classes, copyleft, attribution, ownership checks.
- **`references/delivery-checklist.md`** - Authored-side delivery checklist and gate contract.
- **`references/delivery-practice.md`** - DORA proxies, bus-factor rubric.
- **`references/domain-profiles.md`** - Project-nature classification and mandatory probes.
- **`references/exploitability-narrative.md`** - Attack-path narrative format and tiers.
- **`references/topics/false-positive-patterns.md`** - Vulnerability-candidate verification checklist and dismissal-record rule.
- **`references/topics/controlled-reproduction.md`** - Commissioned reproduction methodology: scenario design, timing windows, counter-hypotheses, synthetic data.
- **`references/topics/seam-composition.md`** - Component-seam assessment: seam census, hazard classes, echo-versus-perform, mandatory rows, strength inversion.
- **`references/topics/sarif-interchange.md`** - Reading committed SARIF and optional model-to-SARIF export mapping.
- **`references/agent-skills.md`** - Agent Skills spec corpus and live-check baseline.
- **`references/agent-configuration.md`** - AGENTS.md, rules, plugin, MCP, guidance-set baselines.
- **`references/source-catalog.md`** - Authoritative external-source registry and corpus index - grep the catalog row needed rather than loading it whole.
- **`references/stacks/`** / **`methodology/`** / **`topics/`** - digests, see `source-catalog.md`.
