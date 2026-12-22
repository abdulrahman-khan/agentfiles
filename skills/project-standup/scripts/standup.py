#!/usr/bin/env python
"""Project standup: one-screen status for every git repo under a folder.

stdlib only. Run: python standup.py [--write-note PATH] [--json] [--root PATH]
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE_FILES = [
    "PROJECT-STATE.md",
    "HANDOFF.md",
    "TODO.md",
    "AGENTS.md",
    "CLAUDE.md",
]
SECTION_WORDS = ("next", "open", "todo", "current focus", "where")
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
ROOT = Path(".")


def git(repo, *args):
    r = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return r.stdout.strip() if r.returncode == 0 else None


def state_hint(repo):
    for rel in STATE_FILES:
        f = repo / rel
        if not f.is_file():
            continue
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        section = ""
        for line in lines:
            if line.startswith("#"):
                section = line.lstrip("# ").strip().lower()
                continue
            if not line.strip() or line.lstrip().startswith(("|", "```", ">", "- [")):
                continue
            if section and any(w in section for w in SECTION_WORDS):
                return line.strip()[:140]
    return ""


def recent_mtime(d, days=7):
    """Max file mtime in d (depth 2) within `days`, else None."""
    cutoff = datetime.now().timestamp() - days * 86400
    newest = 0.0
    try:
        for root, dirs, files in os.walk(d):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
            rel = Path(root).relative_to(d)
            if rel.parts and len(rel.parts) >= 2:
                dirs[:] = []
            for fn in files:
                try:
                    m = os.path.getmtime(os.path.join(root, fn))
                except OSError:
                    continue
                newest = max(newest, m)
    except OSError:
        return None
    return datetime.fromtimestamp(newest).date().isoformat() if newest > cutoff else None


def scan_repo(path):
    head = git(path, "rev-parse", "HEAD")
    entry = {
        "path": str(path.relative_to(ROOT)),
        "branch": git(path, "rev-parse", "--abbrev-ref", "HEAD") or "",
        "commit_date": None,
        "days": None,
        "subject": "",
        "dirty": 0,
        "unpushed": 0,
        "hint": state_hint(path),
    }
    if head is None:
        entry["branch"] = "(no commits)"
        entry["dirty"] = len((git(path, "status", "--porcelain") or "").splitlines())
        return entry
    iso = git(path, "log", "-1", "--format=%cI")
    entry["subject"] = (git(path, "log", "-1", "--format=%s") or "")[:80]
    if iso:
        try:
            dt = datetime.fromisoformat(iso)
            entry["commit_date"] = dt.date().isoformat()
            entry["days"] = (datetime.now(timezone.utc) - dt).days
        except ValueError:
            pass
    entry["dirty"] = len((git(path, "status", "--porcelain") or "").splitlines())
    ahead = git(path, "rev-list", "--count", "@{u}..HEAD")
    entry["unpushed"] = int(ahead) if ahead and ahead.isdigit() else 0
    return entry


def classify(e):
    if e["commit_date"] is None:
        return "FRESH"
    if e["days"] is not None and e["days"] <= 7:
        return "ACTIVE"
    if e["days"] is not None and e["days"] <= 30:
        return "STALE"
    return "DORMANT"


def render(repos, loose):
    today = datetime.now().date().isoformat()
    buckets = {"ACTIVE": [], "STALE": [], "DORMANT": [], "FRESH": []}
    for e in repos:
        buckets[classify(e)].append(e)
    out = [f"# Project Standup - {today}", ""]
    for name in ("ACTIVE", "STALE", "FRESH"):
        rows = buckets[name]
        if name == "FRESH":
            rows = [e for e in rows if e["dirty"]]
        if not rows:
            continue
        out.append(f"## {name} ({len(rows)})")
        out.append("")
        out.append("| Project | Branch | Last commit | Dirty | Unpushed | Latest |")
        out.append("|---|---|---|---|---|---|")
        for e in rows:
            out.append(
                f"| {e['path']} | {e['branch']} | {e['commit_date'] or '-'} "
                f"| {e['dirty']} | {e['unpushed']} | {e['subject']} |"
            )
        out.append("")
        hints = [f"- **{e['path']}** next: {e['hint']}" for e in rows if e["hint"]]
        if hints:
            out.extend(hints)
            out.append("")
    at_risk = [e for e in buckets["DORMANT"] if e["dirty"]]
    if at_risk:
        out.append(f"## Uncommitted work at risk ({len(at_risk)})")
        out.append("")
        for e in sorted(at_risk, key=lambda x: -x["dirty"]):
            out.append(f"- **{e['path']}**: {e['dirty']} uncommitted changes, last commit {e['commit_date']}")
        out.append("")
    dormant = [e for e in buckets["DORMANT"] if not e["dirty"]]
    if dormant:
        out.append(f"Quiet {len(dormant)}: " + ", ".join(sorted(e["path"] for e in dormant)))
        out.append("")
    if loose:
        out.append("## Non-git folders touched this week")
        out.append("")
        for name, day in loose:
            out.append(f"- {name}/ (file activity {day})")
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--write-note", metavar="PATH")
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    global ROOT
    ROOT = args.root.resolve()
    repos = []
    # os.walk with pruning: rglob chokes on broken symlinks inside .venv (lib64/.git)
    for root, dirs, _files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS or d == ".git")
        rel = Path(root).relative_to(ROOT)
        if len(rel.parts) > 2:
            dirs[:] = []
            continue
        if ".git" in dirs:
            repos.append(scan_repo(Path(root)))
            dirs.remove(".git")  # don't descend into the repo's own objects
    repos.sort(key=lambda e: (e["days"] if e["days"] is not None else -1))
    repo_names = {Path(e["path"]).parts[0] for e in repos}
    loose = []
    for d in sorted(ROOT.iterdir()):
        if not d.is_dir() or d.name in repo_names or d.name.startswith((".", "_")):
            continue
        day = recent_mtime(d)
        if day:
            loose.append((d.name, day))
    if args.as_json:
        print(json.dumps({"repos": repos, "loose": loose}, indent=1))
    else:
        digest = render(repos, loose)
        print(digest)
    if args.write_note:
        Path(args.write_note).write_text(render(repos, loose), encoding="utf-8")
        print(f"note: wrote {args.write_note}", file=sys.stderr)


if __name__ == "__main__":
    main()
