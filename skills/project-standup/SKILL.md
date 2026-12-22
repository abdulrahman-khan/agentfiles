---
name: project-standup
description: One-screen status of every git repo under a folder - what is active, what is stale, and what has uncommitted work at risk. Use when the user asks what they are working on, what they forgot, or for a status across projects.
---

# Project standup

```
python scripts/standup.py --root <folder with your repos>
python scripts/standup.py --root <folder> --write-note status.md
python scripts/standup.py --root <folder> --json
```

It uses only the Python standard library and git.
It changes nothing in the repos. `--write-note` replaces the file you name.

| Group | Last commit |
|---|---|
| ACTIVE | within 7 days |
| STALE | 8 to 30 days ago |
| DORMANT | more than 30 days ago |
| FRESH | no commits yet |

Each row shows the branch, uncommitted changes and unpushed commits.
If a repo has a state file such as `PROJECT-STATE.md`, `HANDOFF.md`, `TODO.md`, `AGENTS.md` or `CLAUDE.md`, the first line under a "Next", "Open" or "Todo" heading becomes the hint.

## Reporting

- Lead with uncommitted work in dormant repos. That is the work most likely to be lost.
- Use the script's counts. Never estimate.
- Read a repo's own state file before suggesting its next step.
- An unpushed count of 0 can also mean the branch has no upstream.
