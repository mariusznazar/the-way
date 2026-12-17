# Author report: return-accepted-task-to-refinement

- **Status:** done
- **Commits:** `9cb6310d` (the change), `8315a4a5` (wording of WAY-153's new sentence, rewrap of its *Rejected*)

## Files changed (against base cfe0e8e6, added / removed)

| File | + | - |
|---|---|---|
| foundations/decisions.md | 53 | 8 |
| foundations/part_map.md | 2 | 1 |
| project-level/lead/skill/SKILL.md | 17 | 0 |
| project-level/lead/skill/task_return.md | 3 | 1 |
| project-level/plan/template.md | 22 | 2 |
| project-level/task/skill/draft.md | 2 | 1 |
| project-level/task_line.md | 14 | 3 |

## Foundation entries

### WAY-425 (new, section "Project plan") — `row 1`, `the cycle's` (for the added pair of examples)

- English: An accepted `ready for cycle` task of a project plan whose document stands on a changed source returns to `to refine` before its cycle starts, on the human's word, given at the change or beforehand with a condition; an orchestrator that sees the change itself asks, with the evidence.
- Polish: Przyjęte zadanie planu ze stanem `ready for cycle`, którego dokument stoi na zmienionym źródle, wraca do `to refine` przed startem cyklu na słowo człowieka, dane przy zmianie albo z góry z warunkiem; orkiestrator projektu, który sam widzi zmianę, pyta z dowodem.

Added pair, word for word:

> - complies: task 4 reads ready for cycle, the human says that it returns once task 8 is merged,
>   and after that merge the project orchestrator moves its row to `to refine` with no further
>   question; an orchestrator that sees a merge change what a passage of a ready document stands on
>   asks the human, naming the change and the passage, and leaves the row until the word;
> - violates: the project orchestrator moves a ready row back on its own once it has shown that the
>   source changed; it asks the human to close a request that does not exist before it moves the
>   row; it moves back by this way a task whose cycle has started.

*Rejected* holds the one way row 1's source keeps (the orchestrator returning the task on its own), with its cost.

### WAY-153 (sentence added) — `row 2`, `the cycle's` (for the extended pair of examples)

- English: The plan-state reader reads no task document's `Status:`; the project orchestrator reads it for each `ready for cycle` row when it reconciles and shows the human a document that is not ready.
- Polish: Skrypt stanów planu nie czyta `Status:` dokumentów zadań; orkiestrator projektu czyta go przy uzgadnianiu stanu dla każdego wiersza `ready for cycle` i pokazuje człowiekowi dokument, który nie jest gotowy.

Added parts of the pair, word for word (the lead-in also now names "the `Status:` of task documents"):

> complies: [...] it finds a row reading `ready for cycle` whose task document reads `refining`, shows the human both and does not treat the task as ready;
> violates: the plan-state reader reads the `Status:` lines of task documents; the project orchestrator treats a `ready for cycle` row as ready without reading its document's `Status:`; [...]

*Rationale* gained one sentence; *Rejected* gained the way row 2's source keeps (the script reading `Status:`), with its cost.

Both rows: the search of the foundation found neither already stated.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors" (after the edit, after commit 1, after commit 2)
- `python -B gate/run_tests.py project-level` — exit 0, 302 tests (on commit 1)
- `python -B gate/run_tests.py elements/common` — exit 0, 317 tests (on commit 1)
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests (on commit 1)
- `python -B gate/run_tests.py task-cycle` — exit 0, 642 tests, 2 skipped (on commit 1)
- `python -B gate/run_tests.py gate` — exit 0, 37 tests (on commit 1)
- `python -B gate/run_tests.py elements/common` — exit 0, 317 tests (on commit 2, `8315a4a5`)
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests (on commit 2, `8315a4a5`). `project-level`, `task-cycle` and `gate` were not rerun on commit 2, which changes only `foundations/decisions.md`.
- Probe: the three new change-log item forms match `plan_check.DATED_ITEM` and none matches `plan_check.SIDE_BY_SIDE` — exit 0.
- Whole gate: not run (handoff). No test written: the change is instruction text and foundation entries, and alters no code.

No command ran longer than 15 minutes (the five test directories together took about 7.5 minutes).

## Own-work check

Requirement most likely unmet: item 5, the task's line returns for every task, one outside a plan included — a sentence in `task_line.md` alone would never be read by `refine-task`, which opens that file only to make or ready a line. Check: searched `project-level` for what sends a refiner to the file on a return. Nothing did before this change (`read_sources.md` sends it there only where no line exists), so `draft.md`, which `refine-task`'s SKILL.md has it follow, now points to "Back to refinement".

## Walk through the running product

None: the change alters no behaviour a user sees in a running product (no screen, API answer, command output or shown data); it alters instruction texts and the foundation.

## Choices (way rejected, cost if wrong)

1. Forms of the plan's change-log items: the recording item `return on condition: task <n> once <condition> — "<words>"`, the closing one `return on condition of <date>: ...`. Rejected: a closing item with its own second keyword (two searches instead of one). Cost if wrong: two words for one task on one date cannot be told apart by date and number.
2. A condition met when the row does not read `ready for cycle`, or the cycle has started: no move, the human is told, and a closing item `task <n> not moved — <why>` is written. The task does not say this. Rejected: leaving the item open (it would be found at every reconciliation for good). Cost if wrong: a word given for a row still in refinement lapses, and the human gives it again.
3. "The cycle has started" includes a row for which the reader proposes `in cycle`. Rejected: going by the row's state alone, which can be stale. Cost if wrong: small.
4. Closed-request return (WAY-269) of a plan task: `task_return.md` now has the orchestrator return the line before it moves the row, since `task_line.md` gives plan tasks' lines to the orchestrator and no other write of his covered that route. The document's `Status:` is still changed by the refiner later, so for a while the line reads "in refinement" beside a document reading `ready for cycle`, under a row `to refine`. Rejected: leaving `task_return.md` alone (nobody would move that line). Cost if wrong: one sentence to remove or move.
5. `draft.md` points to the new section (see own-work check). Rejected: the rule in `task_line.md` alone.
6. The new decision relates only as `derives from WAY-124`. Rejected: also WAY-269 or WAY-153, which it neither serves nor narrows.
7. Pairs of examples added to both entries, which marks them `the cycle's`. Rejected: WAY-425 with *Verification* `none`, which gives a reviewer nothing to compare with. Cost if wrong: the human reads two pairs at the merge.

## Questions for the orchestrator

None.

## Reach beyond the dispatch

No guideline file. Read for consistency or as the element skill required: `elements/decisions/skill/` (`SKILL.md`, `read.md`, `decide_entry.md`), `elements/decisions/template.md` and `examples.md` with WAY-03, `elements/common/way_of_working.md` and `rules.md`, `project-level/backlog_place.md` (passage), `project-level/lead/conversation_template.md` (passages), `lead/skill/route_changes.md`, `lead/skill/definition_change.md` (part), `task/skill/orchestrated_mode.md` (part), `task/skill/SKILL.md` (part), `project-level/plan_check.py` (the change-log parts, to confirm the new items pass), `gate/` and `agent-instructions/README.md` (how to run tests), the docstring of `task-cycle/remarks_check.py` (the form of this report).

## Working copies

`.runs/author/` held two edit scripts, the probe and the test logs; removed whole.

## Other places that state what changed

Searched, over `git ls-files` without `docs/`: `goes back to`, `back to to refine`, `returns to refinement`, `ready for cycle`, `to refine`, `supported transition`, `more transition`, `moved to ready`, `task's line`, `task_line`, `task_return`, `WAY-269`, `WAY-153`, `reopen` near a task document.

- Changed: `project-level/plan/template.md` (the sentence under the states table; "Change log"); `foundations/part_map.md`, part project-level (what it answers for on a task's line now includes the return); `project-level/task_line.md` (opening paragraph and its list of matters the rules settle); `project-level/lead/skill/task_return.md`.
- Read and left, still true: WAY-269 (its return after a closed request is unchanged); WAY-154 (its list of the orchestrator's writes does not exclude the new ones); WAY-107 (its list of matters taken from the task place's rules is open); `lead/skill/SKILL.md` "One more transition is supported" (the new bullet follows it as "Another return"); `lead/conversation_template.md`; `backlog_place.md`; `task/skill/orchestrated_mode.md`; `project-level/plan_state.py` (unchanged by the task's decision).

## Unread material

none

## Searches not found or unclear

none
