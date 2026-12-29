# Report — the fix of the review's findings

**Status:** done

## Commits and files

- `0762c950` Fix the minor findings of the review of the whole change (from 6e7e165a).
  - `foundations/decisions.md` (+12 -11): WAY-440 second paragraph, WAY-136 *Rejected*
  - `task-cycle/plan/SKILL.md` (+7 -7): section 3

## Findings

1. **Fixed.** WAY-440 and the second item of "Do not join" now read "such as merging the main branch with another task's change into the task's branch, or an action of a human". Check: the search below finds the old words nowhere.
2. **Fixed.** WAY-136 *Rejected* now reads "and the time they would save is at most what this measurement gives - on three finished tasks …". "small" is gone. The clause "the time of merging them not taken off" stays and carries "before the cost of merging"; it is not said twice.
3. **Fixed.** "(WAY-440)" left the first sentence of the first item and stands at the end of the last item of "Do not join": "… with each other or with a neighbour, as `too_large.md` gives (WAY-440)."

The entries keep their mark `the cycle's`. For WAY-136 the sentence of its meaning changes: "Two chains of slices would save at most what a measurement on three tasks gives." / „Dwa ciągi kawałków dałyby najwyżej tyle, ile pokazuje pomiar na trzech zadaniach.” It replaces the one in the author's report. The added pair of WAY-440 is unchanged.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`.
- `python -B task-cycle/test_slice_size.py` — exit 0, 30 tests.
- `git ls-files -z | xargs -0 rg -U -n "joining\s+the\s+main\s+branch\s+with|small\s+beside\s+the\s+whole"` — no match (`xargs` exit 123).
- The dash search of `guidelines/prose.md` on the fix's staged lines showed no hit before the last reflow of WAY-136, which re-broke an older sentence that holds a dash.
- Not run: the whole gate, and the test directories run before the fix, since the fix changes words and line breaks only.

## Own-work check

Requirement most likely missed: item 7 of the task, the number of the decision stands beside the rule in `plan/SKILL.md`. Read in the diff: WAY-440 stands at the end of the rule's passage, and `too_large.md` cites it too.

## Walk

the-way has no walk; no script that reads records was altered.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| "(WAY-440)" at the end of the "Do not join" list | at the end of the first item - the list, which the decision also carries, would follow it | none |

## Defects left uncorrected

none

## Other places that state what changed

Searched the whole repository for the two old phrases; they stood only where the findings name them. All are changed.

## Reach beyond the dispatch

none

## Unread material

none

## Searches not found or unclear

none

## Working copies

`.runs/author/`: an edit script and the output of the foundation check, removed.
