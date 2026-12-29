# Report — the return step

**Status:** done with concerns

## Result

Nothing to correct, so no commit; the head stays at 500f9b6e. Compared ccb57793..500f9b6e. The return step writes no entry, environment fact, glossary term or invariant.

- Row 1 of *Settlements to record*: WAY-440, written by the foundation step.
- Row 2: `task-cycle/plan/SKILL.md`, section 3, the ordering bullet; written by the foundation step.
- Choice that binds after the merge, the planner's check of neighbours with the size script: it stands in `task-cycle/plan/SKILL.md`, section 4, one skill of the-way, so no entry.
- No new source outside the product and no word that needs a glossary entry.
- The entries WAY-05, WAY-136, WAY-148, WAY-229, WAY-365, WAY-420 and the part map entries `decisions` and `task-cycle` still match. No file moved and no dependency changed.
- WAY-440 keeps no pair to shorten: no test holds any part of it. No changed entry holds a description of tests.

Since 500f9b6e reverts the fix, the meanings in `author-report.md` hold again, the one of WAY-136 included; the replaced sentence in `author-fix-report.md` does not apply. The three Minor findings of the review go to the request as unfixed, as the handoff gives.

## Parts and their checks

| Part of a binding sentence written | Holds it |
|---|---|
| WAY-440: a plan has as few slices as the limit of a slice's size allows | unchecked |
| WAY-440: slices that stand one after another and together fit the limit are one slice, also where their goals differ | unchecked |
| WAY-440: the joined slice works on the highest class of model among its parts | unchecked |
| WAY-440: the planner sets independent slices side by side, the order keeping every dependency | unchecked |
| WAY-440: no join of a slice with a trust boundary or an operation that cannot be undone | unchecked |
| WAY-440: no join across something that no slice does | unchecked |
| WAY-440: no join of a move made for the rule of size with the slice that then adds | unchecked |
| WAY-440: no join of the parts of a slice that proved too large | unchecked |

*Verification* of WAY-440 names every part as unchecked. WAY-136 changed in *Rejected* alone.

## Concerns

- Observed, not corrected: WAY-420 (`foundations/decisions.md`, near line 8245) and `task-cycle/skill/planning.md` (near line 96) let the orchestrator add a slice at the end of the plan for a place only a made slice's *Change* holds. Such a slice could fit with the last slice not yet made, and nothing has the orchestrator join them. WAY-440 asks about the plan the planner writes, and the task sets the check at the plan's review only, so I read WAY-420 as standing. The cost if wrong is one extra slice.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`.
- Search over `git ls-files` for `neighbour`, `WAY-440`, `number|count of slices`, `add a slice`, `slice at the end`, `plan-size`: only the places above show anything that bears on the change.
- Not run: the whole gate, and the test directories, since the step changes no file.

## Own-work check

Requirement most likely missed: WAY-11, a place that still states the old rule of one goal per slice or of the order as dependency. The foundation step's searches and the search above show none.

## Walk

the-way has no walk; no script that reads records was altered.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The slice the orchestrator adds is named as a concern | a sentence in `planning.md` or WAY-440 about joining it - no task, decision or human sets that rule | one extra slice in such a case |

## Other places that state what changed

none — the step altered nothing a file states.

## Reach beyond the dispatch

- WAY-420, the passage on the added slice, found by the search above.

## Unread material

none

## Searches not found or unclear

none

## Working copies

none made in this step.
