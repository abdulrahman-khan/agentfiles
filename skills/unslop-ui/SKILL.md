---
name: unslop-ui
description: Unslop a screen so it reads as designed for the person using it, not generated. Use when the user says a UI looks vibecoded, messy or cluttered, asks to clean up, polish or tighten a page, or asks to check its spacing, labels or flow.
---

# Unslop UI

A screen is slop when it is correct for the machine but tiring for the human: every field shown, every card the same weight, spacing that drifts, the same fact said twice.
The goal is a screen the real user (someone between meetings, someone on a phone) understands in one pass and acts on without hunting.
Evidence comes from the rendered page, never from reading JSX alone.

## Steps

1. **Name the user and the job.**
   Write one line: who opens this screen, why, and the one action they most often came to do (the primary action).
   Read the area's spec or code map first if the project has one; the job comes from the domain, not from the component tree.
   Done when the line names a person, a moment and a primary action.

2. **Render the before.**
   Screenshot the real page at 1440px and 390px with realistic mock data, in the states that matter (filled, empty, read-only, error, another user's record).
   Use the project's browser test harness; [HARNESS.md](HARNESS.md) has the throwaway-spec pattern.
   Done when you have looked at every screenshot yourself.

3. **Walk the flow as that user.**
   Starting at the top, narrate what they read and what they do next for the job in step 1.
   Note every place they would pause: hunting for the primary action, re-reading a label, scrolling past a dead card, meeting the same fact twice.
   Done when you can say, in order, the path the user takes and where it snags.

4. **Audit against the checklist below.**
   Apply every rule to every section of the screen and list all findings before editing anything.
   Done when every rule has been applied and each finding names the element and the fix.

5. **Fix in one pass.**
   Change the page and any shared component it uses.
   A shared component gets an opt-in prop (`wide`, `divided`) whose default keeps every other screen exactly as it was.
   Keep behaviour and data flow intact; this is layout, hierarchy and copy.

6. **Render the after and compare.**
   Re-shoot the same widths and states, look at each, and fix what the new layout broke (wrapping titles, squashed columns, orphaned rules).
   Run the typecheck, lint and the project's test suites, then delete the throwaway spec.
   Done when both widths look right and every suite is green, or a failure is shown to predate the change.

7. **Report.**
   List what changed as before -> after with the measurement or reason, name any shared-component props added, and update the project's code map if it describes the screen.

## Checklist

**Spacing system.**
Pick one card padding, one card-header height, one gap between cards, and apply them everywhere on the screen.
Measure on the screenshot: every card title and body edge should sit on the same x; a title 4px off its neighbours is a finding.
Rules divide sections inside a card; a rule directly under a card heading that already has one is a double rule.

**Type and colour.**
One style per level: every section title the same size, weight and colour.
One primary action on the screen gets the filled button; everything else is outline or a text link.
Red is for the one thing that is wrong, said once.

**Labels earn their place.**
Keep a label when the value is ambiguous without it ("Staff: Test User").
Drop it when the value explains itself (a date, a status chip, a name in a breadcrumb).
Copy says what to do next in the user's words, not the system's.

**Each fact once.**
The same name, status or deadline shown in two places is a finding; keep it where the user looks when they need it.
Two messages stacked to say one thing (a red footer plus a red due line) collapse into one.

**No callouts by default.**
A callout is a tinted box with an icon or coloured left border that sets a note, tip or warning apart from the content around it.
Every callout on the screen is a finding: put the sentence next to the thing it is about as plain text, or drop it.
Keep one only when missing it causes real harm the user cannot undo (data loss, a legal or safety consequence), and the report must say why.

**Pills only where they work.**
A pill is a rounded, tinted chip or badge around a short value.
A pill earns its place when it does a job: a status the user scans a list for (Overdue, Draft), a filter they can remove, an option they can toggle.
Static metadata in a pill (category, type, role, a row of tags) is a finding: show it as plain text, comma-separated if there are several.
A row where most values are pills has no pill that stands out, so keep the one the user scans for and flatten the rest.

**Order follows the job.**
The screen reads top to bottom in the order the user needs things: context, then what needs attention, then the primary task, then reference.
A card for a small edit (attendees, one setting) folds into the section it edits as an inline Edit.
A card with nothing to act on in the current state collapses to one line or hides.

**Phone width.**
At 390px: no sideways scroll, titles never wrap mid-phrase, multi-column rows stack into readable blocks, controls stay finger-sized.

**States.**
Every state from step 2 reads deliberately: empty says what will appear and how, read-only drops the controls instead of disabling them, errors sit next to what failed.
