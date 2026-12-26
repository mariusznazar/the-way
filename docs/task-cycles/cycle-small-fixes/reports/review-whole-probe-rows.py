"""Rows that the script at 41f4444b and the script in the worktree read in goals of a slice.

Run from the worktree's root: python -B .runs/task-cycles/cycle-small-fixes/reports/review-whole-probe-rows.py
"""
import subprocess, sys, tempfile, pathlib, re
d = pathlib.Path(tempfile.mkdtemp(dir='.runs'))
base, head = str(d/'base.py'), 'task-cycle/handoff_rows_check.py'
pathlib.Path(base).write_bytes(subprocess.run(['git','show','41f4444b:task-cycle/handoff_rows_check.py'],capture_output=True,check=True).stdout)
(d/'task.md').write_text("## Settlements to record\n\n| # | Settlement |\n|---|---|\n" + "".join(f"| {n} | S{n} |\n" for n in range(1,13)), encoding='utf-8')
(d/'plan.md').write_text("## Foundation entries\n\n| Entry | From |\n|---|---|\n" + "".join(f"| E{n} | none |\n" for n in range(1,6)), encoding='utf-8')
cases = ["rows 1 and 3 to 8","rows 3 through 8","rows 3 – 8","rows 1, 2, and 3","carry row 5 to 2 files","row 5 - 2 tests hold it","row 5 – 2 tests hold it","row 5\n  - 2 tests hold it","row 5\n- 2 tests hold it","row 2 - 7 tests hold it","rows 3 To 8","Rows 3 TO 8","rows 1 and 2 & 4","rows 1, 2 and also 4","rows 1; 4","rows 8-3","Foundation entries, row 4 to 2 files","Foundation entries, rows 2 to 4"]
for c in cases:
    (d/'h.md').write_text("### Slice 1\n\n- **Goal:** "+c+".\n", encoding='utf-8')
    r=[]
    for s in (base, head):
        p=subprocess.run([sys.executable,'-B',s,str(d/'h.md'),str(d/'task.md'),str(d/'plan.md')],capture_output=True,encoding='utf-8')
        r.append((p.returncode, re.findall(r'^- (\w).*?row (\d+)',p.stdout,re.M), 'WARN' if 'Warning' in p.stdout else '', p.stderr.strip()))
    f=lambda x: f"exit {x[0]} {' '.join(a+b for a,b in x[1]) or 'none'} {x[2]}{x[3]}"
    print(ascii(c),'| base:',f(r[0]),'| head:',f(r[1]))
import shutil; shutil.rmtree(d)
