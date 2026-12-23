PASS 2d15b09c792b1af3b234fbb4d0dd9df5b991d0f4

# Review of the fix - b9a53266..2d15b09c

## The findings of the file

### 1. A plan the relation line only describes is reported as a conflict: fixed

- `names_problem` now gives `unchecked`, "the plan cannot be established from the Task relation", where the relation line names no plan file. My command probe gives exit code 0 and that line in all three cases of the finding.
- Real contradictions stay conflicts: another plan file, another task name in the relation line, a frozen task of another task name. A record whose two lines name the same other plan is still passed over in silence.
- The author also changed `relation_problem`, which the finding did not name: with an absolute source or a linked copy, the short form with a description now leaves the source and the frozen task to decide. An anchored record with such a line confirms its task, and conflicts where its copy names another plan.
- The new tests assert the outcome the task requires, `unchecked` with no conflict or a standing proposal. No branch is made for the input of a test.

### 2. A section placed where `closure.md` says blocks the new readiness approval: fixed

- The section now goes at the end of `## Inputs and constraints`. On a copy of the definition of project 3 with `Status: awaiting approval` and a section there that holds a list item and a `####` decision heading, `readiness_check.py --before-approval` found nothing, exit 0.
- The place still stands before `## Approval record`, under a `###` heading, as item 8 of the task asks. The added sentence on `TODO` agrees with condition a of the check.

No finding was contested.

## Critical

none

## Important

none

## Minor

### 1. A described plan in the record of another plan is still a conflict with an absolute source or a linked copy

- Place: `project-level/plan_state.py`, `of_another_plan`, `if named and (plan_file(named[0]) != plan or named[1] != task.name)`.
- What: a record of the same-named task of another plan whose relation line reads `plan item: the plan in the backlog — reports` is not passed over. With an absolute source of the other task it gives "Task source ... differs from Document"; with a linked frozen copy of this task it gives "frozen task differs from the frozen copy the Document links".
- Why it matters: a conflict lands on this plan's task for a record that is another plan's.
- Why Minor: the base of the whole change gives a conflict in the first case too, the finding's own three cases are fixed, and my earlier survey found no relation line of this form in the records of loop2. It blocks nothing.
- Evidence: `run("relation description, copy OTHER plan, absolute other source", ...)` in `reports/review-whole-probe.py`; for the linked copy the same call with a cleaned source and `frozen` set to the text of this task's copy. Both returned `foreign` on 2d15b09c.

## Out of scope

none

## Declined to judge

- A relation line whose plan value is `.md` alone counts as a plan file and gives a conflict: a degenerate value no cycle writes.

## Other places that state what the fix altered

Searched: `Inputs and constraints`, `before ## Approval record`. No other place states the old placement. WAY-308 and `task-cycle/skill/SKILL.md` say the reader "may" report a conflict for a cleaned relation line; that stays true for a linked copy and for the item-numbered form. WAY-153 needed no change.

## Checks

| Check | Result |
|---|---|
| `python -B -m unittest discover -s project-level -p "test_plan_state*.py"` | OK, 87 tests, 196 s |
| `python -B -m unittest agent-instructions/test_size_invariant.py agent-instructions/test_linter_invariant.py` | OK, 9 tests |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn |
| `reports/review-whole-probe-command.py` | 3 cases, exit 0 and `unchecked` in each |
| `reports/review-whole-probe.py` with 11 cases added for crafted relation lines, sources and linked copies | as described above |
| `readiness_check.py --before-approval` on a copy with the new placement | exit 0, nothing found |

Not run: the whole gate, which is the cycle's own run, and the measurement on loop2, which I did not repeat; the fix report gives 33 of 33. The fix changes only records whose relation line names no plan file, and my survey of loop2 found none. No command ran longer than 15 minutes.

## Reach beyond the dispatch

none

## Working copies

`.runs/review-whole/` held a copy of the probe and copies of the definition of project 3. Removed. No original was changed.

## Unread material

none

## Searches not found or unclear

none
