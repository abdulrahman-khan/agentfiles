---
name: jira-ticket
description: Write, review and publish Jira tickets in a problem-first style, for any project on any Jira site. Use when creating, editing, splitting or reviewing a Jira ticket, or when the user says "make a ticket", "file this", "write this up as a ticket" or pastes a ticket to rework.
---

# Jira Ticket

A ticket is a problem statement another developer can act on without asking questions.
The problem is defined before any solution appears in the body.

## Template

```markdown
**Status:** Not Started

**Priority:** <High/Medium/Low>

**Depends on / Needs:** <tickets or external resources the work cannot start without; delete the line if none>

**Goal:** <one sentence of behaviour change, observable from outside the code>

**Context:** <1-3 sentences: the symptom, where it was seen (file + symbol), the risk if left alone>

**Scope:**

- <imperative bullets, each one bounded; name files and symbols>

**Done when:** <acceptance a third party can check: numbers, thresholds, command output>
```

Fields are exactly these, plus an optional `**Test:**` line when verification is not obvious from Done when.
No Out of scope line: do not document adjacent work.
Title: short, behaviour-first, no ticket-type prefix ("Failed payments retry on their own", not "Fix: add retry loop").

## Writing rules

1. **Goal states behaviour, never implementation.** "A failed upload resumes on its own instead of losing the file", not "add a retry loop to the upload client". Implementation goes in Scope.
2. **Context names the symptom at file + symbol.** Symbols survive refactors, line numbers rot. If the project has no code yet, name the screen, endpoint, dataset or doc instead.
3. **Done when is checkable.** A third party could judge it without you: "runs 1h unattended", "p95 under 200 ms", "`pytest tests/x` passes".
4. **One problem per ticket.** If Scope needs "and then" twice, it is two tickets.
5. **If the Goal won't fit one sentence, the problem is not defined yet.** Read the code or reproduce first. A foggy ticket forwards the confusion.
6. **Concise, plain wording.** No filler, no em dashes, no semicolons, no restating the title in the Goal. Scope bullets start with a verb.

Priority, unless the project defines its own guide:
- **High**: blocks other work or a contract between systems, or touches security, PII or legal obligations.
- **Medium**: correctness risk with a measurable cost (lost or double-counted data, wrong output).
- **Low**: performance or quality work with no deadline.

## Project config

Before drafting, find the project's Jira settings. Check in this order and stop at the first hit:
1. A `Jira` section in the repo's `CLAUDE.md` / `AGENTS.md`, or a `docs/**/jira*.md` file.
2. `~/.config/.jira/.config.yml` (jira-cli) for the site and login. Its default project may be the wrong one, so confirm the key.
3. Ask once for: site, project key, issue type, labels, parent epic.

Use what the repo file says for issue type, labels, parent epic, priority guide and any site quirks.
If the repo has no Jira section, offer to add one (5 lines: site, project key, issue type, default labels, parent epic) so the next session skips the question.

## Workflow

1. **Ground it.** Read the code or doc the ticket is about so Context names real files and symbols. Check the board for duplicates: `jira issue list -p <KEY> --plain --columns key,status,summary`.
2. **Draft** title + body and show them to the user. Never create, comment, transition or link without explicit approval.
3. **Publish** via REST (jira-cli create/edit are unreliable on Windows). Auth = jira-cli `login` + `$env:JIRA_API_TOKEN`, Basic auth. Never print the token.
   ```powershell
   $cfg = Get-Content ~/.config/.jira/.config.yml -Raw
   $login = ([regex]'(?m)^\s*login:\s*"?([^"\r\n]+)"?').Match($cfg).Groups[1].Value.Trim()
   $h = @{Authorization = "Basic " + [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("${login}:$env:JIRA_API_TOKEN"))}
   $p = @{fields=@{project=@{key='<KEY>'}; issuetype=@{name='Task'}; summary=$title; description=$body; priority=@{name='Medium'}; labels=@()}} | ConvertTo-Json -Depth 6
   Invoke-RestMethod -Method Post -Uri '<site>/rest/api/2/issue' -Headers $h -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($p))
   ```
   The `fields` wrapper is mandatory. API v2 takes the description as a plain markdown string. v3 wants ADF, so stay on v2.
4. **Epic and owner.** Set `parent` to the epic key if the project uses one. REST creates assign the API account, so unassign in a follow-up PUT (`@{fields=@{parent=@{key='<EPIC>'}; assignee=$null}}`) unless the user names an owner.
5. **Dependencies.** Link real blockers natively: `jira issue link <blocked> <blocker> Blocks` (this CLI verb works).
6. **Report** as "KEY-XX - Title", never the bare key.
