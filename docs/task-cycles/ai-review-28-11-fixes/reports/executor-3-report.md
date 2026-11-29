# Executor 3 report — slice 3, the check of the rows a slice's handoff names

**Status:** done

**Commits:** `8173cdea` Add the check of the rows a slice's handoff names (branch `task/ai-review-28-11-fixes`, on top of the slice's base `f2aa9461`)

**Check result:** all named checks ran and passed on the final commit; none failed or was left unrun. The one failure seen during the slice (a RUF059 finding in my own test, found by the agent-instructions directory) was fixed before the commit.

## Files changed

| File | Added | Removed |
|---|---|---|
| `task-cycle/handoff_rows_check.py` (new) | 224 | 0 |
| `task-cycle/test_handoff_rows_check.py` (new) | 221 | 0 |
| `task-cycle/skill/planning.md` | 7 | 0 |

The paragraph in `planning.md` stands after the sentence "Give the current ranges beside the copied section; where they differ from the plan's, the current ones hold." (line 38), in section "A slice's handoff".

## Checks (command and exit code)

Run from the worktree root `the worktree's root`.

1. Test first, on the base (script absent): `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` gave `Ran 19 tests`, `FAILED (failures=19)`, so exit 1. I piped the output through `tail`, so the status shown is the unittest result line, not a separately captured exit code.
2. Test on the empty script created to reach the assertions: same command, `FAILED (failures=16)`; the three that pass are the expected-zero cases (no row named, a number that is no row of the table, a number outside the copied section), which an empty script also satisfies.
3. Test after implementation: same command, `Ran 19 tests ... OK`, exit 0.
4. Handoff copy, without fix: `python -B task-cycle/handoff_rows_check.py .runs/executor-3/handoff-copy.md .runs/task-cycles/ai-review-28-11-fixes/task.md` gave exit 1, printing the marker and five lines (rows 1 to 5, the rows the copied section names).
5. Handoff copy, with fix: the same call plus `--fix` gave `wrote 5 missing line(s)` and exit 0; the file then gained the marker and five lines under the section, and the rest of the file was unchanged.
6. Handoff copy, again without fix: exit 0.
7. `python -B gate/run_tests.py task-cycle`: exit 0, `Ran 589 tests ... OK (skipped=2)`. Run twice: once before and once after the test fix below; both exit 0.
8. `python -B gate/run_tests.py agent-instructions`: first run exit 1, `FAILED (failures=1)`: `test_linter_invariant.Linter.test_no_file_of_a_part_breaks_a_blocking_rule` reported `task-cycle\test_handoff_rows_check.py:129:15: RUF059 Unpacked variable out is never used`. I changed `out` to `_` on that line (test only). Rerun: exit 0, `Ran 53 tests ... OK`. The formatter-layout and size invariants ran inside this directory and passed.
9. `python -B gate/run_tests.py product-guidelines`: exit 0, `Ran 14 tests ... OK`.
10. `python -B elements/common/foundation_check.py`: exit 0, `0 errors`.

Ruff itself is not installed in this environment, so the lint and format results come from the gate's own invariant tests (item 8), not from a direct ruff run.

## Failing tests on the slice's base

The base is `f2aa9461`, where `task-cycle/handoff_rows_check.py` does not exist. I measured the new tests there by running them with the script absent (item 1): all 19 fail, each on its assertion. No other test failed for me on the base: the task-cycle, agent-instructions and product-guidelines directories gave no failure of a test that existed before my change, and the one failure in agent-instructions was my own test (item 8). No working copy of the base was made; the script's absence is the base state.

## Own-work check

- **Requirement most likely not met:** the rule that a line counts for a row only where its text after `- row <n> — ` begins with the cell's words, with every run of whitespace as one space, and that a number counts only where the table holds the row. The check: the test `test_a_block_line_with_the_words_passes_whatever_stands_after_them` (double spaces, a tab, an identifier after the words) and `test_a_number_that_is_no_row_of_the_table_is_not_named`, plus `test_rows_two_to_four_written_as_a_range...`, where row 4 is outside the three-row fixture table and is not named. All pass.
- **Requirement second most likely not met:** `--fix` changes nothing else of the file. The check: the fix tests compare the whole file's bytes against the expected text, including a Windows-line-end file (`test_fix_keeps_the_line_ends...`), and a run without `--fix` compares bytes before and after. All pass.

## Tests written (19, in `task-cycle/test_handoff_rows_check.py`)

The failing cases the handoff names are each a test: a section naming row 2 with no block; a block line lacking the row's words; `rows 2–4`; `rows 1, 3 and 2` (joined by commas and `and`); `or` and `·` joined numbers; a number that is no row; a number after `row` outside the copied section; a block line with an identifier after the words; `--fix` on a handoff with no block; `--fix` on one with part of the block; a run without `--fix` that writes nothing. One test for each missing field of the two readings: the copied section; the task's heading; the table; the `#` column; the `Settlement` column. Also: a non-UTF-8 file, the wrong calls, and a Windows-line-end `--fix`.

## Unread material

- `task-cycle/plan/SKILL.md:114-160` — named in *Read*; not opened. The slice does not need it: the planner's wording of the rows is not changed.
- `foundations/part_map.md:105-117` — named in *Read*; not opened.
- `foundations/decisions.md` WAY-419, WAY-404, WAY-295, WAY-339, WAY-120, WAY-136 — not named in this slice's *Read*; not opened. Their rows are in the copied *Settlements to record*.
- `task.md` — not opened as a file; I ran the check against it, as the handoff gives. Its passages came from the handoff's copies.
- Read whole: the handoff, `task-cycle/change/SKILL.md`, `task-cycle/change/slice.md`, `guidelines/coding.md`, `guidelines/testing.md`, `guidelines/coding-check.md`, `task-cycle/tracked_private_paths_check.py`, `task-cycle/slice_size.py`, `task-cycle/skill/planning.md`, `foundations/decisions.md` WAY-344, WAY-148, WAY-385, WAY-386, WAY-394 (by range), `foundations/invariants.md` tracked-file-private-paths, script-imports, ruff-blocking-rules, formatter-layout, function-and-file-size (by range).

## Searches not found or unclear

- **Unclear: the wording of the planning sentence.** The task's *To do* 2, third bullet, gives a code block whose sentence reads "give beside it what that row now is: the identifier …, or, for a row that writes no entry, the row's words", and the bullet's prose says the sentence is to be changed so that the row's words always stand and the identifier stands beside them where the entry stands. I read the block as the sentence the wording departs from, and wrote the changed one in `planning.md`: "give beside it the row's words, and beside those words the identifier of the entry the foundation step wrote for the row, where that entry stands". This matches the Settlement row 1 and the decision the source names. Cost if wrong: the orchestrator's sentence differs from the task's code block, and a reviewer may report the departure.
- **Unclear: the marker when no row is named.** The handoff says `--fix` writes the marker where the handoff lacks it. I write the marker only when at least one line is missing, because a section that names no row needs no block. Cost if wrong: a handoff with no named rows would carry an empty marker line; no check fails on that.
- **Not found: a heading form for `### Slice `.** The handoff says "as `task-cycle/slice_size.py` reads it", but `slice_size.py` has two forms (`SLICE_START` as `###\s+Slice\b`, and `SLICE_HEADING` as `### Slice (\S+?)`). I used the literal opening `### Slice ` that the handoff quotes. A handoff written with two spaces after `###` would not be read; the orchestrator writes these headings itself.
- **Reach beyond the dispatch:** I read `task-cycle/test_tracked_private_paths_check.py` (the exemplar's test file) and `task-cycle/test_remarks_check.py`, to match the shape of a files test and to see how the remarks check's report-reading tests are laid out. Neither is in *Read*. The shape came from the first; I used no content from the second.

## Choices made

1. **Marker written only where a line is missing** (see above). Way rejected: always write the marker under the section. Cost if wrong: an empty block in a handoff that names no row.
2. **Success is silent**, and `--fix` that writes prints one line `wrote N missing line(s) to <path>`. Way rejected: a summary on every run. Cost if wrong: none for the orchestrator, which reads the exit code.
3. **Line ends and a byte order mark kept.** The handoff is read as bytes, the new lines take the file's line end (`\r` for a Windows file), and a leading byte order mark is put back. Way rejected: reading as text and writing back, which would change every line end of a Windows file. Cost if wrong: none found.
4. **A reversed range** (`4-2`) names no row. Way rejected: a range read as its two ends. Cost if wrong: a handoff with such a range would be passed without its rows; none exists in this cycle.
5. **Block end**: the block runs from the marker to the next heading of level 1 to 3 or the end of the file, and `--fix` appends at the last non-blank line of that block. Way rejected: appending at the end of the file. Cost if wrong: none in the tests.
6. **Second run of `--fix` writes nothing** when every named row already has its line. Cost if wrong: none.

## Working copies

- `.runs/executor-3/` held the handoff copy `handoff-copy.md` and gate logs. Removed with `rm -rf` on its full path; `ls` confirms it is gone. The results it held are the check results above.
- No worktree or clone was made.

## Own-report line

Status done; one commit `8173cdea` with three files by path; the script runs and writes as the handoff says; the rest of the plan's slices are untouched.
