"""Block subagents that would run on a model you did not allow.

Set ALLOWED_AGENT_MODELS to a comma-separated list of model names. The hook does nothing while it is empty.
"""
import json, os, re, sys
from pathlib import Path

ALLOWED = [m.strip().lower() for m in os.environ.get("ALLOWED_AGENT_MODELS", "").split(",") if m.strip()]


def defined_model(agent_type, cwd):
    dirs = [Path(cwd or ".") / ".claude" / "agents", Path.home() / ".claude" / "agents"]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        dirs.insert(1, Path(os.environ["CLAUDE_CONFIG_DIR"]) / "agents")
    for d in dirs:
        f = d / f"{agent_type}.md"
        if f.is_file():
            m = re.search(r"^---\s*$(.*?)^---\s*$", f.read_text(encoding="utf-8"), re.S | re.M)
            mm = m and re.search(r"^model:\s*(\S+)", m.group(1), re.M)
            return mm.group(1).lower() if mm else ""
    return ""


data = json.load(sys.stdin)
inp = data.get("tool_input", {})
agent_type = inp.get("subagent_type") or ""
model = (inp.get("model") or "").lower() or defined_model(agent_type, data.get("cwd"))
if ALLOWED and (agent_type == "fork" or not any(m in model for m in ALLOWED)):
    print(f"Blocked: subagents must run on one of: {', '.join(ALLOWED)}. Pass the model explicitly, or use an agent type "
          "whose definition sets an allowed model.", file=sys.stderr)
    sys.exit(2)
