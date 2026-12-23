# Fix report - findings of the review of the whole change

## Status

done

## Commit and files

`2d15b09c` Fix the findings of the review of the whole change, on top of `b9a53266`.

| File | Added | Removed |
|---|---|---|
| `project-level/plan_state.py` | 10 | 2 |
| `project-level/test_plan_state.py` | 35 | 0 |
| `project-level/lead/skill/closure.md` | 6 | 3 |

## Finding 1 - a plan the relation line only describes: fixed

- `names_problem`: a `Task relation:` whose plan value is no plan file gives `unchecked` ("the plan cannot be established from the Task relation"). Another task name in that line, another plan file, or a frozen task of another task name stay a conflict.
- `of_another_plan` is unchanged. A described plan makes it answer no, so the record reaches `names_problem` and ends `unchecked`: the doubt the finding allows for the case of a copy naming another plan.
- The same defect also stood in `relation_problem`, which the probe's command does not reach: with an absolute source or a linked copy, the `plan item: <plan> — <task>` form with a description gave a conflict, where the base did not read that form at all. It now leaves the source and the frozen task to decide, as at the base.
- The item-numbered form with a description, with a linked copy, stays a conflict as at the base (`test_task_relation_naming_the_plan_by_a_description_conflicts_when_the_copy_is_linked`).
- Checks: `test_relation_that_only_describes_the_plan_is_unchecked_not_a_conflict` (the finding's three cases and the item-numbered form) and `test_described_plan_leaves_the_proof_of_an_anchored_record_standing`. Both failed before the fix (`python -B -m unittest project-level/test_plan_state.py -k describe`, exit 1, 5 failures) and pass after it. The reviewer's command probe now gives exit code 0 and `unchecked` in its three cases.

## Finding 2 - the place of the section in an approved definition: fixed

- The section now goes at the end of `## Inputs and constraints`, under a `###` heading. It stands before `## Approval record`, as item 8 asks. A carried task is something the next project starts from, which is what that section holds, and `plan_check.py` numbers no list of it, as it does in `In scope`.
- `closure.md` also says the section holds no `TODO`: a projected entry can carry one, and in that section the readiness check takes it as a finding.
- Check on fresh copies of the definition and plan of project 3, with a section holding a list item and a `####` decision heading:

| Place | `readiness_check.py --before-approval` | `plan_check.py` |
|---|---|---|
| end of `Inputs and constraints` | exit 0, nothing found | exit 0, nothing found |
| end of `Projected foundation changes` (the old words) | exit 1, `fail: h` | exit 1, the entry has no row |
| end of `Inputs and constraints` with a `TODO` | exit 1, `fail: a` | exit 0 |

## Checks

| Command | Result |
|---|---|
| `python -B gate/run_tests.py project-level` | exit 0, 342 tests |
| `python -B gate/run_tests.py agent-instructions` | exit 0, 53 tests |
| `python -B gate/run_tests.py product-guidelines` | exit 0, 14 tests |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff format`, `ruff check --ignore-noqa project-level` (pinned ruff) | unchanged, all checks passed |
| the loop2 measurement again (`reports/author-measure.sh`) | 33 of 33 confirmed, no `conflict` line |

`task-cycle` and `elements/common` were not run: the fix changes no file there. The whole gate was not run.

## Own-work check

Requirement most likely to be missed: a contradiction must stay a conflict after the doubt was added. Check: `test_cleaned_record_and_copy_that_contradict_each_other_conflict` and the `test_other_plans_*` tests, in the `project-level` run above; they pass.

## The walk

The fix of a review's findings walks nothing.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| A described plan with a copy naming another plan is `unchecked` | silence, the copy alone deciding | one line of doubt on a record that may be another plan's |
| A plan with an annotation, `plan.md (handed over …)`, counts as no plan file | cutting the annotation off and reading the name | such a record stays `unchecked` until the plan links its copy |
| The section goes at the end of `Inputs and constraints` | `Background` or `Success`, which hold what the human answered | the next project's definition reads the task in a less fitting section |

## Other places that state what changed

Searched: `may then report a conflict`, `report a conflict`, `before ## Approval record`. Left, still true since they say "may" and a cleaned `Project relation:` line, or a linked copy, can still give a conflict: WAY-308 (binding sentences, *Verification*, *Rationale*), `task-cycle/skill/SKILL.md` ("The record before it is committed"), `task-cycle/skill/request_template.md` (item 12). WAY-153 already says a plan that cannot be established leaves the task unchecked. No code taken over.

## Defects left uncorrected

none

## Reach beyond the dispatch

`project-level/readiness_check.py` (what each section is checked for) and `project-level/definition_template.md` (what a section holds): to choose the place of finding 2.

## Working copies

`.runs/author/` held copies of the loop2 plans, definitions and task notes, a fresh clone of loop2, the reviewer's probe and edit scripts. Removed.

## Unread material

none

## Searches not found or unclear

none
