# Author report - the fix of the review's findings

## Status

done

## Commit and files

Commit `4d3b1c69` "Fix the findings of the review of the whole change", on top of the reviewed head `e964a999`. Not pushed.

| File | Added | Removed |
|---|---|---|
| project-level/lead/conversation_template.md | 3 | 3 |
| project-level/lead/skill/SKILL.md | 7 | 6 |
| project-level/task/skill/orchestrated_mode.md | 3 | 2 |
| task-cycle/plan/SKILL.md | 6 | 6 |

## Findings

**Important 1 - contradictions between sources kept from the human.** Fixed.

- The field *Searched* now holds only where the refiner looked, so the ban on showing it covers nothing else (`conversation_template.md`).
- A contradiction that bears on a question stands in its *Human question* with both passages (`conversation_template.md`, `orchestrated_mode.md`). Any other contradiction stands in the turn's *Sources checked* line.
- The critic reads *Searched* and verifies the contradictions recorded in the question or in *Sources checked* (`lead/skill/SKILL.md`, step 3.4).
- Check: a search for `Searched` over the repository (without `.runs/`) shows no passage left that puts a contradiction into the field.
- WAY-155 is unchanged: it hides only where the refiner looked.

**Minor 1 - "the same rule".** Fixed. The sentence in step 3.2 of `lead/skill/SKILL.md` now names the rule: a required-behavior answer the refiner closed is a sourced document quotation, never code or inference. Check: a search for "same rule" finds no other use in the changed files.

**Minor 2 - the sentence on the-way in the plan skill.** Fixed. It now stands at the end of the item in `task-cycle/plan/SKILL.md`, so "the leaving slice" follows the rule it belongs to.

## Checks

| Command | Exit |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 |
| `python -B instruction-files/check_instructions.py` | 0 (0 error, 0 warn, 6 info), also after the last amend |
| `python -B -m pytest -q -p no:cacheprovider instruction-files agent-instructions/test_skill_entry_points.py` | 0 (134 passed, 5 skipped) |
| dash search on the diff of added lines | no hit |

Not run: the gate, as the handoff sets. No test was written: the change is prose.

The commit was amended once, only to break one long line in `lead/skill/SKILL.md`.

## Other places that state what changed

Searched for `Searched`, "contradiction between" and "same rule" over the repository without `.runs/`. The places that state the changed rule are the four passages changed above. No repeated code was taken over.

## Walk

The fix of a review's findings does not repeat the walk.

## Defects left uncorrected

none

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| A contradiction that bears on a question goes into *Human question*; the rest into *Sources checked* | a new field *Contradictions* without the ban | one field to add |

## Reach beyond the dispatch

none

## Working copies

none made

## Unread material

- `project-level/lead/skill/SKILL.md`, `conversation_template.md` and `orchestrated_mode.md`: read whole during the change; before this fix I re-read only the passages I changed and their surroundings.
- `task-cycle/plan/SKILL.md`, `fix.md`, the findings file and the handoff: read whole. The frozen task was not re-read; I had read it whole during the change.

## Searches not found or unclear

none
