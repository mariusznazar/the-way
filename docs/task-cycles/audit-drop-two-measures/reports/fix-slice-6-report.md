# Fix report: review of slice 6

**Status:** done. Fix range `a7bf1e8c..dfd97906`.

## Findings

### F1 (Important): fixed

No test held that the handoff rule leaves a full round alone while another round lacks a turn. The
finding holds. Added
`test_a_full_round_gains_none_by_a_handoff_while_another_round_lacks_a_turn` to
`process-audit/test_audit_count.py`, with the line `decision:` for WAY-438.

The case has two rounds. The round of the whole change has two turns by their messages. The round of
the slice has one, and gets its second by a handoff. A further turn's handoff names only the file of
the full round, and the turn has no other tie. The share expected is 12000 of 18000 (66.7%).

It fails with the rule broken. On a scratch copy of the scripts, `& wanted` in `tie_by_handoff` was
replaced by the findings files of all rounds. `test_audit_count.py -k Cost.` then ended with exit
code 1. The one failure of 63 tests was the new case, with 83.3% in place of 66.7%.

The code of the head was right and is unchanged.

## Files and commits

- `dfd97906` Test that the handoff rule leaves a full round alone while another lacks a turn
- `process-audit/test_audit_count.py`: 25 lines added, 0 removed.

## Checks

| Command | Result |
|---|---|
| `python -B .runs/executor-6/mut/process-audit/test_audit_count.py -k Cost.` (broken copy) | exit 1, 63 tests, 1 failure: the new case |
| `python -B process-audit/test_audit_count.py -k Cost.` | exit 0, 63 tests OK, 124 s |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `ruff check process-audit/test_audit_count.py` (venv of `requirements-quality.txt`) | exit 0 |
| `ruff format --check process-audit/test_audit_count.py` | exit 0 |
| dash check of `guidelines/prose.md` on the added lines | no line |

Not run: the whole `test_audit_count.py` and the other test files, since the fix adds one test to
the class `Cost` and changes no code. No run on real records, since no script changed.

## Own-work check

Requirement judged most likely unmet: the new case must fail by the break F1 names and by nothing
else in the case. The check is the broken copy above. The head passes, and the broken copy fails on
the share alone: the cost (0.018000) and the number of rounds (2) are the same in both.

## Walk

The-way has no walk through a running product (WAY-437). The fix of a review's findings runs no
walk.

## Choices made

- A new test, not a change of
  `test_a_round_that_two_turns_point_to_gains_none_by_a_handoff_or_a_report`: that test holds the
  cycle where no round lacks a turn, and keeps it. No existing test was changed.

## Working copies

`.runs/executor-6/` of the worktree held the scratch copy of the scripts (`mut/`), the venv and the
logs. It was removed by its full path. No remainder.

## Other places that state what changed

`none`. The fix adds a test and alters no behaviour, count, name, list or path that a file states.

## Defects left uncorrected

The two places that the report of slice 6 named stay as they were. They are outside this finding.

- `process-audit/audit_report.py:404`: the result still says the share is the cost of the subagent
  turns given one of the findings files the record names. The rules of WAY-438 tie more turns.
- `task-cycle/cycle_stages.py:68`: its description says the audit ties a turn to the fix round whose
  findings file it names. This is now one of the ways. A change of that file starts a new series of
  the cost (WAY-339).

## Unread material

`none`. I read the findings file, the row of the fix in `task-cycle/change/SKILL.md` and
`task-cycle/change/fix.md`. The findings file also points to `reports/review-slice-6-probe.txt`,
which no message named for me and which I did not open.

## Searches not found or unclear

`none`.
