PASS ad28275e63a7d48b3dff86db1834a3b55f4a561b

Review of the fix, range `7416b83f..ad28275e`.

## Findings of the findings file

- **Important 1: fixed.** Seven tests that refuse a wrong line now carry `decision: WAY-12 "A test that holds a sentence of a decision carries beside it a line"`. I opened each: together they refuse a missing number, a number of no decision, a missing quotation, and a quotation that is no start of a binding sentence. With my first probe, five of the seven fail (the full stop test in its three subtests). With a second probe, in which `check_decision_line` refuses nothing, `test_decision_line_without_number_fails` fails too. `test_decision_line_naming_no_decision_fails` stays green under both, because the script's general check of decision numbers still reports the unknown number. The behaviour is then still there, so this is no gap. Only comments were added to the tests; no assertion changed.
- **Important 2: fixed.** The *Verification* of WAY-12 names as unchecked "that an invariant named there derives from the decision", and the violating example belongs to that part.
- **Minor 1: fixed.** `task-cycle/skill/foundation_step.md` gives the reason with WAY-114.
- **Minor 2: fixed.** The text reads "part of what".
- **Minor 3: fixed.** The complying example no longer holds the part that tests hold.

No finding was contested.

## New findings in the fix

### Critical

none

### Important

none

### Minor

none

The tests the fix leaves without a line (fewer than three words, text after the quotation, a suffixed or withdrawn number, a stale line) concern details of form that WAY-12's sentence does not give. Seven tests that hold a sentence of a decision gained a line, so the request names them (WAY-03).

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `git rev-parse HEAD` | the head given |
| `python -B elements/common/foundation_check.py`, in a worktree of the head | exit 0, `0 errors` |
| `python -B -m unittest test_foundation_check -k decision_line -k full_stop_inside_a_quoted`, from `elements/common` of that worktree | 15 tests, OK |
| the same after `reports/review-whole-probe-line-check.py` | 9 failures, as expected |
| the same after `reports/review-fix-probe-no-refusal.py` | 11 failures, as expected |
| the test of the invariant `function-and-file-size`, in that worktree | `agent-instructions/test_size_invariant.py`: 4 tests, OK |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn |
| `python -B task-cycle/change_file_sizes.py 7416b83f ad28275e` | `test_foundation_check.py` +7, `decisions.md` -1, `foundation_step.md` +1 |
| added lines with a dash | none |

The whole test directories were not run again: the author reports `elements/common` and `task-cycle` green, and the gate is the cycle's own run. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

`.runs/review-whole/` of the task's worktree held a worktree of the head and the second probe. Both were removed; the probe is kept as `reports/review-fix-probe-no-refusal.py`.

## Unread material

`author-fix-probe-output.txt`: not read, since I ran the probe myself.

## Searches not found or unclear

none
