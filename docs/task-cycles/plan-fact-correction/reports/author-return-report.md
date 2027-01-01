# Return step report: plan-fact-correction

**Status:** done

**Commits:** none. Nothing in the change no longer matched, so the return step made no commit. The head stays `af1664d3`, and `git status --short` shows a clean tree (command `git status --short`, exit 0).

## Settlements

- The task's only row of *Settlements to record* went to `task-cycle/skill/planning.md`, as the author's commit `af1664d3` holds it. No foundation entry is written for it: the row's column names a skill file, not an element.
- The task changes no decision, so no decision, invariant, glossary term, part-map entry or environment fact is written or changed.
- Projected entries: none carried by the task.

## Findings taken over

none. The review of the whole change passed with no finding within the task, and the handoff hands over none.

## Parts and their checks

none. The change writes and alters no binding sentence of a decision and takes away no invariant.

## Other places that state what changed

- Searched (command `git ls-files -z -- ':!.the-way' | xargs -0 rg -n -U 'hand\s+over\s+the\s+old|old\s+words|two\s+accounts|never\s+what\s+the\s+slice|stale\s+sentence|correct\s+that\s+section|its\s+heading\s+and\s+its'`, exit 0): the distinctive words of the new rule appear only in `task-cycle/skill/planning.md` itself. The other hits (`foundations/decisions.md:3233`, `task-cycle/skill/request_template.md:572`, `task-cycle/test_request_check.py:154`) use the same words in unrelated senses and state nothing about the rule.
- Earlier search from the author step (copied-section phrasing: `copy a section`, `section of the plan`, `Ranges of lines`, `words with a note`, `not yet made`): the places that state the copied-section rule are `task-cycle/skill/SKILL.md:237`, `task-cycle/change/slice.md:8` and `:12`, `task-cycle/review/SKILL.md:41`, `task-cycle/plan/SKILL.md:292`, and decision WAY-148. None contradicts the new paragraph, since it adds a correction to the plan before the copy and does not change the copy rule. None changed.

## Own-work check

- Requirement: the accepted paragraph stands in `planning.md` word for word, and the return step leaves no entry or place stale.
- Check: the wording check from the author step (rerun at the report repair; command and exit code in the author report, exit 0, count 1); the search above (exit 0); `git status --short` (exit 0, clean).
- Showed: the wording matches, no other place states the rule, and nothing is left uncommitted.

## Unread material

- `task-cycle/skill/return_step.md` and `task-cycle/skill/foundation_step.md`: read whole.
- The foundation entries the return step's method names (the task's *Decisions in play*: WAY-148, WAY-136, WAY-420, WAY-401): read in the author step, in part. The return step found nothing in them that the change alters, so it read no more of them.
- `foundations/part_map.md` part `task-cycle`: read in part in the author step (lines 106-118). Its file list already covers `task-cycle/**`, so the change alters no part-map entry.

## Searches not found or unclear

none

## Working copies

None made. `.runs/author/` holds nothing.
