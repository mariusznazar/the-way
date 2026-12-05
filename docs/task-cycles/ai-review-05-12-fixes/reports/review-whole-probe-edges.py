"""Probe of how handoff_rows_check.py at the head reads references to rows near the names of
the plan's tables. Run: python -B probe_edges.py <path of task-cycle of the head worktree> <out>"""

import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import handoff_rows_check as h  # noqa: E402

table = {n: f"s{n}" for n in range(1, 21)}
sources = ["Settlements row 2", "Choices, row 3", "Settlements row 6"]
cases = [
    "Foundation entries, row 3",
    "foundation entries, row 3",
    "the plan's choices, row 7",
    "*Choices* table, row 7",
    "Choices (row 7)",
    "Choices C3, row 7",
    "Coverage: row 7",
    "Foundation entries, row 2",
    "Foundation entries rows 1-3",
    "Foundation entries, row 1 and Settlements row 9",
    "**Foundation entries**, row 3",
    "_Choices_, row 7",
    "Choices,\n  row 7",
    "the plan's *Foundation entries*\n  row 3",
    "Foundation entries row 3",
]
lines = []
for text in cases:
    own = sorted(h.own_rows(text, table))
    through, lacked = h.entry_rows(text, sources, table)
    lines.append(f"{text!r}: own={own} through={sorted(through)} lacked={sorted(lacked)}")
Path(sys.argv[2]).write_text("\n".join(lines) + "\n", encoding="utf-8")
