PASS af1664d3052a93ab6c44c9193b84159accfb14a3

# Review of the whole change: plan-fact-correction

Range `a9321276..af1664d3`, one commit, one file: `task-cycle/skill/planning.md`, +8 lines (88-94 and a blank line).

## Findings

### Critical

none

### Important

none

### Minor

none within the task.

### Outside the task's scope

1. Minor, goes beyond the task: `task-cycle/skill/planning.md:88-90` and `:92-94`. The first sentence of the new paragraph holds a condition and two actions (correct the section before the handoff; record the change in *Events*), and the last sentence joins two thoughts with "and". The rule "One thought in a sentence" of `guidelines/prose.md` (WAY-433) gives a condition and each thought a sentence of its own. I found no reading in which an orchestrator would act wrongly because of it. It lies outside the task because item 1 of *To do* fixes the wording word for word; splitting the sentences would depart from the accepted text, so only the human can choose it.

## Judgment against the task and the foundation

- *To do* 1: met. The paragraph equals the task's block word for word, stands once, and lies between the two paragraphs the task names. Both added phrases, "and its *Goal*" and the last sentence, are in it.
- *Settlements to record* row 1: met. Its place is this skill file, and the paragraph carries the rule with one sentence of its reason, as question 1 of "Where it goes" in `elements/decisions/template.md` asks in the-way's own log. No decision is altered, as the task says.
- The exception for ranges of lines agrees with `planning.md:54-55` and with `task-cycle/change/slice.md` ("Where a range differs from the plan's, the dispatch's current range holds").
- "The slice's agent does not open the plan" agrees with `task-cycle/plan/SKILL.md`, `task-cycle/change/slice.md` and WAY-148. Correcting the plan before copying keeps the copy word for word, as WAY-148 requires.
- "Correct facts only, never what the slice makes" bounds this correction alone. The neighbouring paragraphs that add a test's owner (WAY-136) or a place (WAY-420) to a *Goal* give their own cases, and do not collide with it.
- *Events* is the section of `cycle.md` (`task-cycle/record_template.md`, `## Events`), used by that bare name elsewhere in the cycle's skill. This answers the author's unclear item: it is no section of `plan.md`.
- The author's search for other places was repeated with the words of the rule. No place states the opposite.
- The author's own-work check fits: the exact wording and a contradiction with the neighbouring rules are where this change could fail, and I repeated both.
- No walk is due in the-way (WAY-437), and no script was changed. No reserved choice, no trust boundary, no operation that cannot be undone. No invariant test was changed.
- Structure: `planning.md` grew from 108 to 116 lines. The change touches only a Markdown file, which the rule of size does not cover, so its test was not run.

## Declined to judge

- A fact that changed may also stand in a passage of the frozen task or the spec that the handoff copies beside the slice's section; the new rule covers the section of the plan alone. Outside the task: its settlement names only the slice's section in the plan.
- The same need in a change without a plan. The task's *Out of scope* excludes it.

## Parts neither checked nor named

none. The range alters no binding sentence of a decision and takes no invariant away.

## Checks the product gives this review

The change touches no code and no tests, so the list is not due. `guidelines/prose.md` has the review compare the new sentences with its rules (WAY-434): done, with the one finding above.

## Checks run

- `git rev-parse HEAD`: `af1664d3052a93ab6c44c9193b84159accfb14a3`, the head given.
- Comparison of the task's block with the paragraphs of `planning.md`, whitespace normalised, by an inline read-only Python script: 1 match, with the right paragraph before it and after it.
- `python -B instruction-files/check_instructions.py .`: exit 0; 0 errors, 0 warnings, 7 info.
- `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths`: exit 0; 357 files checked, 0 listed. The author had left this check unrun.
- `python -B task-cycle/change_file_sizes.py a9321276 af1664d3`: exit 0; 108 to 116 lines.
- `git diff --check a9321276..af1664d3`: exit 0.
- Search of the added lines for an em dash or an en dash: none.
- A first run of `tracked_private_paths_check.py` without its argument ended with exit 2, a usage error of mine; the run above replaces it.
- Not run: the full gate, which the handoff leaves to CI. No focused test: no test file names `planning.md`, and WAY-401 leaves an agent's behaviour untested.

No command ran longer than 15 minutes.

## Reaches beyond the dispatch

My own selection is that of the reviewer of the whole change. Besides it I read passages of `task-cycle/skill/SKILL.md` (handoffs, the retry, the renumbering), `task-cycle/plan/SKILL.md` (the form of a slice), `task-cycle/change/slice.md`, `task-cycle/record_template.md` (*Events*) and `elements/decisions/template.md` ("Where it goes"), to look for a rule the paragraph contradicts. A hook of the session made me read the human's personal rules on scripts.

## Working copies

`.runs/review-whole/` in the task's worktree held two indexes written by `decision_index.py`. Removed. No worktree or clone was made.

## Unread material

- 3 decisions of the index read whole: WAY-136, WAY-148, WAY-401.
- WAY-420, which the task names: read except a middle part, from the end of its binding sentences to the first examples of its *Verification*. Its binding sentences were read whole in the index.
- The invariants of the part `task-cycle` and of `every`: the output was cut near the end of the list, so an entry at its very end may be unread. The change is one paragraph of a skill, which none of those read concerns beyond `tracked-file-private-paths`, which was run.
- `guidelines/coding.md`, its kind files and `guidelines/testing.md` name the part `task-cycle` but were not read: the change writes no code and no test. `guidelines/prose.md` was read whole.

## Searches not found or unclear

none
