"""PreToolUse guard for Write/Edit/MultiEdit: generated files and em dashes. Exit 2 = block."""
import json, os, re, sys

EM_DASH = '—'
GENERATED_NAMES = {'changelog.md', 'package-lock.json', 'uv.lock', 'yarn.lock', 'pnpm-lock.yaml', 'next-env.d.ts'}
GENERATED_MARK = re.compile(r'(?i)(auto-?generated|do not edit|@generated)')


def block(reason):
    print(f'BLOCKED by guard-write: {reason}', file=sys.stderr)
    sys.exit(2)


def main():
    data = json.load(sys.stdin)
    tool, inp = data.get('tool_name', ''), data.get('tool_input', {})
    path = inp.get('file_path') or inp.get('notebook_path') or ''
    name = os.path.basename(path).lower()
    if tool == 'Write':
        old_parts, new_parts = [], [inp.get('content', '')]
        try:
            old_parts = [open(path, encoding='utf-8', errors='replace').read()]
        except OSError:
            pass
    elif tool == 'MultiEdit':
        old_parts = [e.get('old_string', '') for e in inp.get('edits', [])]
        new_parts = [e.get('new_string', '') for e in inp.get('edits', [])]
    else:
        old_parts, new_parts = [inp.get('old_string', '')], [inp.get('new_string', '')]
    old, new = '\n'.join(old_parts), '\n'.join(new_parts)

    if name in GENERATED_NAMES:
        block(f'{name} is generated or maintained by tooling. Change its source (or run the tool) instead of editing it.')
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            head = ''.join(f.readline() for _ in range(5))
        if GENERATED_MARK.search(head):
            block(f'{path} is marked auto-generated. Edit the generator or its input instead.')
    except OSError:
        pass
    if new.count(EM_DASH) > old.count(EM_DASH):
        block('new text contains an em dash. Use a plain hyphen "-".')
    sys.exit(0)


main()
