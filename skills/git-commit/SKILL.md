---
name: git-commit
description: How to split commits, word them and get them approved. Use before staging, writing a commit message, amending, or planning a batch of commits in any repo.
---

# Git commits

The repo's own recent `git log` beats this file.

Enforced by the hooks in this repo if you install them: no AI co-author trailer, no `git add -A` / `.` / `-f`, no `git commit -a`, no push, subject on one line with a blank line before the body, no em dash. If a hook blocks you, fix the message; never bypass with `--no-verify`.

Rules the hooks cannot check:
- One commit = one reason to change; tests ship with the code they test; mechanical changes (format, rename, deps) stay out of behaviour commits.
- Body: at most 3 jot-note bullets (lowercase fragments, say why), at most ~3 commits per batch.
- Every commit leaves the repo working. Fix your own unpushed commit with `--amend` / `--fixup`, never a "fix the fix" commit.
- Write the message to a file and use `git commit -F <file>`.

Approval flow:
1. Draft every message and show them all in chat as raw text (never in code blocks).
2. Commit only after the user approves. They may edit the wording.
3. Pushing is a separate step that needs its own OK. Hand over the push command.
