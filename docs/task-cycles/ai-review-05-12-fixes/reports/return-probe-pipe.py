"""Run from the root of the-way: python -B <this file> <empty directory for its inputs>

A task whose row 1 holds an escaped pipe, a handoff whose section names row 1 and whose block line
carries only the words before the pipe: the exit code of the base's script and of the head's on it,
and what each prints for the same handoff with no block."""

import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
work = Path(sys.argv[1])
BAR = chr(92) + "|"
task = "## Settlements to record\n\n| # | Settlement |\n|---|---|\n| 1 | keep a " + BAR + " b apart |\n"
plan = "## Foundation entries\n\n| Entry | Kind | From | What depends on it |\n|---|---|---|---|\n"
section = "### Slice 1 - x\n\n- **Goal:** row 1.\n"
marker = "Rows of the task's *Settlements to record* that the section above names:\n"
cut = "- row 1 \u2014 keep a " + chr(92) + "\n"
files = {"task.md": task, "plan.md": plan, "cut.md": section + "\n" + marker + cut, "bare.md": section}
for name, text in files.items():
    (work / name).write_bytes(text.encode("utf-8"))
base = subprocess.run(
    ["git", "show", "196ddca2:task-cycle/handoff_rows_check.py"], capture_output=True, check=True
).stdout
(work / "base_check.py").write_bytes(base)
for label, script, extra in (
    ("base", work / "base_check.py", []),
    ("head", Path("task-cycle/handoff_rows_check.py"), [str(work / "plan.md")]),
):
    for handoff in ("cut.md", "bare.md"):
        run = subprocess.run(
            [sys.executable, "-B", str(script), str(work / handoff), str(work / "task.md"), *extra],
            capture_output=True,
        )
        printed = run.stdout.decode("utf-8").encode("ascii", "backslashreplace").decode()
        print(f"{label} {handoff}: exit {run.returncode} {printed.split()[-6:]}")
