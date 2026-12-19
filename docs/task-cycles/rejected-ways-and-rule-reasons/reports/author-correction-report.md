# Author correction report — correction 1

**Status:** done. Commit `0e60b637`.

## Remark 1 (move WAY-428, wrap lines)

- WAY-18 says a new entry stands at the end of the section of its topic; the question of WAY-428 concerns the *Rejected* field of a decision, so the topic is "Decision entries and the decision log" (the decision index and WAY-18 point nowhere else). WAY-428 now stands at the end of the section **"Decision entries and the decision log"** (after its last entry, before the heading "Accepting and applying decisions"), identifier unchanged.
- Its lines are wrapped to 100 characters (only its heading, 102 characters, stays long); the pointer line in WAY-134 was already wrapped at 100. No meaning changed: the diff is a move and a rewrap.
- References: WAY-134's pointer, the decisions template (line 110) and WAY-07/WAY-428 relations name WAY-428 by identifier alone; none depends on its place.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, 0 errors.
- `python -B gate/run_tests.py elements/common` — exit 0, 329 tests OK.
- Not run: the whole gate, the return step.

## Other places that state what changed

One search (`rg WAY-428` outside the log): only `elements/decisions/template.md`, by identifier; nothing states the section.

## Unread material

none. **Searches not found or unclear:** none. **Defects left uncorrected:** none. Working copies: none made.
