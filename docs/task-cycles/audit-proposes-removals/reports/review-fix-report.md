PASS cdb2053b97377a732e74cda5c8b9e25354b861bc

# Review of the fix, range `826cf35a..cdb2053b`

No blocking finding, and no new finding of any grade.

## Findings of the findings file

- **M1: fixed.** `process-audit/SKILL.md:370` now opens the conditions of a proposal with "The activity
  itself leaves its result in the cycle's record." The list holds both conditions of WAY-435 and of
  *To do* 4. The closing sentence of point 5 gives three reasons for an activity that dropped out, and
  this condition is none of them.
- **M2: fixed.** `process-audit/SKILL.md:177` reads "In points 1-4, before the question, name from the
  rows", and `:190` reads "Where the rows of points 1-4 show nothing to change". What still speaks of
  every matter in that paragraph is the order, the critic and the three outcomes, and each fits point 5.

Contested findings: none.

## The fix diff

- A diff by words shows the two sentences and the one new condition as the only changes. The rest of the
  paragraph is only wrapped anew.
- The altered sentence has hyphens in place of its em dashes, as `guidelines/prose.md` asks.
- No other place states what the fix altered and was left unchanged.
- The description in the header is unchanged, so the generated entry points still hold.

## Critical

none

## Important

none

## Minor

none new. M3 of the review of the whole change lies outside the task and was rightly left alone.

## Declined to judge

none

## Checks

| Command or method | Result |
|---|---|
| `git diff --word-diff=porcelain 826cf35a cdb2053b` | only the changes named above |
| search for `rows show nothing` and `leaves (its/a) result` over the files of the head | no stale place |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn |
| `python -B agent-instructions/skill_entry_points.py` | exit 0, entry points are current |
| search of the added lines for a dash | none |

Not run: the tests of `process-audit`, since the fix changes no Python file, and the full gate, as the
handoff says. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

none made for this review.

## Unread material

none

## Searches not found or unclear

none
