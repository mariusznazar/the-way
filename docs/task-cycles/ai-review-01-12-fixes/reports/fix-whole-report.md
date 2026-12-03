# Report — the fix of the findings of the review of the whole change (task cycle `ai-review-01-12-fixes`)

**Status:** done

## Commits and files

Range from the reviewed head `6ccbb12e` to `8d733437`, one commit, `8d733437`.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 5 | 5 |
| `task-cycle/change/SKILL.md` | 1 | 1 |

## Findings

| Finding | Result | How | Check that shows it |
|---|---|---|---|
| I1 (Important) — WAY-406 looser than the plan skill and the plan review on leaving the walk | fixed | the second paragraph of WAY-406 now reads "only where the running product does not show its change before that later slice is made", the slice that takes the walk over, in the words of `task-cycle/plan/SKILL.md`. In the reviewer's case (slice 1 adds data, slice 3 shows it, slice 5 adds another screen) leaving slice 1's walk to slice 5 now breaks the sentence, since the product shows the change before slice 5 is made | `git grep -n "before a later slice is made" 6ccbb12e -- foundations task-cycle`: exit 0, the one line of WAY-406; the same search of the worktree: exit 1, no line; `git grep -n "before that later slice is" -- foundations task-cycle`: exit 0, WAY-406 and `plan/SKILL.md`; `task-cycle/skill/planning.md` reads "before the later one is made", the same slice |
| M1 (Minor) — word order of the last paragraph of WAY-420 | fixed | "In this area this decision prevails over WAY-229: the orchestrator sets the class of a slice it adds at the end of the plan, by the measure of that decision." — the reviewer's wording; the meaning and the precedence stay | the diff of `8d733437`; the foundation check, exit 0 |
| M2 (Minor) — the plan missing from what WAY-406's *Verification* compares | fixed | "an agent compares the author's or executor's report, the plan, the review and the request with the decision" | the diff of `8d733437`; the foundation check, exit 0 |
| M3 (Minor) — stray comma in `task-cycle/change/SKILL.md` section 3 | fixed | the aside closes with the dash alone: "data the product shows — or a slice whose section leaves a walk to a later slice or takes one over, read `walkthrough.md`" | the diff of `8d733437` |

None contested. The pairs of examples of WAY-406 and WAY-420 are unchanged, so those the author's report quotes for the request still stand word for word, as do its sentences of meaning.

## Checks

All on the tree of `8d733437` (the foundation check, the searches and the check of private paths on the staged files just before the commit).

| Command | Exit | What it showed |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B task-cycle/private_paths_check.py foundations` | 0 | 5 files, 0 listed |
| `python -B gate/run_tests.py task-cycle` | 0 | 620 tests, 2 skipped as Windows cannot run them |
| `python -B gate/run_tests.py elements/common` | 0 | 317 tests |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests |

Not run: the full gate (the cycle's own, or CI's). No test written or changed: the fix changes the text of two entries and of a skill. No test quotes a sentence of WAY-406 or WAY-420.

## Own-work check

- **Requirement most likely missed:** that the condition for leaving the walk reads the same in the entry, the plan skill and the review of the plan (*To do* 3, 4 and 6), which is what I1 found broken.
- **Check:** the searches of the row of I1 above, with the reviewed head as the failing side and the new words as the positive control, and a reading of `task-cycle/skill/planning.md`'s words beside them.
- **Showed:** the old wording stands on `6ccbb12e` and nowhere after the fix; the three places name the slice that takes the walk over.

## Other places that state what changed

Searched, over the tracked files outside `docs/` and `.runs/` and across line breaks: the condition under which a walk is left ("before ... slice is made", sentences that join leaving and the walk); the class of a slice the orchestrator adds; what an agent compares with WAY-406.

- Found stating the condition as the fix now does, and left: `task-cycle/plan/SKILL.md` (the bullet on leaving the walk), `task-cycle/skill/planning.md` (the review of the plan), the pair of WAY-406.
- Found stating the class of the added slice, in agreement, and left: `task-cycle/skill/planning.md` (its *Model* set by the orchestrator), the pair of WAY-420.
- Nothing else states what is compared with WAY-406; the line of WAY-164's *Verification* with the same opening words is another decision's list.
- Changed beyond the findings: nothing.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| I1: "before that later slice is made" | "before that slice is made", the reviewer's one word — in a sentence that opens with "A slice of a plan", "that slice" could be read as the leaving one | none of weight |
| I1: no new example in the pair for leaving past the slice that shows the change | a further violating example — the findings ask the sentence alone, and the sentence now says it | the case is held by the binding sentence, with no example beside it |
| M3: the aside closes with the dash alone | the bullet recast into two sentences | none |

No adaptation of a plan and no invariant test changed.

## Reach beyond the dispatch

- WAY-420 whole in `foundations/decisions.md`: the entry M1 names, written by this change and not in the selection of the first handoff.
- Lines found by the searches above in `foundations/decisions.md` (WAY-164's *Verification*) and `task-cycle/spec/SKILL.md`: read as the matching lines only; neither states what the fix changed.

## Working copies

`.runs/author/` of the worktree held the logs of the four runs of tests; the directory was removed. No worktree or clone was made.

## Unread material

none

## Searches not found or unclear

none
