"""Run from the root of the worktree: python -B .runs/review-correction-1/edge_probe.py LOOP2

The cells the head's script reads from table lines with pipes at the edges, and, for the plans of
the three cycles the task cites, whether the cells `From` differ between the base and the head."""

import subprocess
import sys
import types

sys.dont_write_bytecode = True
sys.path.insert(0, "task-cycle")
import handoff_rows_check as new  # noqa: E402

B = chr(92)
source = subprocess.run(
    ["git", "show", "5ed1cbc6:task-cycle/handoff_rows_check.py"], capture_output=True, check=True
).stdout.decode("utf-8")
old = types.ModuleType("old")
exec(compile(source, "old", "exec"), old.__dict__)

LINES = (
    "| 1 | last cell ends in " + B + "||",
    "| 1 | a " + B + B + "| b |",
    "| 1 | two " + B + "|" + B + "| together |",
    "|| 1 | empty first |",
    "| 1 | trailing " + B + "|   ",
)
out = []
for line in LINES:
    out.append(f"{line!r}: old={old.cells(line)!r} new={new.cells(line)!r}")
for commit, task in (
    ("53a0988", "katalog-przedmiotow"),
    ("4a29928", "pierwsze-narzedzie"),
    ("9b0a108", "samouczek"),
):
    run = subprocess.run(
        ["git", "-C", sys.argv[1], "show", f"{commit}:docs/task-cycles/{task}/plan.md"],
        capture_output=True,
    )
    if run.returncode:
        out.append(f"{task}: no plan.md at {commit}")
        continue
    text = run.stdout.decode("utf-8")
    try:
        before, after = old.entry_sources(text, task), new.entry_sources(text, task)
    except Exception as error:  # noqa: BLE001
        out.append(f"{task}: {type(error).__name__}: {error}")
        continue
    differ = [i + 1 for i, (a, b) in enumerate(zip(before, after)) if a != b]
    pipes = text.count(B + "|")
    out.append(f"{task}: {len(after)} rows, escaped pipes in plan: {pipes}, From differs at: {differ}")
    for i in differ:
        out.append(f"  row {i}: old={before[i - 1]!r} new={after[i - 1]!r}")
with open(".runs/review-correction-1/edge_probe.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("written")
