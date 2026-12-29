# Report: correction 1

**Status:** done

Commit `4b712168c6cd4705b6fb7d0cb9250d1f4b181bd2`, from
`7ee877981bb1d4e6e3aac85a20efd48679d7b0e0`. Not pushed.

| File | Added | Removed |
|---|---|---|
| `task-cycle/skill/ordered_runs.md` | 9 | 5 |
| `task-cycle/plan/SKILL.md` | 3 | 1 |
| `task-cycle/skill/planning.md` | 3 | 1 |

## Remarks

- **Remark 1: made.** "The branch of a run" in `task-cycle/skill/ordered_runs.md` now has the
  orchestrator delete the branch only once the run or the measurement has ended or been cancelled.
  Where it stops waiting for a run that still goes, it leaves the branch until it has read the result.
  The latest moment stays: before the request opens, before the description is edited in a correction,
  or in a stop in a blocked request. There it cancels a run that still goes first, and deletes the
  branch once the run has stopped.
- **Remark 2: made.** The field *Checks* in `task-cycle/plan/SKILL.md` says that they name tests by
  their file, and a directory only where the product's own rules give no smaller selection. The review
  of the plan in `task-cycle/skill/planning.md` checks the same. Both name WAY-441.
- Items 3-7 of the request are accepted, so nothing changed for them.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py`, on the commit | 0 errors |
| `python -B instruction-files/check_instructions.py`, before the last two line breaks | 0 error, 0 warn |
| `python -B gate/run_tests.py product-guidelines`, on the commit | 0, 14 tests |
| `python -B gate/run_tests.py task-cycle`, on the commit | 0, 661 tests, 107 s |

The full gate was not run, as the handoff says. No test was written: the change is text that
instructs agents.

**Own-work check:** the requirement most likely unmet was that no path deletes the branch of a run that
still goes. I went through each end of a run in `ordered_runs.md`: a run after a merge between slices,
which nobody waits for; the run after the last slice with no result in 30 minutes; a measurement with no
result at step 12; a correction; a blocked stop. Each comes to the rule "ended or cancelled". The check
showed one end that the remark does not give, a run that cannot be cancelled; see the choice below.

The-way has no walk through a running product (WAY-437). No script that reads records changed.

## Foundation entries

None written or changed. WAY-441 says nothing of the branch of a run or of its deletion, and its rule
on tests named by file is the one the two sentences for the plan carry.

## Choices

- A run that cannot be cancelled keeps its branch, and the record and the description name the branch,
  as for a deletion that fails. The remark does not give this case. Rejected: deleting the branch all the
  same, which goes against the remark. Cost if wrong: one sentence.

## Other places that state what changed

- Searched, with any whitespace between words: `delete that branch`, `delete the branch`, `run-<n>`,
  `focused checks`, `checks that can actually run`. The deletion stands in `ordered_runs.md` alone.
  The rule for a plan's *Checks* stands in the two files changed.
- `reports/author-report.md` and `reports/return-report.md` say that the two files of the plan stay for
  the other task. That is a record of their time and stays.
- Repeats of code: none.

**Defects left uncorrected:** none

## Reaches beyond the dispatch

None.

## Working copies

`.runs/author/` held the scripts of the edits and the logs. It was removed. One command of mine hung on
an input that never came. I stopped it before it changed a file.

**Unread material:** none

**Searches not found or unclear:** none
