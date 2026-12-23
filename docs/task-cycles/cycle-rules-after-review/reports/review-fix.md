PASS 4d3b1c69186b35b8c12b8e375a73700fba2fc4c0

# Review of the fix

Range e964a999480b738caf9dd2e5be443209fa683626..4d3b1c69186b35b8c12b8e375a73700fba2fc4c0, one commit, four files.

## Findings of the findings file

- **Important 1, contradictions between sources kept from the human: fixed.** *Searched* now holds only where the refiner looked (`project-level/lead/conversation_template.md:130-131`), so the ban on showing it covers what WAY-155 hides and nothing more. A contradiction that bears on a question stands in *Human question* with both passages (`conversation_template.md:132-134`, `project-level/task/skill/orchestrated_mode.md:23-26`), which the round package shows in full. Any other contradiction stands in *Sources checked*, which carries no ban. The critic still verifies the contradictions in both places (`project-level/lead/skill/SKILL.md:174-176`), as WAY-155 and row 8 of the task ask.
- **Minor 1, "the same rule": fixed.** `project-level/lead/skill/SKILL.md:159-160` now names the rule: a required-behavior answer the refiner closed is a sourced document quotation, never code or inference.
- **Minor 2, the sentence on the-way in the plan skill: fixed.** It stands at the end of the item in `task-cycle/plan/SKILL.md`; the other words of the item are unchanged.

The author contests no finding.

## New findings in the fix

- Critical: none
- Important: none
- Minor: none

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0 |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn, 6 info, exit 0 |
| `python -B -m pytest -q -p no:cacheprovider product-guidelines project-level` | exit 0 |
| `git diff --check e964a999 HEAD` | exit 0 |
| Added lines with an em or en dash | none |
| Search of `project-level` and `elements` for "Searched", "Sources checked" and "contradiction between" | no place left that puts a contradiction into *Searched* or hides one from the human |
| The fix diff read against WAY-155 and *To do* 3 of the task | they agree; the fix changes no foundation entry |

Not run: the gate, as the handoff sets. No check ran longer than 15 minutes.

## Reach beyond the dispatch

none

## Working copies

none made

## Unread material

none

## Searches not found or unclear

none
