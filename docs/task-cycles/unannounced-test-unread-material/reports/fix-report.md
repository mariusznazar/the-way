# Fix report - the Minor finding of the review of the whole change

- **Status:** done
- **Commit:** `7379dc44` "Name what the measurement of the missing probe counted" (from `ca3d5b37`), not pushed

## Files changed (added / removed)

- `foundations/decisions.md` 12 / 9

## The finding

1. "The measurement in *Rejected* does not say what was measured" - fixed in both places. *Rejected* of WAY-136 and of WAY-229 now read: "such a probe was missing in two of four slices looked at, taken from two planned changes of one game product, each slice having left a test failing that its plan did not announce". The sentence on the product's own measurement stays. No task, request or path is named. No finding is contested.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, "0 errors" (after the commit).
- Not run: the whole gate (the handoff forbids it) and the directory tests; the fix changes prose of two *Rejected* fields only.

## Own-work check

- Requirement most likely unmet: the two places carry the conditions, and no third place states the figure without them.
- Check: `git ls-files -z -- ':!.the-way' | xargs -0 rg -nU 'two\s+of\s+four|four\s+slices'`, and the diff of the decision log.
- Result: two matches, `foundations/decisions.md:6925` and `:7162`, each followed by the conditions.

## Walk

the-way has no walk, and the fix alters no script that reads records.

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` of the worktree held one one-off script for the edit; the directory is removed.

## Other places that state what changed

Searched "two of four" and "four slices" over tracked files; the two places of the finding are the only ones, and both are changed.

## Defects left uncorrected

none

**Unread material:** none

**Searches not found or unclear:** none
