# Correction 1 report - the human's remarks

- **Status:** done
- **Commit:** `aa0f7720` "Have the plan edited before the review of the whole change after the last slice" (from `e49d51ea`), not pushed

## Files changed (added / removed)

- `foundations/decisions.md` 3 / 3
- `task-cycle/skill/SKILL.md` 3 / 2
- `task-cycle/skill/planning.md` 2 / 1
- `task-cycle/plan/SKILL.md` 2 / 1

## The remarks

1. As made: „**popraw w tym PR-ze**. W kroku dla prowadzącego (`task-cycle/skill/SKILL.md`) dopisz, że po ostatnim kawałku plan poprawia się przed przeglądem całej zmiany, tak jak mówi decyzja. Zmiana przyjętego brzmienia w tym miejscu jest w porządku. Sprawdź, czy to samo „before the next slice” w `task-cycle/plan/SKILL.md` i w zdaniu reguły w `foundations/decisions.md` nie ma tej samej luki; jeśli ma, dopisz tak samo krótko.”
   How: all four places had the gap, the one of `planning.md` that the handoff names included.
   - `task-cycle/skill/SKILL.md`, step 9.4: added "After the last slice, do this before the review of the whole change."
   - `task-cycle/skill/planning.md`, "A slice's handoff": added "After the last slice, do so before the review of the whole change."
   - `task-cycle/plan/SKILL.md`: added "After the last slice, it does so before the review of the whole change."
   - WAY-136, the binding sentence: "by editing it before the next slice or the whole-change review". The paragraph already holds three sentences, so the words join the existing one. The entry stays within the limits of a decision.
2. Points 2 and 3 of the remarks concern the request's description; nothing changed for them.

The accepted blocks of step 9.4, `planning.md` and `plan/SKILL.md` keep their words; each gained a sentence of its own after them.

## Foundation entry

- **WAY-136** - `the cycle's`, `row 1` extended: row 1 gives the edit "before the next slice", and the case after the last slice comes from the remark.
  - EN: A test that fails because the slice did what its *Goal* asks is a gap of the plan, which the orchestrator closes by editing the plan before the next slice, or after the last slice before the review of the whole change.
  - PL: Test, który pada, bo kawałek zrobił to, co każe jego *Goal*, jest luką planu, którą prowadzący zamyka poprawką planu przed następnym kawałkiem, a po ostatnim kawałku przed przeglądem całej zmiany.
- *Rejected* is unchanged: the added words complete the sentence of row 1, which already has the ways of its source there.
- No pair of examples added or altered. WAY-136 *Verification* already counted the case after the last slice, and needs no change.

## Return step

- Compared WAY-136 and WAY-229 with the four places: WAY-229 gives no time of the edit and stays.
- Settlement places: unchanged (row 1 in WAY-136). No new source, glossary word or choice that needs a place of its own.

**Parts and their checks:**

- WAY-136, the altered words on when the plan is edited: unchecked, which *Verification* says of the whole decision.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, "0 errors", before and after the commit.
- `python -B gate/run_tests.py task-cycle` - exit 0, 661 tests, 2 skipped, 169 s.
- `python -B gate/run_tests.py elements/common` - exit 0, 329 tests, 278 s.
- `python -B gate/run_tests.py agent-instructions` - exit 0, 53 tests, 21 s.
- The test runs ran on the tree before the commit; the commit holds that tree unchanged.
- The dash command of `guidelines/prose.md` on the correction's diff: no added line holds a dash.
- Not run: the whole gate.

## Own-work check

- Requirement most likely unmet: no place that gives the time of the plan edit for such a test is left with "before the next slice" alone.
- Check: `git ls-files -z -- ':!.the-way' ':!docs' | xargs -0 rg -nU 'before\s+(you\s+dispatch\s+)?(the\s+)?next\s+slice|before\s+the\s+review\s+of\s+the\s+whole|after\s+the\s+last\s+slice'`, together with a read of step 9.4, whose "Before the next slice" begins with a capital and which the pattern does not match.
- Result: the search gave `decisions.md`, `planning.md` and `plan/SKILL.md`; with step 9.4 these are the four places changed. The other match on the edit of the plan is the one under *Defects left uncorrected*.

## Walk

the-way has no walk, and the correction alters no script that reads records.

## Reaches beyond the dispatch

none

## Working copies

`.runs/author/` of the worktree held two one-off edit scripts and the output of the test runs; the directory is removed.

## Other places that state what changed

The search above. Changed: the four places. Left as they are: WAY-136 *Verification* (already states the case after the last slice), and the *Rationale* of decisions.

## Defects left uncorrected

- `task-cycle/skill/planning.md`, "A slice's handoff", the paragraph on places outside a slice's *Change*: "As you take its work in, before you dispatch the next slice, settle each such place by the plan" gives no time for the report of the last slice. It concerns other places and repeats, not a failing test, and it stood so before this change.

**Unread material:** none

**Searches not found or unclear:** none
