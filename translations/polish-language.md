# Polish Translation

## Purpose

> **Scope:** Polish rendering of the audit report and parameter prompts: analysis model, status and severity vocabulary, fixed vocabulary values, terminology dictionary, prompt phrasing, section headings, table headers, style rules, encoding, and diacritics preservation

> **Key items:** English-first analysis, translation tables, terminology dictionary, prompt phrasing, status and severity mapping, style rules, diacritics

This file defines the Polish rendering of the audit report and of the parameter-configuration prompts.

When the report language is Polish, apply every translation and rule in this file to the corresponding English terms.

The default report language is English.

This file is loaded only when the report language is Polish.

## Contents

| Section                                     | Line | What it covers                              |
|---------------------------------------------|------|---------------------------------------------|
| Analysis And Rendering                      | 86   | Analysis model and terminology precedence   |
| Pair Skeleton                               | 105  | English-skeleton pair convention            |
| Status And Severity Vocabulary              | 138  | Status And Severity Vocabulary guidance     |
| Fixed Vocabulary Values                     | 272  | Polish renderings of descriptive values     |
| Terminology                                 | 331  | English to Polish technical dictionary      |
| Calque And Style Replacements               | 499  | Forbidden calques and their replacements    |
| Parameter Prompts                           | 653  | Polish phrasing for configuration questions |
| Style Rules                                 | 687  | Style Rules guidance                        |
| Post-Translation Calque Sweep               | 795  | Literal-translation defect classes to sweep |
| Translation Pre-Flight Checklist            | 810  | Defect classes to fix before the pipeline   |
| Diacritics Frequently Misspelled            | 846  | Diacritics Frequently Misspelled guidance   |
| Output Filename                             | 881  | Output Filename guidance                    |
| Document Information                        | 907  | Document Information guidance               |
| Audit Coverage                              | 969  | Coverage rendering                          |
| Project Inventory                           | 1004 | Project Inventory guidance                  |
| Glossary                                    | 1014 | Glossary guidance                           |
| Technology Stack                            | 1072 | Technology Stack guidance                   |
| Executive Summary                           | 1089 | Executive Summary guidance                  |
| Health Dashboard                            | 1113 | Health Dashboard guidance                   |
| Scorecard                                   | 1128 | Scorecard guidance                          |
| Scoring Rubrics                             | 1156 | Scoring Rubrics guidance                    |
| Delivery Practice                           | 1180 | Delivery and continuity rendering           |
| High-Level Observations                     | 1203 | High-Level Observations guidance            |
| Auditing Methodology                        | 1210 | Auditing Methodology guidance               |
| System Context                              | 1239 | System Context guidance                     |
| Software Bill of Materials                  | 1252 | SBOM section rendering                      |
| License Compliance                          | 1275 | License and IP section rendering            |
| Architectural Assessment                    | 1293 | Architectural Assessment guidance           |
| Architectural Subsections                   | 1300 | Architectural Subsections guidance          |
| Skill Definition Conformance                | 1316 | Skill Definition Conformance guidance       |
| Guidance Conformance                        | 1324 | Guidance Conformance guidance               |
| AI System Assessment                        | 1338 | AI System Assessment guidance               |
| Standards Conformance                       | 1349 | Standards Conformance guidance              |
| Requirements Conformance                    | 1370 | Requirements Conformance guidance           |
| Baseline Conformance                        | 1383 | Baseline Conformance guidance               |
| Structure Conformance                       | 1397 | Structure Conformance guidance              |
| Code Style                                  | 1414 | Code Style guidance                         |
| Reference Sources                           | 1445 | Reference Sources guidance                  |
| Strengths And What's Working                | 1455 | Strengths And What's Working guidance       |
| Technical Findings                          | 1461 | Technical Findings guidance                 |
| Technical Debt Register                     | 1521 | Technical Debt Register guidance            |
| Risk Register                               | 1535 | Risk Register guidance                      |
| Solution Comparison                         | 1556 | Solution Comparison guidance                |
| Remediation Roadmap                         | 1568 | Remediation Roadmap guidance                |
| Recommendation Classification               | 1591 | Recommendation Classification guidance      |
| Changes Since Previous Audit                | 1606 | Changes Since Previous Audit guidance       |
| Scope Exclusions                            | 1640 | Scope Exclusions guidance                   |
| Limitations And Unknowns                    | 1648 | Limitations And Unknowns guidance           |
| Follow-up Plan                              | 1662 | Follow-up Plan guidance                     |
| Further Verification                        | 1677 | Further Verification guidance               |
| Executed Evidence                           | 1689 | Executed Evidence guidance                  |
| Hunt Legacy Sections                        | 1702 | Hunt (legacy) Style Sections guidance       |
| Hunt Defect Sections                        | 1729 | Hunt Defect Sections guidance               |
| Brief Style Sections                        | 1775 | Brief Style Sections guidance               |
| Review (legacy) Style Sections              | 1834 | Review (legacy) Style Sections guidance     |
| Validation Protocol                         | 1870 | Validation Protocol guidance                |
| Threat Model                                | 1911 | Threat Model guidance                       |
| API Contract Conformance                    | 1924 | API Contract Conformance guidance           |
| API Compatibility And Versioning Discipline | 1933 | API Compatibility And Versioning guidance   |
| Evidence And Decision Terms                 | 1942 | Evidence And Decision Terms guidance        |
| Skill Definition Conformance Table          | 2001 | Skill Definition Conformance Table guidance |
| Structure Review                            | 2016 | Structure Review guidance                   |

Use the map to read the sections relevant to the task, unless the active procedure requires the whole file.

## Analysis And Rendering

Analysis runs in English regardless of the report language.

Evidence notes, finding drafts, partial conclusions, and assembled part files are written in English, and the report is rendered into Polish in a single pass that applies this file.

Reasoning in English keeps the analysis anchored to the English rules, rubrics, and fixed vocabularies in the rest of the skill, and a single render pass applies one terminology convention to the whole document.

A Polish-language request produces a file pair by default:
the canonical English report is written and validated first, then this file renders it into Polish, and both files ship in the same operation - `AUDIT-<rewizja>-EN.md` and `AUDIT-<rewizja>-PL.md`, per Output Filename and `principles/multilingual-output.md`.

Only an explicit "only the Polish report" scope produces the Polish file alone.

When the audited project establishes its own Polish terminology, for example a project glossary or Polish design documents, prefer those established forms over the defaults in this file and record the choice.

Direct quotes, code, configuration keys, file paths, identifiers, and record IDs are never translated.

Fixed report tokens - statuses, severities, and result markers - render in Polish per Status And Severity Vocabulary.

## Pair Skeleton

A report shipped as a language pair (`<stem>-<revision>-EN.md` plus `<stem>-<revision>-PL.md`) renders a fully Polish surface in the translation file: `##` and `###` section headings, `- **Label:**` field labels, Document Information row labels, summary-table headers, and status and verdict tokens all render per this file's canonical tables - `## Spis treści`, `## Słownik pojęć`, `- **Filar:**`, `Styl raportu`, `Zastosowany`, `OK`.

The English skeleton that remains is the declared set only:
register and evidence identifiers (`FND-SEC-001`, `EVD-022`, `PAR-1`), `###` glossary acronym and register subsections (`### FND`, `### SPI`, `### SLO (Service Level Objective)`), governed vocabulary declared English in the vocabulary tables, and code spans, file paths, commands, and identifiers, which stay verbatim.

`###` register block headings keep the `ID <translated title> (proj)` shape with no colon after the identifier - the identifier and project suffix are English, the title is Polish.

`](#anchor)` link targets follow the translated headings and become Polish slugs - `[CWE](#słownik-pojęć)`, `](#metodologia-audytu)`, `](#projekt-<name>)` - while targets inside English `###` glossary subsections stay English (`](#fnd)`, `](#rsk)`).

Anchor slugs are always lowercase - `#sbom`, `#stride` - never a literal uppercase form like `#SBOM`, and every internal link keeps its `#` prefix.

Editing a governed heading after links exist recomputes the slug - a renamed heading invalidates every link to it, so anchor targets are regenerated alongside the rename.

Every surface carrying a section name or governed phrase renders the canonical Polish form, not only headings - Contents link texts, coverage and inventory row labels, bold pseudo-headings, the document title, and section-name references inside prose and table cells.
A `Status` column and a `Werdykt` column carry different governed sets:
status cells render `OK` / `Częściowy` / `Niezaliczony` / `Nieznany` / `N/D`, verdict cells `Zaliczony` / `Częściowo` / `Niezaliczony` - `Pozytywny` and `Częściowy` never appear in a `Werdykt` column.

The ``Projekt ` <name> ` `` form renders `## Projekt ` <name> `` in the Polish file and ` ## Project `<name>`` in the English file - the governed project label translates like every other section name, and Contents entries and project-naming cells follow the same convention.

The `Projects` / `Projekty` row of the Document Information table is the one exception - it lists the bare project names as linked code spans, `[` name `](#projekt-name)` or `[` name `](#project-name)`, never `[Projekt ` name `]` or `[Project ` name `]`.

`check-translation.py` accepts sibling-matching English headings and labels via `--en` or an auto-detected `-EN` sibling.
`lint-polish.py` exempts the same surfaces on a pair file.

`map-translation.py --en` heading and identifier parity is the authoritative structural check for a pair - run it before the prose checks.
Every translated heading, label, and header must appear in this file's tables so the reverse map restores the English surface.

Pairs whose English forms collide on one Polish token - `Fail` / `Failed` or `Pass` / `Passed` mapping to the same declined token - resolve by column context:
the governed nouns table assigns `Failed` / `Passed` to `Werdykt` columns and `Fail` / `Pass` to `Status` / `Wynik` columns, and the reverse map keeps the first-declared pair.
`check-translation.py --en` compares each pair file against its English sibling and reports only failures the translation introduced. Anomalies identical in both files print as `INHERITED` notes.

## Status And Severity Vocabulary

Fixed report tokens render in Polish in the report body.

The English column in the tables below carries the report's rendered forms (`Pass`, `High`, `Not run`) - the canonical uppercase tokens stay in the vocabulary definitions.

The English forms remain the analysis and validation vocabulary - mechanical checks run on the English-mapped working copy.

Tokens that do not decline keep fixed label forms:

| English token              | Polish render                 |
|----------------------------|-------------------------------|
| `Pass`                     | `OK`                          |
| `Partial` / `Partially`    | `Częściowo`                   |
| `N/A`                      | `N/D`                         |
| `Error`                    | `Błąd`                        |
| `Excluded by scope`        | `Poza zakresem`               |
| `Out of scope`             | `Poza zakresem`               |
| `Not applicable`           | `Nie dotyczy`                 |
| `Not specified`            | `Nie podano`                  |
| `Insufficient information` | `Niewystarczające informacje` |
| `Severity:`                | `Ważność:`                    |
| `Score:`                   | `Wynik:`                      |
| `Observation`              | `Obserwacja`                  |
| `Concern`                  | `Zastrzeżenie`                |

`Observation` and `Concern` are the evidence/finding type tags:
`Obserwacja` records an independently re-derivable fact, `Zastrzeżenie` is a judgment built on observations - never `Wniosek`, which means conclusion.

In `- **Field:**` bullet lists they render title-cased `Obserwacja`/`Zastrzeżenie`.

The Due Diligence Coverage column named `Concern` keeps its separate rendering `Obszar ryzyka`, the two uses are not the same word's job.

Declinable values agree in gender with the noun their column header or `- **Field:**` label names.

The governed nouns are masculine `wynik`, `status`, `charakter odstępstwa`, `wpływ`, `wysiłek`, `priorytet`, and `poziom`, feminine `ważność`, `złożoność`, `pewność oceny`, `gotowość`, `zmiana`, `weryfikacja`, `klasa`, `ocena`, `zgodność`, and `licencja`, and neuter `prawdopodobieństwo`, `wykorzystanie podatności`, `ryzyko rezydualne`, `ryzyko licencyjne`, and `postanowienie`.

In a two-column key-value table the row label's head noun governs - `Poziom szczegółowości` takes `Szczegółowy` and `Gotowość` takes `Niegotowa`.

A header that names no declinable noun - `Bezpośredni/przechodni`, `Podstawa`, `Uwagi`, `Poprzedni`, `Bieżący` - defers to the row's subject noun, so a transition-table cell describing an `ustalenie` renders the neuter form `Otwarte` / `Nowe` / `Zamknięte` and a `Bezpośredni/przechodni` cell for a `zależność` renders `programistyczna`.

| English                  | Masculine                 | Feminine                  | Neuter                    |
|--------------------------|---------------------------|---------------------------|---------------------------|
| `Critical`               | Krytyczny                 | Krytyczna                 | Krytyczne                 |
| `High`                   | Wysoki                    | Wysoka                    | Wysokie                   |
| `Medium`                 | Średni                    | Średnia                   | Średnie                   |
| `Low`                    | Niski                     | Niska                     | Niskie                    |
| `Moderate`               | Umiarkowany               | Umiarkowana               | Umiarkowane               |
| `Passed`                 | Zaliczony                 | Zaliczona                 | Zaliczone                 |
| `Partial`                | Częściowy                 | Częściowa                 | Częściowe                 |
| `Fail`                   | Niezaliczony              | Niezaliczona              | Niezaliczone              |
| `Unknown`                | Nieznany                  | Nieznana                  | Nieznane                  |
| `Not run`                | Nieuruchomiony            | Nieuruchomiona            | Nieuruchomione            |
| `Not assessed`           | Nieoceniony               | Nieoceniona               | Nieocenione               |
| `Not inspected`          | Niezbadany                | Niezbadana                | Niezbadane                |
| `Not collected`          | Niezebrany                | Niezebrana                | Niezebrane                |
| `Undetermined`           | Nieokreślony              | Nieokreślona              | Nieokreślone              |
| `Covered`                | Objęty                    | Objęta                    | Objęte                    |
| `Not done`               | Niewykonany               | Niewykonana               | Niewykonane               |
| `Open`                   | Otwarty                   | Otwarta                   | Otwarte                   |
| `Closed`                 | Zamknięty                 | Zamknięta                 | Zamknięte                 |
| `In progress`            | Trwający                  | Trwająca                  | Trwające                  |
| `Resolved`               | Rozwiązany                | Rozwiązana                | Rozwiązane                |
| `Accepted`               | Zaakceptowany             | Zaakceptowana             | Zaakceptowane             |
| `Transferred`            | Przeniesiony              | Przeniesiona              | Przeniesione              |
| `Monitoring`             | Monitorowany              | Monitorowana              | Monitorowane              |
| `New`                    | Nowy                      | Nowa                      | Nowe                      |
| `Unchanged`              | Niezmieniony              | Niezmieniona              | Niezmienione              |
| `Reopened`               | Wznowiony                 | Wznowiona                 | Wznowione                 |
| `Verified` / `Inspected` | Zweryfikowany             | Zweryfikowana             | Zweryfikowane             |
| `Confirmed`              | Potwierdzony              | Potwierdzona              | Potwierdzone              |
| `Reported`               | Zadeklarowany             | Zadeklarowana             | Zadeklarowane             |
| `Inferred`               | Wniosekowany              | Wniosekowana              | Wniosekowane              |
| `Applied`                | Zastosowany               | Zastosowana               | Zastosowane               |
| `Ready`                  | Gotowy                    | Gotowa                    | Gotowe                    |
| `Not ready`              | Niegotowy                 | Niegotowa                 | Niegotowe                 |
| `Pending evidence`       | Oczekujący                | Oczekująca                | Oczekujące                |
| `Recommended`            | Zalecany                  | Zalecana                  | Zalecane                  |
| `Optional`               | Opcjonalny                | Opcjonalna                | Opcjonalne                |
| `Not recommended`        | Niezalecany               | Niezalecana               | Niezalecane               |
| `Theoretical`            | Teoretyczny               | Teoretyczna               | Teoretyczne               |
| `Static-confirmed`       | Potwierdzony statycznie   | Potwierdzona statycznie   | Potwierdzone statycznie   |
| `Dynamically-verified`   | Zweryfikowany dynamicznie | Zweryfikowana dynamicznie | Zweryfikowane dynamicznie |
| `Deliberate`             | Świadomy                  | Świadoma                  | Świadome                  |
| `Blocked`                | Zablokowany               | Zablokowana               | Zablokowane               |
| `Skipped`                | Pominięty                 | Pominięta                 | Pominięte                 |
| `Planned`                | Zaplanowany               | Zaplanowana               | Zaplanowane               |
| `Unresolved`             | Nierozstrzygnięty         | Nierozstrzygnięta         | Nierozstrzygnięte         |
| `Still open`             | Nadal otwarty             | Nadal otwarta             | Nadal otwarte             |
| `Deferred`               | Odroczony                 | Odroczona                 | Odroczone                 |
| `Reclassified`           | Przeklasyfikowany         | Przeklasyfikowana         | Przeklasyfikowane         |
| `Retired`                | Wycofany                  | Wycofana                  | Wycofane                  |
| `Reopened`               | Ponownie otwarty          | Ponownie otwarta          | Ponownie otwarte          |

Token columns (`Wynik`, `Status`, `Zmiana`, `Weryfikacja`, `Ważność`, `Wpływ`, `Prawdopodobieństwo`, `Klasa`, `Ocena`, `Gotowość`, `Pewność oceny`, `Charakter odstępstwa`) and token-definition tables use the agreed title-case form - the first letter uppercase, the rest lowercase.

All-caps Polish words never appear in report cells: Polish reads them as shouted abbreviations, so `WYSOKA`, `TEORETYCZNE`, or `WNIOSEK` are always wrong.

Only true abbreviations stay uppercase: `OK`, `N/D`.

`scripts/lint-polish.py` flags all-caps Polish token forms as errors.

Every governed token a vocabulary paragraph names also appears as a row in the two-column or gendered tables on this page - a prose-only declaration never inverts under `map-translation.py`, and the mapped copy fails validation on the unmapped token.

A token-column cell is one word - only the indeclinable phrase tokens (`Częściowo`, `Poza zakresem`, `Nie dotyczy`, `Niewystarczające informacje`) run longer.

In `- **Field:**` bullet lists, values keep title case consistent with neighboring values, for example `Ważność: Wysoka` next to `Status: Otwarty` - never `Niskie` next to `Otwarty`.

Running prose cites a token as a bold declined lowercase word - `ustalenia o ważności **wysokiej**`, `gotowość oceniona jako **niegotowa**`, `wynik **nieokreślony**`.

Narrative table cells use natural sentence case - `sześć ustaleń wysokich`.

A `Wynik` / `Result` column draws its values only from `OK`, `Częściowy`, `Niezaliczony`, `Nieznany`, `N/D`, `Brak`, `Nie podano`, `Nieuruchomiony`, `Nieoceniony`, `Niezbadany`, `Poza zakresem`, `Zastosowany`, `Zweryfikowany`, `Zadeklarowany`, `Wniosekowany`, and the numeric or star forms the selected scale defines.

The `Status` column carries lifecycle states - `Otwarty`, `Zamknięty`, `OK`, `Trwający`, `Rozwiązany`, `Zaakceptowany`, `Przeniesiony`, `Monitorowany` - and coverage states `Objęty`, `Częściowo`, `Niewykonany`, `Nie dotyczy`.

The `Zmiana` column carries only movement since the previous audit: `Nowa`, `Niezmieniona`, `Wznowiona`, `Zamknięta`.

The `Status` and `Zmiana` columns never share values on the same row beyond the deliberate `Zamknięty` / `Zamknięta` overlap.

The `Weryfikacja` state column carries `Zweryfikowana`, `Potwierdzona`, or `Zadeklarowana` and stays empty for a `Nowa` finding.

The `Klasa` column carries `Zalecana`, `Opcjonalna`, or `Niezalecana`, the `Ocena` column carries `OK`, `Częściowo`, `Niezaliczona`, or `N/D`, and the `Gotowość` column and `Gotowość` key-value rows carry `Gotowa`, `Niegotowa`, `Oczekująca`, or `Nieoceniona`.

The `Charakter odstępstwa` bullet values are `Brak udokumentowanego uzasadnienia`, `Świadomy - udokumentowana decyzja`, `Nieokreślony`, or `N/D`.

Reports written before this revision carried neuter fixed forms (`Otwarte`, `Nowe`, `Niezaliczone`) and all-caps agreed forms (`WYSOKA`, `NIEZALICZONE`) in governed columns - a re-audit reads all of them.

Record identifiers (`FND-001`, `EVD-042`, `RSK-010`), priority codes (`P1` - `P4`), `CWE-####`, CVSS vectors, commands, and anything inside verbatim evidence stay unchanged.

When the `1-5` or `1-3` numeric scale is selected, use `Wynik: X/5` or `Wynik: X/3`.

When `5 stars` or `3 stars` is selected, use `Wynik:` followed by the unchanged star bar.

## Fixed Vocabulary Values

Descriptive values are rendered in Polish and agree in gender with the noun they describe: `wpływ`, `wysiłek`, and `priorytet` take `Wysoki` / `Średni` / `Niski`, `złożoność` and `ważność` take `Wysoka` / `Średnia` / `Niska`, `prawdopodobieństwo` and `ryzyko` take `Wysokie` / `Średnie` / `Niskie`.

| English                          | Polish                                   |
|----------------------------------|------------------------------------------|
| `Detailed`                       | `Szczegółowy`                            |
| `Standard`                       | `Standardowy`                            |
| `Brief`                          | `Skrócony`                               |
| `5 stars`                        | `5 gwiazd`                               |
| `3 stars`                        | `3 gwiazdy`                              |
| `Stars` (prompt option)          | `Gwiazdy`                                |
| `Enabled`                        | `Włączony` or `Aktywny`                  |
| `Error`                          | `Błąd`                                   |
| `Disabled`                       | `Wyłączony`                              |
| `Prototype`                      | `Prototyp`                               |
| `Early development`              | `Wczesny rozwój`                         |
| `Pre-production`                 | `Etap przedprodukcyjny`                  |
| `Production-ready`               | `Gotowość produkcyjna`                   |
| `Undetermined`                   | `Nieokreślony`                           |
| `Ready`                          | `Gotowy`                                 |
| `Not ready`                      | `Niegotowy`                              |
| `Pending evidence`               | `Oczekujące`                             |
| `Not assessed`                   | `Nieoceniony`                            |
| `Full`                           | `Pełna`                                  |
| `Partial`                        | `Częściowa`                              |
| `None`                           | `Brak`                                   |
| `Not applicable`                 | `nie dotyczy`                            |
| `source-only`                    | `wyłącznie na podstawie kodu źródłowego` |
| `executed-readonly`              | `wykonanie tylko do odczytu`             |
| `executed-commands`              | `wykonanie zleconych poleceń`            |
| `audit` (report style)           | `audyt`                                  |
| `audit (legacy)` (report style)  | `audyt (legacy)`                         |
| `hunt` (report style)            | `Usterki`                                |
| `hunt (legacy)` (report style)   | `polowanie na usterki (legacy)`          |
| `brief` (report style)           | `skrót`                                  |
| `review (legacy)` (report style) | `przegląd`                               |
| `Source` (evidence level)        | `Źródło`                                 |
| `Model` (evidence level)         | `Model`                                  |
| `App` (evidence level)           | `Aplikacja`                              |
| `Deployed` (evidence level)      | `Wdrożenie`                              |
| `Unknown` (evidence level)       | `Nieznany`                               |
| `Internal` (breaking change)     | `wewnętrzne`                             |
| `Public API` (breaking change)   | `publiczne API`                          |
| `engineering improvement`        | `doskonalenie inżynieryjne`              |
| `production readiness`           | `gotowość produkcyjna`                   |
| `technical due diligence`        | `due diligence`                          |
| `No documented rationale`        | `Brak udokumentowanego uzasadnienia`     |
| `Deliberate - recorded decision` | `Świadome - udokumentowana decyzja`      |
| `New`                            | `Nowe`                                   |
| `Unchanged`                      | `Niezmienione`                           |
| `Reopened`                       | `Wznowione`                              |
| `Closed`                         | `Zamknięte`                              |
| `Confirmed`                      | `Potwierdzone`                           |

Numeric scales `1-10`, `1-5`, and `1-3` stay unchanged.

Renaming a report-style token or its filename stem ripples through every surface that names it: this table, the style-name mentions and stem paragraphs in this file, the process documents (`audit-intake`, `parameter-phase`, `report-format`, the style's `*-style.md`), `scripts/lint-polish.py`'s caps-token keep-list, and `evals/evals.json`. An eval written against the contract a style name used to carry is repointed to the legacy style name or rewritten, and the renamed display value still needs its row here so the mapped copy reads the English style name.

## Terminology

The dictionary maps recurring English technical terms to their preferred Polish forms.

Entries with two forms separated by `/` are context-dependent, pick the form that fits the sentence rather than always translating the same English word identically.

| English                                | Polish                                                                      |
|----------------------------------------|-----------------------------------------------------------------------------|
| AI-assisted development workflow       | proces wytwarzania oprogramowania wspomagany przez AI                       |
| absence assessment                     | charakter odstępstwa                                                        |
| access token                           | token dostępu                                                               |
| action                                 | działanie                                                                   |
| API contract validation                | kontrola poprawności kontraktu API                                          |
| attack path                            | ścieżka ataku                                                               |
| attack surface                         | powierzchnia ataku                                                          |
| assurance                              | zapewnienie                                                                 |
| attribution                            | przypisanie autorstwa                                                       |
| authoritative source                   | źródło autorytatywne                                                        |
| automated compliance check/enforcement | automatyczna weryfikacja zgodności                                          |
| automated enforcement                  | automatyczne egzekwowanie reguł                                             |
| baseline                               | wartość bazowa / lista zaakceptowanych odchyleń                             |
| backup restore                         | odtworzenie z kopii zapasowej                                               |
| backup restore test                    | test odtwarzania kopii zapasowej                                            |
| backup retention                       | retencja kopii zapasowych                                                   |
| build                                  | proces budowania                                                            |
| build artifact                         | artefakt wynikowy / artefakt wdrożeniowy                                    |
| build job                              | zadanie budowania                                                           |
| build reproducibility                  | powtarzalność procesu budowania                                             |
| bus factor                             | bus factor (ryzyko koncentracji wiedzy)                                     |
| carries / ships / contains             | zawiera / ma / jest obarczony (niepewnością, kosztem)                       |
| change document                        | dokument zmiany                                                             |
| change review                          | przegląd zmian                                                              |
| code provenance                        | pochodzenie kodu                                                            |
| code provenance traceability           | identyfikowalność pochodzenia kodu                                          |
| commit                                 | zatwierdzenie                                                               |
| Common Weakness Enumeration            | klasyfikacja typowych błędów bezpieczeństwa oprogramowania                  |
| concern (evidence/finding tag)         | zastrzeżenie (never `wniosek` - that means conclusion)                      |
| control execution                      | kontrola dynamiczna                                                         |
| contract test                          | test zgodności kontraktu / test kontraktowy                                 |
| contract/implementation mismatch       | rozbieżność między kontraktem a implementacją                               |
| copyleft                               | copyleft (nie tłumaczyć)                                                    |
| credentials                            | poświadczenia                                                               |
| deadline                               | termin                                                                      |
| demo credentials                       | poświadczenia demonstracyjne                                                |
| delivery practice                      | praktyka dostarczania                                                       |
| decision                               | decyzja                                                                     |
| dependency analysis                    | analiza zależności                                                          |
| dependency vulnerability scanning      | analiza podatności zależności / skanowanie podatności zależności            |
| deploy                                 | wdrażać                                                                     |
| deployability                          | zdolność do wdrażania                                                       |
| deployment                             | wdrożenie                                                                   |
| deployment gate                        | warunek dopuszczenia do wdrożenia                                           |
| deployment job                         | zadanie wdrożeniowe                                                         |
| documentation drift                    | rozbieżność dokumentacji ze stanem systemu / dezaktualizacja                |
| embedded repository                    | dołączone repozytorium / repozytorium dołączone                             |
| endpoint                               | punkt końcowy / endpoint                                                    |
| error-report intake                    | przyjęcie raportów błędów                                                   |
| evidence                               | informacje ustalone na podstawie repozytorium / dowód                       |
| evidence register                      | rejestr dowodów audytowych                                                  |
| exemption                              | pominięcie                                                                  |
| exploitability narrative               | narracja wykorzystania podatności                                           |
| fail-closed                            | odmowa dostępu / zamknięcie w przypadku błędu                               |
| fail-fast                              | natychmiastowe przerwanie przy błędzie                                      |
| fallback                               | mechanizm awaryjny / obsługa zastępcza                                      |
| finding                                | ustalenie                                                                   |
| guard                                  | mechanizm ochronny                                                          |
| handler                                | handler / procedura obsługi                                                 |
| hardened                               | wzmocniony / wzmocniona / wzmocnione                                        |
| hardening                              | zabezpieczenia                                                              |
| host key pinning                       | przypięcie klucza hosta                                                     |
| installation package                   | pakiet instalacyjny                                                         |
| inventory                              | wykaz                                                                       |
| join                                   | łączenie                                                                    |
| key-person risk                        | ryzyko koncentracji kompetencji                                             |
| layering                               | podział na warstwy                                                          |
| lean / slim (pliku, dokumentu)         | mały                                                                        |
| license compliance                     | zgodność licencyjna                                                         |
| likelihood                             | prawdopodobieństwo                                                          |
| lockfile                               | plik blokady zależności                                                     |
| lookup                                 | wyszukiwanie                                                                |
| maintainability                        | utrzymywalność                                                              |
| materialized risk                      | ryzyko się zrealizowało                                                     |
| manual deployment gate                 | ręczne zatwierdzenie wdrożenia                                              |
| maturity level                         | poziom dojrzałości                                                          |
| member (instancji, workspace)          | składnik                                                                    |
| membership                             | przynależność (do instancji)                                                |
| merge                                  | włączenie do gałęzi / scalenie                                              |
| merge request / pull request           | żądanie włączenia zmian                                                     |
| mitigation                             | środek ograniczający ryzyko                                                 |
| mismatch                               | rozbieżność / niezgodność                                                   |
| network surface                        | powierzchnia ataku dostępna przez sieć                                      |
| non-conformity / gap                   | niezgodność / luka                                                          |
| observability                          | obserwowalność                                                              |
| observation                            | obserwacja                                                                  |
| parity                                 | zgodność / równoważność                                                     |
| path canonicalization / canonicalize   | normalizacja ścieżek / normalizować                                         |
| path traversal                         | manipulacja ścieżką                                                         |
| operational readiness                  | gotowość operacyjna                                                         |
| operational security                   | bezpieczeństwo operacyjne                                                   |
| owner                                  | właściciel                                                                  |
| package                                | pakiet                                                                      |
| pipeline / CI pipeline                 | proces / proces CI / proces CI/CD                                           |
| prefetch                               | wstępne pobranie / pobranie                                                 |
| pre-production                         | etap przedprodukcyjny / środowisko przedprodukcyjne                         |
| production / prod                      | środowisko produkcyjne                                                      |
| promise (JavaScript)                   | Promise (nie tłumaczyć)                                                     |
| re-audit                               | ponowny audyt                                                               |
| production-ready                       | gotowość produkcyjna                                                        |
| public error-report intake             | publiczny punkt przyjęcia raportów błędów                                   |
| quality gate                           | kryterium jakości / warunek jakości                                         |
| rate limiting                          | ograniczenie częstotliwości żądań                                           |
| recommendation                         | zalecenie / zalecenie naprawcze                                             |
| recommendation classification          | klasyfikacja zaleceń                                                        |
| refresh token                          | token odświeżania                                                           |
| remediation                            | działanie naprawcze                                                         |
| remediation plan                       | działania naprawcze                                                         |
| reproducible build                     | powtarzalny proces budowania                                                |
| residual risk                          | ryzyko rezydualne                                                           |
| resolve                                | ustalić (lokalizacja, wartość) / rozstrzygnąć (spór) / usunąć (diagnostyka) |
| reuse detection                        | wykrywanie ponownego użycia tokenu                                          |
| review                                 | przegląd                                                                    |
| risk register                          | rejestr ryzyk                                                               |
| root cause                             | przyczyna źródłowa                                                          |
| routing                                | kierowanie                                                                  |
| runtime                                | środowisko uruchomieniowe                                                   |
| runtime scope                          | zakres uruchomieniowy                                                       |
| scalability                            | skalowalność                                                                |
| scorecard                              | karta oceny                                                                 |
| seam (testability)                     | punkt podstawienia                                                          |
| security control                       | środek bezpieczeństwa / mechanizm kontrolny                                 |
| sign-off                               | zatwierdzenie / akceptacja formalna                                         |
| seed data                              | dane inicjalizacyjne                                                        |
| seeding                                | inicjalizacja danych                                                        |
| seeding mechanism                      | mechanizm inicjalizacji danych                                              |
| severity                               | waga                                                                        |
| Software Bill of Materials             | składniki oprogramowania                                                    |
| source of truth                        | źródło prawdy                                                               |
| source-only                            | wyłącznie na podstawie kodu źródłowego                                      |
| stakeholder                            | interesariusz                                                               |
| static handler                         | statyczny handler                                                           |
| status                                 | status                                                                      |
| surface area of code                   | zakres kodu                                                                 |
| suppressed (advisory)                  | pominięty / pominięta / pominięte                                           |
| testability                            | testowalność                                                                |
| test inventory                         | rozbudowany zakres testów                                                   |
| threat                                 | zagrożenie                                                                  |
| threat model                           | model zagrożeń                                                              |
| tiny                                   | drobny                                                                      |
| TLS termination                        | terminacja TLS / zakończenie połączenia TLS                                 |
| token reuse                            | ponowne użycie tokenu                                                       |
| toolchain                              | łańcuch narzędzi                                                            |
| trade-off                              | kompromis                                                                   |
| triage                                 | przegląd i klasyfikacja                                                     |
| trust boundary                         | granica zaufania                                                            |
| unauthenticated                        | bez uwierzytelnienia                                                        |
| verdict                                | werdykt                                                                     |
| verified in sources                    | zweryfikowany w repozytorium                                                |
| version drift                          | rozbieżność wersji / niespójność wersjonowania                              |
| version pinning                        | zamrożenie wersji                                                           |
| visual designer                        | projektowanie wizualne                                                      |
| vulnerability                          | podatność                                                                   |
| vulnerability assessment               | ocena podatności                                                            |
| vulnerability triage                   | weryfikacja i klasyfikacja podatności                                       |
| weakness                               | błąd bezpieczeństwa / podatność bezpieczeństwa                              |
| weakness classification                | klasyfikacja błędów bezpieczeństwa                                          |
| weight                                 | waga                                                                        |
| workflow                               | przepływ pracy / proces                                                     |

## Calque And Style Replacements

This table is machine-readable - `scripts/lint-polish.py` parses it and flags every `Instead of` form it finds in Polish report output.

Keep entries as single words or short fixed phrases the checker can match literally.

| Instead of                                                                                                              | Use                                                 | Note                                                                                                                                                                                                 |
|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| rozjazd                                                                                                                 | rozbieżność / niezgodność                           | calque of English drift/mismatch                                                                                                                                                                     |
| dryf dokumentacji                                                                                                       | dezaktualizacja dokumentacji                        | drift is `narastająca rozbieżność` elsewhere                                                                                                                                                         |
| dryf                                                                                                                    | narastająca rozbieżność / odchylenie                | context-dependent                                                                                                                                                                                    |
| baseline                                                                                                                | wartość bazowa / lista zaakceptowanych odchyleń     | spell out or keep English only in tool output                                                                                                                                                        |
| brama                                                                                                                   | warunek / kontrola blokująca                        | `gate`, `quality gate`, `lint gate`                                                                                                                                                                  |
| bramka                                                                                                                  | warunek / kontrola blokująca                        | same calque, diminutive                                                                                                                                                                              |
| martwa brama                                                                                                            | nieskuteczna kontrola                               | dead gate                                                                                                                                                                                            |
| strażnik                                                                                                                | mechanizm ochronny                                  | guard                                                                                                                                                                                                |
| triaż                                                                                                                   | przegląd i klasyfikacja                             | vulnerability triage                                                                                                                                                                                 |
| parzystość                                                                                                              | zgodność / równoważność                             | parity is not parzystość                                                                                                                                                                             |
| paritet                                                                                                                 | zgodność / równoważność                             | parity is not paritet                                                                                                                                                                                |
| powierzchnia kodu                                                                                                       | zakres kodu                                         | surface area of code                                                                                                                                                                                 |
| powierzchnia sieci                                                                                                      | powierzchnia ataku dostępna przez sieć              | network surface                                                                                                                                                                                      |
| kontrola wykonawcza                                                                                                     | kontrola dynamiczna                                 | control execution                                                                                                                                                                                    |
| zmaterializowane ryzyko                                                                                                 | ryzyko się zrealizowało                             | name the concrete effect where possible                                                                                                                                                              |
| czynnik autobusowy                                                                                                      | bus factor (ryzyko koncentracji wiedzy)             | gloss at first use, then `bus factor`                                                                                                                                                                |
| commit                                                                                                                  | zatwierdzenie                                       | not a loanword - Terminology entry, code spans and commands stay verbatim                                                                                                                            |
| commitowany                                                                                                             | zatwierdzony / dodany do repozytorium               | jargon derivative - use the Terminology entry or a description                                                                                                                                       |
| onboardowanie                                                                                                           | wdrażanie nowych osób / wprowadzenie                | onboarding                                                                                                                                                                                           |
| progresywne ujawnianie                                                                                                  | stopniowe ujawnianie                                | progressive disclosure                                                                                                                                                                               |
| wielorazowy                                                                                                             | wielokrotnego użytku                                | reusable                                                                                                                                                                                             |
| linkowanych                                                                                                             | połączonych / powiązanych                           | linked                                                                                                                                                                                               |
| multi-agentowy                                                                                                          | wieloagentowy                                       | multi-agent                                                                                                                                                                                          |
| dostawczone                                                                                                             | dostarczone                                         | misspelling of dostarczone                                                                                                                                                                           |
| wydawniczy                                                                                                              | wydaniowy                                           | release lifecycle, not publishing                                                                                                                                                                    |
| siostrzana gałąź                                                                                                        | pozostała gałąź / gałąź równoległa                  | sibling branch                                                                                                                                                                                       |
| siostrzany                                                                                                              | pozostały / równoległy                              | sibling                                                                                                                                                                                              |
| konsumowana                                                                                                             | używana / pobierana                                 | consumed                                                                                                                                                                                             |
| zaadresować                                                                                                             | rozwiązać / uwzględnić                              | address an issue                                                                                                                                                                                     |
| celują w                                                                                                                | kierują do / dotyczą                                | aim at                                                                                                                                                                                               |
| kosztują kontekst                                                                                                       | zajmują kontekst / zużywają kontekst                | cost context                                                                                                                                                                                         |
| przypięty (wersja)                                                                                                      | zamrożony (wersja)                                  | `przypięcie` is reserved for host keys                                                                                                                                                               |
| nieprzypięty toolchain                                                                                                  | nieustalona wersja środowiska                       | unpinned toolchain                                                                                                                                                                                   |
| pod                                                                                                                     | poniżej / w ramach / zgodnie z                      | `under` calque: `pod nagłówkiem` -> `w sekcji`                                                                                                                                                       |
| plus (spójnik)                                                                                                          | oraz / a także                                      | `plus` never joins Polish clauses                                                                                                                                                                    |
| deweloper                                                                                                               | programista                                         | `deweloper` means a construction developer - a software developer is a `programista`                                                                                                                 |
| deweloperski / deweloperska / deweloperskie                                                                             | programistyczny / programistyczna / programistyczne | the software adjective is `programistyczny`, never `deweloperski`                                                                                                                                    |
| deweloperską / deweloperskiej                                                                                           | programistyczną / programistycznej                  | declined forms of the same calque                                                                                                                                                                    |
| software engineer                                                                                                       | inżynier oprogramowania                             | a `software engineer` renders `inżynier oprogramowania`, not `deweloper`                                                                                                                             |
| per (przyimek)                                                                                                          | dla każdego / na                                    | `per project` -> `dla każdego projektu`                                                                                                                                                              |
| niesie (cecha, zawartość)                                                                                               | zawiera / ma / wnosi / powoduje                     | carrying is physical - contents take `zawiera`/`ma` (`rekord zawiera pola`, `obraz zawiera Chromium`), a burden takes `obarczony` (`obarczony niepewnością`), a carried-in effect `wnosi`/`powoduje` |
| koniec API / końce API / końca API                                                                                      | punkt końcowy                                       | `endpoint` - `koniec` means the end of a thing                                                                                                                                                       |
| członek / członka / członkowi / członkiem / członku / członkowie / członków / członkom / członkami / członkach          | składnik                                            | member of an instance or workspace - a person's team role stays `członek`                                                                                                                            |
| członkostwo                                                                                                             | przynależność                                       | membership in an instance or workspace                                                                                                                                                               |
| inwentarz                                                                                                               | wykaz                                               | a file or component census - `inwentarz` is livestock or physical stock                                                                                                                              |
| zwolnienie / zwolniony                                                                                                  | pominięcie / pominięty                              | an exemption or suppressed item - `zwolnienie` reads as release from a duty                                                                                                                          |
| wyciszenie / wyciszone / wyciszony                                                                                      | pominięcie / pominięte                              | advisory suppression - `wyciszenie` belongs to literal alert muting                                                                                                                                  |
| warstwowość                                                                                                             | podział na warstwy                                  | layering                                                                                                                                                                                             |
| dotyka                                                                                                                  | dotyczy / zmienia                                   | touches                                                                                                                                                                                              |
| zyskuje                                                                                                                 | zostaje wzbogacony o / otrzymuje                    | gains                                                                                                                                                                                                |
| właściciel dokumentu / właściciela dokumentu / właściciele dokumentów / właścicieli dokumentów / właścicielem dokumentu | dokument nadrzędny                                  | owner of a document - contract roles such as `Właściciel weryfikacji` stay untouched                                                                                                                 |
| mieszkają                                                                                                               | znajdują się / są umieszczone                       | files do not live                                                                                                                                                                                    |
| żyje (plik)                                                                                                             | znajduje się                                        | same personification                                                                                                                                                                                 |
| lustro                                                                                                                  | kopia struktury / kopia                             | mirror                                                                                                                                                                                               |
| ładunek                                                                                                                 | zawartość / blok danych                             | payload                                                                                                                                                                                              |
| zakotwiczone                                                                                                            | osadzone / utrwalone                                | anchored                                                                                                                                                                                             |
| wyposażenie                                                                                                             | zawartość / skład                                   | files are not equipped                                                                                                                                                                               |
| rekursują                                                                                                               | przechodzą rekurencyjnie / schodzą rekurencyjnie    | recurse                                                                                                                                                                                              |
| rozstrzygnięta lokalizacja                                                                                              | ustalona lokalizacja                                | calque of resolved location                                                                                                                                                                          |
| zastany                                                                                                                 | istniejący wcześniej / odziedziczony                | pre-existing                                                                                                                                                                                         |
| delta kodowa                                                                                                            | zakres zmian w kodzie                               | code delta                                                                                                                                                                                           |
| rozdzielczy (rzeczownik)                                                                                                | plik kierujący                                      | router file                                                                                                                                                                                          |
| paczka                                                                                                                  | pakiet                                              | package                                                                                                                                                                                              |
| joiny                                                                                                                   | łączenia                                            | joins                                                                                                                                                                                                |
| lookupy                                                                                                                 | wyszukiwania                                        | lookups                                                                                                                                                                                              |
| tylko, gdy                                                                                                              | tylko wtedy, gdy                                    | syntax                                                                                                                                                                                               |
| w. (skrót wierszy)                                                                                                      | wiersze / linie                                     | no `w.` abbreviation                                                                                                                                                                                 |
| potok                                                                                                                   | proces / proces CI                                  | pipeline                                                                                                                                                                                             |
| deployować                                                                                                              | wdrażać                                             | deploy                                                                                                                                                                                               |
| requestować                                                                                                             | zgłaszać                                            | request                                                                                                                                                                                              |
| fixować                                                                                                                 | poprawiać                                           | fix                                                                                                                                                                                                  |
| kastomizacja                                                                                                            | dostosowanie                                        | customization                                                                                                                                                                                        |
| stakeholderzy                                                                                                           | interesariusze                                      | stakeholders                                                                                                                                                                                         |
| ownerzy biznesowi                                                                                                       | właściciele biznesowi                               | business owners                                                                                                                                                                                      |
| status report                                                                                                           | raport o statusie                                   |                                                                                                                                                                                                      |
| meeting minutes                                                                                                         | protokół zebrania                                   |                                                                                                                                                                                                      |
| dane skrapane                                                                                                           | dane skrapowane                                     | scraped data                                                                                                                                                                                         |
| usankcjonować                                                                                                           | sankcjonować / formalizować                         | misspelling                                                                                                                                                                                          |
| prozatorski                                                                                                             | opisowy / narracyjny                                | prosaic                                                                                                                                                                                              |
| tier                                                                                                                    | poziom                                              | exploitability tier                                                                                                                                                                                  |
| drift                                                                                                                   | rozbieżność / dezaktualizacja                       | English word inside Polish prose                                                                                                                                                                     |
| uplok                                                                                                                   | wgrywanie / przesyłanie                             | misspelled `upload`                                                                                                                                                                                  |
| upload                                                                                                                  | wgrywanie / przesyłanie                             | upload to a remote store                                                                                                                                                                             |
| seed                                                                                                                    | dane inicjalizacyjne / wpis inicjalizacyjny         | seed data, seeded account                                                                                                                                                                            |
| fallback                                                                                                                | mechanizm awaryjny / obsługa zastępcza              | bare noun - `fallbackData` in code stays verbatim                                                                                                                                                    |
| pipeline                                                                                                                | proces CI / proces                                  | bare noun - a job name in code stays verbatim                                                                                                                                                        |
| konsumuj                                                                                                                | używają / pobierają                                 | consume                                                                                                                                                                                              |
| skanery podatności                                                                                                      | skanowanie podatności                               | the unrun activity, not the tools                                                                                                                                                                    |
| skanerów podatności                                                                                                     | skanowania podatności                               | same phrase, genitive                                                                                                                                                                                |
| stem                                                                                                                    | podstawa nazwy pliku                                | filename stem, for example in the delivery prompt                                                                                                                                                    |
| traversowanie                                                                                                           | manipulacja ścieżką                                 | path traversal                                                                                                                                                                                       |
| traversowania                                                                                                           | manipulacji ścieżką                                 | path traversal, genitive                                                                                                                                                                             |
| kanonikalizacja                                                                                                         | normalizacja ścieżek                                | path canonicalization                                                                                                                                                                                |
| kanonikalizować                                                                                                         | normalizować                                        | canonicalize - `kanoniczny` stays as the adjective                                                                                                                                                   |
| hartowanie                                                                                                              | zabezpieczenia                                      | hardening                                                                                                                                                                                            |
| hartowania                                                                                                              | zabezpieczeń                                        | hardening, genitive                                                                                                                                                                                  |
| utwardzenie                                                                                                             | zabezpieczenia                                      | hardening noun                                                                                                                                                                                       |
| utwardzanie                                                                                                             | zabezpieczenia                                      | hardening noun                                                                                                                                                                                       |
| utwardzony                                                                                                              | wzmocniony / wzmocniona / wzmocnione                | hardened adjective                                                                                                                                                                                   |
| wzmocnienie                                                                                                             | zabezpieczenia                                      | hardening noun - the adjective is `wzmocniony/-a`                                                                                                                                                    |
| szew podstawienia                                                                                                       | punkt podstawienia                                  | seam                                                                                                                                                                                                 |
| szew                                                                                                                    | punkt podstawienia                                  | seam in the testability sense                                                                                                                                                                        |
| szwy                                                                                                                    | punkty podstawienia                                 | seams, plural                                                                                                                                                                                        |
| statyczne procedury                                                                                                     | statyczne handlery                                  | static handlers                                                                                                                                                                                      |
| statycznych procedur                                                                                                    | statycznych handlerów                               | static handlers, genitive                                                                                                                                                                            |
| przemierzona lokalizacja                                                                                                | lokalizacja wskazana przez ścieżkę                  | traversed location                                                                                                                                                                                   |
| chud                                                                                                                    | mały / drobny                                       | slim/lean file or document is `mały`, tiny is `drobny` - stem covers every inflection of `chudy`                                                                                                     |
| ustny                                                                                                                   | udokumentowany / nieudokumentowany                  | a verbal claim is not evidence - name the documentation state                                                                                                                                        |
| w około                                                                                                                 | przez / dokładna liczba                             | ungrammatical hedge - an evidence count renders exact                                                                                                                                                |
| niniejszy                                                                                                               | ten                                                 | report self-reference is `Ten raport`, never `Niniejszy raport`                                                                                                                                      |
| migawka                                                                                                                 | zatwierdzenie / zmiana                              | a code snapshot is `przy zatwierdzeniu` or `przy zmianie`                                                                                                                                            |
| dozwolonego użycia                                                                                                      | użycia                                              | `produkcyjny profil użycia`, never `profil dozwolonego użycia`                                                                                                                                       |
| rejestr dowodów wykonanych                                                                                              | wykonane czynności                                  | section name                                                                                                                                                                                         |
| ślady ścieżek funkcjonalnych                                                                                            | ścieżki funkcjonalne                                | section name                                                                                                                                                                                         |
| zestawienie składników oprogramowania                                                                                   | składniki oprogramowania                            | section name and `SBOM` gloss                                                                                                                                                                        |
| praktyka dostarczania i ciągłość zespołu                                                                                | dostarczanie i ciągłość                             | section name                                                                                                                                                                                         |

### Sanctioned Idioms

This table is machine-readable - `scripts/lint-polish.py` masks every `Allowed phrase` before the calque check, so the fixed idioms below do not fire the `pod` stem or other calque rules.

| Allowed phrase    | Covers                                                    |
|-------------------|-----------------------------------------------------------|
| pod względem      | `pod` - `with regard to`, a fixed Polish idiom            |
| pod kątem         | `pod` - `in terms of`, `with regard to`                   |
| pod adresem       | `pod` - `at (address)`                                    |
| pod presją        | `pod` - `under pressure`                                  |
| pod uwagę         | `pod` - `take into account`                               |
| pod lupą          | `pod` - `under review`, `under scrutiny`                  |
| brama lint/format | `brama` - the Terminology rendering of `Lint/format gate` |

### Canonical Names Kept Verbatim

This table is machine-readable - `scripts/lint-polish.py` masks every `Canonical name` before the calque check, so stems such as `request` do not fire inside these names.

External-taxonomy names not listed here (CWE titles, OWASP names, RFC titles) stay wrapped in backticks instead.

| Canonical name              | Reason                         |
|-----------------------------|--------------------------------|
| Request for Comments        | RFC expansion, verbatim        |
| Cross-Site Request Forgery  | CWE-352 title, verbatim        |
| Server-Side Request Forgery | OWASP A10 name, verbatim       |
| pull request                | canonical version-control term |
| merge request               | canonical version-control term |
| Conventional Commits        | proper name, verbatim          |

## Parameter Prompts

The Parameter Configuration questions are asked in Polish when the user's request is in Polish.

Apply these phrasing rules:

- Report delivery uses `sposób dostarczania raportu` or `dostarczenie raportu`, never `dostawa`.
  Ask `Jak dostarczyć raport?` or `Gdzie zapisać plik raportu?`.
- The file option without the revision number is `Plik bez numeru rewizji` (for example `docs/report/AUDYT.md`). The English `stem` is never used in a Polish prompt.
  Under `pair` language output the filenames keep the English stem with language suffixes - `docs/report/AUDIT-1.0-EN.md` and `docs/report/AUDIT-1.0-PL.md`, bare option `docs/report/AUDIT-PL.md` - and `AUDYT` names only a single-language report.
  For a `Usterki` or `przegląd` report this bare option (`docs/report/USTERKI.md`, `docs/report/PRZEGLĄD.md`) is the default and the revisioned `USTERKI-1.0.md` / `PRZEGLĄD-1.0.md` is the alternative.
- Date-named subdirectory options use `katalogi dzienne` or `ścieżka daty` / `ścieżka dzienna`.
  `Datowy` and `datowa` are not proper Polish words and must not be used.
- The detail-level question is `Jaki poziom szczegółowości powinien mieć raport?` with options `Szczegółowy` (domyślny), `Standardowy`, and `Skrócony`.
- The evaluation-scale question is `Jaką skalę ocen zastosować dla karty wyników?` with options `1-10` (domyślna), `1-5`, `1-3`, and `Gwiazdy`. When `Gwiazdy` is selected, ask the follow-up `Ile gwiazd ma mieć skala?` with options `5 gwiazd` (domyślnie) and `3 gwiazdy`.
- `Inline` is offered as `W treści odpowiedzi` and `Custom report file` as `Własny plik raportu`.
- The trailing bypass options are `Użyj wartości domyślnej: <wartość>` and `Użyj wartości domyślnych dla wszystkich pozostałych pytań`.
- The Skill Update Check question is `Dostępna jest aktualizacja umiejętności (<n> nowych zatwierdzeń). Zaktualizować teraz czy pominąć w tej sesji?`
  with options `Zaktualizuj teraz` and `Pomiń w tej sesji`.
- The `Report style` row in the defaults summary renders `Styl raportu` with values `audyt`, `Usterki`, `skrót`, and `przegląd`.
- When a previous review report is found, the audit-mode question reads `Znaleziono poprzedni raport przeglądu: <ścieżka> (rewizja <n>, data <d>). Czy wykonać ponowny przegląd względem tego raportu, czy nowy przegląd?`
  with the `Ponowny przegląd` and `Nowy przegląd` option forms matching the audit-mode variants.
- The audit-mode question is `Znaleziono poprzedni raport audytu: <ścieżka> (rewizja <n>, data
  <d>). Czy wykonać ponowny audyt względem tego raportu, czy nowy audyt?` with options
  `Ponowny audyt - porównaj z <plik>`, `Ponowny audyt ze zmienionymi parametrami - porównaj i zmień parametry`, and `Nowy audyt - zignoruj poprzedni raport`. The baseline-confirmation variant is `Potwierdź, że <ścieżka> to poprawna podstawa ponownego audytu.` with options `Potwierdź - ponowny audyt względem <plik>`, `Ponowny audyt ze zmienionymi parametrami`, and `Nowy audyt`. The changed-parameters follow-up is `Które parametry zmienić?`, and the recovered value on each prompt is marked `(poprzednia, domyślna)`.
  When a requested re-audit finds no previous report, ask `Nie znaleziono poprzedniego raportu audytu. Wykonać nowy audyt (rewizja 1.0)?` with the option `Wykonaj nowy audyt`. Mark the recommended option with `(zalecane)`.
- The project-inclusion question is `Które projekty uwzględnić w audycie?`, a multi-select list naming each project by path and kind, with recommended projects checked by default and installed or external directories listed unchecked with the reason `zainstalowane/zewnętrzne`.
  An all-unchecked answer asks `Wykluczono wszystkie projekty. Przerwać audyt?`.
- The skills-scope question is `Ocenić umiejętności jako komponenty projektu czy jako niezależne projekty?` with options `Oceń jako komponenty projektu` (zalecane) and `Oceń każdą umiejętność jako niezależny projekt`.
- JSON parameter documents per `process/json-exchange.md` keep English keys, parameter `id` s, and `menu` letters untranslated. Only `question` and `description` text and option labels render in Polish.
- The JSON-mode and diagnostic-mode context description following the emitted document is `Oczekujące decyzje:
  <lista parametrów>. Dokument JSON powyżej ma charakter informacyjny - pytania zostaną zadane
  jak zwykle.`

## Style Rules

- Do not use "Title Case" in section and chapter names, use sentence case.
- Use "Przykład zawartości" instead of "Content Example".
- Use neuter gender for acronyms treated as nouns: "czyste PWA" (not "czysta PWA"), "czyste SPA" (not "czysta SPA").
- Preserve all Polish diacritics (for example, "ą", "ę", "ć", "ł", "ń", "ó", "ś", "ź", "ż", "Ą", "Ę", "Ć", "Ł", "Ń", "Ó", "Ś", "Ź", "Ż") in every section, heading, table cell, and paragraph.
  Do not transliterate or strip diacritics.
- Write the report in UTF-8 encoding. Do not use ASCII-only fallback for Polish text.
- Prefer the Polish form from the Terminology table. Established anglicisms such as `endpoint`, `frontend`, `backend`, `CI/CD`, and `lint` may stay untranslated.
  Never combine both forms of one term in a single phrase:
  write `środowisko uruchomieniowe` or `runtime`, never `środowisko uruchomieniowe runtime`.
- `Runtime` compounds translate in full: `środowisko uruchomieniowe definicji` for `definition runtime`, or the standalone `środowisko uruchomieniowe` when the qualifier can be dropped. A bare `Runtime` never modifies a Polish noun, so `Runtime definicji` is wrong.
- `Package` renders `pakiet`, never `paczka`, and `installation package` renders `pakiet instalacyjny`. Compounds follow the same rule:
  `anatomia pakietu`, `anatomia pakietu definicji`, or the shorter `anatomia definicji`, never `anatomia paczki definicji`.
- `Join` renders `łączenie` (`łączenia` in plural), never `joiny`, and `lookup` renders `wyszukiwanie` (`wyszukiwania` in plural), never `lookupy`.
- `Prefetch` renders `wstępne pobranie` or the shorter `pobranie`.
- `Visual designer` renders `projektowanie wizualne`, never `designer wizualny`.
- `Fail-closed` renders `odmowa dostępu` or `zamknięcie w przypadku błędu`, depending on context.
- Do not translate one English word the same way everywhere.
  Software-engineering terms are context-dependent:
  `weakness` is `błąd bezpieczeństwa` or `podatność bezpieczeństwa`, `drift` is `rozbieżność` or `dezaktualizacja`, `gate` is `warunek` or `kontrola`, `workflow` is `przepływ pracy` or `proces`, `fallback` is `mechanizm awaryjny` or `obsługa zastępcza`.
- Avoid literal calques. Use `rozbieżność` or `niezgodność` instead of `rozjazd`, `dezaktualizacja dokumentacji` or `rozbieżność dokumentacji ze stanem systemu` instead of `dryf dokumentacji`, `nieustalona wersja środowiska` (for example `nieustalona wersja środowiska Node.js`) instead of `nieprzypięty toolchain`, `nieskuteczna kontrola lintowania` instead of `martwa brama lint`, `warunki weryfikacyjne` instead of `bramy weryfikacji`, and `weryfikacja i klasyfikacja podatności` instead of `triaż podatności`.
- Describe `CWE` as `klasyfikacja typowych błędów bezpieczeństwa oprogramowania`.
  CWE classifies weakness types that can lead to vulnerabilities, CVE identifies concrete vulnerabilities.
- Describe `CSP` as `polityka bezpieczeństwa`, not `polityka nagłówkowa`.
- Describe `CI/CD` as `ciągłe budowanie i wdrażanie`, not `potok budowania i wdrażania`.
- `ASCII` needs no Polish gloss such as `ograniczony zestaw znaków`.
- `CRLF`, `CR`, and `LF` are character codes, do not expand or describe them.
- Use `odpowiednie do przedmiotu` for "applicable to the subject", not `stosowne do przedmiotu`.
- Within a table column, keep capitalization consistent:
  when most cells in a column start with an uppercase letter, capitalize the first letter of every value in that column.
  The rule covers the value column of the `Informacje o dokumencie` table the same way - `Doskonalenie inżynieryjne`, `Wewnętrzne środowisko produkcyjne` - while literal values (versions, dates, paths, revisions, links) stay verbatim.
- A value cell that carries a fixed-vocabulary token renders the agreed title-case form, and the `Wersja umiejętności` cell carries the bare version (`2.0.2`), never a product-name prefix.
- When one modifier governs a likelihood-impact pair in prose, name `prawdopodobieństwo` first and join with `oraz`:
  `o wysokim prawdopodobieństwie oraz wpływie`.
- The static-scope sentence reads `Nie uruchamiano aplikacji, testów, budowania ani skanowania podatności.` - `skanowanie` names the unrun activity, `skanery` would name tools.
- In a multi-project report the project attribution lives in the finding block's `Komponent`/`Obiekty` field and the summary table's `Projekt` column - headings stay bare `### FND-SEC-001 Tytuł` and titles stay bare `Brak pliku LICENSE`, never a `(backend)` parenthetical or a `[backend]` prefix.
- A register detail-block heading renders `### <ID> <Tytuł>` - the identifier, one space, then the title with its first letter capitalized and no colon after the identifier.
  Polish applies the shape uniformly to `FND`, `RSK`, `REC`, and `TDR` blocks - the colon once shown in the English `### FND-` template never carries over.
- `- **Field:**` bullet-list values start with an uppercase letter, for example `Podstawa: Kontrola dostępu bez uwierzytelnienia`.
  Values that start with a code span or link stay verbatim.
- A code span holding a governed vocabulary token - a status, severity, confidence, maturity, or verdict word is translated like the unspanned form:
  `Poziom: \` Teoretyczne\ ``, never ` Poziom: \ `Theoretical\``.
  Code spans preserve only machine tokens - identifiers, paths, commands, flags, and literals quoted from the subject.
- In the Słownik pojęć, definition cells and the Polish gloss after ` - ` start with an uppercase letter: `Secure Shell - Szyfrowana powłoka`, `znaki końca linii` renders `Znaki końca linii`.
- Glossary glosses name the thing precisely, without padding: `SSH - Szyfrowana powłoka`, `SMTP - Protokół wysyłania poczty`, `npm - Menedżer pakietów Node`, `SCP - Kopiowanie plików protokołem SSH`, `TLS - Szyfrowana warstwa transportu`, `TTL - Czas życia`, `RSK - Identyfikator w rejestrze ryzyk`.
- Describe `pipeline` as `proces`, `proces CI`, or `proces CI/CD`, never `potok`.
- Use `bez uwierzytelnienia` instead of `nieuwierzytelniony`:
  `kontrola dostępu bez uwierzytelnienia`, `punkt przyjęcia raportów błędów bez uwierzytelnienia`.
- `version pinning` renders `zamrożenie wersji`, and `przypięcie` is reserved for host keys (`przypięcie klucza hosta`, `przypięcie known_hosts`).
- `new endpoint` as a unit of change reads `nowa operacja`, and the standalone anglicism `endpoint` stays.
- `Inferred` renders `Wnioskowane` in descriptive use and `Wniosekowany` / `Wniosekowana` / `Wniosekowane` in token columns, never `Wywnioskowane`.
  `Wniosekowany` belongs to `wnioskować` (to infer) - it is unrelated to `Zastrzeżenie`, the `Concern` tag.
- Keep one register per report. The default register is everyday Polish software-engineering usage (`audyt`, `audytor`, `audytowanie`), not the ISO-standards register that writes `audit` / `auditor`. The ISO spelling is a documented exception only, never mixed in with the default, and never a per-section choice.
- `pull request`, `merge`, `roadmapa`, `due diligence`, `copyleft`, and `SBOM` (spelled out once as `składniki oprogramowania`) are settled loanwords and stay untranslated. `commit` is not a loanword here.
  It follows its Terminology entry `zatwierdzenie`.
- Every English term the skill adds to report headings or scored dimensions gets a Terminology entry before it is used in a Polish report. Polish reports are checked against this file verbatim under PAR-16, ad hoc translation is not allowed.
- Use `N/D` for `N/A` and `Błąd` for `ERROR`/`Error` in Polish reports.
- The score-band legend is labeled `Skala oceny`, never `Legenda pasm` or `Skala ocen`.
- Broad test coverage is `rozbudowany zakres testów`, not `szeroki inwentarz testowy`.
- Effort estimates use plain units: `godziny`, not `godziny-dzień`.
- The verb `rozejść się` uses the past-tense forms `rozszedł się`, `rozeszła się`, `rozeszło się`, and `rozeszli` / `rozeszły się`, never `rozeszedł się`, for example `kontrakt rozszedł się z implementacją`.
- Keep one thought per sentence. Most prose sentences run 15-25 words, and approximately 35 words is the practical upper limit.
  Split longer sentences instead of chaining clauses.
- Never join two independent clauses with a bare comma. Use a full stop, a colon when the second clause explains the first, or a conjunction (`więc`, `natomiast`, `ponieważ`).
- Every prose sentence carries an explicit predicate.
  Nominal fragments belong in table cells and bullet labels, not in running prose.
- The grammatical subject that performs an action is a person, a tool, or a process. Files, branches, sections, and repositories do not act - describe their state with a passive or nominal construction: `gałąź została rozszerzona` or `rozszerzenie gałęzi`, not `gałąź dodaje`.
- An adverbial participle (`imiesłów przysłówkowy`) is allowed only when its subject matches the main clause's subject:
  `przechodząc do` is wrong when the subject of the main clause is a document or a table.
- Keep enumeration members in the same grammatical form.
  Prefer a bulleted list once an enumeration exceeds four members or carries nested structure.
- Noun chains stop at three members - expand beyond that into a prepositional phrase.
- One concept carries one name through the whole report. Precedence order: established Polish term, then a settled English loanword used uninflected and glossed at first use, then a Polish description. Jargon derivatives such as `commitowany` or `onboardowanie` are replaced by the Terminology entry or a description.
- A term without a settled Polish equivalent takes a first-use gloss with the English word in parentheses - `punkt podstawienia (ang. seam)` - then the bare Polish form.
  The gloss stays out of headings and table titles, which must match verbatim.
- Technical names keep canonical spelling - `Git`, `SemVer`, `Docker`, `Node.js` - and product names decline normally where grammar requires (`Dockera`). Filenames, commands, and identifiers never decline and take a generic noun instead:
  `plik \`AGENTS.md\``, `system GitLab`. Abbreviations expand at first use and enter the Słownik pojęć: `MR`, `SAST`. Do not abbreviate `wierszy` as `w.`.
- Literal names of software, tools, packages, and special files render in code spans - `Node.js`, `Express`, `package-lock.json`, `nginx`, `LICENSE` - so a literal name stands apart from prose.
  Match case-sensitively and by context: a package name that collides with a Polish word is wrapped only where it names the artifact, never where the word itself is used - `jest` in a dependency list is the test runner, `jest` in `Token jest zapisywany` is the verb.
  Glossary acronyms keep their link instead of a code span - `[API](#słownik)`, never `` ` API ` ``.
- A section or subsection name cited inside a sentence declines to the case the sentence requires - `w sekcji Szczegółowych ustaleń technicznych`, `sekcje oceny architektury` - the nominative heading form pasted into prose reads like a label, not a sentence part.
- A mid-sentence reference to a report section stays lowercase declined prose - `znajduje się w [działaniach naprawczych](#działania-naprawcze)` - capitalization belongs to headings and the Spis treści.
- A count or measurement drawn from evidence renders as an exact figure without an approximation hedge - `561 zatwierdzeń`, not `około 561 zatwierdzeń` - and `około` marks only a magnitude the evidence does not pin down.
- An agreement or decision described as `ustny` renders by its documentation state - `Udokumentowane`, `Nieudokumentowane`, `Brak dokumentacji` - a verbal claim is not evidence and the word stays out of status cells.
- Verbatim foreign-language quotations are marked as quotations and carry a Polish gloss beside them, and they are never woven into Polish grammar.
  Own renderings are paraphrased or marked as translations, not presented as quotes.
- Polish report output uses ASCII punctuation by default: straight quotes `"` and `'`, the spaced hyphen ` - ` for dashes, `...` for an ellipsis, and `->` or a word (`->` spelled out) for arrows. Typographic forms (`"..."`, `-`, `-`, `->`, `...`)
  appear only when the task or the source document explicitly establishes them - for audit reports they are never introduced on the writer's own initiative.
- Defined Polish names are used verbatim mid-sentence without extra capitalization: `źródła prawdy`, not `Źródła Prawdy`, in the middle of a sentence.
- `referencja Git (ref)` at first use, then `ref`.
- Finding titles in summary tables are copied verbatim from the `### FND-...` headings - never rephrased. The same verbatim-copy rule covers recommendation titles from the `### REC-...`
  headings and every later repetition of either title: risk registers, roadmaps, follow-up plans, and the Validation Protocol all cite the title exactly as the heading states it.
- A Polish finding title orders its modifier first - `Nieaudytowalne okna 0.5.x`, not `Okna 0.5.x nieaudytowalne` - and an adverb precedes the phrase it modifies - `Ciasteczka sesji domyślnie bez flagi Secure`, not `Ciasteczka sesji bez flagi Secure domyślnie`.
- A finding heading that states a condition keeps its copula - `Dostęp nie jest ograniczony`, never the headline-style elision `Dostęp nie ograniczony`.
- A `Typ systemu` value, `Poziom dojrzałości`, `Cel audytu`, and readiness gates must not contradict one another:
  a `środowisko produkcyjne` claim alongside an `etap przedprodukcyjny` engagement context is a defect to fix before delivery.
- Report self-reference uses `Ten raport`, never `Niniejszy raport`, and a code snapshot is `przy zmianie` or `przy zatwierdzeniu` - never `przy migawce`.
- Severity, status, and readiness adjectives counted in running prose stay lowercase - `siedem ustaleń - jedno średnie, sześć niskich` - while governed cells and `- **Ważność:**`
  field values keep the title-case token forms `Średnia`, `Niska`.
- An adjective agrees in gender, number, and case with its noun - `podwójni strażnicy`, never `podwójne strażnicy`.
- An adjective keeps its idiomatic case frame - `czytelny` governs `dla` + genitive (`czytelny dla składników`), never a bare dative (`czytelny składnikom`).
- A `Zaobserwowano:` line joins the finding description paragraph on a consecutive line - the description and its observation render as one paragraph.
- The `skrót` verdict opens `Werdykt platformy brzmi **<token>**` and the `Usterki` readiness opens `Gotowość: **<token>**` - a plain word leads, the token carries the bold.
- The verdict-support profile sentence reads `Produkcyjny profil użycia nie może zostać potwierdzony, dopóki istnieją usterki oraz luki bezpieczeństwa.` - the profile is `profil użycia`, never `profil dozwolonego użycia`, and a security exposure is `luki bezpieczeństwa`.
- The `Usterki` report speaks of `audyt usterek` in prose - `polowanie` survives only inside the legacy style name `polowanie na usterki (legacy)`.
- A sentence opens with a word, not a code span or an emphasis marker - `Plik \`server.ts\` nie rejestruje`, `Endpoint \`/render\` wiąże`.

## Post-Translation Calque Sweep

Run this sweep on the rendered Polish file before the validation pipeline.

Each class is a systematic literal-translation defect a human reviewer rejected - check the whole file for the class, not only the flagged line.

- **Wrong-sense nouns:** a polysemous English term rendered by its wrong Polish sense - `endpoint` is `punkt końcowy` or the loanword `endpoint`, never `koniec`. `exemption` or `suppressed` is `pominięcie` / `pominięte`, never `zwolnienie` / `wyciszenie`. `inventory` is `wykaz`, never `inwentarz`.
- **Calque compounds:** `hardening` is `zabezpieczenia` (noun) and `wzmocniony / wzmocniona / wzmocnione` (adjective), never `utwardzenie` / `wzmocnienie`. `layering` is `podział na warstwy`, never `warstwowość`.
- **Physical verbs on abstract content:** `carries`, `ships`, and `contains` render `zawiera` / `ma` - `obraz zawiera Chromium`, `rekord zawiera pola`, `wymiar jest obarczony niepewnością` - `niesie` is physical carrying.
- **Instance nouns:** a `member` of an instance or workspace is `składnik` and `membership` is `przynależność`, never `członek` / `członkostwo`. `czytelny` governs `dla` + genitive (`czytelny dla składników`), never a bare dative.
- **Register headings:** `### <ID> <Tytuł>` - no colon after the identifier, first letter capitalized.
- **Title word order:** the modifier precedes the noun and an adverb precedes the phrase it modifies - `Nieaudytowalne okna`, `domyślnie bez flagi Secure`.
- **Copula in finding headings:** the predicate keeps `jest` / `nie jest` - `Dostęp nie jest ograniczony`, never `Dostęp nie ograniczony`.
- **Mid-sentence section references:** lowercase declined prose - `znajduje się w [działaniach naprawczych](#działania-naprawcze)`.

## Translation Pre-Flight Checklist

Run this checklist after the rendering pass, before the validation pipeline.

The validation pipeline runs in order: `lint-polish.py`, `lint-prose.py`, `link-glossary.py --lang pl --check`, `check-translation.py`, `map-translation.py` into a scratch copy, `format-table.py` on the mapped copy, then `validate-report.py`.
Skipping `check-translation.py` drops the Polish-only invariants - verbatim register titles, anchor resolution, and contract label sets - that the mapped copy cannot see.

Every item encodes a defect class that has been observed failing a shipped report.
Fixing them here is cheaper than discovering them through validator output.

- **Prose punctuation:** no `;` in prose (outside code spans, fences, and tables)
  - split the sentence or use ` - `. No typographic characters anywhere:
  `""""--''...` are all flagged - use ASCII `"` `-` `'` `...` only.
- **No literal `per`: ** decline it - `dla każdego`, `na`, `dla`, or rewrite.
  `per` inside a hyphenated compound is still a hit.
- **Approximations and abbreviations:** `~N` -> `ok. N`, and never `w.` as an abbreviation - write `wierszy` in full.
- **Verbatim terms:** contract English terms that must not be translated (`pin the measured baseline`, CI/CD stage names, tool identifiers) stay inside code spans - `lint-polish` flags them in plain text.
- **Block field labels:** `***Label:**` fields inside `### FND-...`, `### RSK-...`, `### REC-...`, `### TDR-...` blocks come from that register's label table only - `Wpływ` on findings, never `Skutek` (which is `Effect` and belongs to risk narrative, not a field label at all).
  `check-translation.py` flags any out-of-set label.
- **Register rows:** register tables translate one row per source row - an evidence ledger never drops `EVD-NNN` rows, and identifier numbering stays contiguous. `check-translation.py` flags counts that disagree with prose.
- **Register titles:** summary-table title cells copy the `### ID
  <title>` heading text verbatim - including the ` (project)` suffix
  on multi-project reports. Never rephrase a title between the summary and the detail block.
- **Heading anchors:** after any `###` heading rename, re-derive its GitHub slug (lowercase, diacritics kept, spaces to hyphens) and update every `](#...)` link that targets it - `check-translation.py` flags unresolved anchors.
- **Glossary-link placement:** keep a lowercase word, ` - `, or punctuation between an `[ACRONYM](#słownik)` link and any capitalized noun - otherwise the English-mapped copy reads as a compound name. Working patterns: `warstwa nad [IDB]`, `[API] - dyscyplina`, `Metryka - [DORA]`, `klucz dla [WAL]`.
- **Canonical governed phrases:** governed terms come from this contract verbatim - `Punkt odniesienia zgodności`, `Metryka`, `Wywódzenie` - not paraphrased.
  `map-translation.py` reports collisions as warnings - every one is a review target.
- **Block separation:** one blank line separates a table from the next block - a `**label**` or paragraph butting onto the last `|` row renders inside the table or breaks the label.
- **Balanced bold:** every `**` on a line closes its pair - a stray `** ` after a `**Field:**` label renders as literal asterisks.
- **Sentence length:** sentences over ~40 words are warn-level, not fail-level - but mass violations usually mean calqued English syntax.
  Split before linting rather than after.
- **Mapped-validation budgets:** the English-mapped copy is validated against the English contract, so Polish renderings must fit its structural budgets, which are stricter than the Polish lint thresholds - block titles stay at or under 80 characters after mapping (aim ~75 in Polish, since phrase inversion shifts length), register-block sentences stay at or under 20 words, and every prose line stays at or under 100 characters. Inside `### FND-`, `### RSK-`, `### REC-`, and `### TDR-` blocks each source line must be a complete sentence ending with a period - never soft-wrap a sentence across lines, because the register-prose check reads lines, not paragraphs. A parenthesized reference group stays on one line (`(FND-AAA-001, FND-BBB-002)`), never split at its comma.
  Tighten or split rather than translating literally.
- **Whole-word replaces:** bulk replacements match whole-word forms - replacing a verb stem corrupts longer words that contain it (`niesie` inside `odniesienia`). Verify replacements against a diff.
- **Source-word sweep:** no source-language words survive outside code spans, identifiers, and governed verbatim terms - sweep for English function words (`the`, `of`, `to`, `none`, `blocks`) in titles and prose before linting.

## Diacritics Frequently Misspelled

The following Polish words are frequently written without diacritics by mistake.

Always use the correct form with diacritics:

- `Poziom dojrzałości` (not `Poziom dojrzalosci`)
- `Testowalność` (not `Testowalnosc`)
- `Jakość` (not `Jakosc`)
- `Jakość kodu` (not `Jakosc kodu`)
- `Zgodność` (not `Zgodnosc`)
- `Zgodność ze stosem` (not `Zgodnosc ze stosem`)
- `Utrzymywalność` (not `Utrzymywalnosc`)
- `Zdolność do wdrażania` (not `Zdolnosc do wdrazania`)
- `Skalowalność` (not `Skalowalnosc`)
- `Bezpieczeństwo` (not `Bezpieczenstwo`)
- `Bezpieczeństwo operacyjne` (not `Bezpieczenstwo operacyjne`)
- `Poprawność projektowa` (not `Poprawnosc projektowa`)
- `Obserwowalność` (not `Obserwowalnosc`)
- `Środowisko` (not `Srodowisko`)
- `Narzędzia` (not `Narzedzia`)
- `Zarządzanie` (not `Zarzadzanie`)
- `Wartość` (not `Wartosc`)
- `Wpływ` (not `Wplyw`)
- `Prawdopodobieństwo` (not `Prawdopodobienstwo`)
- `Szczegóły` (not `Szczegoly`)
- `Szczegółowy` (not `Szczegolowy`)
- `Przegląd` (not `Przeglad`)
- `Oświadczenie` (not `Oswiadczenie`)
- `Założenia` (not `Zalozenia`)
- `Wysiłek` (not `Wysilek`)
- `Złożoność` (not `Zlozonosc`)
- `Oryginalność` (not `Oryginalnosc`)
- `Wdrażanie` (not `Wdrazanie`)

## Output Filename

A Polish-language request resolves `Language output` to `pair` unless it explicitly scopes to a single language.

Under `pair` both files share the English stem with a language suffix:
`AUDIT-1.0-EN.md` for the canonical English report and `AUDIT-1.0-PL.md` for its Polish rendering, with `AUDIT-EN.md` / `AUDIT-PL.md` offered as the bare alternative pair.

The `AUDYT` stem never appears in a pair.

A single-language Polish report carries the report revision on the Polish stem:
`AUDYT-1.0.md` for a first audit instead of `AUDIT-1.0.md`, with plain `AUDYT.md` offered as an alternative.

When a previous report exists, the default filename carries the new revision - for example `AUDIT-1.1-EN.md` / `AUDIT-1.1-PL.md` under `pair`, `AUDYT-1.1.md` for a single-language report - and the previous file is never overwritten.

A `Usterki` report uses the `USTERKI` stem and inverts the default:
`USTERKI.md` for a first hunt, with `USTERKI-1.0.md` offered as the revisioned alternative, and `USTERKI-<revision>.md` once a previous hunt report exists.
A `polowanie na usterki (legacy)` report keeps the `POLOWANIE` stem under the same convention.

A `skrót` report uses the `BRIEF` stem with language suffixes under `pair` output - `BRIEF-<revision>-EN.md` plus `BRIEF-<revision>-PL.md`, bare option `BRIEF-PL.md`.
`SKRÓT` names only a single-language report - `SKRÓT.md` for a first brief, `SKRÓT-1.0.md` as the revisioned alternative, and `SKRÓT-<revision>.md` once a previous brief report exists.

A `przegląd` report uses the `PRZEGLĄD` stem under the same bare-first default:
`PRZEGLĄD.md` for a first review, `PRZEGLĄD-1.0.md` as the revisioned alternative, and `PRZEGLĄD-<revision>.md` once a previous review report exists.

When the previous report is a bare `<podstawa>.md` file in the resolved output directory, it is renamed to `<podstawa>-<rewizja>.md` before the new report is written - for example `USTERKI.md` becomes `USTERKI-1.0.md` and the new hunt takes `USTERKI-1.1.md`.

## Document Information

The Document Information table uses an empty header row with no column names.

| English              | Polish                  |
|----------------------|-------------------------|
| Document Information | Informacje o dokumencie |
| Subject              | Przedmiot               |
| Report Language      | Język                   |
| Audit Date           | Data audytu             |
| Report Revision      | Rewizja raportu         |
| Report Date          | Data raportu            |
| State                | Stan                    |
| Detail Level         | Poziom szczegółowości   |
| Evaluation Scale     | Skala oceny             |
| Language             | Język                   |
| Audit Purpose        | Cel audytu              |
| Target Environment   | Środowisko docelowe     |
| Verification Scope   | Zakres weryfikacji      |
| Subject Revision     | Wersja źródeł           |
| Subject Version      | Wersja oprogramowania   |
| Dirty-Tree State     | Stan prac               |
| Report Style         | Styl raportu            |
| Review Scope         | Zakres przeglądu        |
| Evidence Mode        | Tryb dowodów            |
| Skill Version        | Wersja umiejętności     |
| Time taken           | Czas wykonania          |
| Previous Report      | Poprzedni raport        |
| Translations         | Tłumaczenia             |
| Projects             | Projekty                |

The `Stan` row is written only while the report is `Roboczy`.

It is omitted when the report is final.

The `Stan prac` row is written only when the working tree is dirty.

It is omitted when the tree is clean.

It is omitted when the default sentence-separated layout applies.

The `Descriptive Mode` row is omitted.

The setting is evident from the presence or absence of the `Słownik pojęć` section, and a re-audit recovers it that way.

Value cells use the Fixed Vocabulary Values table for `State`, `Detail Level`, `Evaluation Scale`, `Audit Purpose`, `Verification Scope`, `Report Style`, and `Evidence Mode`, and `Polski` for `Language`.

Under `pair` language output each file's `Tłumaczenia` / `Translations` row names the sibling file - the Polish report lists `AUDIT-<rewizja>-EN.md`, the English report lists `AUDIT-<rewizja>-PL.md`.

The row carries the sibling filename only - no language annotation such as `(Angielski - kanoniczny)` follows it.

A single-language report omits the row.

The `Cel audytu` cell carries a purpose value only - `ponowny audyt` is never prefixed into it, since `Rewizja raportu`, `Poprzedni raport`, and the `Zmiany od poprzedniego audytu` section already carry the re-audit status.

A re-audit `Styl raportu` cell reads `Audyt (ponowny względem <plik-bazowy>)` - `Audyt` is already the style value, so `ponowny audyt względem` shortens to `ponowny względem` there.
Standalone `ponowny audyt` forms keep the noun elsewhere.

The `Czas wykonania` cell carries the audit run's own duration, identical to the English report.

A Polish rendering produced in a later pass keeps that figure, and when it records its own generation time instead, the cell annotates the difference, for example `hh:mm (czas wygenerowania wersji PL - audyt EN: hh:mm)` - a bare mismatch with the English value is a defect.

## Audit Coverage

| English                              | Polish                               |
|--------------------------------------|--------------------------------------|
| Audit Coverage                       | Zakres audytu                        |
| Report type                          | Typ raportu                          |
| Status                               | Status                               |
| Rationale                            | Uzasadnienie                         |
| Software Architecture Review         | Przegląd architektury oprogramowania |
| Code Quality Audit                   | Audyt jakości kodu                   |
| Security Vulnerability Assessment    | Ocena podatności bezpieczeństwa      |
| Open Source License Compliance       | Zgodność licencji open source        |
| Penetration Test                     | Test penetracyjny                    |
| Performance Audit                    | Audyt wydajności                     |
| Cloud Infrastructure Audit           | Audyt infrastruktury chmurowej       |
| AI Governance Audit                  | Audyt zarządzania AI                 |
| Technical Due Diligence              | Audyt techniczny (due diligence)     |
| SBOM / Software Composition Analysis | SBOM / analiza składu oprogramowania |
| ISO/IEC 27001 Certification          | Certyfikacja ISO/IEC 27001           |
| SOC 2 Attestation Examination        | Badanie atestacyjne SOC 2            |

The four coverage statuses render per Status And Severity Vocabulary: `Objęty`, `Częściowo`, `Niewykonany`, `Nie dotyczy`.

A row classified `Nie dotyczy` is omitted from the table entirely.

SOC 2 is an attestation examination performed by a CPA firm, not a certification - keep the two rows separate and never write `certyfikacja SOC 2`.

The table records which audit types the report does and does not answer, and it never claims an assurance level the audit does not define.

An `Audyt zarządzania AI` row omitted as `Nie dotyczy` never suppresses AI-provenance findings in the `Pochodzenie AI` pillar - the row answers whether governance of an AI system was assessed, the pillar answers how the source was authored.

A `Uzasadnienie` cell names covered artifacts directly with their linked terms - `model zagrożeń, [CWE](#słownik)` - not nominalized wrappers like `mapowania CWE`.

A `Niewykonane` rationale stays minimal - `Odrębny rodzaj zlecenia` - the matching `Wyłączenia raportu` bullet carries the caveat, not the cell.

## Project Inventory

| English           | Polish          |
|-------------------|-----------------|
| Project Inventory | Wykaz projektów |
| Project           | Projekt         |
| Path              | Ścieżka         |
| Version           | Wersja          |
| Description       | Opis            |

## Glossary Index

| English             | Polish                                   |
|---------------------|------------------------------------------|
| Glossary Index      | Słownik pojęć                            |
| Term                | Skrót                                    |
| Definition          | Definicja                                |
| Identifier triplets | Trzyliterowe przedrostki identyfikatorów |
| Triplet             | Przedrostek                              |
| Scope               | Zakres                                   |
| Description         | Opis                                     |

Each term cell stays in its original form.

A term cell is a markdown link only when the term carries a longer `###` description below the index table, pointing to that description's anchor.

Acronym occurrences in the report body link to the description, or to the index table at `#słownik` when there is none.

Register-identifier links resolve against the Polish file's own headings: a cited `FND`, `RSK`, `REC`, or `TDR` identifier links to its `### <ID>` block heading rendered with the Polish title, and `EVD` / `PAR` identifiers link to their Polish register-section anchors - for example `#rejestr-dowodów-audytowych` and `#protokół-walidacji` - never to the English anchors.

The identifier text itself is never translated.

Acronyms inside capitalized compound names are not linked, for example `AI` in `AI Provenance` or `UI` in `Material UI`, and adjacent acronym pairs such as `NIST RMF` count as one compound.

Definitions and descriptions are written in Polish.

The Słownik pojęć mirrors the English glossary term for term - nothing added, nothing dropped.

A term the English glossary does not carry, for example `MR`, is written as plain text in the body and never takes a `#słownik` link - adding a row to satisfy an invented link breaks parity in both directions.

Identifier descriptions in `###` subsections prefer short, direct phrasing, for example `Identyfikatory obowiązują tylko w tym raporcie i w kolejnych wersjach mogą być inne.`
and `Identyfikator zalecenia w działaniach naprawczych`.

A register-identifier definition writes the name and its role as a comma apposition - `Lista dowodów, prefiks identyfikatorów dowodów` - not with a spaced hyphen.

Every acronym used anywhere in the report gets a Słownik pojęć entry when the term is one the Słownik pojęć defines - acronyms outside its set stay plain text per the mirror rule above.

The entry names the class of the thing precisely - an organization, a standard, a specification, a framework, a metric set, a file format - not just the expansion:

- `OWASP` is an organization and its project names - `Fundacja OWASP` - never `standard OWASP`.
- `REST` is an architectural style - `styl architektoniczny` - not a contract or a protocol.
- `E2E` names whole-flow tests - `testy całego przepływu` - not a synonym for `UI tests`.
- `API` is `interfejs programowania aplikacji`.
- `ASVS` is `standard weryfikacji bezpieczeństwa aplikacji OWASP`.
- `DORA` is the metrics set - `metryki DORA` - not a process.
- `JWT` is `token JSON podpisany i opcjonalnie szyfrowany`.
- `RBAC` is `kontrola dostępu oparta na rolach`.
- `SSH` is `szyfrowana powłoka i protokół zdalnego dostępu`.
- `UI` is `interfejs użytkownika`.
- `ADR` is `rejestr decyzji architektonicznych` - a decision record, not a directory.
- `NFR` is `wymaganie niefunkcjonalne`.
- `OSS` is `oprogramowanie o otwartym kodzie źródłowym`.
- `RMF` is `ramy zarządzania ryzykiem NIST`.
- `CVE` is `identyfikator konkretnej podatności` - distinguished from `CWE`, which classifies weakness types.
- `XSS` is `wstrzykiwanie skryptów` - script injection into rendered markup.
- `ISO` is the organization `Międzynarodowa Organizacja Normalizacyjna` and `IEC` is `Międzynarodowa Komisja Elektrotechniczna` - separate entries, joint standards carry both marks as `ISO/IEC`.
- `TDD` collides with `test-driven development` - spell out the form in full (`Audyt techniczny (due diligence)` for the coverage label, `due diligence` standalone) and never abbreviate it `TDD` in a Polish report.

## Technology Stack

| English          | Polish                              |
|------------------|-------------------------------------|
| Technology Stack | Stos technologiczny                 |
| Layer            | Warstwa                             |
| Technology       | Technologie                         |
| Languages        | Języki                              |
| Frameworks       | Frameworki                          |
| Runtime/Platform | Środowisko uruchomieniowe/Platforma |
| Build tooling    | Narzędzia budowania                 |
| Test tooling     | Narzędzia testowe                   |
| Package manager  | Zarządzanie pakietami               |
| Key libraries    | Kluczowe biblioteki                 |
| Data stores      | Magazyny danych                     |
| Target platforms | Docelowe platformy                  |

## Executive Summary

| English           | Polish                  |
|-------------------|-------------------------|
| Executive Summary | Podsumowanie wykonawcze |
| Field             | Pole                    |
| Value             | Wartość                 |
| System type       | Typ systemu             |
| Scope             | Zakres                  |
| Source basis      | Źródło danych           |
| Maturity level    | Poziom dojrzałości      |

The label is `Źródło danych` - `Podstawa źródłowa` is never a governed label here, and `Poziom dojrzałości` carries the governed value `Etap przedprodukcyjny`, never the bare adjective `Przedprodukcyjny`.

| English                        | Polish                      |
|--------------------------------|-----------------------------|
| Overall score                  | Wynik ogólny                |
| Summary description            | Opis podsumowujący          |
| Production Readiness Threshold | Próg gotowości produkcyjnej |
| Immediate Actions              | Działania natychmiastowe    |
| Lowest                         | Najniższy                   |
| Risks                          | Ryzyka                      |
| Readiness                      | Gotowość                    |

## Health Dashboard

| English               | Polish                     |
|-----------------------|----------------------------|
| Health Dashboard      | Panel oceny projektu       |
| Risk Map              | Mapa ryzyk                 |
| Impact                | Wpływ                      |
| Likelihood            | Prawdopodobieństwo         |
| Published score       | Wynik publikowany          |
| Readiness             | Gotowość                   |
| Key qualification     | Kluczowe zastrzeżenie      |
| Scorecard Summary     | Karta oceny - podsumowanie |
| Interpretation limits | Ograniczenia interpretacji |
| Team & Continuity     | Zespół i ciągłość          |

## Scorecard

| English                 | Polish                         |
|-------------------------|--------------------------------|
| Dimension               | Wymiar                         |
| Score                   | Wynik                          |
| Notes                   | Uwagi                          |
| Functional Suitability  | Przydatność funkcjonalna       |
| Testability             | Testowalność                   |
| Design Soundness        | Poprawność projektowa          |
| Code Quality            | Jakość kodu                    |
| Code Style              | Styl kodu                      |
| Stack Alignment         | Zgodność ze stosem             |
| Dependency Health       | Zależności                     |
| Maintainability         | Utrzymywalność                 |
| Structure               | Struktura                      |
| Deployability           | Zdolność do wdrażania          |
| Scalability             | Skalowalność                   |
| Security                | Bezpieczeństwo                 |
| Compliance              | Zgodność                       |
| Observability           | Obserwowalność                 |
| Operational Safety      | Bezpieczeństwo operacyjne      |
| Documentation           | Dokumentacja                   |
| API Compatibility       | Zgodność API                   |
| Delivery & Continuity   | Dostarczanie i ciągłość        |
| Originality & Licensing | Oryginalność i licencjonowanie |
| Skill Definition        | Definicja umiejętności         |

## Scoring Rubrics

| English         | Polish           |
|-----------------|------------------|
| Scoring Rubrics | Reguły punktacji |
| Excellent       | Doskonała        |
| Good            | Dobra            |
| Average         | Średnia          |
| Poor            | Słaba            |
| Bad             | Zła              |

| English     | Polish         |
|-------------|----------------|
| Score Range | Zakres wyników |
| Definition  | Definicja      |

The one-line legend preceding a scorecard is labeled `Skala oceny` and names every band of the selected scale:

- `1-10`: `Skala oceny: 1-3 Słaba · 4-6 Średnia · 7-8 Dobra · 9-10 Doskonała`
- `1-5`: `Skala oceny: 1 Zła · 2 Słaba · 3 Średnia · 4 Dobra · 5 Doskonała`
- `1-3`: `Skala oceny: 1 Słaba · 2 Średnia · 3 Doskonała`
- `5 stars`: `Skala oceny: ★ Zła · ★★ Słaba · ★★★ Średnia · ★★★★ Dobra · ★★★★★ Doskonała`
- `3 stars`: `Skala oceny: ★ Słaba · ★★ Średnia · ★★★ Doskonała`

## Delivery Practice

| English                         | Polish                                  |
|---------------------------------|-----------------------------------------|
| Delivery Practice               | Dostarczanie i ciągłość                 |
| DORA metric                     | Metryka DORA                            |
| Change lead time                | Czas realizacji zmiany                  |
| Deployment frequency            | Częstotliwość wdrożeń                   |
| Failed deployment recovery time | Czas odtworzenia po nieudanym wdrożeniu |
| Change fail rate                | Wskaźnik nieudanych zmian               |
| Deployment rework rate          | Wskaźnik prac poprawkowych po wdrożeniu |
| Result                          | Wynik                                   |
| Basis                           | Podstawa                                |
| Observed / proxy                | Zmierzone / zastępcze                   |
| Commit-author concentration     | Koncentracja autorstwa zatwierdzeń      |
| Bus-factor rating               | Ocena bus factor                        |
| `HIGH`                          | `Wysokie`                               |
| `MODERATE`                      | `Umiarkowane`                           |
| `LOW`                           | `Niskie`                                |
| Support / cost obligations      | Zobowiązania wsparcia i kosztów         |

Metric cells keep machine-readable `NOT SPECIFIED` rendering as `Nieokreślony`, matching the fixed-vocabulary treatment of missing organizational data.

## High-Level Observations

| English                 | Polish              |
|-------------------------|---------------------|
| High-Level Observations | Kluczowe obserwacje |
| Observation             | Obserwacja          |

## Auditing Methodology

| English                     | Polish                       |
|-----------------------------|------------------------------|
| Auditing Methodology        | Metodologia audytu           |
| Methodology overview        | Przegląd metodologiczny      |
| Audit evidence statement    | Oświadczenie o dowodach      |
| Attribute                   | Atrybut                      |
| Criteria                    | Kryterium                    |
| Method                      | Metoda                       |
| Evidence                    | Dowód                        |
| Outcome                     | Rezultat                     |
| Criteria table              | Tabela kryteriów             |
| Family                      | Rodzina                      |
| Applicability               | Dotyczy                      |
| Criticality                 | Krytyczność                  |
| Sufficiency                 | Wystarczalność               |
| Severity definitions        | Definicje ważności           |
| Files                       | Pliki                        |
| Read depth                  | Głębokość czytania           |
| Measurement                 | Pomiar                       |
| Band                        | Pasmo                        |
| Principle                   | Zasada                       |
| Reference standards         | Standardy odniesienia        |
| Severity                    | Ważność                      |
| Impact                      | Wpływ                        |
| Likelihood                  | Prawdopodobieństwo           |
| Blocks Production Readiness | Blokuje gotowość produkcyjną |

## System Context

| English                | Polish                |
|------------------------|-----------------------|
| System Context         | Kontekst systemu      |
| Aspect                 | Aspekt                |
| Detail                 | Szczegóły             |
| Functional description | Opis funkcjonalny     |
| Architecture overview  | Przegląd architektury |
| Key components         | Kluczowe komponenty   |
| External dependencies  | Zależności zewnętrzne |
| Assumptions            | Założenia             |

## Software Bill of Materials

| English                    | Polish                     |
|----------------------------|----------------------------|
| Software Bill of Materials | Składniki oprogramowania   |
| Component                  | Komponent                  |
| Version                    | Wersja                     |
| Direct/Transitive          | Bezpośredni / przechodni   |
| License                    | Licencja                   |
| Risk                       | Ryzyko                     |
| Advisory                   | Podatności                 |
| Applicable                 | Ma zastosowanie            |
| Mitigated                  | Ograniczona                |
| Not applicable             | Nie dotyczy                |
| Under investigation        | W trakcie badania          |
| None identified            | Nie zidentyfikowano        |
| Not checked                | Nie sprawdzono             |
| Source                     | Źródło                     |
| Multi-project SBOM         | Wieloprojektowe składniki  |
| SBOM Source                | Źródło składników          |
| manifest-derived           | wyprowadzone z manifestów  |
| machine-readable SBOM      | maszynowy wykaz składników |

## License Compliance

| English                         | Polish                                  |
|---------------------------------|-----------------------------------------|
| License Compliance              | Zgodność licencyjna                     |
| License class                   | Klasa licencji                          |
| Permissive                      | Permisyjna                              |
| Weak-copyleft                   | Słabe copyleft                          |
| Strong-copyleft                 | Silne copyleft                          |
| Proprietary                     | Własnościowa                            |
| License compatibility           | Zgodność licencji                       |
| Notice / attribution            | Nota licencyjna / przypisanie autorstwa |
| Source provenance               | Pochodzenie kodu                        |
| Ownership / assignment evidence | Dowód własności / cesji praw            |
| Copyleft linkage conflict       | Konflikt powiązania copyleft            |

License-class cells use the feminine adjective forms shown, agreeing with `licencja`.

## Architectural Assessment

| English                  | Polish             |
|--------------------------|--------------------|
| Architectural Assessment | Ocena architektury |
| Design Principles        | Zasady projektowe  |

## Architectural Subsections

| English                       | Polish                             |
|-------------------------------|------------------------------------|
| What Works                    | Co działa                          |
| What Needs Attention          | Co wymaga uwagi                    |
| Data Flow Diagram             | Diagram przepływu danych           |
| Design Patterns               | Wzorce projektowe                  |
| Architecture Decision Records | Rejestr decyzji architektonicznych |
| ADR                           | ADR                                |
| Industry Baseline Comparison  | Porównanie z praktyką branżową     |

`Rejestr decyzji architektonicznych` is the in-section label.

Where the decisions list stands as a main section, `Decyzje architektoniczne` is also correct.

## Skill Definition Conformance

| English                      | Polish                          |
|------------------------------|---------------------------------|
| Skill Definition Conformance | Zgodność definicji umiejętności |
| Skills Inventory             | Inwentaryzacja umiejętności     |
| Agent Artifacts              | Artefakty agentowe              |

## Guidance Conformance

| English                | Polish                         |
|------------------------|--------------------------------|
| Guidance Conformance   | Zgodność wytycznych agentowych |
| Guidance inventory     | Inwentaryzacja wytycznych      |
| Entry route            | Ścieżka wejścia                |
| Index of record        | Indeks podstawowy              |
| Consolidated topology  | Topologia scalona              |
| Owner selection        | Dobór właściciela              |
| Role resolution        | Rozwiązanie ról                |
| Restricted directories | Katalogi zastrzeżone           |
| Vendored documents     | Dokumenty dołączone            |

## AI System Assessment

| English                 | Polish                    |
|-------------------------|---------------------------|
| AI System Assessment    | Ocena systemu AI          |
| Model provenance        | Pochodzenie modelu        |
| Data provenance         | Pochodzenie danych        |
| Evaluation evidence     | Dowody ewaluacji          |
| Safety controls         | Kontrole bezpieczeństwa   |
| Monitoring and rollback | Monitorowanie i wycofanie |

## Standards Conformance

| English                | Polish                    |
|------------------------|---------------------------|
| Standards Conformance  | Zgodność ze standardami   |
| Standards inventory    | Inwentaryzacja standardów |
| Document               | Dokument                  |
| Path                   | Ścieżka                   |
| Stack Coverage         | Zakres stosu              |
| Code conformance       | Zgodność kodu             |
| Area                   | Obszar                    |
| Standard Rule          | Reguła standardu          |
| Standards quality      | Jakość standardów         |
| Standards Position     | Pozycja standardu         |
| External Best Practice | Zewnętrzna dobra praktyka |
| Alignment              | Zgodność                  |
| Aligned                | Zgodne                    |
| Partially aligned      | Częściowo zgodne          |
| Partially              | Częściowo                 |
| Diverges               | Rozbieżne                 |

## Requirements Conformance

| English                  | Polish                 |
|--------------------------|------------------------|
| Requirements Conformance | Zgodność z wymaganiami |
| Requirements inventory   | Inwentaryzacja wymagań |
| Requirement              | Wymaganie              |
| Source                   | Źródło                 |
| Status                   | Status                 |
| Evidence                 | Dowód                  |

The section appears when the subject ships a document that declares product requirements or acceptance criteria, and each requirement row renders `OK`, `Częściowy`, `Niezaliczony`, or `Nieznany` in its `Status` cell.

## Baseline Conformance

| English                    | Polish                          |
|----------------------------|---------------------------------|
| Baseline Conformance       | Zgodność z podstawą inżynierską |
| Baseline                   | Podstawa                        |
| Applicability              | Dotyczy                         |
| Runtime/toolchain pinning  | Przypięcie wykonania/toolchainu |
| Dependency reproducibility | Powtarzalność zależności        |
| Lint/format gate           | Brama lint/format               |
| Test floor                 | Podstawa testowa                |
| Secrets hygiene            | Higiena sekretów                |
| CLI output contract        | Kontrakt wyjścia CLI            |

## Structure Conformance

| English                   | Polish                         |
|---------------------------|--------------------------------|
| Structure Conformance     | Zgodność struktury projektu    |
| Directory and file naming | Nazewnictwo katalogów i plików |
| Code division             | Podział kodu                   |
| Component                 | Komponent                      |
| Surface                   | Powierzchnia                   |
| Convention                | Konwencja                      |
| Observed                  | Stan zaobserwowany             |
| Division Rule             | Reguła podziału                |
| Directories               | Katalogi                       |
| Source files              | Pliki źródłowe                 |
| Test files                | Pliki testowe                  |
| Documentation             | Dokumentacja                   |

## Code Style

| English                   | Polish                               |
|---------------------------|--------------------------------------|
| Code Style                | Styl kodu                            |
| In-code identifier naming | Nazewnictwo identyfikatorów w kodzie |
| Convention Profile        | Profil konwencji                     |
| Consistency Census        | Spis spójności                       |
| Naming Quality Review     | Przegląd jakości nazewnictwa         |
| Craft Notes               | Uwagi warsztatowe                    |
| Suggestion                | Sugestia                             |
| Convention tier           | Poziom konwencji                     |
| Dominant shapes           | Dominujące wzorce                    |
| Kind                      | Rodzaj                               |
| Dominant                  | Dominujące                           |
| Share                     | Udział                               |
| Outliers                  | Odstępstwa                           |
| Trend                     | Tendencja                            |
| Idiomatic                 | Idiomatyczny                         |
| Element                   | Element                              |
| Stack Rule                | Reguła stosu                         |
| Observed Pattern          | Wzorzec zaobserwowany                |
| Namespaces and packages   | Przestrzenie nazw i pakiety          |
| Classes and records       | Klasy i rekordy                      |
| Interfaces                | Interfejsy                           |
| Role suffixes             | Przyrostki ról                       |
| Methods and functions     | Metody i funkcje                     |
| Parameters and locals     | Parametry i zmienne lokalne          |
| Private fields            | Pola prywatne                        |
| Constants and enum values | Stałe i wartości wyliczeniowe        |

## Reference Sources

| English                       | Polish                   |
|-------------------------------|--------------------------|
| Reference Sources             | Bibliografia             |
| Reference                     | Odniesienie              |
| Publisher or Author           | Wydawca lub autor        |
| Used In                       | Zastosowane w            |
| No external sources consulted | Brak źródeł zewnętrznych |

## Strengths And What's Working

| English                      | Polish                   |
|------------------------------|--------------------------|
| Strengths and What's Working | Mocne strony i co działa |

## Technical Findings

| English            | Polish                   |
|--------------------|--------------------------|
| Technical Findings | Ustalenia techniczne     |
| Summary table      | Tabela podsumowania      |
| Finding            | Ustalenie                |
| Pillar             | Filar                    |
| Severity           | Ważność                  |
| Title              | Tytuł                    |
| Result             | Wynik                    |
| Status             | Status                   |
| Change             | Zmiana                   |
| Verification       | Weryfikacja              |
| Type               | Typ                      |
| Security           | Bezpieczeństwo           |
| Targets            | Obiekty                  |
| Basis              | Podstawa                 |
| Criteria           | Kryterium                |
| Absence            | Charakter odstępstwa     |
| Description        | Opis                     |
| Impact             | Wpływ                    |
| Recommendation     | Zalecenie                |
| Method             | Metoda                   |
| Verification       | Weryfikacja              |
| Confirmation       | Potwierdzenie            |
| Breaking           | Łamanie                  |
| Applicability      | Dotyczy                  |
| Confidence         | Pewność oceny            |
| Mitigation         | Łagodzenie               |
| Exploitability     | Wykorzystanie podatności |
| Evidence           | Dowód                    |
| Provenance         | Pochodzenie              |

The `Weryfikacja` field leads with `Tak` or `Nie` and a title-cased qualifier, for example `- **Weryfikacja:** Tak - zaobserwowane w źródłach`.
Omit the field when verification was never attempted.

The `Potwierdzenie` field is required on every finding under `executed-readonly` and `executed-commands` and omitted under `source-only` - it leads with `Tak` or `Nie` and a qualifier.

The `Łamanie` field takes `Brak`, `wewnętrzne`, or `publiczne API`, and the `Dotyczy` field takes `dotyczy`, `warunkowe`, `nie dotyczy`, or `niezweryfikowane`.

`Pewność oceny` and `Wykorzystanie podatności` carry the same title-case token values as every other field (`Wysoka`, `Teoretyczne`), and `Ważność`, `Status`, `Zmiana`, `Typ`, and `Charakter odstępstwa` take title-case phrases (`Wysoka`, `Otwarty`, `Nowa`, `Obserwacja`, `Nieokreślony`).

The `Podstawa pochodzenia` field appears only on `FND-AIP-` blocks and takes `Zadeklarowana`, `Zaświadczona`, `Dostarczona`, `Wskazana`, or `Nieokreślona`.

The exploitability narrative labels translate as `Warunek wstępny:`, `Ścieżka:`, `Wpływ:`, and `Niepewność:` - they are part of the narrative prose, not fixed tokens.

### Pillar Names

| English                                   | Polish                                  |
|-------------------------------------------|-----------------------------------------|
| Architecture & Design                     | Architektura i projektowanie            |
| Structure & Organization                  | Struktura i organizacja                 |
| Code Quality                              | Jakość kodu                             |
| Security & Compliance                     | Bezpieczeństwo i zgodność               |
| Infrastructure & CI/CD                    | Infrastruktura i CI/CD                  |
| AI Provenance & Code Origin               | Pochodzenie AI i kod                    |
| Copyrights & Originality                  | Prawa autorskie i oryginalność          |
| API Compatibility & Versioning Discipline | Zgodność API i dyscyplina wersjonowania |

## Technical Debt Register

| English  | Polish    |
|----------|-----------|
| Debt     | Dług      |
| Item     | Pozycja   |
| Category | Kategoria |
| Source   | Źródło    |
| Cost     | Koszt     |
| Delay    | Zwłoka    |
| Status   | Status    |

The `Źródło` cell carries an `FND-XXX` link or the literal token `Bezpośrednia obserwacja` for a `Direct observation` source - `Obserwacja bezpośrednia` is the reversed-order calque and never renders.

## Risk Register

| English       | Polish                      |
|---------------|-----------------------------|
| Risk Register | Rejestr ryzyk               |
| Risk          | Ryzyko                      |
| Description   | Opis                        |
| Source        | Źródło                      |
| Impact        | Wpływ                       |
| Scope         | Zakres                      |
| Likelihood    | Prawdopodobieństwo          |
| Severity      | Ważność                     |
| Mitigation    | Środek ograniczający ryzyko |
| Confidence    | Pewność oceny               |
| Trigger       | Wyzwalacz                   |
| Controls      | Mechanizmy kontrolne        |
| Residual      | Ryzyko rezydualne           |
| Status        | Status                      |
| Owner         | Właściciel                  |
| Closure       | Zamknięcie                  |

## Solution Comparison

| English               | Polish                |
|-----------------------|-----------------------|
| Solution Comparison   | Porównanie rozwiązań  |
| Trade-off             | Kompromis             |
| Context               | Kontekst              |
| Option A: gain / cost | Opcja A: zysk / koszt |
| Option B: gain / cost | Opcja B: zysk / koszt |
| Evidence              | Dowód                 |
| Implication           | Implikacja            |

## Remediation Roadmap

| English             | Polish                  |
|---------------------|-------------------------|
| Remediation Roadmap | Działania naprawcze     |
| Rec                 | Identyfikator zalecenia |
| Priority            | Priorytet               |
| Finding             | Ustalenie               |
| Recommendation      | Zalecenie               |
| Impact              | Wpływ                   |
| Effort              | Wysiłek                 |
| Complexity          | Złożoność               |
| Verification        | Weryfikacja             |
| Breaking            | Łamanie                 |
| Condition           | Warunek końcowy         |
| Alternatives        | Rozważane alternatywy   |
| Confidence          | Pewność                 |
| Residual            | Ryzyko rezydualne       |
| Owner               | Właściciel              |
| Depends             | Zależy                  |
| Milestone           | Kamień milowy           |
| Proof               | Dowód zamknięcia        |

## Recommendation Classification

| English                       | Polish                  |
|-------------------------------|-------------------------|
| Recommendation Classification | Klasyfikacja zaleceń    |
| Rec                           | Identyfikator zalecenia |
| Recommendation                | Zalecenie               |
| Class                         | Klasa                   |
| Basis                         | Podstawa                |
| Recommended                   | Zalecana                |
| Optional                      | Opcjonalna              |
| Not recommended               | Niezalecana             |

Wartość `Undetermined` w polu `Charakter odstępstwa` przyjmuje formę `Nieokreślony`.

## Changes Since Previous Audit

| English                      | Polish                        |
|------------------------------|-------------------------------|
| Changes Since Previous Audit | Zmiany od poprzedniego audytu |
| Field                        | Pole                          |
| Previous Report              | Poprzedni raport              |
| Current Report               | Bieżący raport                |
| File                         | Plik                          |
| Revision                     | Rewizja                       |
| Version                      | Wersja                        |
| Date                         | Data                          |
| Detail level                 | Poziom szczegółowości         |
| Evaluation scale             | Skala oceny                   |
| Finding transitions          | Zmiany ustaleń                |
| Change                       | Zmiana                        |
| Finding                      | Ustalenie                     |
| Previous                     | Poprzedni                     |
| Current                      | Bieżący                       |
| Note                         | Uwaga                         |
| Score delta                  | Zmiana wyników                |
| Dimension                    | Wymiar                        |
| Direction                    | Kierunek                      |
| Up                           | W górę                        |
| Down                         | W dół                         |
| Unchanged                    | Niezmieniona                  |
| New                          | Nowa                          |
| Reopened                     | Wznowiona                     |
| Open                         | Otwarty                       |
| Closed                       | Zamknięta / Zamknięty         |
| Weryfikacja                  | Zweryfikowana                 |
| Confirmed                    | Potwierdzona                  |
| Reported                     | Zadeklarowana                 |

## Scope Exclusions

| English          | Polish             |
|------------------|--------------------|
| Scope Exclusions | Wyłączenia raportu |
| Scope            | Zakres             |
| Justification    | Uzasadnienie       |

## Limitations And Unknowns

| English           | Polish               |
|-------------------|----------------------|
| Known Limitations | Znane ograniczenia   |
| Item              | Pozycja              |
| Type              | Typ                  |
| Unrun check       | Niewykonana kontrola |
| Unknown           | Niewiadoma           |
| Reason            | Powód                |
| Resolution        | Rozwiązanie          |

A `Rejestr sprzeczności` block inside this section or a standalone section in the `Usterki` and `sprawdzenie` styles renders its columns as `Temat`, `Ten audyt`, `Stwierdzenie zewnętrzne`, `Wskazania dowodów`, and `Status`, with status values `Potwierdzone`, `Obalone`, `Nieodtwarzalne`, or `Oczekujące`.

## Follow-up Plan

| English                 | Polish                                      |
|-------------------------|---------------------------------------------|
| Follow-up Plan          | Plan ponownego audytu i działań następczych |
| Finding                 | Ustalenie                                   |
| Priority                | Priorytet                                   |
| Verification Owner      | Właściciel weryfikacji                      |
| Closure Evidence        | Dowód zamknięcia                            |
| Target Re-audit Trigger | Wyzwalacz ponownego audytu                  |
| Claim                   | Twierdzenie                                 |
| Command / Procedure     | Polecenie / procedura                       |
| Pass Criteria           | Kryteria zaliczenia                         |
| Resolves                | Rozwiązuje                                  |

## Further Verification

| English              | Polish             |
|----------------------|--------------------|
| Further Verification | Dalsza weryfikacja |
| Check                | Kontrola           |
| Finding              | Ustalenie          |
| Command              | Polecenie          |
| Expected evidence    | Oczekiwany dowód   |

The handoff lists runtime checks the operator can run to convert `Uruchomienie: nie` findings into executed evidence.

## Executed Evidence

| English           | Polish             |
|-------------------|--------------------|
| Executed Evidence | Wykonane czynności |
| Command           | Polecenie          |
| Version           | Wersja             |
| Scope             | Zakres             |
| Exit status       | Kod wyjścia        |
| Artifact          | Artefakt           |

The log records every bounded execution a `wykonanie tylko do odczytu` report performed.

## Hunt Legacy Sections

The `hunt (legacy)` variant keeps the pre-redesign verdict/domain layout - these mappings govern its sections.

| English                  | Polish               |
|--------------------------|----------------------|
| Verdict                  | Werdykt              |
| Domain Ratings           | Oceny domen          |
| Rating                   | Ocena                |
| Basis                    | Podstawa             |
| Journey Traces           | Ścieżki funkcjonalne |
| Domain Findings          | Ustalenia domenowe   |
| Risk Register            | Rejestr ryzyk        |
| Remediation Phases       | Fazy naprawcze       |
| Contradiction Register   | Rejestr sprzeczności |
| Methodology And Evidence | Metodologia i dowody |
| Domain                   | Domena               |
| Journey                  | Ścieżka              |
| Phase                    | Faza                 |
| Window                   | Okno                 |

The `Werdykt` paragraph takes `Gotowy`, `Warunkowo gotowy`, or `Niegotowy`, and a hard readiness gate renders `Spełniona`, `Niespełniona`, or `Nieoceniona`.

The fixed domains render `Poprawność`, `Bezpieczeństwo`, `Niezawodność`, `Wydajność`, `Zależności`, `Wdrożenie`, `Testowalność`, `Dokumentacja`, `Utrzymywalność`, and `Pochodzenie`, with ratings `Czerwona`, `Bursztynowa`, `Zielona`, or `Nieoceniona` agreeing with `ocena`.

A `polowanie na usterki (legacy)` report replaces the scorecard and recommendation classification with domain verdicts and remediation phases, and `Kontekst systemu` carries the project discovery.

## Hunt Defect Sections

The default `hunt` report - the defect and health register - renders these sections.

| English                       | Polish                    |
|-------------------------------|---------------------------|
| Document Information          | Informacje o dokumencie   |
| Contents                      | Spis treści               |
| Health Assessment             | Ocena stanu               |
| Findings                      | Ustalenia                 |
| Remediation Plan              | Plan naprawczy            |
| Previous Findings             | Wcześniejsze ustalenia    |
| Scope and Limitations         | Zakres i ograniczenia     |
| Glossary                      | Słownik                   |
| Readiness                     | Gotowość                  |
| Disposition                   | Postanowienie             |
| Component                     | Komponent                 |
| Class                         | Klasa                     |
| Reason                        | Powód                     |
| Owner                         | Właściciel                |
| Decided                       | Decyzja                   |
| Review                        | Termin przeglądu          |
| Conditions                    | Warunki                   |
| Depends                       | Zależy od                 |
| Change                        | Zmiana                    |
| Defect                        | Usterka                   |
| Improvement                   | Usprawnienie              |
| Hypothesis                    | Hipoteza                  |
| Accepted Risk                 | Zaakceptowane ryzyko      |
| Won't Fix                     | Bez naprawy               |
| Infrastructure and Operations | Infrastruktura i operacje |
| Report                        | Raport                    |
| Role                          | Rola                      |
| Crossing                      | Przejście                 |
| Producer site                 | Miejsce producenta        |
| Consumer site                 | Miejsce konsumenta        |
| Representation match          | Zgodność reprezentacji    |

The `Gotowość` line takes `Gotowe`, `Zagrożone`, `Zablokowane`, or `Nieocenione` - feminine agreement with `gotowość`.

A finding `Klasa` renders `Usterka`, `Usprawnienie`, `Hipoteza`, or `Obserwacja`, `Ważność` adds `Informacyjna` to the shared set, `Status` renders `Otwarty`, `W toku`, `Rozwiązany`, `Zweryfikowany`, `Ponownie otwarty`, or `Odrzucony` - masculine agreement with `status`, `Postanowienie` renders `Zaplanowane`, `Odroczone`, `Zaakceptowane ryzyko`, `Bez naprawy`, `Poza zakresem`, or `Brak` - neuter agreement with `postanowienie`, and `Zmiana` renders `Nowa`, `Nadal otwarta`, `Rozwiązana`, `Ponownie otwarta`, `Odroczona`, `Zaakceptowana`, `Przeklasyfikowana`, or `Wycofana`.

The `### FND-` block fields render `Komponent`, `Klasa`, `Ważność`, `Status`, `Postanowienie`, `Priorytet`, `Pewność oceny`, `Wpływ`, `Dowód`, `Zalecenie`, `Weryfikacja`, and the decision fields `Powód`, `Właściciel`, `Decyzja`, `Termin przeglądu`, `Warunki`.

A `Usterki` report of this variant carries no `Werdykt`, `Oceny domen`, `Rejestr ryzyk`, `Fazy naprawcze`, or `Protokół walidacji` section.

## Brief Style Sections

The `skrót` report renders these sections.

| English                       | Polish                         |
|-------------------------------|--------------------------------|
| Document Information          | Informacje o dokumencie        |
| Current State                 | Stan bieżący                   |
| Findings                      | Ustalenia                      |
| Plan                          | Plan                           |
| Known And Deferred            | Znane i odroczone              |
| Evidence And Trust            | Dowody i wiarygodność          |
| Changes Since Previous Report | Zmiany od poprzedniego raportu |
| Glossary                      | Słownik                        |
| Verdict                       | Werdykt                        |
| Gate                          | Kryterium / Próg               |
| Result                        | Wynik                          |
| Basis                         | Podstawa                       |
| Finding                       | Ustalenie                      |
| Title                         | Tytuł                          |
| Severity                      | Ważność                        |
| Area                          | Obszar                         |
| Priority                      | Priorytet                      |
| Status                        | Status                         |
| Verification                  | Potwierdzenie                  |
| Blocks                        | Blokuje                        |
| Observation                   | Obserwacja                     |
| Impact                        | Wpływ                          |
| Fix                           | Naprawa                        |
| Effort                        | Nakład                         |
| Closure                       | Warunek                        |
| Reason                        | Powód                          |
| Owner                         | Właściciel                     |
| Review                        | Termin przeglądu               |
| Control                       | Środek zastępczy               |
| Action                        | Działanie                      |
| Term                          | Termin                         |
| Meaning                       | Znaczenie                      |
| Immediate Actions             | Działania natychmiastowe       |
| What Works                    | Co działa                      |
| Known Horizon                 | Horyzont znanych usterek       |
| Phase                         | Faza                           |
| Target                        | Cel                            |
| Change                        | Zmiana                         |

The `Werdykt` line takes `Gotowy`, `Warunkowo gotowy`, `Niegotowy`, or `Nieoceniony`.

A `Kryterium` names a concrete requirement the release must meet and a `Próg` names a threshold whose crossing enables progress - the gates table uses `Kryterium | Wynik | Podstawa` headers, gate profile names such as `Laboratory`, `Controlled Sharing`, or `Production` stay verbatim, and the `Wynik` cell keeps the verbatim `Met`, `Met (provisional)`, `Not met`, or `Not assessable` contract vocabulary.

The `Status` field renders `Otwarty`, `Zaplanowany`, `W toku`, `Znany`, `Badany`, `Naprawiony`, or `Nie usterka` - masculine agreement with `status` - and `Potwierdzenie` takes `Wyk`, `Źr`, or `Hip`.

`Zmiana` renders `Nowa`, `Nadal otwarta`, `Rozwiązana`, `Ponownie otwarta`, `Odroczona`, `Zaakceptowana`, `Przeklasyfikowana`, or `Wycofana`.

A `skrót` report carries no `Werdykt` section, `Rejestr wykonania`, `Plan poprawy`, `Rejestr retestów`, or `Protokół walidacji` section - the brief contract omits them.

The `Stan bieżący` domain-signal sentence renders the fixed domain names and the rating colors with the `Oceny domen` vocabulary - `Poprawność`, `Bezpieczeństwo`, `Niezawodność`, `Wydajność`, `Zależności`, `Wdrożenie`, `Testowalność`, `Dokumentacja`, `Utrzymywalność`, `Pochodzenie` with `Czerwona`, `Bursztynowa`, `Zielona`, `Nieoceniona` agreeing with `ocena` (`wskazują bursztynową` elides `ocenę`).

The optional trailing `Słownik` keeps the same linking rule as `Słownik pojęć` - each term's first occurrence links `#słownik`, and table header cells count as occurrences, so a `Kryterium` column header renders `[Kryterium](#słownik)`.

## Review (legacy) Style Sections

| English                    | Polish                      |
|----------------------------|-----------------------------|
| Check Plan And Methodology | Plan kontroli i metodologia |
| Execution Register         | Rejestr wykonania           |
| Check                      | Kontrola                    |
| Command                    | Polecenie                   |
| Interpretation             | Interpretacja               |
| Artifact                   | Artefakt                    |
| Improvement Plan           | Plan poprawy                |
| Retest Register            | Rejestr retestów            |
| Metrics Snapshot           | Zestawienie metryk          |
| Artifact Manifest          | Manifest artefaktów         |
| Level                      | Poziom                      |
| Scenario                   | Scenariusz                  |
| Disposition                | Dyspozycja                  |
| Contradiction Register     | Rejestr sprzeczności        |
| Appendix                   | Załącznik                   |

A `przegląd` report replaces the scorecard and recommendation classification with the execution register and improvement plan.

Its `Werdykt` paragraph takes the same `Gotowy`, `Warunkowo gotowy`, or `Niegotowy` values as `polowanie na usterki (legacy)`.

An optional appendix heading renders `Załącznik <litera>: <tytuł>`.

The `Rejestr wykonania` `Wynik` column carries `OK`, `Niezaliczony`, `Błąd`, `Zablokowany`, `Pominięty`, `Nieuruchomiony`, or `N/D` - the masculine forms agree with `wynik`.

The `Dyspozycja` column carries `Zaplanowana`, `Odroczona`, `Zaakceptowana - brak działania`, or `Nierozstrzygnięta`.

A `Poziom dowodu` field takes `Źródło`, `Model`, `Aplikacja`, `Wdrożenie`, or `Nieznany`, and a permitted-use profile renders `laboratoryjny`, `kontrolowane udostępnienie`, or `produkcyjny`.

The summary `Wynik` column header never renders `Rezultat` - `Rezultat` maps `Outcome` in criteria and conformance tables, not the findings-summary `Result` header.

A `Podstawa pochodzenia` field takes `Wskazana`, never `Wskazane` - the governed forms are feminine.

## Validation Protocol

| English                  | Polish                      |
|--------------------------|-----------------------------|
| Validation Protocol      | Protokół walidacji          |
| Check                    | Kontrola                    |
| Result                   | Wynik                       |
| Evidence / Justification | Dowód / uzasadnienie        |
| Applied                  | Zastosowany                 |
| Parity baseline          | Punkt odniesienia zgodności |
| FND cross-referencing    | Powiązania FND              |
| RSK cross-referencing    | Powiązania RSK              |
| REC cross-referencing    | Powiązania REC              |
| Count reconciliation     | Uzgodnienie liczb           |
| Conditional sections     | Sekcje warunkowe            |
| Formatting               | Formatowanie                |

`Zastosowany` is the only governed PAR result token - the impersonal `Zastosowano` never appears.

The `Protokół walidacji` carries rows `PAR-1` through `PAR-20` in fixed order.

`PAR-18` renders `N/D` under `Styl raportu: Usterki` or `przegląd` - neither style carries a `Klasyfikacja zaleceń` section, and `PAR-20` renders `N/D` under `Usterki`, which never runs the structure assessment.

A Polish report mirrors the English Validation Protocol row for row - the same checks in the same order, no rows added or dropped, and check names and justifications rendered in Polish.

Rows that record a language-dependent check are re-evaluated for the report language, not mirrored verbatim: `PAR-16` renders `Zastosowany` with evidence such as `Język raportu to polski. Zastosowano kontrakt językowy` - never a literal `N/A`.

Tool names in evidence text stay as the English record names them (`lint-prose.py`, `validate-report.py`, `format-table.py`).

Polish-language quality checks run as pre-delivery gates and never earn report rows.

The tool map is explicit about which file each gate applies to:

- a spell-check pass over the rendered Polish text,
- `scripts/lint-polish.py` reporting zero errors - run it with `--rules <path to translations/polish-language.md>` whenever the script executes as a `.tmp.` copy outside the skill repository, or the calque tables never load,
- `scripts/check-translation.py` reporting zero errors - it covers summary-table title agreement against `### FND-...` / `### REC-...` headings, reconciliation of register counts in prose against the tables, and the sentence-length review against Style Rules,
- `scripts/map-translation.py` with `--rules` producing the English-mapped copy, then `scripts/validate-report.py` reporting zero issues on that copy - the validator never runs on a translated report directly and exits with guidance instead,
- `scripts/format-table.py` runs on the English source - on the translation run it with `--check` first, and when the source carries a table geometry quirk, mirror it and note the intentional deviation in the parity evidence row.

Where a row records translation parity, its evidence states `tokeny maszynowe przetłumaczone, parytet strukturalny zachowany` - never a claim of preserved English tokens, which the Polish token vocabulary contradicts.

## Threat Model

| English            | Polish               |
|--------------------|----------------------|
| Threat Model       | Model zagrożeń       |
| Boundary           | Granica zaufania     |
| STRIDE             | STRIDE               |
| Threat Description | Opis zagrożenia      |
| Control            | Środek ograniczający |
| Finding            | Ustalenie            |

Bold lead-in labels that name each threat in narrative paragraphs (for example `**Token forgery**` or `**Session context bleed**`) are translated like table cells - `**Podszycie tokenu**` - keeping the bold markup and sentence-case Polish.

## API Contract Conformance

| English                  | Polish             |
|--------------------------|--------------------|
| API Contract Conformance | Zgodność kontraktu |
| Dimension                | Wymiar             |
| Status                   | Status             |
| Evidence                 | Dowód              |

## API Compatibility And Versioning Discipline

| English                                   | Polish                                  |
|-------------------------------------------|-----------------------------------------|
| API Compatibility & Versioning Discipline | Zgodność API i dyscyplina wersjonowania |
| Dimension                                 | Wymiar                                  |
| Status                                    | Status                                  |
| Evidence                                  | Dowód                                   |

## Evidence And Decision Terms

Translate prose labels below, while preserving machine tokens such as `EVD-001`, CWE IDs, CVSS vectors, tool commands, and execution-state codes.

| English                      | Polish                            |
|------------------------------|-----------------------------------|
| Evidence And Decision Limits | Dowody i ograniczenia decyzji     |
| Evidence List                | Lista dowodów                     |
| Evidence                     | Dowód                             |
| Source                       | Źródło                            |
| Result                       | Wynik                             |
| Artifact                     | Artefakt                          |
| Basis                        | Podstawa                          |
| Absence                      | Charakter odstępstwa              |
| Confidence                   | Pewność oceny                     |
| Weryfikacja                  | Weryfikacja                       |
| Mitigation                   | Łagodzenie                        |
| Security                     | Bezpieczeństwo                    |
| Inspected                    | Zweryfikowany                     |
| Reported                     | Zadeklarowany                     |
| Inferred                     | Wniosekowany                      |
| Readiness Cost               | Koszt osiągnięcia gotowości       |
| Operational Objectives       | Cele operacyjne                   |
| Due Diligence Coverage       | Zakres weryfikacji                |
| Work Item                    | Pakiet prac                       |
| Source Recommendations       | Zalecenia źródłowe                |
| Effort Range                 | Zakres nakładu pracy              |
| Basis                        | Podstawa                          |
| Dependencies                 | Zależności                        |
| Metric                       | Metryka                           |
| Target                       | Cel                               |
| Measured Result              | Wynik pomiaru                     |
| Window                       | Okres pomiaru                     |
| Source                       | Źródło                            |
| Owner                        | Właściciel                        |
| Concern                      | Obszar ryzyka                     |
| Missing Artifact / Next Step | Brakujący artefakt / kolejny krok |
| Meaning                      | Znaczenie                         |
| Treatment                    | Postępowanie                      |
| Quality Characteristic       | Charakterystyka jakości           |
| Lens Evidence                | Dowody w Lens                     |
| Functional Suitability       | Przydatność funkcjonalna          |
| Performance Efficiency       | Efektywność wydajnościowa         |
| Compatibility                | Kompatybilność                    |
| Interaction Capability       | Zdolność interakcji               |
| Reliability                  | Niezawodność                      |
| Flexibility                  | Elastyczność                      |
| Safety                       | Bezpieczeństwo przed szkodami     |
| Support Continuity           | Ciągłość wsparcia                 |
| Ownership Cost               | Koszt utrzymania                  |
| Roadmap Feasibility          | Wykonalność planu rozwoju         |
| Supplier Continuity          | Ciągłość dostawcy                 |
| IP Rights                    | Prawa własności intelektualnej    |
| Data Obligations             | Obowiązki dotyczące danych        |

Result markers produced by the audit render in Polish: `Nieuruchomiony`, `Nieoceniony`, `Niezbadany`, `Nieokreślony`, `Poza zakresem`, `Niewystarczające informacje`, and `N/D`.

Record identifiers, CWE IDs, CVSS vectors, tool commands, and code stay unchanged.

## Skill Definition Conformance Table

| English    | Polish         |
|------------|----------------|
| Dimension  | Wymiar         |
| Status     | Status         |
| Evidence   | Dowód          |
| Skill      | Umiejętność    |
| Path       | Ścieżka        |
| Name Match | Zgodność nazwy |
| Key Gaps   | Kluczowe luki  |
| Artifact   | Artefakt       |
| Type       | Typ            |
| Notes      | Uwagi          |

## Structure Review

The structure review content defined in `process/report-format/structure-review.md` renders in Polish with the mappings below.

| English                     | Polish                        |
|-----------------------------|-------------------------------|
| Structure Review            | Przegląd struktury            |
| Project Context             | Kontekst projektu             |
| Structural Overview         | Przegląd struktury projektu   |
| Findings                    | Ustalenia                     |
| Positive Practices          | Pozytywne praktyki            |
| Recommendations             | Zalecenia                     |
| Prioritization              | Priorytetyzacja               |
| Limitations and Assumptions | Ograniczenia i założenia      |
| Review Scope                | Zakres przeglądu              |
| Structure                   | Struktura                     |
| Directory organization      | Organizacja katalogów         |
| Naming conventions          | Konwencje nazewnicze          |
| Component placement         | Rozmieszczenie komponentów    |
| Supporting-artifact layout  | Układ artefaktów pomocniczych |
| Consistency                 | Spójność                      |
| Level                       | Poziom                        |
| Directory                   | Katalog                       |
| Contents                    | Spis treści                   |
| Table of Contents           | Spis treści                   |
| Role                        | Rola                          |
| Area                        | Obszar                        |
| Verdict                     | Werdykt                       |
| Necessary                   | Konieczne                     |
| Meaningful                  | Znaczące                      |
| Optional                    | Opcjonalne                    |
| Practice                    | Praktyka                      |
| Evidence                    | Dowód                         |
| Recommendation              | Zalecenie                     |
| Rationale                   | Uzasadnienie                  |
| Addresses                   | Odnosi się do                 |

Verdict cells in the `Werdykt` column render `Zaliczony`, `Częściowo`, or `Niezaliczony` for `Passed`, `Partially`, and `Failed`, and `FND-STR-` identifiers stay unchanged.

A `skrót` request scoped to a change set - a commit range, pull or merge request, or branch diff - produces a standard `skrót` report scoped to that change set, with the range recorded in the `Zakres przeglądu` row of `Informacje o dokumencie`.

## Contents Group Labels

The grouped `Spis treści` labels render per this table.
They apply to the reorganized `Audyt` layout's seven groups and the `Usterki` contents groups.

| English                      | Polish                 |
|------------------------------|------------------------|
| Scope and context            | Zakres i kontekst      |
| Overview and decisions       | Podsumowanie i decyzje |
| Dependencies and conformance | Zależności i zgodność  |
| Methodology and evidence     | Metodologia i dowody   |
| Engineering assessment       | Ocena techniczna       |
| Findings and action          | Ustalenia i działania  |
| Glossary and sources         | Słownik i źródła       |
| Findings and plan            | Ustalenia i plan       |
| Evidence and reference       | Dowody i źródła        |

`Dowody i źródła` is the compact label - the expanded form `Dowody i materiały źródłowe` stays acceptable where a longer label reads better.

## Re-Translation After Restyle

When the English sibling report is restyled or reordered, rebuild the translated file by reordering its existing `##` blocks to the new order and translating only the added or changed sections - moved prose keeps its shipped translation, never retranslate it from scratch.
Run the mapped-copy gate (`map-translation.py` + `validate-report.py`) after the rebuild.

When the same Polish phrase maps different English contract phrases in different tables, the mapper keeps the first-seen pair and the mapped copy may flag the other use - for example `Zależności` inverting to `Dependencies` inside the scorecard, where `Dependency Health` is the governed dimension.
Resolve by giving the non-governed term a qualified Polish label in its contract table, or record the artifact in the validation report when both glosses are legitimate.
