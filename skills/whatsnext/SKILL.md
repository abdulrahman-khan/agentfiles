---
name: whatsnext
description: "Grounded what's-left / next-steps report backed by evidence, not memory. Use for /whatsnext, 'what's next', 'what's left', 'where are we', or before resuming stalled work."
---

The user wants to know the current state of the work and the next moves.
Produce a report where every claim is backed by something you just read or ran - never by conversation memory alone, because memory is what may have gone stale.

## Steps

1. **Fix the scope.** One project or task. If the cwd is a repo, that repo. If the cwd is a workspace root holding many repos, run the `project-standup` skill first and let the user's question narrow which repo to report on.

2. **Gather evidence.** Check every source that exists here, in this order. Skip silently what does not exist:
   - `git status`, `git log --oneline -10`, unpushed commits (`git log @{u}..HEAD --oneline`), current branch.
   - State docs: `PROJECT-STATE.md`, `HANDOFF.md`, the notes folder, `CHANGELOG` (read-only), the TODO/Next section of `CLAUDE.md` / `AGENTS.md` / `README`.
   - Lessons: the `LEARNINGS.md` index, plus any scope file whose trigger matches this work (see the `gather-findings` skill) - blocked items often repeat a mistake already recorded there.
   - Execution truth: do tests or a build exist (Makefile, package.json scripts)? Run the cheap/fast one if it has been touched this session; otherwise note "test state unknown" rather than guessing.
   - Conversation history: corrections, promises made, tasks you were mid-way through.
   - Open tickets/issues if a tracker CLI is configured and the task references one.

3. **Reconcile.** A step counts as done only with evidence: a commit, a passing check, a file that exists, a doc that says so.
   When state docs and git disagree, report both: git is what *happened*, docs are the *intent*. Name the disagreement as its own line instead of silently picking one.

4. **Report.** Use exactly this shape, in this order:

   ```
   ## <project> - <one-line orientation>

   **Done (verified)**
   - <item> - <evidence: commit / file / passing check>

   **Next** (numbered, max 5, ordered by dependency)
   1. <action> - first command or file to touch. ~<time estimate>

   **Blocked**
   - <item> - <why, and the one thing that unblocks it>

   **Needs you**
   - <decision or input only the operator can supply>
   ```

   Cap each section; if "Next" wants more than 5 items, the 6th onward are not next, they belong in a backlog mention of one line.

Completion criterion: every Done item names its evidence, every Next item names the concrete first action, and the reader can start work without asking a follow-up question.

## Rules

- Read-only skill: gather, report, stop. Wait for the user to pick a Next item before doing any of it.
- Prefer the repo's own state docs for intent; the `AGENTS.md` known-non-issues section (if present) suppresses items that look stalled but are deliberate.
- Fresh session with no git? Report from docs and files alone and label the section "no git evidence".
- "Needs you" stays empty when nothing awaits the operator; do not manufacture one.
