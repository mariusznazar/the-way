PASS a6b34baecc15d636a320aa8ff25661d1f05fc69c

Review of the fix of the findings of the review of the whole change, `d4f8ec41..a6b34bae`.

## The findings of the findings file

1. **Important, three starting files against WAY-251: fixed.** `product-guidelines/coding/starting_set.md:8-9`, `product-guidelines/styleguide/starting_rules.md:10-12` and `product-guidelines/testing/starting_set.md:9-10` carry "where it reaches the goal" and WAY-113. A search for `human prefers` and `is offered in its` finds no passage without the condition.
2. **Important, WAY-114 against WAY-287: fixed.** The rule stands in a paragraph of its own that ends "In this area this decision prevails over WAY-287.", *Relations* reads `narrows WAY-287`, and *Rationale* gives the reason. WAY-287 does not narrow WAY-114 back. *To do* 17 gives the outcome, and the fix report quotes it for the request (WAY-25). No meaning of the moved sentence changed.
3. **Minor, the exclusion in WAY-30: fixed.** The last sentence and the *Rationale* now bind the loss of an only check and the pair of examples to the removal of a description and the naming of a part. A change of an invariant's identifier needs no approval, as on the base.
4. **Minor, kind 19 and the blocked variant: fixed.** Kind 19 says what each answer runs, `task-cycle/skill/correction.md` has a line for item 19, the table of variants has a row for the question of the goal, and the row of a correction lists item 19.
5. **Minor, no `unknown` line in WAY-251: fixed.** *Rejected* ends with the line. *Rationale* still gives no reason for the condition; the binding sentence points to WAY-113, which holds it.
6. **Minor, "compares a work with it": fixed** in WAY-114, WAY-138 and WAY-251.
7. **Minor, repeated identifiers and "leads that": fixed** in `project-level/definition_template.md` and `project-level/task/skill/find_settlements.md`.

The author contested no finding.

## New findings in the fix

### Critical

none

### Important

none

### Minor

1. **The starting files do not say what happens where the preferred tool does not reach the goal.** Place: `product-guidelines/coding/starting_set.md:8-12`, `product-guidelines/styleguide/starting_rules.md:10-13`, `product-guidelines/testing/starting_set.md:9-12`. The new condition leaves such a tool unproposed. The next bullet of each file starts the research of the first guidelines only "where the human has no preference", so an agent whose human prefers a tool short of the goal finds no instruction to look for another. The agent can still follow WAY-113 and show the lack of the tool, so nothing false is said and the case is rare. A few words in that bullet, such as "or prefers a tool that does not reach the goal", would close it. Within the task.

## Declined to judge

none

## Checks

- `git rev-parse HEAD`: `a6b34bae`, the head given; the worktree was clean.
- `python -B elements/common/foundation_check.py`: exit 0, `0 errors`.
- `python -B instruction-files/check_instructions.py`: exit 0, `0 error, 0 warn, 6 info`.
- `python -B gate/run_tests.py product-guidelines`: exit 0, 14 tests.
- Manual: the whole diff of the fix read against each finding and against `guidelines/prose.md`; searches for other places that state what the fix altered (the preferred tool, the list of item numbers, `narrows WAY-114` and `narrows WAY-287`) found none left unchanged.
- Not run again: the tests of `task-cycle`, `project-level` and `elements/common`. The fix changes prose alone, and the author reports them green (649, 331 and 329 tests). The whole gate is left to CI.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/correction.md:100-133`, to read the new line for item 19 in its place.

## Working copies

none made; `.runs/review-whole/` does not exist.

## Unread material:

none

## Searches not found or unclear:

none
