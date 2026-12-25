# Agent Instructions

## Purpose

> **Scope:** Index of the standalone ready-to-use agent instruction documents held in this directory

> **Key items:** instruction inventory, demand availability, application contract, artifact conventions

Open this index when the request asks which instruction sets the skill carries, or when a named instruction set is applied.

## What This Directory Holds

Each file is a complete, self-contained instruction document written for an agent as its operating instructions - mission, boundaries, method, evidence rules, and output contract in one artifact.

An instruction document is applied on demand only: it never loads during an audit or any other operation, and no procedure in this skill reads it as part of its own ruleset.

Listing answers the request that asks what instruction sets are available.
Applying one happens only when the user names it.

Generating a parameterized commissioning prompt for an external agent is the `audit request` operation in `process/audit-request.md`, not this directory - the documents here are fixed curated artifacts.

## Application Contract

When the user names an instruction set - "use the software audit instructions", "run the independent audit instructions" - read the document and adopt it as the operating instructions for the work it defines.

The adopted document governs the engagement it describes.
The skill's own audit workflow does not merge into it, because the instruction documents carry their own complete method.

Where the document and the host session conflict - tool access, permissions, safety rules - the host's boundaries win and the deviation is reported.

## Inventory

| Document                               | Purpose                                                                                                                                                                                                                  |
|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Software-Audit-Agent-Instructions.md` | Independent blind software-engineering audit: first-principles assessment excluding prior assessments, with staged workflow, evidence-mode ladder, controlled reproductions, and a single self-contained Markdown report |

## Artifact Conventions

Instruction documents are payload artifacts, not skill rule files:

- Each is self-contained - readable and applicable without any other file in this skill.
- Each keeps its native structure - numbered sections, metadata block, appendices - rather than the skill's Purpose-and-Contents skeleton.
- Mechanical prose style follows `docs/STYLE.md`: ASCII punctuation, no semicolons in prose, unwrapped logical lines, tables aligned by source width, headings no deeper than H3.
- Filenames describe the artifact and stay stable once published, because external consumers reference them.
- New instruction documents register in this index and in the `README.md` tree, per `docs/MAINTENANCE.md`.
