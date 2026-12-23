import sys
R = '.runs/task-cycles/audit-drop-two-measures/'
n, base, gap = sys.argv[1], sys.argv[2], open(sys.argv[3], encoding='utf-8').read() if len(sys.argv) > 3 else ''
ex = open(R + 'reports/executor-%s-handoff.md' % n, encoding='utf-8').read()
body = ex[ex.index('## Answers of the two questions at start'):]
h = f"""# Handoff: review of slice {n}

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number {n}).
Range to review: {base}..HEAD of the worktree (name the head in your report).
The author's report: `{R}reports/executor-{n}-report.md`.
Your directory for working copies: `.runs/review-slice-{n}/`
Report: `{R}reports/review-slice-{n}-report.md`

{open(R + 'common_handoff.md', encoding='utf-8').read()}
{gap}
## The selection the executor got

{body}
"""
open(R + 'reports/review-slice-%s-handoff.md' % n, 'w', encoding='utf-8').write(h)
