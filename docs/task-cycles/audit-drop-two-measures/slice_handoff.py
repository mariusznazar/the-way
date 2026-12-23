import re, sys, subprocess
R = '.runs/task-cycles/audit-drop-two-measures/'
def rd(p):
    return open(p, encoding='utf-8').read()
def current(path, name):
    lines = rd(path).split('\n')
    if path.endswith('decisions.md'):
        pat, stop = r'### %s\b' % name, r'##'
    else:
        pat, stop = r'## %s\s*$' % re.escape(name), r'## '
    for i, l in enumerate(lines):
        if re.match(pat, l):
            j = i + 1
            while j < len(lines) and not re.match(stop, lines[j]):
                j += 1
            return '%s:%d-%d %s' % (path, i + 1, j - 1, name)
    return '%s %s: heading not found' % (path, name)
n, start = sys.argv[1], sys.argv[2]
notes = rd(sys.argv[3]) if len(sys.argv) > 3 else ''
plan = rd(R + 'plan.md')
section = '### Slice %s' % n + plan.split('\n### Slice %s ' % n, 1)[1].join([' ', '']) if False else None
m = re.search(r'(?ms)^### Slice %s .*?(?=^### Slice |^## Coverage)' % n, plan)
section = m.group(0).rstrip()
found = re.findall(r'`(foundations/[a-z_]+\.md):\d+-\d+`\s+([A-Za-z0-9-]+)', section)
extra = ''
if int(n) >= 6:
    found.append(('foundations/decisions.md', 'WAY-438'))
ranges = '\n'.join('- ' + current(p, name) for p, name in found)
h = f"""# Handoff: executor of slice {n}

Method: `task-cycle/change/SKILL.md` in the worktree; your variant: "a slice, or the retry of a slice".
Your slice starts at commit {start}: measure on it each test that fails for you. Make only your slice, commit it by path (English message), and return. Status: `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`.
Your directory for working copies: `.runs/executor-{n}/`
Report: `{R}reports/executor-{n}-report.md`

{rd(R + 'common_handoff.md')}
## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

{section}

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

{ranges}

The frozen task is `{R}task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `{R}plan.md`; read that section alone where your *Goal* cites a choice.
{notes}
"""
out = R + 'reports/executor-%s-handoff.md' % n
open(out, 'w', encoding='utf-8').write(h)
r = subprocess.run([sys.executable, '-B', 'task-cycle/handoff_rows_check.py', out, R + 'task.md', R + 'plan.md', '--fix'], capture_output=True)
print(r.returncode, r.stdout.decode('utf-8', 'replace').encode('ascii', 'replace').decode()[-1500:])
