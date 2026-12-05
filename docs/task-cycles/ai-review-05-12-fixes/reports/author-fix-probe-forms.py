"""Run from the root of the-way: python -B <this file>

The forms the review's finding I-1 lists, and forms right after a name of a table, each read by the
script: the rows of the task's table it counts on its own and those it gives through an entry of a
plan of nine entries whose cell From names row 2."""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "task-cycle")
import handoff_rows_check as check  # noqa: E402

TABLE = {number: f"row {number}" for number in range(1, 10)}
SOURCES = ["Settlements row 2"] * 9
FORMS = (
    # the forms of the finding: the word does not stand right after a name so written
    "Choices (row 7)",
    "*Choices* table, row 7",
    "Choices C3, row 7",
    "Coverage: row 7",
    "foundation entries, row 3",
    "the plan's choices, row 7",
    "_Choices_, row 7",
    # right after the name
    "Choices, row 7",
    "Choices row 7",
    "*Choices*, rows 7 and 8",
    "**Coverage** row 7",
    "Foundation\nentries, row 3",
    "*Foundation entries* rows 3",
)
for form in FORMS:
    own = sorted(check.own_rows(form, TABLE))
    through, lacked = check.entry_rows(form, SOURCES, TABLE)
    print(f"{form!r}: own={own} through={sorted(through)}")
