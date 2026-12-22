---
name: rename-tab
description: Gives the current conversation a short, findable title. Use for /rename-tab or when the user asks to rename or title this conversation.
---

# Rename the current conversation

1. Pick a title from the whole conversation, not only the last message.
2. Rename the session with the agent's own command or tool. If it has none, give the user the title to paste.
3. Confirm the new title in one line.

## Title rules

- 2 to 5 words, about 40 characters at most.
- Name the topic or the thing being made, not the request. Write "checkout retry fix", not "help me fix the checkout".
- No filler such as "question about" or "write a".
- No dates, session ids or model names.
- Prefer a project name over a generic noun.
- If it could be confused with another recent conversation, add the word that tells them apart.
- Match the letter case of the user's other titles.

Never rename any other session unless the user names it.
