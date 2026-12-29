# Report — correction 1

**Status:** done

## Commits and files

- `76bf4d65` Keep a plan made after a failed whole-change attempt in more than one slice (from 75ed6620).
  - `foundations/decisions.md` (+19 -15): WAY-440, WAY-136 *Rejected*
  - `task-cycle/plan/SKILL.md` (+5 -3), `task-cycle/plan/too_large.md` (+2 -1)

## The remarks

1. „After one agent failed to make a whole change because it was too big…” — fix it in this request: one sentence saying that a plan made after a failed attempt at the whole change does not join everything back into one slice, also where the size script lets it fit.
   - Made in `task-cycle/plan/too_large.md`: "Do not join all the slices back into one, also where `task-cycle/slice_size.py` would let that one slice fit (WAY-440)."
   - In agreement with it: WAY-440 gained the binding sentence "In a plan made after an attempt at the whole change proved too large, it does not join all the slices back into one, also where that one would fit the limit." The "Do not join" list of `task-cycle/plan/SKILL.md` names the case.
2. „Two passages of the new text read badly” — fix it in this request:
   - in the example of what has to happen between two slices, do not use “join” for the main branch; say “merging” instead;
     - Made in WAY-440 and in `task-cycle/plan/SKILL.md`: "such as merging the main branch with another task's change into the task's branch, or an action of a human".
   - in the rejected idea of WAY-136, take the judging words (“small beside the whole cycle”) out and let the figures of the three tasks stand as what they are, a measurement of three tasks, not a limit for all tasks.
     - Made: "cost the change meets without gaining a check - in a measurement of three finished tasks of one game product, …, and the saving computed for splitting the work once into two chains of slices and joining it once was 2:42, 2:41 and 1:40, …". The words "small beside the whole cycle" and "the most … would have saved" are gone. The conditions of the computation stay.

Items 3 and 4 are accepted as they stand; nothing done for them.

## Entries

| Mark | Entry | Meaning (English) | Znaczenie (PL) |
|---|---|---|---|
| the cycle's | WAY-440, new sentence | A plan made after a failed attempt at the whole change is not joined back into one slice. | Plan po nieudanej próbie zrobienia całej zmiany nie jest sklejany z powrotem w jeden kawałek. |
| the cycle's | WAY-136, *Rejected* only | A measurement of three tasks gives the saving computed for two chains of slices. | Pomiar trzech zadań podaje wyliczoną oszczędność dwóch ciągów kawałków. |

The meaning of WAY-136 replaces the one in `author-report.md`.

Also changed in WAY-440:

- The `violates:` example gained, word for word: "after a failed attempt at the whole change, the plan joins every slice back into one."
- *Rationale* gained: "The size of a slice counts only what is read and how many files change, so it can let through a change that an author has already failed to hold."
- *Rejected*: the sentence of what was weighed is unknown now covers this case too.

## Checks

- `python -B elements/common/foundation_check.py` (after `git add`) — exit 0, `0 errors`.
- `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n "joining\s+the\s+main|small\s+beside\s+the\s+whole"` — no match (`xargs` exit 123).
- The dash search on the staged lines: one hit, an older sentence of WAY-136 that is only broken anew.
- Not run: the whole gate (CI's), and the test directories, since the correction changes prose alone.

## Own-work check

Requirement most likely missed: remark 1 holds in every text that tells the planner to join. Read `task-cycle/plan/SKILL.md` sections 3 and 4, `too_large.md` and `task-cycle/skill/planning.md`: section 4 joins only the pairs "that section 3 lets you join", and `planning.md` sends a plan back by what `SKILL.md` gives, so both take the new case from the list. No agent was run on the text to see what it does.

## Walk

the-way has no walk; no script that reads records was altered.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The new rule is written as "not all slices back into one" | "keeps at least two slices", which would also force a division of work that cannot be divided | a planner may still join down to two slices that are too large again, and the second failure sends it back to planning |
| The sentence stands in WAY-440 too | in `too_large.md` alone, against the decision's "slices that fit together are one slice" | one more place to keep |

## Other places that state what changed

Searched the repository for the two old phrases: they stood only where changed. For the new rule, read the planner's texts named in the own-work check; `planning.md` needs no change.

## Defects left uncorrected

- `task-cycle/plan/SKILL.md`, section 3, first item of the list on joining: "(WAY-440)" still stands after its first sentence, not at the end of the passage (the review's third Minor finding); no remark asks for it.

## Reach beyond the dispatch

none

## Unread material

none

## Searches not found or unclear

none

## Working copies

`.runs/author/`: one edit script, removed.
