PASS ea37213a3fd01d3b51ecb787b13bd7f10bdfbc07

Review of the return step, range `7379dc44..ea37213a` (one commit, `foundations/decisions.md` 4 added / 3 removed).

## Findings

- **Critical:** none
- **Important:** none
- **Minor:** none

## What was judged

- The commit changes only the opening sentence of *Verification* in WAY-136 and in WAY-229. No binding sentence, no example of a pair, no *Rationale* and no *Rejected* changes in the range.
- The new statement "No invariant and no test checks any part of this decision" is true of both. No line `decision:` or `invariant:` names WAY-136 or WAY-229, and neither identifier stands in the invariants, the part map, the glossary, the environment facts, `elements/` or `gate/`. In code, only the docstring of `task-cycle/slice_size.py` names WAY-136, and a docstring is no test line.
- The form agrees with "Verification" of `elements/decisions/template.md`: one statement for the whole decision, no list of parts, then the pair. Both pairs stay, as the template requires where neither a test nor an invariant holds the decision.
- WAY-419: the parts that the change writes in the two decisions (the exception in WAY-136, the last sentence of its paragraph in WAY-229) are now named as unchecked. The base and the foundation step held them by the pairs, which remain, so no part lost its check.
- Settlements: row 1 stands in WAY-136, row 2 in WAY-229 and row 3 in `task-cycle/skill/SKILL.md`, "The end of a code review", each in the words the task gives. The pairs of both decisions carry the four points that *To do* asks of *Verification*. No row is missed.
- `guidelines/prose.md`: the altered sentences keep its rules; no added line holds an em dash or an en dash.
- No invariant test changes, no reserved choice, no trust boundary, no operation that cannot be undone, no screenshot file.
- The own-work check of the author names the requirement where this step is weakest (WAY-419), and its search would show a line that contradicts the statement. No walk is due (WAY-437), and no script that reads records changes.

## Declined to judge

- Step 9.4 says "Before the next slice is dispatched, edit the plan" and does not name the case after the last slice, which *Verification* of WAY-136 names. The step's text is outside this range, and the task gives both wordings; they do not contradict each other. Out of scope.

## Checks

- `git rev-parse HEAD` - `ea37213a3fd01d3b51ecb787b13bd7f10bdfbc07`, the head given.
- `python -B elements/common/foundation_check.py` - exit 0, "0 errors".
- `git grep -nE '(decision|invariant):.*WAY-(136|229)\b'` - no match. Positive control: the search for lines `decision:` with any number finds 285.
- `git grep -nE 'WAY-(136|229)([^0-9]|$)' -- foundations ':!foundations/decisions.md' elements gate` - exit 1, no match.
- `git diff --check 7379dc44..ea37213a` - exit 0.
- Search of the range's added lines for an em dash or an en dash - no match.
- Not run: `python -B gate/run_tests.py elements/common`, which the author reports as exit 0 (329 tests, 354 s). I take that as the author's claim. The range changes two sentences of *Verification*, which the check of the foundation above reads.
- No check ran longer than 15 minutes, and none was stopped.

## Reaches beyond the dispatch

- `task-cycle/skill/SKILL.md`, `task-cycle/skill/planning.md`, `task-cycle/change/slice.md`, `task-cycle/plan/SKILL.md`: their diff from `bc3ad67e` to the head, and in the first the passage of "Start and record" on unread material - to compare the settlements and the two decisions with the text they describe.

## Working copies

None made. `.runs/review-return/` was not created.

**Unread material:** none

**Searches not found or unclear:** none
