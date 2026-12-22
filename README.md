# agentfiles

Like dotfiles, but for coding agents.
These are the skills, rules, hooks and connections I use with Claude Code, OpenCode, Qwen Code and Hermes.

| Folder | What is in it |
|---|---|
| `skills/` | Skills I wrote. Each one covers one kind of task. |
| `rules/` | The global instructions every agent reads, my reply style, and commands an agent may never run. |
| `hooks/` | Python scripts that block an agent before it does something I don't allow. |
| `agents/` | Two subagents: a cheap read-only scout and a builder. |
| `connections.md` | The MCP servers and connectors I use. |

## Skills

| Skill | What it does |
|---|---|
| `jira-ticket` | Writes Jira tickets that define the problem before the solution. |
| `git-commit` | How I want commits split, worded and approved. |
| `whatsnext` | Reports what is left on a project, with evidence for each claim. |
| `wat` | Short recap for when I lose track of a session. |
| `gather-findings` | Turns a session's mistakes into rules the next session reads. |
| `gap-close` | I explain a file first, then the agent fills the gaps and quizzes me. |
| `walkthrough` | Goes through changed files two at a time. |
| `visual-brief` | Explains a plan as a page of diagrams. |
| `ui-research` | Turns a UI idea into a mockup and a verdict on how to build it. |
| `unslop-ui` | Cleans up a screen that looks generated. |
| `llm-integration` | Rules for code that calls a model and reads its output. |
| `project-standup` | Shows which repos are active, stale or holding uncommitted work. |
| `agent-cron-jobs` | Sets up and debugs scheduled scripts and agents. |
| `rename-tab` | Gives a conversation a title I can find later. |
| `meeting-recording-extract` | Turns a meeting recording into a transcript and a digest. |
| `document-transcription-audit` | Checks notes against the document they came from. |
| `html-screenshot-verification` | Screenshots a local page to check that it renders. |
| `study-note-rework` | Reworks course notes and builds exam guides. |
| `fix-offscreen-window` | Brings a Windows app back when it opens off-screen. |

## Install

Skills, using the [skills CLI](https://github.com/vercel-labs/skills):

```
npx skills add abdulrahman-khan/agentfiles
```

Hooks: copy `hooks/*.py` into `~/.claude/hooks/`, then merge `hooks/settings.example.json` into `~/.claude/settings.json`.

`limit-agent-models.py` does nothing until you list your allowed models in `ALLOWED_AGENT_MODELS`.
The two agents use your default model. Add a `model:` line to run them on a cheaper one.
