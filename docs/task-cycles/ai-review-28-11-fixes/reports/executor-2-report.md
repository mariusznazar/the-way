# Executor report — slice 2 (the four passages for the skill files)

**Status:** done
**Commit:** f2aa9461 on branch `task/ai-review-28-11-fixes` (base 0bc5863f), author as the repository's configured identity
**Check result:** all four Checks passed; no check failed or was left unrun

## Files changed

| File | Added | Removed |
|---|---|---|
| `task-cycle/change/SKILL.md` | 5 | 0 |
| `task-cycle/plan/SKILL.md` | 2 | 1 |
| `task-cycle/review/SKILL.md` | 3 | 0 |
| `process-audit/SKILL.md` | 1 | 1 |

Total: 4 files, 11 insertions, 2 deletions. The frontmatter (`name:`, `description:`) of the four files is untouched, so no entry point and no generator was run.

## Placement of each passage

1. `task-cycle/change/SKILL.md`: the passage of To do 1 is the continuation of the bullet ending "…holds nothing of it." (the bullet at about line 79), wrapped with the bullet's two-space indent. Nothing else in that bullet or file changed.
2. `task-cycle/plan/SKILL.md`: the passage of To do 1, second bullet, sits between "…(WAY-160)." and "A slice that writes an invariant whose *Method* reads `test`…" in the *Checks* bullet (about line 183). Its sentence is followed by a space and the existing sentence, which the text otherwise keeps.
3. `task-cycle/review/SKILL.md`: the passage of To do 3 is a new line directly after "(WAY-364)." (line 160), before the blank line at 161. It ends "…no later review can see that part broken (WAY-419)." The form follows the other grading rules, which end with "(WAY-xxx)." after the sentence.
4. `process-audit/SKILL.md`: the passage of To do 7 is inserted right after "…gives it (WAY-113)." in the paragraph "Take the matters one at a time…" (step 3, line 169), before "The recommendation rests on…", which continues unchanged.

## Choices made

- **Blockquote marker dropped (item 7).** The task document prints the To do 7 passage as a Markdown blockquote (`> When every matter…`). The `>` is the quoting of the task document, not part of the text, so it is not written into `process-audit/SKILL.md`. The words are verbatim. Rejected: keeping the `>`, which would put a stray quote mark into a skill's prose. Cost if wrong: low; a one-character change if the orchestrator wants it kept.
- **Identifier form (review passage).** The handoff's wording "followed by the identifier… in parentheses" was taken as "(WAY-419)." after the sentence's full stop, matching the form "(WAY-364)." of the sentences above it. Rejected: "broken. (WAY-419)." Cost if wrong: cosmetic.
- **Line wrapping.** The inserted sentences are wrapped to the file's line width with the bullet's indent; wrapping does not change the text. The searches allow any whitespace between words, so the wrap does not affect the Checks.

## Checks run (each from the worktree root, `the worktree's root`)

1. `rg -U 'After\s+you\s+write…run\s+the\s+foundation\s+check' $(git ls-files task-cycle/change/SKILL.md)` — match found, exit 0.
2. `rg -U 'A\s+slice\s+that\s+writes\s+or\s+changes\s+a\s+test\s+carrying\s+a\s+line\s+\Wdecision:\W,…names\s+the\s+foundation\s+check' $(git ls-files task-cycle/plan/SKILL.md)` — match found, exit 0.
3. `rg -U 'A\s+finding\s+that\s+a\s+change\s+leaves\s+a\s+part\s+of\s+a\s+binding\s+sentence…examples' $(git ls-files task-cycle/review/SKILL.md)` — match found, exit 0.
4. `rg -U 'send\s+them\s+all\s+to\s+one\s+fresh\s+critic\s+in\s+the\s+background' $(git ls-files process-audit/SKILL.md)` — match found, exit 0.
5. `git diff --stat 0bc5863f -- task-cycle process-audit` — exit 0; names exactly the four files (above).
6. `python -B gate/run_tests.py product-guidelines` — exit 0, "Ran 14 tests … OK". No test failed, so no test was measured on the base.
7. `python -B elements/common/foundation_check.py` — exit 0, "0 errors".

The full gate was not run (the handoff forbids it). No review was run (the boundary is the slice's return).

## Failing tests on the slice's base

None. No test failed after the change, so none needed a measure on base `0bc5863f`.

## Working copies

None made. The two check logs written into `.runs/` for the two runs were removed. The worktree status is clean after the commit.

## Unread material

- `.runs/task-cycles/ai-review-28-11-fixes/task.md` — not opened, as the handoff forbids; the passages the handoff copies were used as the text.
- `elements/common/critique/SKILL.md` — named in the slice's *Read*; not read whole. It bears on the To do 7 passage only through the word "critic" and "critique", whose meaning the passage uses as given.
- `elements/decisions/template.md:270-295`, `foundations/decisions.md` entries WAY-12, WAY-321, WAY-136, WAY-263, WAY-364 and WAY-120 — named in the slice's *Read*; not read. The handoff copies their passages and the slice's text does not depend on them beyond the copied passages.
- WAY-419 — only located by a heading search (`foundations/decisions.md:7944`); its text was not read whole. The orchestrator's assignment of WAY-419 to row 2 was used as given.
- `task-cycle/change/slice.md` — read whole.
- The four target files — read whole before editing.

## Searches not found or unclear

- None not found. The one unclear point is the blockquote in the To do 7 passage (see Choices).

## Own-work check

- Requirement most likely not met: the passages must sit "as the end of that bullet" (change), "right before" the plan's sentence, "right after" the review's paragraph line, and "right after" the process-audit sentence, with no other text in the four files changed.
- Check: `git diff 0bc5863f -- task-cycle process-audit` (above) shows exactly 11 additions and 2 deletions; the two deletions are the existing lines that the insertions split (plan's line 183, audit's line 169), with their text kept in full after the insertion point. Read against the diff, nothing else changed.
- Result: passed; the four searches and the diff stat agree.
