"""PreToolUse guard for Bash/PowerShell: dangerous git, sloppy staging, and commit-message rules.

Exit 2 = block (stderr goes back to the agent as the instruction). JSON "ask" = make the user confirm.
"""
import json, os, re, shlex, subprocess, sys

EM_DASH = '—'
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿]')
GIT = r'\bgit(?:\s+(?:-C|-c)\s+\S+|\s+--[\w-]+(?:=\S+)?)*\s+'  # tolerate git -C dir / -c k=v / --no-pager

BLOCK = [
    (GIT + r'push\b', 'Pushing needs the user\'s explicit OK. Hand over the push command instead.'),
    (GIT + r'reset\s+--hard\b', 'reset --hard discards work. Ask the user, or use git stash / a new branch.'),
    (GIT + r'clean\s+-\w*f', 'git clean deletes untracked files. Ask the user first.'),
    (GIT + r'branch\s+-D\b', 'Force-deleting a branch can lose commits. Ask the user first.'),
    (GIT + r'(checkout|restore)\s+(--\s+)?\.(\s|$)', 'Discarding all changes in the tree. Name the exact paths, and ask the user first.'),
    (GIT + r'add\s+(-A|--all|\.|-f|--force)(\s|$)', 'Stage explicit paths only (git add path/a path/b). -A / . / -f sweep in stray or ignored files.'),
    (GIT + r'commit\b[^|;&\n]*\s(-a|--all|-\w*a\w*m)\b', 'No git commit -a: stage explicit paths, then commit.'),
    (GIT + r'commit\b[^|;&\n]*\s(--no-verify|-n)(\s|$)', 'Never bypass hooks. Fix whatever the hook reports.'),
    (GIT + r'commit\b.*&&\s*git\s+push\b', 'Never chain commit and push; a push is its own step with its own OK.'),
]


def emit_ask(reason):
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'ask', 'permissionDecisionReason': reason}}))
    sys.exit(0)


def block(reason):
    print(f'BLOCKED by guard-bash: {reason}', file=sys.stderr)
    sys.exit(2)


def commit_message(cmd, cwd):
    """Message of a `git commit -m/-F` in cmd, or None if it cannot be read statically."""
    try:
        argv = shlex.split(cmd[re.search(GIT + r'commit\b', cmd).start():], posix=True)
    except (ValueError, AttributeError):
        return None
    msgs, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a in ('&&', '||', ';', '|'):
            break
        if a in ('-m', '--message') and i + 1 < len(argv):
            msgs.append(argv[i + 1]); i += 2; continue
        if a in ('-F', '--file') and i + 1 < len(argv):
            path = argv[i + 1] if os.path.isabs(argv[i + 1]) else os.path.join(cwd, argv[i + 1])
            try:
                return open(path, encoding='utf-8').read()
            except OSError:
                return None
        i += 1
    return '\n\n'.join(msgs) if msgs else None


def check_message(msg):
    lines = msg.strip('\n').splitlines()
    subject = lines[0] if lines else ''
    problems = []
    if len(subject) > 72:
        problems.append(f'subject is {len(subject)} chars; keep it <= 72')
    if len(lines) > 1 and lines[1].strip():
        problems.append('add a blank line after the subject, or the body merges into the title')
    bullets = [l for l in lines[2:] if l.lstrip().startswith('- ')]
    if len(bullets) > 3:
        problems.append(f'{len(bullets)} body bullets; max 3 jot-notes')
    if re.search(r'(?im)^\s*co-authored-by:', msg):
        problems.append('remove the Co-authored-by trailer')
    if re.search(r'(?im)^\W*generated (with|by)\b|^[\w-]*session: *https?://', msg):
        problems.append('remove agent attribution (generated-by line or session link)')
    if EM_DASH in msg:
        problems.append('replace the em dash with a plain hyphen')
    if EMOJI.search(msg):
        problems.append('remove emoji')
    return problems


def main():
    data = json.load(sys.stdin)
    cmd = data.get('tool_input', {}).get('command', '') or ''
    cwd = data.get('cwd') or os.getcwd()
    for pattern, reason in BLOCK:
        if re.search(pattern, cmd):
            block(reason)
    if re.search(GIT + r'commit\b', cmd):
        branch = subprocess.run(['git', '-C', cwd, 'branch', '--show-current'], capture_output=True, text=True).stdout.strip()
        if branch in ('main', 'master'):
            block(f'Committing straight to {branch}. Create a feature branch first.')
        msg = commit_message(cmd, cwd)
        if msg is not None and (problems := check_message(msg)):
            block('commit message: ' + '; '.join(problems) + '. See the git-commit skill.')
        if re.search(r'\s--amend\b', cmd):
            emit_ask('Amending rewrites a commit. OK only if it is unpushed and yours.')
    sys.exit(0)


main()
