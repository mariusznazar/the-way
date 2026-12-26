**Status:** done

Branch `task/cycle-small-fixes`, fix range `1bdc014d..d05080ce`, one commit. Not pushed, the full gate not run.

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| `foundations/decisions.md` | 2 | 2 |
| `task-cycle/handoff_rows_check.py` | 15 | 8 |
| `task-cycle/skill/planning.md` | 4 | 4 |
| `task-cycle/test_handoff_rows_check.py` | 53 | 0 |

## Findings

1. **Fixed.** A range whose last number is smaller than its first gives its first number and is warned of, `rows 8-3` with no spaces included. A hyphen or dash that opens a line joins no numbers; `row 5`, then `- 2 tests`, reads row 5 and warns, since a sign and a number follow. The head of the script says both. Shown by `test_a_smaller_number_after_a_range_sign_keeps_the_first_row_and_is_warned_of`, `..._keeps_the_row_of_the_entry` and `test_a_dash_that_opens_a_line_joins_no_numbers`, which failed before the fix, and by `reports/review-whole-probe-rows.py`: each of its lost-row cases gives the row again, with a warning. WAY-429 is unchanged: its sentence on a further number that follows one more word or sign covers these passages.
2. **Fixed.** `NUMBER` ignores the case of letters as `ROW_NAMES` does. `test_a_range_word_written_in_capitals_names_each_row` failed before the fix and passes.
3. **Fixed.** In `planning.md` the sentence on the warning stands behind the one on both blocks, so "That holds for both blocks" points to the identifier again.
4. **Fixed.** WAY-213: "selects from them the files of the task's parts and, when the spec or plan adds a part, those of that part, opens a file whole only ...". Form only; no test quotes the decision.
5. **Fixed.** `test_a_list_with_a_comma_before_or_names_each_row`. With `or` taken out of the comma joiner in a copy of the script, it fails.
6. **Fixed.** `test_a_number_passed_over_right_after_the_entries_table_is_warned_of`. With `ENTRIES_TABLE` taken out of `passed_over` in a copy, it fails.

## Checks

All from the worktree's root.

| Command | Exit | Result |
|---|---|---|
| `python -B task-cycle/test_handoff_rows_check.py`, new tests before the fix | 1 | 73 tests, 12 failures (findings 1 and 2; the tests of 5 and 6 pass on the existing code, their break shown by the two mutations) |
| the same, after the fix | 0 | 73 tests OK |
| the two mutations of findings 5 and 6, each on a copy of the script and its test | 1, 1 | each new test fails |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/review-whole-probe-rows.py` | 0 | no row of the base lost |
| `python -B .runs/task-cycles/cycle-small-fixes/reports/author-probe-row-readings.py` | 0 | 31 plans, 763 references, the same 7 read differently and the same 2 warned as before the fix |
| `ruff.exe check task-cycle/`, `ruff.exe format --check task-cycle/` | 0, 0 | passed |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B gate/run_tests.py task-cycle` | 0 | 661 tests, 2 skipped by their Windows conditions |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests |

One run of the mutation script ended in an error of my script, not of a test: it decoded the test's error output as UTF-8 while the output was in the console's code page. Rerun with `PYTHONIOENCODING=utf-8`, both mutations gave the result above.

Not run: the full gate (the cycle's). No check ran longer than 15 minutes and none was stopped.

A behaviour that stays, seen in the probe: `row 2 - 7 tests hold it` reads rows 2 to 7, because the task asks that a spaced hyphen make a range. It adds rows and loses none.

## Other places that state what changed

Searched for the range forms (`<first>-<last>`, `range of rows written`) and the sentence of WAY-213 (`of a part the spec or plan adds`). Changed: the head of the script and WAY-213. Left: `product-guidelines/reading.md`, which already states it in two sentences; the `<first>-<last>` of `task-cycle/plan/SKILL.md` and `slice_size.py`, which are ranges of lines and another thing. No code taken over.

## Defects left uncorrected

none

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` of the worktree: edit scripts, test outputs and the mutated copies of the script and its test. Removed. The probe of the review made its own temporary directory under `.runs/` and removed it.

## Unread material

none

## Searches not found or unclear

none
