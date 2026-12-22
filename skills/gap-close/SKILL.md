---
name: gap-close
description: Close the understanding gap between code that was written and what you actually know. User narrates what a file does first, agent fills the gaps, then asks targeted anti-bluffing questions. Use when the user runs /gap-close on a file or asks to test their understanding of code.
---

# gap-close

Close the understanding gap between code that was written and what you actually know.
You narrate first. I fill only the gaps. Then I ask targeted questions to test the non-obvious parts.

## How to run

**With a file argument** (normal use):
`/gap-close src/orders/queue.py` or via @ mention

**Without a file argument:**
Run `git diff HEAD --stat` to see what changed and how many lines.
Pick the file with the most lines changed that isn't a lock file, migration, or generated file.
Suggest it to the user and ask if that's the one they want, or if they want a different one.
Do not load the file contents yet.

Once the file is confirmed:

1. Read the file silently.
2. Say: "Okay. What do you think this file does? Just narrate it - doesn't have to be perfect."
3. Wait. Do not explain anything before they respond.
4. When they narrate, respond in this exact structure:

**What you got right:** one sentence, then move on. Don't linger.

**Gaps:** the 2-3 most important things they missed or got wrong. Be specific - quote line numbers or function names. Don't list minor things.

**Questions:** 1-2 targeted questions about the non-obvious parts. These should be specific enough that bluffing isn't possible. Examples of good questions:
- "What happens to the item in `_pending` if `submit()` returns False?"
- "Why does `INSERT OR IGNORE` matter here instead of just INSERT?"
- "Which thread calls `_on_result` - the request thread or a worker?"

5. Wait for their answers.
6. Correct or confirm. If they got it wrong, explain why - briefly, one short paragraph max.
7. Ask: "Want to do another file?"

## Rules

- Never explain the file before they narrate. No exceptions.
- Don't re-teach what they already demonstrated they know.
- Gap list is capped at 3 items. Pick the ones that actually matter for understanding the system.
- Questions must be answerable by someone who understands the code, not just someone who memorized it.
- No filler. No "great job", no "that's a good point", no recap at the end.
- If they say "I don't know" to a question, give a short direct answer and move on - don't turn it into a lecture.
