# Report: executor of slice 8

**Status:** done

## Commits and files

Commit `5df5b7a8` on `task/audit-drop-two-measures`, on base `80f90dc2`.

| File | Added | Removed |
|---|---|---|
| `process-audit/record_reading.py` | 77 | 11 |
| `process-audit/audit_count.py` (description at the head) | 11 | 1 |
| `process-audit/audit_report.py` (the cell and the text of *Cost*) | 7 | 2 |
| `process-audit/version_analysis.py` (no mark where the cost is withdrawn) | 4 | 0 |
| `process-audit/test_audit_count.py` | 147 | 1 |

## Behaviour

- A file `reports/correction-<n>-remarks.md` of the copy that no subagent turn names, in its message or in a handoff file it names, marks the cost. The cell reads `<amount> (incomplete)`, *Unknown values* gives the reason under `Complete cost` with the file (and `and N more`), and both shares are unknown with the same reason. This is decided before any tie of turns to rounds. The number of fix rounds is still read from the record.
- Nothing is marked for a correction given as `target-branch · none` alone, for the older form, without the column *Files named*, where a turn reads `unknown` or its cell is no list of files, where the rows of one turn disagree, where a handoff file that a turn names cannot be read, or where the cost is withdrawn because the cycle changed the stage script.
- Each handoff is now read once per cycle (`functools.cache` in `handoff_reader`), which returns None for a handoff that cannot be read.
- `Cycle.incomplete` (bool) is the flag Slice 9 can use for the medians.

## Run on real records (WAY-437)

The-way has no walk. `python -B process-audit/audit_count.py --locations <copy whose audit_results lies in .runs/executor-8/>` ran from 06:50:43 to 06:55:38 with exit 0: 315 cycles in 2 of 2 repositories, with the price list of the checkout. Two cycles are marked, both of loop2, as the task expects and no other: `odrzucony-zapis-bez-utraty` (128.864292, 6 fix rounds) and `wiedza` (72.077782, 5 fix rounds). Both lack `reports/correction-1-remarks.md`. The acceptance comparison of the shares is Slice 9's and was not made here.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B -m unittest discover -s process-audit -p test_audit_count.py -k correction -k incomplete -k unmarked -k marked` before the code | 1 | the new tests failed: the cost carried no mark |
| `python -B process-audit/test_audit_count.py`, first whole run | 1 | 1 failure of 208, see *Changed tests* |
| `python -B process-audit/test_audit_count.py`, after the change of that test's input | 0 | 208 tests OK (303 s) |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | 0 | 51 tests OK (188 s) |
| `python -B agent-instructions/test_size_invariant.py` | 0 | OK |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | 0 | clean |
| invariant test `-k cannot_be_read_leaves_the_cost` with the check of the file mode removed from `read_file` | 1 | fails on the case "a symbolic link" |
| the same after restoring `read_file` | 0 | OK |

The product's gate was not run (the handoff asks for focused tests only). No check ran longer than 15 minutes.

## Changed tests

- `Cost.test_a_file_of_remarks_that_no_round_opens_with_leaves_the_share_after_them_unknown`, case "a second correction beside a recorded one": the last turn's message now also names `reports/correction-2-remarks.md`. Cause on the side of the requirement (task, item 5): no turn named that file, so the cost now lacks a correction and both shares are unknown. Every expected value is unchanged, and the test still holds that the share after a review stays given where the record and the stages disagree. No test was deleted or weakened.
- The case "no correction round" of the same test, and `test_a_correction_that_only_refreshed_the_target_branch_leaves_both_shares_given`, pass unchanged: their turns name handoffs that the copy does not hold, so nothing is marked there (choice 6). The new test `..._refreshed_the_target_branch_marks_no_cost` checks the exception of the mark with readable handoffs.

## Own-work check

Requirement most likely to be missed: nothing is marked where the files the turns were given are not all known, a handoff that cannot be read included (choice 6). Checks: `test_no_cost_is_marked_where_the_files_the_turns_were_given_are_not_known` and `test_a_handoff_that_cannot_be_read_leaves_the_cost_unmarked` pass, and the second fails when a link is read as a file.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Where `cycle.md` cannot be read, no correction counts as given as `target-branch · none`, so a file of remarks that no turn names marks the cost, and the shares give the reason of the mark, not of the record. | No mark without a record: the amount would enter a median although no turn names the correction | A refresh of the target branch is marked in a cycle whose record cannot be read |
| Only subagent turns count as naming the file, as for the ties of WAY-438; the orchestrator's rows do not. | Counting the orchestrator's cell too: its stretch is no turn of a correction | A correction the orchestrator made alone would be marked |
| One reason names the first missing file and the number of the others, as the existing reason of the share after the human's remarks does (`first_of`, used by both). | A row for each missing file: several reasons for one value of one cycle | The reader opens the copy to learn the other names |

## Other places that state what changed

Searched for `incomplete`, `cost is still given`, `Cost (USD)` over the tracked files outside `foundations/` and `docs/`, and `share after`, `cost in corrections`, `Unknown values`, `correction.*remarks` in `process-audit/SKILL.md` and `task-cycle/skill/correction.md`.

- Changed: the head of `process-audit/audit_count.py` and the text of the section *Cost* in `process-audit/audit_report.py`.
- Named only, outside my *Change*: `process-audit/SKILL.md`, the passage on the shares around lines 219-232, which does not yet describe the mark (Slice 9 writes it).

## Reaches beyond the dispatch

- `process-audit/record_items.py` (`refresh_only_remarks`, `fix_round`) and `process-audit/audit_report.py` (the section *Cost*): to call the exception and to write the cell.
- `process-audit/price_list.md`, a search for the date and the 5.6 models: to know that the real run prices them.

## Working copies

`.runs/executor-8/` of the worktree (a venv, the copy of the locations file, the results of the real run, edit scripts, test logs): removed with `rm -rf` of the full path after the commit.

## Unread material

`process-audit/test_audit_count.py` was read in the ranges the handoff gives and around the places changed, not whole; `process-audit/audit_count.py`, `audit_report.py` and `version_analysis.py` likewise in the passages the change touches.

## Searches not found or unclear

none
