---
name: wat
description: "Very quick recap of this conversation: what we're doing and what got done. Use for /wat, 'wat', 'what are we doing', 'recap'."
---

Give the user a fast recap of the current conversation so they can re-orient.
Source is the conversation itself; do not run tools or gather extra evidence.

Output exactly this shape, nothing else:

```
**Doing:** <one line - the goal of this conversation>

**Done:**
- <thing finished>
- <thing finished>
```

## Rules

- Max 5 bullets under Done, each one short line. Merge small items.
- Only list what was finished. If nothing is finished yet, write "- nothing yet".
- No next steps, no questions, no preamble, no closer. That is what `/whatsnext` is for.
- Read-only: report and stop.
