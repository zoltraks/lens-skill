# Accessibility Baseline

## Purpose

> **Scope:** The source-inspectable subset of WCAG 2.2 and WAI-ARIA practice

> **Key items:** conditional `ACC` criteria family, checkable conformance criteria, keyboard and focus rules, ARIA discipline, media and form requirements

This file distills the WCAG 2.2, WAI overview, ARIA Authoring Practices, and MDN sources listed in `references/source-catalog.md` into the constraints an audit can verify from markup and script source.

Snapshot date: 2026-10-27.

Screen-reader behavior and rendered contrast are not source-verifiable.

This file covers only what markup and scripts prove.

Feeds `assessment/best-practices.md` and the accessibility pillar of `references/stacks/web.md` subjects.

## Conditional Criteria Family

A UI-bearing subject activates the conditional `ACC` accessibility family during Criteria Planning.

A subject is UI-bearing when `frontend` is a primary or secondary nature, or when inspected evidence shows production rendered markup, a browser client, or a desktop shell even when the domain profile is still being corrected.

When no such surface exists, omit the family and record the deliberate omission for Scope Exclusions rather than manufacturing `N/A` rows.

When a UI-bearing surface first appears after the criteria freeze, the post-freeze applicability-change protocol governs the late addition.

The family is additive conformance criteria, not a new score-channel dimension.

Each entry uses `channel: "conformance"`, `catalogue_id: null`, the canonical `compliance` dimension, and this file as its source.

In a multi-project model, the dimension carries the project prefix, and a repeated entry takes the same `-02`, `-03` style suffix as duplicated score-channel criteria while `catalogue_id` stays null.

Its `weight` is `1` because the model schema requires a positive number, and the weight has no scoring effect.

The shared `method` is the accessibility census plus targeted source inspection.

The shared `sufficiency` rule is a fully enumerated denominator with each row resolved or explicitly bounded as unresolved, using `INSPECTED` or `STATICALLY_DERIVED` evidence.

| Criteria       | Criticality | WCAG 2.2 class                                                              | Census denominator                                                                       | Expected source-inspectable result                                                              |
|----------------|-------------|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `ACC-CONTRAST` | medium      | 1.4.3 Contrast (Minimum), 1.4.11 Non-text Contrast                          | Author-specified text, background, component, and focus-indicator color pairs            | Resolved pairs meet 4.5:1 or 3:1 as applicable                                                  |
| `ACC-ALT`      | medium      | 1.1.1 Non-text Content                                                      | Production images, icons, canvases, image inputs, and meaningful visual media            | Meaningful non-text content has a text alternative, decorative content is marked decorative     |
| `ACC-FORM`     | medium      | 1.3.1 Info and Relationships, 3.3.x Input Assistance, 4.1.2 Name/Role/Value | Production form controls, custom form widgets, and validation messages                   | Controls expose programmatic labels or instructions, and errors are programmatically associated |
| `ACC-KEYBOARD` | high        | 2.1.x Keyboard, 2.4.7 Focus Visible                                         | Production interactive elements, custom widgets, dialogs, menus, and focus-handling code | Every interactive surface is keyboard operable, visible in focus, and free of keyboard traps    |

These criteria measure source-inspectable exposure only.

A `PASS` never claims rendered WCAG conformance, assistive-technology behavior, or compliance certification.

### ACC-CONTRAST

Enumerate author-specified color rules, design tokens, theme objects, inline styles, and focus-indicator overrides in production UI source.

Resolve token or variable references as far as the source permits, and classify each text/background or component/background pair by text size and UI role where the markup or style context resolves it.

Derive ratios from resolved colors with the WCAG contrast formula `(L1 + 0.05) / (L2 + 0.05)`, where `L1` is the lighter relative luminance.

For sRGB channels in the range 0 to 1, linearize each channel `c` as `c / 12.92` when `c <= 0.04045` and as `((c + 0.055) / 1.055)^2.4` otherwise, then calculate `L = 0.2126R + 0.7152G + 0.0722B`.

Transparent or composited colors resolve only when the final source-derived composite color is known.

Normal text requires 4.5:1, large text requires 3:1, and user-interface components plus graphical objects require 3:1 against adjacent colors.

Large text means at least 18 point, about 24 CSS pixels, or at least 14 point bold, about 18.67 CSS pixels.

Exclude inactive components, purely decorative presentation, and logotypes only when source context proves the WCAG exception applies.

`outline: none`, `outline: 0`, or removal of the platform focus indicator without a visible replacement is evidence for `ACC-KEYBOARD`, while a present focus indicator whose colors fail the applicable ratio is an `ACC-CONTRAST` violation.

Unstyled native text and controls are outside the author-specified-pair denominator.

Text placed over an image, gradient, or video surface enters the denominator as unresolved unless the source statically resolves the effective background colors.

A zero denominator resolves `PASS` as no author-created contrast risk, never as a rendered contrast proof.

Dynamically themed, inherited, single-sided, or runtime-computed colors that cannot be statically resolved are unresolved rows, not passes and not automatic violations.

### ACC-ALT

Enumerate production `<img>` elements, `<picture>` wrappers and their fallback images, `<input type="image">`, SVG or icon components, canvas surfaces, icon-only buttons, and meaningful visual media.

A meaningful image or control needs a text alternative or accessible name that serves the same purpose.

A decorative image needs empty `alt=""` or an equivalent explicit decorative marking.

Missing `alt`, missing accessible names on icon-only controls, and canvas or icon content with no equivalent text are violations.

Suspicious alternatives such as filenames, placeholder text, or repetition of the surrounding caption are candidates confirmed by reading the local context.

### ACC-FORM

Enumerate production `input`, `select`, `textarea`, form-associated custom elements, and validation messages.

Hidden controls are outside the label denominator, while submit, reset, and image-button controls still need accessible names.

A control passes when it has a persistent associated `<label>`, `aria-label`, or `aria-labelledby` source, or an equivalent framework mechanism that resolves to one.

A placeholder is not a label.

Error identification passes when the error text is programmatically tied to the control through `aria-describedby`, an equivalent framework binding, or a surrounding structure whose relationship is explicit in source.

A custom form control also needs the name, role, and state exposure required by 4.1.2.

### ACC-KEYBOARD

Enumerate native links and buttons, elements carrying click or pointer handlers, custom widgets, dialogs, menus, roving-focus containers, and focus-handling code in production UI source.

A non-native element with click or pointer behavior is a violation when it lacks a keyboard activation path or keyboard focusability.

A missing equivalent role is separately confirmed against the 4.1.2 baseline rather than assumed to prove a keyboard failure.

A positive `tabindex` is a candidate rather than an automatic defect.

Confirm it as a violation only when the source shows it reordering focus away from DOM order.

Focus-management code that can cycle focus inside a dialog or menu needs an escape, close, or outbound path.

A trap that cannot be ruled out stays unresolved rather than being assumed.

Focus suppression is a violation in this entry when the missing visible indicator prevents keyboard users from perceiving position.

### Family Outcome Rules

For a non-empty denominator, `PASS` requires zero confirmed violations and resolution of every row in the entry's denominator.

`PARTIAL` covers confirmed violations bounded to a subset, or unresolved rows while at least half the denominator is resolved.

Its mastery fraction is confirmed clean rows divided by the full denominator, with unresolved rows counted as not clean.

When no row is confirmed clean, `PARTIAL` is unavailable: use `FAIL` when a violation is confirmed and `UNKNOWN` when none is.

`FAIL` applies when the implementation is systematically absent, a violation sits on a primary user journey, or the census shows the class is generally unhandled.

`UNKNOWN` applies when fewer than half the denominator rows can be resolved and the census carries no confirmed violation.

`NOT_APPLICABLE` applies when the entry's own denominator is absent, such as a UI with no form controls for `ACC-FORM`, with `deployment-model` as the model basis.

`NOT_ASSESSED` requires the recorded skip reason demanded by the frozen-denominator reconciliation.

Markup structure is `INSPECTED` evidence, while calculated contrast ratios and multi-hop token resolution are `STATICALLY_DERIVED` evidence.

## WCAG 2.2 Source-Inspectable Criteria

From https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/standards-guidelines/wcag/ - the Level A/AA subset checkable from source.

- 1.1.1 Non-text Content: `<img>` needs `alt`. Decorative images use empty `alt=""`.
  Missing `alt` is a defect.
- 1.2.x Media: `<video>` carries `track kind="captions"` / `subtitles` for prerecorded audio content. `<audio>` equivalents for speech.
- 1.3.1 Info and Relationships: form controls have associated `<label>` or `aria-label` / `aria-labelledby`. `<table>` data cells associate via `<th>` / `scope` / `headers`.
- 1.4.1 Use of Color: color-only signals (red/green status without text or icon) are findings when visible in source.
- 2.1.x Keyboard: `tabindex`, `keydown` / `keyup` handlers, and no keyboard traps (`tabindex="-1"` containers that swallow focus).
  `onclick` -only divs with no keyboard path are defects.
- 2.4.x Navigable: `<title>` per page, visible focus indicator must not be removed (`outline: none` without an alternative), skip links for keyboard users when heavy nav precedes content.
- 3.1.1 Language of Page: `<html lang>` present (stack-level check in `references/stacks/web.md`).
- 3.3.x Input Assistance: error identification text near the field, `aria-invalid` + `aria-describedby` for programmatic association.
- 4.1.2 Name/Role/Value: custom controls expose name, role, and state - div-buttons without `role="button"` / `tabindex` / `aria-*` are defects.

## ARIA Discipline

From https://www.w3.org/WAI/ARIA/apg/.

- First rule of ARIA: use native HTML before ARIA.
  `role` / `aria-*` on elements that already carry the semantics (`<button role="button">`) is redundancy, on `div` + `onclick` it's the defect fix.
- `role="dialog"` needs `aria-modal`, focus management, and `aria-labelledby`.
  `role="alert"` announces without focus.
- ARIA must not conflict with native semantics (`<a href>` gets no `role="button"` need).
  Hidden content (`display:none`) must not carry ARIA-focusable children.
- `aria-live` regions announce async updates. Their absence on status feeds is an observation, their misuse (live on rapidly-changing regions) is too.

## MDN Practical Anchors

From https://developer.mozilla.org/en-US/docs/Web/Accessibility.

- Focus order follows DOM order. Reordering with CSS `order` / `float` while DOM order differs creates a focus/source mismatch.
- `prefers-reduced-motion` media query is the vestibular-safety hook.
  Animations that ignore it are an observation.
- Touch targets and `pointer` events need pointer-type alternatives beyond hover-only interaction.

## Maintainer-Standard Floor

From the maintainer's accessibility standard.

- WCAG 2.2 Level AA is the declared floor: axe-core reports zero violations in CI, every interactive element is keyboard-operable with a visible `:focus-visible` style (3:1 minimum), text contrast meets 4.5:1 (3:1 large text, 3:1 UI components), no information is color-only, custom widgets follow the ARIA Authoring Practices patterns, 200% zoom works without horizontal scroll (400% with reflow), and `prefers-reduced-motion` is respected.

## Live Check

When web fetch is available, spot-check one success-criteria number against the WCAG 2.2 text and one pattern name against the ARIA APG.

Record whichever baseline - this snapshot or the live pages - the audit used, and note drift in Known Limitations.

The check is best-effort, never blocks the audit, and never executes the audited project.
