"""Run from the root of the way: python -B <this file> <checkout of loop2>

The words the script reads from cells of a table in which pipes stand in several places, by the
script of this tree and by the one of 5ed1cbc6, and, for each frozen task of the three cycles the
task of the change cites, the rows whose words differ between the two."""

import subprocess
import sys
import types

sys.dont_write_bytecode = True
sys.path.insert(0, "task-cycle")
import handoff_rows_check as new  # noqa: E402

source = subprocess.run(
    ["git", "show", "5ed1cbc6:task-cycle/handoff_rows_check.py"], capture_output=True, check=True
).stdout.decode("utf-8")
old = types.ModuleType("old")
exec(compile(source, "old", "exec"), old.__dict__)
BAR = chr(92) + "|"
HEAD = "## Settlements to record\n\n| # | Settlement | Goes to |\n|---|---|---|\n"
FORMS = (
    "| 1 | plain words | x |",
    "| 1 | a " + BAR + " b | x |",
    "| 1 | `a" + BAR + "b` and " + BAR + " twice | x |",
    "| 1 | " + BAR + " opens the words | x |",
    "| 1 | closes the words " + BAR + " | x |",
    "| 1 | closes with no space" + BAR + "| x |",
    "| 1 | x | ends the line " + BAR + " |",
)
for form in FORMS:
    print(f"{form}  old={old.settlements(HEAD + form, 't')[1]!r}  new={new.settlements(HEAD + form, 't')[1]!r}")
for commit, task in (
    ("53a0988", "katalog-przedmiotow"),
    ("4a29928", "pierwsze-narzedzie"),
    ("9b0a108", "samouczek"),
):
    text = subprocess.run(
        ["git", "-C", sys.argv[1], "show", f"{commit}:docs/task-cycles/{task}/task.md"],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")
    before, after = old.settlements(text, task), new.settlements(text, task)
    differ = sorted(n for n in set(before) | set(after) if before.get(n) != after.get(n))
    print(f"{task}: {len(after)} rows, rows whose words differ: {differ}")
