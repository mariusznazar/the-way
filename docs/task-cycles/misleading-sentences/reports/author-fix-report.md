# Author fix report - findings of the review of the whole change

**Status:** done

## Commits

- `a6b34bae` Fix the findings of the review of the whole change (on `d4f8ec41`)

## Findings

1. **Important, starting files propose the preferred tool without the condition - fixed.**
   `product-guidelines/coding/starting_set.md`, `styleguide/starting_rules.md` and
   `testing/starting_set.md` now read "A tool the human prefers is the one proposed where it reaches
   the goal, and no other is offered in its place (WAY-113)." Check: search for `human\s+prefers`
   shows the condition in all three.
2. **Important, WAY-114 against WAY-287 - fixed.** The sentence on an entry altered only in what
   checks it is a paragraph of its own and ends "In this area this decision prevails over WAY-287.";
   *Relations* reads `narrows WAY-287`; *Rationale* gives why. Check: the foundation check, 0 errors;
   WAY-114 holds 258 binding words in paragraphs of 195 and 63.
   Passage of the accepted task that gives the outcome (WAY-25), *To do* 17, word for word: "WAY-114
   mówi, że wpis, który zmienia się tylko przez nazwanie części niesprawdzonej, nie trafia do pozycji
   przyjmowanych przez człowieka, tak jak mówi `task-cycle/skill/foundation_step.md`." The request
   quotes it at WAY-114, which stays marked `the cycle's`.
3. **Minor, the exclusion in WAY-30 - fixed.** The last sentence and the *Rationale* now tie the loss
   of an only check and the added or removed pair to the removal of a description of tests and the
   naming of a part as unchecked. The change of an invariant's identifier needs no approval, as on
   the base. WAY-30 holds 296 binding words.
4. **Minor, kind 19 and the blocked variant - fixed.** `task-cycle/skill/request_template.md`: kind 19
   says that the answer to change the goal runs a correction and an answer to keep it needs none; the
   table of variants has a row for the question of the goal; the row of a correction lists item 19
   beside 8, 4, 9, 14 and 16. `task-cycle/skill/correction.md` has a line for item 19.
5. **Minor, no `unknown` in WAY-251 - fixed.** *Rejected* ends "for the condition that the preferred
   tool reaches the goal: unknown."
6. **Minor, "compares a work with it" - fixed** in WAY-114, WAY-138 and WAY-251: "compares the work
   with it".
7. **Minor, repeated identifiers and "leads that" - fixed.** `project-level/definition_template.md`
   carries "(WAY-138)" once, at the end of the passage, and reads "`settle-technology` leads both the
   tests and the offer." `project-level/task/skill/find_settlements.md` carries "(WAY-134)" once, at
   the end of the paragraph.

## Files (added / removed lines)

`foundations/decisions.md`, the three starting files, `project-level/definition_template.md`,
`project-level/task/skill/find_settlements.md`, `task-cycle/skill/correction.md`,
`task-cycle/skill/request_template.md`.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, `0 errors`.
- `python -B gate/run_tests.py product-guidelines` - exit 0 (14 tests)
- `python -B gate/run_tests.py task-cycle` - exit 0 (649, 2 skipped as POSIX-only)
- `python -B gate/run_tests.py project-level` - exit 0 (331)
- `python -B gate/run_tests.py elements/common` - exit 0 (329)
- Not run: the whole gate (the handoff excludes it). No test was written: the fix is prose.
- No check ran longer than 15 minutes.

## Own-work check

Requirement judged weakest: finding 3, that the narrowed sentence of WAY-30 still says what *To do*
16 says. Check: read against its three parts - the exemption covers the removal of a description and
the naming of a part; it does not reach the loss of an only check; it does not reach an added or
removed pair. All three stand.

## Other places that state what changed

- The preferred tool: searched `human prefers`, `other is offered`, `preferred tool`, `tool the
  human` with any whitespace. The three starting files changed; the three `new_tools.md` and WAY-251
  already carry the condition.
- The list of item numbers: searched `9, 14`, `14 or 16`, `kinds 4, 8`. Changed the row of a
  correction in the table of variants. No other list found.
- The exemption of WAY-30, the precedence of WAY-114 and the wording of the findings 6 and 7: no
  other place states them.

No code was taken over.

## Defects left uncorrected

none

## Choices (way rejected; cost if wrong)

- WAY-114 takes a second paragraph, since the first already held three sentences. Rejected: joining
  two sentences. Cost: a reword.
- The answer to change the goal runs a correction, as every answer to do an item in the request does.
  Rejected: a route of its own through a spec. Cost: a large change of goal would want one.

## Walk

A fix reports no walk.

## Working copies

`.runs/author/` held the edit script and the test logs; removed. No worktree or clone.

## Reaches beyond the dispatch

- WAY-287, its *Scope* and *Relations*, and its binding sentences as the finding quotes them.
- `process-audit/record_items.py`, searched for a range of item kinds: none found.

## Unread material

none

## Searches not found or unclear

none
