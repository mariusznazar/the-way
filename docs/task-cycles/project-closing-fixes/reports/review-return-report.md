PASS cd07558c46ab017badd9193930fb42f6b92b4d60

# Review of the return step - project-closing-fixes

Range `2d15b09c..cd07558c`: one commit, `foundations/decisions.md` and `project-level/lead/skill/closure.md`, four changed sentences or parts of them. No code and no test changed.

## Critical

none

## Important

none

## Minor

1. **The commit message says more than the code does.** Place: message of `cd07558c`, "WAY-153 now limits the doubt about a plan to the records read by names, as the code does".
   - What is wrong: the code also leaves a record with a linked frozen copy unchecked over its plan. `relation_problem` and `membership_problem` in `project-level/plan_state.py` return `unresolved` with "plan cannot be resolved without the removed source document".
   - Why it matters little: WAY-153 itself makes no such exclusive claim. Its second paragraph speaks of records read by names, and its first paragraph ("reports what it cannot establish") covers the linked case. Only a reader of the history sees the message.
   - Evidence: the two functions, read at the head. A rewrite of the history for this is not worth its risk.

## What was verified

- **WAY-153, altered sentence, against the code.** `record_provenance` sends a record to `names_problem` only where no frozen copy is linked and the source gives no absolute path, which is what "read this way" refers to. There an untold plan, in the frozen task or in `Task relation:`, gives `unresolved`, hence `unchecked` with the reason. Names that contradict each other or this plan give a conflict, which the first paragraph and `project-plan-state-evidence` cover.
- **The narrowing loses no meaning of the task.** Row 1 of *Settlements to record* speaks of the cleaned record. Item 1 keeps the linked and the absolute-path cases "as today", and today a described plan with a linked copy gives a conflict (`test_task_relation_naming_the_plan_by_a_description_conflicts_when_the_copy_is_linked`). The former general wording denied that.
- **Other places that state the rule** agree: WAY-308 *Rationale* ("Where they do not establish the plan, it leaves the task unchecked"), `task-cycle/skill/SKILL.md` ("Where neither establishes the plan, it reports the task `unchecked`").
- **Limits of WAY-05:** the paragraph has two sentences.
- **Parts of the altered sentence and their checks (WAY-419).** Each test was opened and seen to fail when its part breaks (mutations below):
  - more than one record of a snapshot: `test_two_records_in_one_snapshot_are_unchecked_and_one_in_another_still_confirms`;
  - names that do not establish the plan: `test_relation_that_only_describes_the_plan_is_unchecked_not_a_conflict`, and `test_cleaned_copy_whose_plan_cannot_be_told_is_unchecked`, which the author's report does not list;
  - the tie by the two names, not altered here: `test_cleaned_copy_is_tied_to_the_plan_task_by_names`.
- **`closure.md`, two reasons.** Both come from the ways not chosen of the task (questions 4 and 2) and give the one sentence of reason WAY-293 asks. Neither changes what the agent does: the choice stays the human's, and the answer still goes into the closing item before the whole is shown again.
- **Entries left unchanged.** `project-plan-state-evidence` holds as written. The passing over of another plan's record has no sentence of its own in WAY-153; the task limits that entry to the sentence of row 1, and a test holds the behaviour. No finding.
- **`guidelines/prose.md`:** the changed sentences name their things, use verbs, add no dash and repeat no identifier.
- **Reserved choice, operation that cannot be undone, changed invariant test:** none in the range. The trust boundary `project-level/plan_state.py` is untouched.

## Declined to judge

- The raggedly wrapped line after "against the first answer. Where" in `closure.md`: the short line stood there before this range, and it does not change what a reader sees rendered.

## Checks

| Command | Result |
|---|---|
| `git rev-parse HEAD` | `cd07558c...`, the head given; worktree clean |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn |
| `python -B -m unittest project-level/test_plan_state.py -k describe -k two_records -k tied_to -k of_another_plan -k frozen_task` | OK, 10 tests |
| Mutation in a worktree of the head: a described `Task relation:` plan returns `foreign` in place of `unresolved` | the test of the described relation fails, 4 subtests |
| Mutation: `len(owned) > 1` to `> 99` | the test of two records fails |
| Mutation: an untold plan in the frozen task returns `foreign` | `test_cleaned_copy_whose_plan_cannot_be_told_is_unchecked` fails, the other 56 of the file pass |
| `git diff --check` and a search of the added lines for a dash | nothing found |

Not run: the whole gate, which is the cycle's own run. No command ran longer than 15 minutes.

## Reach beyond the dispatch

- `foundations/decisions.md`, WAY-308, WAY-05 and WAY-293, each whole: the text beside WAY-153, the limits of an entry, and the reason a skill's rule carries.
- `project-level/lead/skill/closure.md` whole: the changed sentences in their place.
- `project-level/plan_state.py`, the functions of provenance, and the tests named above: to compare the entry with the code.
- `task-cycle/skill/SKILL.md`, the points on `Task relation:` and `Task source:`: another statement of the rule.
- `elements/decisions/template.md`, lines found by a search for "reason": where a rule of a skill goes.

## Working copies

`.runs/review-return/head`, a worktree of `cd07558c`. Removed, with its directory `.runs/review-return/`.

## Unread material

none

## Searches not found or unclear

none
