"""Compare the row readings and warnings of handoff_rows_check.py over every plan.md of the history.

Run from the worktree's root: python -B .runs/task-cycles/cycle-small-fixes/reports/author-probe-row-readings.py
"""

import subprocess
import sys
import types

sys.path.insert(0, "task-cycle")
sys.stdout.reconfigure(encoding="utf-8")
import handoff_rows_check as check  # noqa: E402


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, encoding="utf-8", check=True).stdout


old = types.ModuleType("old_check")
exec(git("show", "41f4444b:task-cycle/handoff_rows_check.py"), old.__dict__)
blobs = {}
for line in git("rev-list", "--all", "--objects").splitlines():
    sha, _, name = line.partition(" ")
    if name.endswith("/plan.md") and "task-cycles/" in name:
        blobs[sha] = name
references, differ, warned = 0, 0, {}
for sha, name in blobs.items():
    text = git("cat-file", "-p", sha)
    before = [(t, [(s.start, s.stop) for s in spans]) for t, spans in old.row_references(text)]
    after = [(r.table, [(s.start, s.stop) for s in r.spans]) for r in check.row_references(text)]
    references += len(after)
    differ += sum(one != two for one, two in zip(before, after, strict=True))
    for passage in check.passed_over(text):
        warned.setdefault(passage, name)
print(len(blobs), "plans,", references, "references,", differ, "read differently")
for passage, name in warned.items():
    print("warned:", repr(passage), name)
