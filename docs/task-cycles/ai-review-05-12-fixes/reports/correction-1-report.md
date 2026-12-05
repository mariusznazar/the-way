# Report — correction 1 for the human's remarks (task ai-review-05-12-fixes)

## Status

done

## Commits and files

Range from the branch's head `5ed1cbc6`.

- `6ac24b0e` — the fix of remark 2, with its tests.
- `a90723d4` — the line `decision:` of the third of those tests.

| File | Added | Removed |
|---|---|---|
| `task-cycle/handoff_rows_check.py` | 10 | 4 |
| `task-cycle/test_handoff_rows_check.py` | 38 | 0 |

## Remarks, as made and how

1. "Fix or let through, item 1 (the changed script was never walked through in a real large change) —
   let through, no task. The script already ran on the orders of three real changes; a fault would
   show at the next large change of a product."
   - Nothing changed.
2. "Fix or let through, item 2 (a settled point whose text holds an escaped vertical bar is cut at
   that bar, and the script still reports success) — fix in this request: the script keeps the whole
   text of such a point, with a test on a point holding `\|`. The loss is silent, and the fix is
   small."
   - `cells` in `task-cycle/handoff_rows_check.py` no longer takes a pipe with a backslash before it
     for a divider of cells; it reads it as a pipe of the cell's text, so the block line carries the
     whole words with `|` where the table has `\|`. A block line cut at the pipe no longer counts for
     its row, and `--fix` writes the whole line.
   - The reading of the plan's table uses the same splitting; the step that took escaped pipes out of
     the plan before its cells were read is gone.
   - The description at the head of the script says how such a pipe is read.
   - Tests, each on a task whose settlement holds `\|`: a block line cut at the pipe is reported and
     the whole line printed; `--fix` writes the whole words and a second run ends with 0; a pipe that
     ends a table line with no closing bar stays in the words.
3. "Items 3–7 under "You accept by merging" are accepted."
   - Nothing changed. One count that item 7 states has grown through remark 2: see *Other places that
     state what changed*.

## Checks run

| Command | Exit | Note |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`, the three tests written, the code unchanged | 1 | 49 tests, 3 failures, each an assertion of a new test on the cut words; no error |
| the same, after the code | 0 | 49 tests |
| `ruff check --ignore-noqa` and `ruff format --check` on the script and its test (Ruff of the main checkout's `.runs/quality-venv`) | 0 | |
| a compile of the script with `-W error::SyntaxWarning` | 0 | the head of the script writes the escaped pipe with two backslashes |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` | 0 | 22 tests, on the tree of `6ac24b0e` |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors, no `listed:` line; run on the tree of `6ac24b0e` and again with the third line `decision:` |
| `python -B gate/run_tests.py agent-instructions` | 0 | on the tree of `6ac24b0e`; linter, formatter and size among them |
| `python -B instruction-files/check_instructions.py` | 0 | 0 errors, 0 warnings, on the tree of `6ac24b0e` |
| on the tree of `a90723d4`: the rows tests, `ruff check` and `ruff format --check`, the foundation check | 0 | `a90723d4` adds one comment line in the test file; the other checks above were not run again for it |

Not run: the whole gate (the orchestrator's or CI's, WAY-160) and the test files whose code the
correction does not touch. No check ran longer than 15 minutes.

The change of how cells are read reworks the reading of the task's table and of the plan's
(WAY-344): each field of both readings, the headings, the tables and the columns `#`, *Settlement* and
*From*, is checked as before, each by its test.

## Own-work check (WAY-164)

- **Requirement most likely unmet:** remark 2 beyond the places my tests give a pipe: the whole text
  of a settled point is kept wherever the escaped pipe stands, and nothing else of the reading moves.
- **Check:** the probe `reports/correction-1-probe-pipes.py`, output
  `reports/correction-1-probe-pipes.txt`, command
  `python -B <report dir>/reports/correction-1-probe-pipes.py <checkout of loop2>`, exit 0, the output
  reproduced byte for byte; and the measurement of my first report run again,
  `reports/author-probe-measure.py`, exit 0.
- **Showed:** with the pipe in the middle, twice, inside backticks, at the start, at the end and
  against the closing bar, the script of `5ed1cbc6` cut the words and the new one keeps them. The 35
  settled points of the three frozen tasks of the product cycles read the same by both scripts, so
  none of them shows the case. The measurement over those cycles' handoffs is byte for byte the one
  of the first report.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| `\|` stands in the block line as `\|` is read in a table, a plain `\|` without its backslash, as the check of a project plan reads it | the backslash kept as the cell writes it: the line would show a backslash where it stands inside backticks | a line copied by hand with the backslash counts as missing, and `--fix` writes the whole line beside it |
| One splitting of cells for the task and the plan | the task's reading alone corrected, the plan's keeping its own step | none seen: the words read from the plans of the three cycles did not move |
| The bars that open and close a table line are taken off as before, an escaped pipe at the end of a line with no closing bar excepted | taking every bar off the ends, which would cut that last pipe | two patterns where one split stood |
| All three new tests carry the line `decision:` of WAY-148's sentence on the script, since each fails where the block would carry cut words of a row | the line on two of them alone | one comment line to drop |

## Other places that state what changed

Searched the whole tree, records of earlier cycles aside, for `escaped pipe`, `escaped bar`, `pipe is`,
`cut at`, and for the name of the script in the Markdown files.

- Changed: the head of `task-cycle/handoff_rows_check.py` and the descriptions of `cells` and
  `entry_sources` there.
- Found and left: the other hits speak of other scripts or of other cuts. No decision, skill or
  guideline states how the script reads a cell, and WAY-148 stands: its block gives the words of the
  row.
- Outside the tracked files, for the orchestrator, who writes the request: `request.md` states what
  the correction altered, that the cut is unfixed (item 2 of *Fix or let through* and *Findings
  outside the task's scope*) and that ten new tests carry a line `decision:` of WAY-148 (item 7 and
  *Foundation entries*, 2): with this correction they are thirteen.

**Defects left uncorrected:**

- `task-cycle/handoff_rows_check.py:29`, a line of the description at the head, 105 characters where
  the paragraph wraps at 100: the Minor finding of the review of the fix that the request lists.
- `task-cycle/handoff_rows_check.py:279`, a line of the description of `section_lacks`, 101
  characters, of the same kind; the formatter leaves such descriptions as they are.

## Walk through the running product

None: a correction reports no walk, and remark 1 lets the walk of the changed script through.

## Reach beyond the dispatch

- `project-level/plan_check.py`, the passage on its tables: how the-way reads an escaped pipe
  elsewhere.
- The repository loop2 at the three commits the task cites, by `git show`: the frozen tasks, and the
  plans and handoffs the measurement reads.

The foundation entries and the guideline files the handoff names I had read whole earlier in this
session; for this correction I read WAY-148 and WAY-289 again at the ranges given, and of the
foundation only WAY-148 changed on the branch.

## Working copies

All stood in `.runs/author/` of the task's worktree: helper scripts that edited the script and its
test, the probe and its output, the base's copy of the script, the output of the rerun measurement
and logs of the checks. The directory was removed; none remains. Kept beside this report:
`reports/correction-1-probe-pipes.py` and `reports/correction-1-probe-pipes.txt`. No worktree or
clone was made, and nothing was written in loop2.

**Unread material:** none

**Searches not found or unclear:** none
