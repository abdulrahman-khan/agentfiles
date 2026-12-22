---
name: walkthrough
description: Walk through changed files 2 at a time, explaining each with raw notes + arrow flow format
---

# Walkthrough

Walk through the current git changes file by file, 2 at a time, using the raw notes + arrow flow format.

## How to run

1. Run `git diff HEAD --name-only` to get the list of changed files. If there are no uncommitted changes, use `git diff HEAD~1 --name-only` to get files from the last commit.
2. Present 2 files at a time. For each file:

**Format for each file:**

```
### <filename>

**Notes:**
- what the file does (one line)
- key design decisions
- what comes in, what goes out
- anything non-obvious or worth flagging

**Flow:**
input/trigger
→ step one
→ step two
→ output or side effect
→ edge case: what happens
```

3. After each pair, stop and wait. Do not continue until the user says to go next.
4. When all files are done, say "All done."

## Rules

- No prose paragraphs
- No examples unless the user asks
- No preamble - start with the first pair immediately
- Keep notes tight - 3 to 5 bullets max per file
- Keep flow tight - show the logic path, not every line of code
