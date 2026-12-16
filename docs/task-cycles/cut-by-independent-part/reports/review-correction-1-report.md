PASS b0de4eee71601973f95bfb360cf016746e3fd522

# Review of correction 1: cut-by-independent-part

Range `ff892e4234c21ceb247b8e2a057ce9efa7b991d9..b0de4eee71601973f95bfb360cf016746e3fd522`, one
commit, `b0de4eee` "Point the review of the whole change to the cut rule and name what follows a
move question". `git rev-parse HEAD` in the worktree gives `b0de4eee71601973f95bfb360cf016746e3fd522`,
the head given. Files: `task-cycle/review/whole_change.md` (+5), `task-cycle/skill/correction.md`
(+8 -2).

## The remarks

1. **Made.** "Fix or let through, 1 (a reviewer in a product is not told the conditions of a good
   cut) — add it in this request. [...] One short passage in `task-cycle/review/whole_change.md`
   ("The structure of the code the change leaves"), pointing to WAY-365 rather than restating its
   conditions, so it adds no fifth copy." —
   `task-cycle/review/whole_change.md:68-71` adds one paragraph at the end of that section: where
   the range moves code because of a threshold, as the plan, an agent's report or the numbers of
   the section show, the reviewer reads WAY-365 whole and compares each move with it; the entry's
   path is given for the-way (`foundations/decisions.md`) and for a product
   (`.the-way/foundations/decisions.md`). It restates none of the conditions of WAY-365
   (no re-export, no mutual use of definitions, imports and tests pointed in the same step, the part
   that changes on its own), so no further copy of them is made. Grading stays with the sentence
   before it (section 3 of `SKILL.md`, WAY-363), which the task puts out of scope.
2. **Made, with gaps in the new sentences (Minor findings 1-3 below).** "Minor findings, 2
   (`task-cycle/skill/correction.md:62-64` leaves two things to inference) — fix in the same round:
   name the stages run after the answer and the class of model of the fresh agent." —
   `task-cycle/skill/correction.md:62-70` now names the class of the fresh agent ("on the class of
   model that the one that asked was dispatched on (WAY-229)") and the stages run after the answer,
   in order: the review of the plan (step 8), the plan's *Foundation entries*, the slices not made
   with their checks and reviews (step 9), the review of the fix where a fix asked, the review of
   the whole change and the return step (step 11). It also names the answer that takes a division
   designed by a spec: steps 6 and 7. The class sentence agrees with WAY-229 (the one author and a
   fix on their own class; a class, not a model, so a later session's probe still applies) and with
   step 9 of `task-cycle/skill/SKILL.md:491-492` ("a fresh author of the same class"). The step
   numbers check against `task-cycle/skill/SKILL.md`: step 6 at :414, step 7 at :421, step 8 at
   :423, step 9 at :483, step 11 at :637. The gate (step 10) and the reconciliation are left out of
   the list, which is right: `correction.md:31-37` reconciles at the start of every correction and
   `correction.md:54-55` runs the gate on the corrected tree.
3. **Let through, nothing to do.** "Minor findings, 1 (the coding guidelines repeat WAY-365) — let
   through; the task asked for it and the pointer was added." The range does not touch
   `guidelines/coding.md`; nothing was done, as the remark asks.

## Findings

### Critical

none

### Important

none

### Minor

1. `task-cycle/skill/correction.md:67-70` — the order puts "the review of the fix where a fix
   asked" after "the slices not made, each with its check and review (step 9)". Where the agent
   that asked is the agent of a fix of a slice's review (sub-step 5 of step 9, "A `FAIL` gets one
   fix and one review of the fix"), the ordinary route reviews that fix before the next slice is
   made (`task-cycle/skill/SKILL.md:559-565`); read "in this order" literally, the orchestrator makes
   the remaining slices first and has the slice's fix reviewed after them, on code that later
   slices already build on. For a fix of the whole change's findings the order is right. Why it
   matters: the remark asked for the sentence to leave nothing to inference, and here it states a
   wrong order for one of the two kinds of fix. Evidence: the two passages named. Within the task
   (remark 2). The path is rare (a slice with a review of its own, a `FAIL`, and a fix that meets
   the threshold with no part to split off), and the review of the whole change still judges all
   the code, hence Minor.
2. `task-cycle/skill/correction.md:63-65` — for an answer that takes "a division along a part that a
   spec designs", the sentence says to run step 6 and step 7 and stops there. It does not say what
   becomes of the code the stop left on the branch (the request of a move question is opened with
   "the branch not reset", `task-cycle/skill/SKILL.md:353`), nor what runs after step 7 chooses the
   route again. Step 6 speaks of "after a discarded attempt, that attempt's report", and WAY-135
   lists as a violation "a spec is written around the code of an attempt that met an open design
   choice", while WAY-365 calls the move "no open design choice"; an orchestrator can read the gap
   either way: keep the slices or the author's commits made so far and write the spec around them,
   or reset the branch as for `returned`. The following sentence ("Then run what the stop left out,
   from the stage that asked") stands after "Otherwise ..." and so reads as belonging to that branch
   only. Why it matters: this is the kind of inference remark 2 asked to remove ("A sentence an
   agent has to infer from is one the next agent reads differently"), and the two readings lead to
   different branches. Within the task (remark 2). Minor: the path is rare and the earlier text
   handled it worse (it sent this answer to the agent that asked).
3. `task-cycle/skill/correction.md:67-70` — the list of what the stop left out names no review of
   a correction, although the agent of a correction is one of the agents that moves code and can
   return the move question (`task-cycle/change/SKILL.md:108-118`, "a fix or a correction ... Only
   where no part can be split off so, commit what you have and return the status `blocked`"). Where
   a correction's agent asked, the list gives nothing after its resumption but the review of the
   whole change and the return step; the review of the correction, which "The end of a code review"
   requires of every correction, is not named. Within the task (remark 2). Minor: the general
   correction flow at `correction.md:43-48` already has every correction reviewed, so an
   orchestrator is unlikely to skip it.
4. `task-cycle/skill/request_template.md:603` (outside the diff) — the row of the variant for a
   question of a move lists "the stages not run — the review of the whole change, the return step,
   the reconciliation, the slices not made"; it lacks the review of the plan, the plan's
   *Foundation entries* and the review of the fix that the corrected `correction.md:67-70` now runs
   after the answer. The correction report says "No other file states either"; this row states
   the stages the stop left out, which is what the correction named. The human then reads, in the
   blocked request of a planner's question, a list without the review of the plan that will run.
   Within the task (remark 2, WAY-420). Minor: the list shown to the human is short by stages that
   the orchestrator still runs from `correction.md`.

## Declined to judge

- The grade a reviewer gives to a cut that breaks WAY-365 where the file stays under the threshold
  (Minor by WAY-363): the task's *Out of scope* names WAY-363; the correction report says the same.
- Who writes the product's decision when the human picks an exception or a higher threshold: the
  sentence that sends that answer to the agent that asked stood before the correction, and the
  remarks do not reach it.

## Checks

| Command | Exit / what it showed |
|---|---|
| `git rev-parse HEAD`, `git log` and `git diff` on the range | 0; head matches, one commit |
| `python -B elements/common/foundation_check.py` | 0, "0 errors" |
| `python -B instruction-files/check_instructions.py` | 0, "0 error, 0 warn, 5 info" |
| `python -B -m unittest test_skills_reach_the_way_sessions` (in `gate/`) | 0, 2 tests OK |
| `python -B -m unittest test_skill_references` (in `product-guidelines/`) | 0, 14 tests OK |
| `python -B -m unittest test_skill_entry_points test_instruction_files` (in `agent-instructions/`) | 0, 22 tests OK |
| `git status --short` after the checks | clean |
| Manual: step numbers of the new list against `task-cycle/skill/SKILL.md` | each step named matches |
| Manual: the class sentence against WAY-229 and `SKILL.md:491-492` | agrees |
| Manual: the author's search for other places, repeated by the words "question of a move", "no part can be split off" and "stages not run" with `git grep` | found `task-cycle/skill/request_template.md:603` (Minor 4); the other hits state the stop, not what follows it |

All checks read the reviewed worktree and changed nothing in it. Not run: the full suite (the
cycle's own run). No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/review/fix.md`, whole: named by section 1 of the review skill for a correction.
- `task-cycle/skill/SKILL.md:325-364` and `:399-700`: to check the step numbers, the paragraph on
  `blocked` and the order of a slice's fix and review that the new sentences rely on.
- `task-cycle/skill/spec_review.md`, whole: what step 7 does with code already on the branch.
- `task-cycle/change/SKILL.md:95-122` and `:286-296`: which agents can return the move question.
- `task-cycle/plan/SKILL.md:222-232`: the planner's return of the move question.
- `task-cycle/skill/request_template.md:603`: found by the repeated search.
- `task-cycle/remarks_check.py`, docstring: the form this report's last section must take.

## Working copies

None made; the directory `.runs/review-correction-1/` was not created.

## Unread material

- none

## Searches not found or unclear

- Whether an answer that takes "a division along a part that a spec designs" makes the move
  question an open design choice under WAY-135, with the attempt on the branch discarded before
  the spec, is settled neither by WAY-135, which speaks of an agent that returns `returned`, nor by
  WAY-365, which calls the move "no open design choice" and offers the spec as a way.
