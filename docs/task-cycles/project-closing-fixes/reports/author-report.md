# Author report - project-closing-fixes

## Status

done

## Commits and files

- `29ed24f5` Tie a cleaned cycle record to its plan task and extend the closing of a project

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 26 | 13 |
| `project-level/lead/skill/closure.md` | 61 | 23 |
| `project-level/plan_state.py` | 169 | 64 |
| `project-level/test_plan_state.py` | 183 | 20 |
| `project-level/test_plan_state_invariant.py` | 16 | 4 |
| `task-cycle/record_template.md` | 3 | 2 |
| `task-cycle/skill/SKILL.md` | 4 | 4 |

`plan_state.py` is 811 lines, under the 1200 of WAY-385, and no function is near 110, so nothing was moved.

## Foundation entries

### WAY-153 - row 1

- EN: a record that gives no absolute source path, for a task whose plan links no frozen copy, is tied to the task by the plan's file name and the task's name, and where more than one record of a snapshot matches, or the plan cannot be established, the task stays unchecked there and the reader says why.
- PL: zapis bez ścieżki bezwzględnej źródła, gdy plan nie wskazuje zamrożonej kopii zadania, skrypt wiąże z zadaniem po nazwie pliku planu i nazwie zadania, a gdy w jednym commicie pasuje więcej niż jeden zapis albo planu nie da się ustalić, zostawia tam zadanie niepotwierdzone i mówi dlaczego.
- The two sentences stand in a paragraph of their own, since the first paragraph already holds three. *Rationale* and *Rejected* extended (the two ways not chosen under question 1). *Verification* rewritten in the form of the template.

### WAY-308 - the cycle's

- EN: the reader of a plan's state no longer needs the absolute source path of a cleaned record; its remaining weak point is that two projects of one product with the same plan file name and task name are not told apart.
- PL: skrypt stanu planu nie potrzebuje już ścieżki bezwzględnej ze źródła oczyszczonego zapisu; zostaje słaba strona: nie odróżni dwóch projektów jednego produktu z tą samą nazwą pliku planu i zadania.
- *Rationale* as item 5 of the task orders; binding sentences unchanged. *Verification* only takes the new lead sentence ("No invariant and no test checks any part of this decision"), as the task's *Context* asks.

Rows 2-5 are written in `project-level/lead/skill/closure.md`; no entry. The invariant `project-plan-state-evidence` keeps its sentence; its tests changed.

## Checks

| Command | Result |
|---|---|
| `python -B -m unittest discover -s project-level -p "test_plan_state*.py"`, new tests on the old code | failed: 21 failures of 84 (exit code hidden by a pipe) |
| the same after the code | OK, 84 |
| `python -B gate/run_tests.py project-level` | OK, 340 tests |
| `python -B gate/run_tests.py elements/common` | OK, 329 tests (before two hyphens in `decisions.md`; the foundation check ran after them) |
| `python -B gate/run_tests.py task-cycle` | OK, 649 tests, 2 skipped (before a rewrap of `closure.md`) |
| `python -B gate/run_tests.py agent-instructions` | first run exit 1 (formatter layout); after `ruff format`, exit 0 on the committed tree |
| `python -B gate/run_tests.py product-guidelines`, `... instruction-files` | exit 0, exit 0 |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `ruff check --ignore-noqa project-level` (pinned ruff) | All checks passed |
| `python -B task-cycle/private_paths_check.py project-level` | 0 listed |

No command ran longer than 15 minutes. The whole gate was not run.

Invariant tests seen failing once:

- `test_two_records_of_one_snapshot_remain_unchecked`: failed on the old code (in the run of 21 failures), passes now.
- `test_cleaned_record_with_an_untold_plan_remains_unchecked`: the old code passed it, so `plan_file` was broken for a moment to return `plan.md`; `python -B -m unittest project-level/test_plan_state_invariant.py -k untold` gave FAILED (1), and OK after the restore.

Changed existing tests, cause in the requirement (the task's *Context* names them):

- `test_source_without_a_leading_absolute_path_is_unchecked` is now `..._is_tied_by_plan_and_task_names` (item 1).
- `test_cleaned_copy_of_an_unfinished_plan_item_is_unchecked_until_the_copy_is_linked` is replaced by `test_cleaned_copy_is_tied_to_the_plan_task_by_names` (item 1).
- `test_unanchored_same_basename_provenance_remains_unchecked` (invariant) is replaced by the two invariant tests above: its case is now confirmed by names, the accepted weak point.

## Measurement of the acceptance criteria

Copies of the three plans and definitions; in them only the `Status:` line of plan 2 (`handed over 2026-11-25`) and the fingerprint of project 4 (plan and approval record) changed. A fresh clone of loop2; nothing written to GitHub.

| Plan | Tasks `done` | Confirmed, old code | Confirmed, new code |
|---|---|---|---|
| project 2 | 25 | 0 | 25 |
| project 3 | 3 | 0 | 3 |
| project 4 | 5 | 0 | 5 |

- No confirmed task carries a `conflict` or `unchecked` line.
- Every confirmation was checked against its record and pull request: `reports/author-confirmations.txt`, one line each with the record path, the two relation lines and the merged pull request of the branch `task/<task>` that holds the record commits. All 33 agree. A script gathered the lines and I read them; I did not open each pull request page.
- `samouczek`: project 2 is confirmed from #196 and project 4's row from #223, different commits, no conflict.
- Commands: `reports/author-measure.sh`, `reports/author-check-confirmations.py`.

Seen beside the criteria: rows of the copies that are not `done` now get proposals: project 3 `spotkanie-rzemieslnika` (#231), project 4 `edycja-reguly` (#221), `samouczek` (#223) and `wiedza` (#226), each to `done`. All four pull requests are merged.

## Own-work check

Requirement most likely to be missed: item 3 for a plan that links a frozen copy (the other plan's record must say nothing, where the content comparison would call it a conflict). Check: `test_linked_copy_passes_over_the_record_of_another_plan`; it failed on the old code (exit 1 of the reader) and passes now.

The closing steps of `closure.md` (items 6-9) are instructions to an agent and have no test. I checked one claim of item 8 on a copy of a definition: a `###` section before `## Approval record` gives only the changed fingerprint and an informational `listed: h` line, a `##` heading is a finding.

## The walk

the-way has no walk. The script reads records; its run on the real records of loop2 is the measurement above.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| A record whose `Task relation:` is no `plan item` form is not tied by names; it stays unchecked, as with an absolute source | "the copy decides" for every other form, `independent` included | a record mislabelled by its cycle stays unchecked |
| For another plan's record, a relation of any form that names no plan lets the copy decide, `independent` included (the words of item 3) | requiring `plan item` there too | none for this task: either way it is no trace of it |
| The `plan item: <plan> — <task>` form is read with an absolute source too | reading it only for cleaned records | a record that names another plan in this form while its copy names this one is now a conflict |
| A plan is "named" only by a value ending `.md`; a description is no plan | comparing any text | a plan file without that suffix stays unchecked |
| Record names a description, copy names this plan: conflict, as with a linked copy (WAY-308) | unchecked | one more question to the human |
| Another plan's record is passed over also where the linked copy equals that record's copy (the words of item 3) | keeping a conflict there | a plan row linking another plan's copy reads as "completion cannot be established", not as a conflict |
| Two records in one snapshot are unchecked for every kind of source (item 4) | only for cleaned records | none found |
| The frozen task written from the repository root resolves against the record's own directory | resolving against the root of the cycle directory | a record kept in a subfolder of its cycle directory would not find it |
| The question of the closing stands in section 6 with the preview, and the whole is shown again with the answer | a new step before the preview | one more turn, which the preview needs anyway |
| `closure.md`, *What the closing leaves as it is*, now says the definition of the closed project | leaving "the definition", which item 8 would contradict for the next project's | none |

## Other places that state what changed

Searched with `rg -U` over the files git lists: `anchor`, `cannot anchor`, `loss above`, `until the plan row`, `frozen copy`, `not delivered`, `four nested`, `closing item`, `changes nothing of the definition`, `never changes the definition`, `Task source`, `Task relation`.

Changed: `task-cycle/skill/SKILL.md` ("The record before it is committed"), `task-cycle/record_template.md` (`Task source:`), WAY-308 *Rationale*, `closure.md` (intro, sections 5 and 8). Read and left, still true: `project-level/plan/template.md` (`Document` column; the closing item), `project-level/lead/skill/SKILL.md`, `foundations/part_map.md` (the surface `project-plan-state-command`), WAY-412 and WAY-413. No code taken over.

## Reach beyond the dispatch

- `elements/decisions/template.md` and `elements/decisions/skill/SKILL.md`: the entries.
- `foundations/decisions.md`, WAY-365, WAY-385 (and WAY-426 printed with them): the rule of size.
- `task-cycle/skill/SKILL.md` lines 835-895, `project-level/plan/template.md` lines 205-240, `project-level/readiness_check.py`: the texts to change and item 8.
- `agent-instructions/test_linter_invariant.py`: where the pinned ruff lies.

## Working copies

`.runs/author/` held the clone of loop2, the copies of the plans, definitions and task notes, a survey of record forms and edit scripts. Removed. The confirmations and the two measuring scripts are kept in `reports/`; the copies of the author's notes are not.

## Unread material

`foundations/part_map.md`: the parts `project-level`, `task-cycle` and `decisions` and the surface entry read; the rest not.

## Searches not found or unclear

none
