PASS 9cb5f72892f0a19a59883a934316bebced0f0a1c

Range reviewed: `3e4e803e..9cb5f728`, the fix of the 14 Minor findings of the review of the whole
change. The author contests none.

## Findings of the file

| Finding | State | Evidence |
|---|---|---|
| 1 | fixed | `reports/review-whole-probe.py` prints `[2, 3]` in both cases; with the old condition put back, the new test fails |
| 2 | fixed | with `is_findings_file(path)` removed, the new case of `test_a_later_turn_is_not_tied_by_a_report_where_the_rule_does_not_reach_it` fails; the other half is gone |
| 3 | fixed | `add_cost` records the reason under `Fix rounds`; with that line removed, the tests fail |
| 4 | fixed | the reason of a round that lacks a turn names the handoff that could not be read; with the note removed, the tests fail |
| 5 | fixed | `process-audit/SKILL.md`: "a round that counts after a review" |
| 6 | fixed | `process-audit/SKILL.md`, the text of *Cost* and the head of `audit_count.py` name both files |
| 7 | fixed | the line `decision:` is removed; other tests hold the sentence it quoted |
| 8 | fixed | the head of `audit_count.py` cites WAY-350 |
| 9 | fixed | the comment says "for the mechanism measures"; see new Minor 1 on its line |
| 10 | fixed | the three instruction files cite WAY-438; `task-cycle/cycle_stages.py` is unchanged |
| 11 | fixed | the docstring has a hyphen |
| 12 | fixed | the comment gives the reason for the limit |
| 13 | fixed | the lines named are wrapped; the words of `foundations/decisions.md` are the same before and after |
| 14 | fixed | both branches have a test, and both tests pass |

## Critical

None.

## Important

None.

## Minor, new in the fix

They block nothing (WAY-162).

1. `process-audit/record_reading.py:127`: the fix of finding 9 left the comment on a line of 134
   characters, where the file wraps at 100. The formatter does not wrap comments.
2. `process-audit/audit_report.py:415` and `process-audit/audit_count.py:88` say that *Fix rounds* is
   the number of findings files that *Review rounds* names, and the reason in `fix_rounds_shares` of
   `record_reading.py` says "the round of the findings file" also for a file of remarks. The texts
   beside them now set the human's remarks apart from findings files, so a reader can take
   corrections as not counted, while they are. The author names these places as left. Say "rounds",
   and "the round that opens with".

## Declined to judge

- `unseen_corrections` and `tie_by_handoff` can each read the same handoff of a cycle, as the author
  notes. That code is from before the fix, and no value depends on it.

## Changed tests to name in the request

The line `decision:` of WAY-337 removed in `test_record_items.py`, and the assertion added to the test
of the invariant `audit-count-refuses-record-links`. In the test of `audit-series-script-paths` only
the docstring changed. No expected value was weakened.

For the return step: tests now hold both halves of "names neither a review's findings file nor the
human's remarks" in WAY-438, so that part need not stay named as unchecked.

## Checks

| Check | Result |
|---|---|
| `python -B process-audit/test_audit_count.py Cost`, limited with `-k` to the tests the fix added or changed | exit 0 |
| The same with four mutations of `record_reading.py`, one at a time in a working copy | exit 1 each |
| `python -B .runs/task-cycles/audit-drop-two-measures/reports/review-whole-probe.py` | `[2, 3]` twice |
| `python -B agent-instructions/test_size_invariant.py` | OK |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 errors, 0 warnings, 6 infos |

Taken from the author's report and not repeated, as the dispatch says: the whole tests of
`process-audit` and `agent-instructions` on `9cb5f728`, exit 0. Its two runs on the real records,
which show no row that differs between `3e4e803e` and `9cb5f728`, I did not repeat either. The whole
gate was not run. No check of mine ran longer than 15 minutes.

## Reaches beyond the dispatch

None.

## Working copies

The directory `.runs/review-whole/` of the reviewed worktree with one git worktree, `mut`. Removed,
and `git worktree prune` run.

## Unread material:

none

## Searches not found or unclear:

none
