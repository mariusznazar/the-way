PASS 72341ef9a2441babf39030dd815cd5641a49f269

# Review of the fix — ai-review-05-12-fixes

Range `41a80339..72341ef9`, one commit (`72341ef9`). `git rev-parse HEAD` in the worktree gave
`72341ef9a2441babf39030dd815cd5641a49f269`, the head of the dispatch. Bounded by
`reports/review-whole-findings.md` (I-1 blocking, M-1 Minor within the task), as
`task-cycle/review/fix.md` gives.

## Findings of the findings file

**I-1 — fixed.** The second paragraph of WAY-148 (`foundations/decisions.md:6568-6573`) now says that
"a number that names a row of a table of the plan is itself no number of a row of *Settlements to
record*; a number names a row of a table of the plan only where its word `row` or `rows` stands right
after the table's name, written with its capitals, plain or marked with `*`, with or without a comma
between." Its clause `tests:` (`foundations/decisions.md:6596-6599`) carries the same limit. I set
each form of my probe against the code of `ROW_NAMES` (`task-cycle/handoff_rows_check.py:80-83`,
unchanged by the fix) and the new sentence:
- `Choices (row 7)`, `*Choices* table, row 7`, `Choices C3, row 7`, `Coverage: row 7` — the word `row`
  does not stand right after the name, so by the sentence the number names no row of a plan table and
  stays a settlement number; the script counts it as one. They agree.
- `foundation entries, row 3`, `the plan's choices, row 7` — not written with the table's capitals; the
  sentence and the script agree as above.
- `_Choices_, row 7` — marked with `_`, not `*`; agree. `**Choices**, row 7` and `*Foundation\n entries*
  rows 3–4` — marked with `*`, broken over a line; the sentence and the script both read them as rows
  of the plan's table.
The sentence no longer says more than the code, and the code does what the task's point 4 asks. The
script's description now reads "plain or marked with `*`" in place of the broader "in italics or
not" (`task-cycle/handoff_rows_check.py:25-26`). The tests' lines `decision:` quote "Such a number is
also each one that the cell", which still stands. The author's own-work note on `*Choices,* row 7`
(a comma inside the asterisks) is a form no measured handoff showed; the sentence's "right after the
table's name, … marked with `*`, with or without a comma between" does not clearly cover it, and I
leave it as the author did — it is a rarer form of the kind the task's *Out of scope* accepts.

**M-1 — fixed.** `reports/author-fix-report.md`, section *M-1*, now gives the assessment the task's
*Context* asked for: the risk is accepted, a walk that cannot run shows as a failed or unperformed
check (`task-cycle/change/ui_check.md`, first point; `task-cycle/change/walkthrough.md`, section 5),
and what stays open (a browser taking memory from a run of another cycle on the same computer, not
measured) is named. No file of the change needed to change for it.

## New findings in the fix diff

### Critical

none

### Important

none

### Minor

**N-1. A line of the description the fix rewrapped stands over the width of 100.**
`task-cycle/handoff_rows_check.py:27` is 105 characters ("number joined to it as above. After
`Coverage` or `Choices` it does not count. After `Foundation entries`"), where the rest of that
paragraph wraps at 100. The formatter leaves docstrings unwrapped and its invariant and the linter
pass, so nothing checks it; it is polish only. Within the task. (Lines 37 and 273, at 104 and 101,
predate the fix.)

## Declined to judge

none

## Checks run

| Command or method | Exit | What it showed |
|---|---|---|
| `git diff 41a80339..72341ef9`, `git log 41a80339..72341ef9` | 0 | two files: WAY-148 and the script's description; no code or test changed |
| `python -B elements/common/foundation_check.py`, worktree of `72341ef9` | 0 | `0 errors` |
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`, same worktree | 0 | 46 tests OK |
| `python -B -m unittest discover -s agent-instructions -p "test_linter_invariant.py"`, same worktree | 0 | 5 tests OK |
| `ruff check --ignore-noqa` and `ruff format --check` on `task-cycle/handoff_rows_check.py` (Ruff of the main checkout's `.runs/quality-venv`), same worktree | 0, 0 | passed, already formatted |
| `awk 'length>100'` on `task-cycle/handoff_rows_check.py` | 0 | lines 27 (105), 37 (104), 273 (101) — N-1 |
| manual: each form of `reports/review-whole-probe-edges.txt` set against the new sentence of WAY-148 and `ROW_NAMES`, which the fix did not change, so the probe's output from the first review still holds for the code | — | they agree (I-1 fixed) |

Not run: the whole gate (the orchestrator's or CI's, WAY-160). No command ran longer than 15
minutes.

## Reach beyond the dispatch

none — `task-cycle/review/fix.md` is the file the method names for a fix; my own probe and report of
the first review are named by the handoff.

## Working copies

A detached worktree of `72341ef9` stood at `.runs/review-whole/wt-fix` of the task's worktree for the
checks above. It was removed with `git worktree remove --force` and `git worktree prune`, and
`.runs/review-whole/` with it; none remains.

**Unread material:** none

**Searches not found or unclear:** none
