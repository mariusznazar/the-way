"""Probe of the review of the whole change: run from the root of the worktree, python -B <path>.
Round B lacks a turn. A later turn names B's report and the file round A opens with, a report
with no `findings` in its name. WAY-438 counts that turn for B (it names no file with `findings`
in its name and no remarks); the code does not."""
import sys

sys.path.insert(0, "process-audit")
from record_items import FixRound
from record_reading import tied_turns

A = "reports/review-correction-1-report.md"
B = "reports/whole-findings.md"
R = "reports/fix.md"
rounds = [
    FixRound(A, frozenset({A}), frozenset()),
    FixRound(B, frozenset({B}), frozenset({R})),
]
for label, last in (("B's report alone", {R}), ("B's report and the file A opens with", {R, A})):
    turns = [frozenset({A}), frozenset({A}), frozenset({B}), frozenset(last)]
    serving, _, pointing = tied_turns(turns, rounds, lambda path: frozenset())
    print(label, "-> turns of B:", sorted(pointing[1]))
