# Return step report - project-closing-fixes

## Status

done

## Commit

`cd07558c` Take the return step of the project closing change, on top of `2d15b09c`. `foundations/decisions.md` +2 -2, `project-level/lead/skill/closure.md` +2 -2.

## Compared

| Compared | Result |
|---|---|
| WAY-153 | one sentence corrected, below |
| WAY-308 | matches the code; unchanged |
| WAY-411, WAY-412, WAY-413, WAY-414, WAY-415, WAY-118, WAY-142, WAY-147 | match `closure.md` and the code; unchanged |
| `project-plan-state-evidence`, `project-plan-state-subprocesses` | hold; unchanged |
| part map: `project-level`, `task-cycle`, `decisions`, `project-plan-state-command` | match: no new dependency, no changed argument, exit code or written file; unchanged |

## Settlements and where they went

- WAY-153 (row 1), second paragraph: "or the plan cannot be established" now reads "or the names of a record read this way do not establish the plan". The general words said that any record with an untold plan is left unchecked, while a record with a linked copy and a described `Task relation:` or `Project relation:` can still give a conflict, as the task keeps it (item 1, "as today", and WAY-308). Row 1 itself speaks of the cleaned record. The entry stays `row 1`.
  - EN: a record with no absolute source path, for a task whose plan links no frozen copy, is tied to the task by the plan's file name and the task's name; where more than one record of a snapshot matches, or the names of such a record do not establish the plan, the task stays unchecked there with the reason.
  - PL: zapis bez ścieżki bezwzględnej źródła, gdy plan nie wskazuje zamrożonej kopii, skrypt wiąże z zadaniem po nazwie pliku planu i nazwie zadania; gdy w jednym commicie pasuje więcej niż jeden zapis albo nazwy takiego zapisu nie ustalają planu, zostawia tam zadanie niepotwierdzone i mówi dlaczego.
- `project-level/lead/skill/closure.md` (rows 2 and 3): one reason added to each, taken from the ways not chosen of the task, since a rule that stands in a skill of the-way carries one sentence of its reason (WAY-293). Rows 4 and 5 already carried theirs.
- No environment fact, glossary term, invariant or new decision: the change rests on no source outside the product and uses no word in a new meaning.

## Choices that bind after the merge and got no entry

- A record of the same-named task of another plan is passed over (item 3 of the task). It binds, and WAY-153 would be its place, but the task's *Decisions in play* says WAY-153 changes by the sentence of row 1 and the rest stays. WAY-153 already limits a proposal to evidence tied to the plan's task, and `test_record_of_another_plan_is_no_trace_and_no_conflict` holds the behaviour.
- The other choices of the author's and the fix's reports are forms read by the code, held by tests, or instructions in `closure.md`.

## Parts and their checks

| Part | Held by |
|---|---|
| WAY-153: a record with no absolute source and no linked copy is tied by the two names | `test_cleaned_copy_is_tied_to_the_plan_task_by_names` |
| WAY-153: more than one record of a snapshot leaves the task unchecked there, with the reason | `test_two_records_in_one_snapshot_are_unchecked_and_one_in_another_still_confirms`; `project-plan-state-evidence` |
| WAY-153: names that do not establish the plan leave the task unchecked, with the reason | `test_relation_that_only_describes_the_plan_is_unchecked_not_a_conflict`; `project-plan-state-evidence` |
| WAY-153, first paragraph, not altered | as *Verification* gives: the four invariants; unchecked: applying proposals, resolving PR outcomes, checking the `Status:` of task documents |

WAY-308 has no altered binding sentence, and the change took no invariant away.

## Search

By the names the code adds (`of_another_plan`, `relation_names`, `names_problem`, `membership_problem`, `frozen_artifact`) and the words (`more than one record`, `delivered in part`, `success:`, `not delivered`, `same-named task`, `cannot be established`, `next project`, `closing item`, `unchecked until`), over the files git lists except the records of cycles. No other place states what the change altered. `project-level/lead/skill/SKILL.md` and `conversation_template.md` speak of a same-named task of another plan for conversations, not for cycle records.

## The Minor finding of the fix's review

Not fixed, as the handoff says; no entry states otherwise after the narrowed sentence.

## Checks

| Command | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 error, 0 warn |
| `python -B gate/run_tests.py agent-instructions`, `... product-guidelines` | exit 0, exit 0 |
| `python -B -m unittest project-level/test_plan_state.py -k describe -k two_records -k tied_to` | OK, 4 tests |

No code changed. The whole gate was not run.

## Working copies

`.runs/author/` held one edit script. Removed.

## Reach beyond the dispatch

`elements/decisions/template.md`, "Decision or invariant": the questions that place a choice.

## Unread material

none

## Searches not found or unclear

none
