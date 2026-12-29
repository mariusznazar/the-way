PASS 76bf4d65153eeb5feef834539e6f89471e447b0f

# Review of correction 1 - fewest-slices

Range: 75ed6620..76bf4d65, one commit, three files of text. Blocking: 0. Minor: 1. Out of scope: 0.

## The remarks

1. A plan after a failed attempt at the whole change: **made.** `task-cycle/plan/too_large.md:16-17`
   says it in one sentence, the case where the size script lets the one slice fit included. WAY-440
   carries the same rule in its second paragraph, and the list "Do not join" in section 3 of
   `task-cycle/plan/SKILL.md` names it. The three places agree. The other texts that lead to a join
   take the case from that list: section 4 joins only what "section 3 lets you join", and
   `task-cycle/skill/planning.md` returns a plan by what `task-cycle/plan/SKILL.md` gives.
2. Two passages that read badly:
   - "merging" for the main branch: **made**, in WAY-440 and in `task-cycle/plan/SKILL.md`. "Join" for
     the main branch stands nowhere in the files git lists.
   - the judging words out of WAY-136: **made.** "small beside the whole cycle" is gone, no sentence
     states a limit for all tasks, and the figures stand as "a measurement of three finished tasks of
     one game product" with their conditions. The general bound that failed the earlier fix is not
     there: that fix was reverted.

Items 3 and 4 are accepted by the human as they stand, so the place of "(WAY-440)" in section 3 is no
finding here.

## Critical

none

## Important

none

## Minor

1. `foundations/decisions.md:6918-6921` (WAY-136, *Rejected*): "the saving computed for splitting the
   work once into two chains of slices and joining it once was 2:42, 2:41 and 1:40, computed from".
   The task calls these figures the highest saving with one split ("najwyższa oszczędność"). The
   correction dropped "the most that", which was a fact of the measurement and no judging word, so a
   reader cannot tell that they are the best split of each task and not one split that was tried.
   "Computed" also stands twice. Proposed: "and the highest saving from splitting the work once into
   two chains of slices and joining it once was 2:42, 2:41 and 1:40, computed from their plans and
   measured times". Minor, since the figures and the other conditions are right.

## The rest of the diff

- WAY-440: its second paragraph has three sentences, within WAY-05. *Verification* still says that no
  invariant and no test checks any part, and the pair of examples gained the new case (WAY-419).
  *Rejected* says that what was weighed for the new case is unknown (WAY-428).
- The new sentence of *Rationale* on what the size counts names the measure and no script, and gives
  the reason of the new rule. No finding.
- The binding sentences of WAY-136 are unchanged.
- The rule leaves the planner free to join down to two slices. The author names this among the
  choices, and the remark asks for no more.
- No walk is due in the-way (WAY-437), and no script changed.

**Declined to judge**

none

## Checks run

- `python -B elements/common/foundation_check.py` - exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py` - 0 errors, 0 warnings.
- `git diff --check 75ed6620 76bf4d65` - exit 0.
- `git ls-files -z | xargs -0 rg -U -n 'joining\s+the\s+main|small\s+beside\s+the\s+whole|at\s+most\s+what\s+this'` -
  no match.
- The figures of WAY-136 compared by hand with the table in the task's *Context*: they agree.
- Not run: the test directories, since the correction changes only words of Markdown, and the whole
  gate (CI's). No planner was run on the new text, so how one applies it is unverified.

## Reaches beyond the dispatch

- `task-cycle/skill/planning.md:8-34` and sections 3 and 4 of `task-cycle/plan/SKILL.md`: to see
  whether another text still tells the planner to join in the new case.
- `git diff 0762c950 75ed6620` on `foundations/` and `task-cycle/`: to see that the failed fix was
  reverted.

## Working copies

none made.

**Unread material:** none

**Searches not found or unclear:** none
