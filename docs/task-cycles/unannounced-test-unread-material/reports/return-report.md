# Return step report

- **Status:** done
- **Commit:** `ea37213a` "Name the parts of the two changed decisions that nothing checks" (from `7379dc44`), not pushed

## Files changed (added / removed)

- `foundations/decisions.md` 4 / 3

## What was corrected

- *Verification* of WAY-136 and of WAY-229 now opens with "No invariant and no test checks any part of this decision", as `elements/decisions/template.md` gives it, and each then says "An agent compares ... with it". Neither field named a part as unchecked, although the change writes a binding sentence in each. No pair of examples is added, dropped or altered, and no binding sentence changes. No entry gets a new mark.

## Places the settlements went to

- Row 1 - sentence of WAY-136 (written by the foundation step).
- Row 2 - sentence of WAY-229 (written by the foundation step).
- Row 3 - `task-cycle/skill/SKILL.md`, "The end of a code review" (written by the foundation step).
- The return step found no missed row, no choice that binds after the merge and needs a place of its own, no outside source for an environment fact and no word that needs a glossary entry. "Gap of the plan" is used in its plain sense, also where `task-cycle/record_template.md` and `task-cycle/review/whole_change.md` already had it.

## What was compared with the change

- WAY-136 and WAY-229 with step 9 of `task-cycle/skill/SKILL.md`, `task-cycle/skill/planning.md`, `task-cycle/change/slice.md` and `task-cycle/plan/SKILL.md`; WAY-161, WAY-162, WAY-148, WAY-164, WAY-401, WAY-410 and row 3 with the skill text; the part map entries of `task-cycle` and `decisions`. Apart from the point above, nothing needed a correction.

## One observation, not corrected

- *Verification* of WAY-136 counts as a breach a test left unnamed when the work goes on "after the last slice to the review of the whole change". The new passage of step 9.4 says "Before the next slice is dispatched, edit the plan" and does not mention the last slice. The two do not contradict each other. The passage is accepted word for word, so it stands.

## Parts and their checks:

- WAY-136, the sentence's new exception (a test that fails because the slice did what its *Goal* asks is no failing check, and the orchestrator edits the plan before the next slice): unchecked.
- WAY-229, the new sentence (such a test gets no retry): unchecked.
- No invariant was taken away, and no test carries a line `decision:` for either decision.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, "0 errors", before and after the commit.
- `python -B gate/run_tests.py elements/common` - exit 0, 329 tests, 354 s, on the committed tree.
- The dash command of `guidelines/prose.md` on the return step's diff: no added line holds a dash.
- Not run: the whole gate.

## Own-work check

- Requirement most likely unmet: each part of each binding sentence the change writes is held by a check or named as unchecked (WAY-419).
- Check: `git grep -nE '(decision|invariant):.*WAY-(136|229)\b'` and a search of both identifiers in the invariants, part map, glossary and environment facts.
- Result: no match in either (exit 1), so both decisions are unchecked whole, which their *Verification* now says.

## Walk

the-way has no walk, and the return step alters no script that reads records.

## Reaches beyond the dispatch

- `task-cycle/skill/correction.md`, a passage on a correction for unread material: compared with row 3. It does not conflict with it.

## Working copies

`.runs/author/` of the worktree held the output of the test run; the directory is removed.

## Other places that state what changed

Searched over tracked files (`.the-way` and `docs/` left out): "gap of the plan", "carry the gap", "the gap", "completed reading", "dispatching a fix", "did what its". Nothing states the old rule; nothing changed besides the two *Verification* fields.

**Unread material:** none

**Searches not found or unclear:** none
