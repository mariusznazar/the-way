**Status:** done

The return step of `task/cycle-small-fixes` at `d05080ce`. Nothing needed correction, so there is no commit. Not pushed, the full gate not run.

## Where each settlement went

| Row of *Settlements to record* | Place |
|---|---|
| 1 | WAY-255, its second paragraph |
| 2 | WAY-429, the paragraph on reading row numbers written in words |
| 3 | WAY-429, the paragraph on the executor and the reviewer of a slice |
| 4 | WAY-213, its second binding sentence |
| 5 | WAY-439 (new, section "Review of a change") |
| 6 | `task-cycle/skill/planning.md`, "A slice's handoff" |

No row was missed by the foundation step. Beside the rows, the change alters WAY-421 (a stopped check is one stopped at the limit that held for it).

No environment fact, glossary entry or further entry is written: the change rests on no source outside the product and uses no word in a new meaning. The choices of the script made by the author and the fix (a descending range keeps its first number, a dash that opens a line joins nothing, no warning after `Coverage` or `Choices`, a warning for a cell `From`) stand in the script and its head, and tests hold them; they are single values of the code (question 3 of "Where it goes"). That a report naming `guidelines/testing.md` as unread goes back to its reviewer stands in `task-cycle/skill/SKILL.md` alone.

## Parts and their checks

The tests are those of `task-cycle/test_handoff_rows_check.py` with a line `decision:`.

| Decision and part | Invariant or test |
|---|---|
| WAY-429: a range and a list of row numbers written in words are read | `test_a_range_written_with_to_through_or_a_spaced_dash_names_each_row`, `test_a_range_word_written_in_capitals_names_each_row`, `test_a_list_with_a_comma_before_and_names_each_row`, `..._before_or_...` |
| WAY-429: a further number after one more word or sign is warned of, naming the passage | `test_a_number_that_follows_the_numbers_read_by_one_word_or_sign_is_warned_of`, `..._in_a_cell_from_is_warned_of_...`, `..._right_after_the_entries_table_is_warned_of`, the two tests of a smaller number, `test_a_dash_that_opens_a_line_joins_no_numbers` |
| WAY-429: the warning says to check the passage and write the line by hand | `test_a_number_that_follows_the_numbers_read_by_one_word_or_sign_is_warned_of` |
| WAY-429: the warning changes no exit code | `test_a_passed_over_number_is_warned_of_with_every_line_present_and_exit_code_zero` |
| WAY-429: the executor or reviewer of a slice runs the script without `--fix` and names each row; the orchestrator's run stays its duty | unchecked, named in *Verification* |
| WAY-255: the limit starts with the command, and time in a queue does not count | unchecked, *Verification* says so of the whole decision |
| WAY-255: a dispatch may lengthen it to at most twice an earlier run, with that time and its place; otherwise one limit for every product | unchecked, as above |
| WAY-255: a stopped run counts only with progress to the end, and the dispatch says it was stopped | unchecked, as above |
| WAY-421: a check stopped at the limit that held for it is shown | unchecked, *Verification* says so of the whole decision |
| WAY-213: the orchestrator reads headers and the kind index, and a file whole only where a judgment or question turns on it | unchecked, *Verification* says so of the whole decision |
| WAY-439: the whole-change reviewer lists each check the product gives it, with result or reason | unchecked, *Verification* says so of the whole decision |
| WAY-439: a report without the list goes back | unchecked, as above |
| WAY-439: a product without testing guidelines gets the sentence and no return | unchecked, as above |

No part had its invariant taken away. No touched entry still holds a clause `tests:`. The pair of WAY-439 and the pair of WAY-429 cover no part that a test holds.

## Comparison with the code and the search

Compared WAY-213, 255, 421, 429 and 439 with the skills and the script, and WAY-160, 253 and 289 as entries the change touches without altering. Searched the foundation by the words the change adds (`kind index`, `header of every`, `in a queue`, `longer limit`, `unfinished`, `row numbers`, `written in words`, a mutation run or a list of the whole-change reviewer) and by the new names of the script; no further entry states the old rule. The part map needs no change: no file is added or removed and no dependency changes.

One point judged and left: WAY-429 says the script warns where a further number follows "the numbers it read", and the script gives no warning after `Coverage` or `Choices`. The entry already says such a number is no number of a row of the task, so the script reads no row there, and I hold the sentence true.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |

No other check was run: nothing changed since the fix, whose report gives its directory tests.

## Reaches beyond the dispatch

WAY-289, to see whether a check the reviewer lists as not run needs a word there; it does not.

## Working copies

none

## Unread material

none

## Searches not found or unclear

none
