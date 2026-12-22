---
name: ui-research
description: "Research pass that turns a UI improvement idea into a product-accurate mockup plus a written implementation verdict. Use for /ui-research, 'do a research pass on this UI', 'should we use a library for this', 'is this the right implementation', 'mock this screen', or before rebuilding any hand-rolled chart, grid, dashboard or report."
---

The user wants to know whether a UI idea is worth building, what it should actually look like, and whether a library should carry it. Two artefacts, in this order: a mockup that looks like the real product, and a research note with a verdict and sources.

## Steps

1. **Read the real stack first (5 minutes).** Open the app's `package.json`, its CSS/token config (Tailwind config, theme file, CSS variables), and one real page component for the area being redesigned. Record the framework major version, CSS approach, token names, icon library, and **whether a component or chart library is already installed**. Designing against a library the repo does not have is the failure mode that makes a mockup useless.

2. **Mine the schema for real taxonomies and real content (10 minutes).** Read the DDL, enums, seed data and any client-supplied documents. Every category, status, unit and label in the mockup must come from there, not from what usually appears in this kind of screen. If a grouping is genuinely yours, label it a proposal and name the person who must sign it off. Do not invent an enum because the screen needs axes; find the enum the product already stores and derive the axes from it.

3. **Pin the hard constraints.** PHI/PII or data-residency rules usually ban hosted chart services and third-party analytics. Write the constraint list down before choosing anything.

4. **Build the mockup as one self-contained HTML file in a local-only notes folder (~1 hour).** Rules that keep it honest:
   - Copy the app's real token values into the theme, and use the app's class names, so transplanting is mechanical.
   - Real component shape, fake numbers. No production data.
   - Vanilla JS that renders the DOM you would render in the framework; a transplant diff should be small.
   - No new dependency, and no component library the repo does not already use.
   - Ship the working state only: no annotations, watermarks or "concept" styling in the product area.
   - Keep the JS in sidecar source files plus a small splice script; never hand-edit a large generated HTML file.
   - Label any placeholder computation as a placeholder in the UI, or it becomes an accidental spec.

5. **Preview over HTTP, never `file://`.** `python -m http.server <port> --bind 127.0.0.1` in the mockup's folder (background), and bump `?v=N` every pass or you will debug a stale cached copy.

6. **Verify every pass in a real browser, with numbers (5 minutes a pass).** Assert computed styles, track counts, element counts and `getBoundingClientRect()`; read console errors every pass; screenshot every pass. Two traps that cost real time:
   - A viewport screenshot cannot prove bottom-aligned content: a fixed-height container drawn with little data looks identical to a broken one. Test with the *shortest* dataset.
   - Auto-sizing layouts hide bugs. Four items in a `repeat(auto)` grid look correct while being four times wider than the page beside them. Fix track counts when columns must be comparable.

7. **Run the library/a11y/print research as a background subagent; read only its summary.** Hand it the verified facts from steps 1-3 so it does not re-derive them, and require a file with a comparison table plus a URL for every claim. For each candidate: current version, minzipped size, licence, **peer-dependency compatibility with the app's framework major**, SSR safety, tree-shakeability, the accessibility output it actually emits, and whether it can run without sending data to a third party. Then ask the deciding question: **what does this dependency remove from the codebase?** If the layout maths, axes and tooltips would still be ours to write, it adds supply-chain risk and changes nothing - hand-roll it. Record unverified numbers as unverified.

8. **Default to primitives over kits.** The usual correct verdict for a token-customised app with no component library: no chart library, but adopt unstyled, framework-agnostic accessibility primitives (focus trap, listbox, tooltip, dialog, popover positioning) when the screen needs focus return and overlay behaviour.

9. **Audit the accessibility of what you just built and fix it in the same pass.** Recurring failures on dense data screens, with the fix:
   - Interactive `<text>` or `<title>` inside SVG: the `<title>` becomes the SVG's accessible name and a browser-native tooltip you cannot style, so the announced name and the visible label disagree. Make decorative visual SVG `role="img"` with an `aria-label`, and put interactive controls in real HTML buttons.
   - Colour-only encoding: add a second cue inside the mark (a number, shape or pattern), not just a legend.
   - Hover-only information: put a text equivalent on the page, or make the control focusable.
   - Toggle buttons with no pressed state: `aria-pressed`. Filter chips that change silently: `aria-live`.
   - Clickable text below a 24x24px target (WCAG 2.2 target size).
   - A control hidden behind `sm:hidden` as the only mobile path for a desktop-only affordance.

10. **Do a print/PDF pass whenever the artefact is a report.** `@page { size: A4 landscape; margin: 10mm }`, `print-color-adjust: exact` on everything or the palette greyscales out, hide controls and any mockup chrome, `break-inside: avoid` per section, cap chart SVG height, and a real `<button>` calling `window.print()`. Then emulate print media and confirm computed `display` actually changed.

11. **Write the verdict to a dated note and index it.** Comparison table, hand-rolled vs library, component library, accessibility gaps with WCAG numbers, print/PDF, sources. Add the row to the project's notes index in the same edit.

12. **End by listing what needs a human.** Every mapping, threshold or definition you proposed goes in a short list addressed to a named owner, with your recommended answer next to each.

## Do not

- Do not invent enums, categories or business rules to fill a chart.
- Do not paste real customer or user data into a mockup, log or commit.
- Do not use a hosted rendering or analytics service for sensitive data.
- Do not commit the mockup or the research note unless asked; they normally live in the repo's local-only notes directory.
- Do not present a menu of libraries without picking one.
- Do not trust a screenshot on its own, and never trust one for bottom-aligned content.
