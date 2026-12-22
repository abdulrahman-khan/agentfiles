---
name: gather-findings
description: "Mine the finished session for mistakes and inefficiencies, then persist durable lessons into scoped repo files so future sessions start smarter. Use for /gather-findings, 'gather findings', 'what could you do better', after a rough session, or when the same mistake happens twice."
---

The user wants this session's friction converted into durable guidance so the next agent session costs fewer tokens and repeats fewer mistakes.
The output is edits to repo steering files, not an apology paragraph. A lesson that exists only in chat is lost; a lesson in the right file is loaded by the next session automatically.

## What counts as a finding

Record only **non-obvious** issues - things the next agent could not have known by reading the repo:
- A correction from the operator ("no, not like that", "stop", "I already said").
- A wasted cycle: read-edited-re-read, re-running an expensive command, exploring files that turned out irrelevant, a tool call that failed for a discoverable reason.
- A wrong assumption about the environment (wrong python, wrong branch convention, a service that needs a flag nobody documented).
- A near-miss the repo's own checks did not catch.

Skip: ordinary compile errors, expected test failures, typos, anything already written down. The store stays small or it becomes noise that misguides future runs.

## The store is sharded by scope

A large repo has many small parts, and a lesson about one part must not tax sessions working on another. The layout:

```
LEARNINGS.md              # index only: one row per scope
.learnings/
  global.md               # repo-wide lessons (branching, commits, doc conventions)
  wsl-local-testing.md    # one file per area of work
  billing-api.md          # named for the part, not the ticket
```

Each index row is a **context pointer**: scope file, the trigger that should make an agent read it (a path glob or a standing activity), one line of what lives there.

```markdown
# LEARNINGS - index

Read this file at session start; open a scope file only when its trigger fires for what you are about to touch.

| Scope | File | Read when |
|-------|------|-----------|
| Global | [.learnings/global.md](.learnings/global.md) | always |
| Local testing (WSL) | [.learnings/wsl-local-testing.md](.learnings/wsl-local-testing.md) | running the app/tests locally, WSL setup, docker-compose |
| Billing API | [.learnings/billing-api.md](.learnings/billing-api.md) | touching `src/billing/` or invoice endpoints |
```

Scope = the smallest area of work that shares friction, not a directory tree. "WSL local testing" is one scope even though it spans dirs; "every file in src/" is too broad and should split.

## Steps

1. **Sweep the session.** Walk the conversation and list every candidate: what happened, what it cost (tokens, round-trips, operator time), and why. Include the operator's corrections verbatim - they are the highest-signal evidence in the session.

2. **Read the index and the scopes you touched.** Open root `LEARNINGS.md` (create from the template if absent), then only the scope files whose trigger matched this session's work. For each candidate, search that scope file for a similar lesson - a recurring mistake is a finding about the *rule*, not a new lesson: increment its Repeats column instead of adding a row.

3. **Write the findings.** Append each row to the scope file that owns it, picking the narrowest scope that covers it; a genuinely repo-wide lesson goes to `global.md`. New scope needed? Create the file, add its index row with a concrete trigger (glob or named activity). One sentence per Rule column, phrased positively (state the target behavior, never "don't X").

4. **Promote the strong ones.** Apply the ladder to every row with Repeats >= 1 or obvious high severity, one level per occurrence:
   - **Row in the scope file** - default home; read when the trigger fires.
   - **Standing rule in `AGENTS.md` / `CLAUDE.md`** - only when the lesson applies to nearly every session in this repo regardless of scope; these files carry always-on context cost, so add one navigation-pointer-length line, not a paragraph.
   - **Automated check** - when the lesson is mechanically checkable (format, naming, forbidden file, missing flag), propose the lint/test/hook that makes the lesson unbreakable; a check beats prose every time. Write the check only with the operator's go-ahead if it changes CI or hooks.
   - **Skill update** - when the lesson belongs to a recurring procedure, edit that skill instead of (or in addition to) the row.

5. **Curate.** While each touched file is open: delete or strike rows the codebase has made obsolete; merge duplicates; when a scope file exceeds ~25 live rows, retire the oldest Repeats=0 rows older than 90 days into its `## Archive` section, and consider whether the scope should split. Retire explicitly - never silently delete.

6. **Report.** Reply with: N new lessons (which scopes), M recurrences promoted, K rows retired, and the one promotion that matters most. Commit only when asked.

Completion criterion: every operator correction in the session is either recorded as a row, folded into an existing row's Repeats, or judged already-covered by an existing rule - and you can name which; and every index row's trigger is specific enough that an agent can tell fire from no-fire.

## Templates

Root index - see the example table above ("The store is sharded by scope"). Scope file:

```markdown
# LEARNINGS - <scope>

Lessons for <scope>. Owned by <paths/activities>. Repeats > 0 = the rule is not preventing recurrence; strengthen or promote it.

| # | Date | Type | Context | What went wrong | Rule (positive phrasing) | Repeats |
|---|------|------|---------|-----------------|--------------------------|---------|
```

Type: `tool` (environment/CLI quirk), `behavior` (agent habit), `workflow` (ordering/process), `architecture` (design decision), `communication` (output format).

## Pointers

- The sibling `whatsnext` skill consumes these files too: a lesson like "the state doc lives in docs/" belongs in `global.md` AND as a navigation pointer in AGENTS.md.
