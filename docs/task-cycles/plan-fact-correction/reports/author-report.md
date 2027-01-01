# Author report: plan-fact-correction

**Status:** done

## Files changed and commits

- `task-cycle/skill/planning.md`: +8, -0. One new paragraph in section "A slice's handoff", placed after the paragraph that starts "The handoff of a slice lists no failing test" and before the paragraph that starts "A report of a slice's executor". Wording is the accepted text of item 1 of *To do*, word for word, broken into lines like the neighbouring text. Both added words "and its *Goal*" and the last sentence are in it.
- Commit `af1664d3` (branch `task/plan-fact-correction`): "Correct the facts of a slice's section in the plan before its handoff". Author email is the private address the repo's account uses.

No foundation entry was written: the task's only *Settlements to record* row goes to `task-cycle/skill/planning.md`, and the task changes no decision.

## Checks run

- Wording check, command: `rg -U -c 'Where\s+an\s+answer,\s+a\s+message\s+or\s+a\s+merge\s+changes\s+a\s+fact\s+that\s+the\s+section\s+of\s+a\s+slice\s+not\s+yet\s+made\s+states,\s+such\s+as\s+a\s+number,\s+a\s+name\s+or\s+a\s+command,\s+correct\s+that\s+section\s+in\s+`plan\.md`,\s+its\s+heading\s+and\s+its\s+\*Goal\*\s+included,\s+before\s+you\s+build\s+the\s+slice.s\s+handoff,\s+and\s+record\s+the\s+change\s+in\s+\*Events\*\.\s+Do\s+not\s+hand\s+over\s+the\s+old\s+words\s+with\s+a\s+note\s+that\s+something\s+else\s+holds\.\s+Correct\s+facts\s+only,\s+never\s+what\s+the\s+slice\s+makes\.\s+Ranges\s+of\s+lines\s+are\s+the\s+exception:\s+give\s+the\s+current\s+ones\s+beside\s+the\s+copied\s+section,\s+as\s+above\.\s+The\s+slice.s\s+agent\s+does\s+not\s+open\s+the\s+plan,\s+and\s+two\s+accounts\s+of\s+one\s+fact\s+in\s+its\s+handoff\s+leave\s+it\s+to\s+guess\s+which\s+holds\.' task-cycle/skill/planning.md`. Result: count 1, exit 0.
- Dash check, command: `git diff --no-color -U0 $(git merge-base HEAD origin/HEAD) | grep -E '^\+\+\+ |^\+.*(—|–)'`, with `origin/HEAD` resolving to `a9321276`. Result: exit 0, but the only line printed is the file header `+++ b/task-cycle/skill/planning.md`, which the pattern's first alternative matches. No added line holds a dash, so the exit code 0 does not mean a dash was found.
- Search of Python files for the paragraph's heading words, command: `rg -l -g '*.py' 'planning\.md|A slice.s handoff' .`. Result: no match, exit 1. No test file reads `planning.md`, so no focused test applies.
- Not run: the invariant check `tracked-file-private-paths` (`task-cycle/private_paths_check.py`). Its text is read, and the added text holds no absolute path or note link by reading, but the script was not run.
- Not run: the full gate (`gate/run_tests.py` without a directory), as the handoff forbids it. No foundation check: no decision sentence or test line changed.
- No invariant test was written or changed, so no before/after run is due.

## Own-work check

- Requirement: the paragraph lands in `planning.md` word for word, and no other place in the slice handoff rules contradicts it.
- Check: the wording grep above, and a search of `task-cycle/skill/SKILL.md:237`, `task-cycle/change/slice.md` and `task-cycle/plan/SKILL.md:292`, and the decision WAY-148 passage, for text the new rule could contradict.
- Showed: the wording matches. The existing "copy a section ... word for word, never restated in other words" rule stays true, since the new rule only says to correct the section in the plan first. No contradiction found.

## Reaches beyond the dispatch

- Read whole, as the handoff names: `task-cycle/change/SKILL.md`, the frozen task, `task-cycle/skill/foundation_step.md`, `guidelines/prose.md`, `task-cycle/skill/planning.md`.
- Read in part, as named: decisions WAY-148, WAY-136, WAY-420, WAY-437 and WAY-401 (the passages from their headings on), invariant `tracked-file-private-paths`, and the `task-cycle` part in `foundations/part_map.md` (lines 106-118, from a search, not read whole).
- Reach beyond the dispatch: the personal rule file `the author's personal rule file on git`, read because a pre-commit hook asked for it. My first commit attempt was blocked by that hook; I read the file and retried the same commit with no change.

## Working copies

None made. No worktree, clone or prepared input was created, so none needs removal.

## Other places that state what changed

- Searched: `copy a section`, `section of the plan`, `Ranges of lines`, `words with a note`, `not yet made` over all tracked files (excluding `.the-way`).
- Found and not changed (they state the copied-section rule, which still holds):
  - `task-cycle/skill/SKILL.md:237` (copy a section word for word),
  - `task-cycle/change/slice.md:8` and `:12`,
  - `task-cycle/review/SKILL.md:41`,
  - `task-cycle/plan/SKILL.md:292`,
  - `foundations/decisions.md` WAY-148, WAY-429 (decision text, not altered by this task).
- The change adds a rule; it alters no count, name, list or path, so no other place needed changing.

## Defects left uncorrected

none

## Unread material

- `foundations/part_map.md` part `task-cycle`: read in part (lines 106-118 only, found by search). Nothing in it bears on the change.
- The decision passages: read from their headings to the lines shown by the reads. Not read to the next heading for WAY-420 and WAY-401 beyond the lines shown; nothing in them bears on a paragraph of planning.md.

## Searches not found or unclear

- The word *Events* in the paragraph: the cycle record's *Events* is used in `task-cycle/skill/SKILL.md`, but `task-cycle/plan/SKILL.md` does not define an *Events* section of `plan.md`. I did not find where plan.md's *Events* is defined. The paragraph names it as the place for the change record.

## Concern about the accepted wording (reported, not changed)

- Prose rule "One thought in a sentence" (`guidelines/prose.md`): the first sentence packs several actions (correct, heading and Goal included, before building the handoff, record in Events). The accepted text is kept as the handoff asks.
