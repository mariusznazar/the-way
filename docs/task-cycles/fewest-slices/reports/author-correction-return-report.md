# Report — the return step of correction 1

**Status:** done with concerns

## Result

Compared 75ed6620..76bf4d65. Nothing to correct, so no commit; the head stays at 76bf4d65. The step writes no entry, environment fact, glossary term or invariant.

- WAY-440, `task-cycle/plan/SKILL.md` and `task-cycle/plan/too_large.md` say the same of a plan made after a failed attempt at the whole change.
- "merging the main branch" reads the same in WAY-440 and in `SKILL.md`.
- WAY-136 changed in *Rejected* alone and still matches its binding sentences.
- Remark 1 binds after the merge and stands in WAY-440. No new source outside the product and no word that needs a glossary entry.
- The part map is unaffected.

## Parts and their checks

| Part of a binding sentence written or altered | Holds it |
|---|---|
| WAY-440: in a plan made after an attempt at the whole change proved too large, the slices are not all joined back into one, also where that one would fit the limit | unchecked |
| WAY-440: no join across something that no slice does, with its reworded example | unchecked |

*Verification* of WAY-440 names every part as unchecked.

## Concerns

- Observed, not corrected: `task-cycle/plan/SKILL.md` near line 128 still says that where the planning route yields only one useful slice, it stays one, and inseparable work is not divided. The new rule bars joining, not such a plan. So after a failed attempt a planner that sees the work as inseparable may still write one slice. No remark, task or decision says what it does then.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`.
- Search over `git ls-files` for `back into one`, `one-author attempt`, `attempt at the whole change` and `only one useful`: the places found match, save the concern above.
- Not run: the whole gate, and the test directories, since the step changes no file.

## Own-work check

Requirement most likely missed: a text that still tells the planner to join everything after a failed attempt. The search above and section 4 of `SKILL.md`, which joins only what section 3 lets join, show none.

## Walk

the-way has no walk; no script that reads records was altered.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The one-slice sentence of `SKILL.md` is named as a concern | a rule for an inseparable change that already failed as a whole - nothing settles it | the same change fails a second time and goes back to planning |

## Other places that state what changed

none — the step altered nothing a file states.

## Reach beyond the dispatch

none

## Unread material

none

## Searches not found or unclear

none

## Working copies

none made in this step.
