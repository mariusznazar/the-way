# Return step: return-accepted-task-to-refinement

- **Status:** done
- **Commit:** `e39cb55d` (on `8c797a67`); `origin/foundations` held no commit the branch lacks when the step began.

## Record fields

- Foundation compared with code: WAY-425 and WAY-153 (written by the change); WAY-269, WAY-154, WAY-124, WAY-142, WAY-144, WAY-315, WAY-107, WAY-134 (named by the task); WAY-293 (found by the search); the part map's project-level entry. The entries match the texts. WAY-153's "reads no `Status:` line of a task document" was checked against `project-level/plan_state.py`, whose `Status:` reads are those of the plan and the definition. One mismatch, with WAY-293's second paragraph (a rule in one skill or template stands there with one sentence of its reason): two rules of the change had none. Corrected: `project-level/plan/template.md`, "Change log" (why the closing item is written where no move is made); `project-level/task_line.md`, "Back to refinement" (why the line returns).
- Decisions written or changed: WAY-425 and WAY-153 by the change; none in this step.
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: project-level (by the change); none in this step.
- Projected entries written whole or in part: none
- Rows of *Settlements to record* written: row 1 — WAY-425; row 2 — a sentence of WAY-153 (both by the change).
- Choices that bind after the merge: that a condition met on a row that can no longer move is closed with no move — an instruction for how an agent works, held by one template, so it stays in `project-level/plan/template.md` with its reason and gets no entry (WAY-293); that a plan task returning after a closed request has its line returned by the project orchestrator — held in `project-level/lead/skill/task_return.md`, which points to the section of `task_line.md` that now gives the reason; no entry.
- Pairs of examples: no test holds a part of WAY-425 or of the new sentence of WAY-153, so both pairs stay.

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| project-level/plan/template.md | 2 | 1 |
| project-level/task_line.md | 2 | 1 |

## Checks (on `e39cb55d`)

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors"
- `python -B gate/run_tests.py project-level` — exit 0, 302 tests
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests
- `python -B gate/run_tests.py elements/common` — exit 0, 317 tests
- `task-cycle`, `gate` and the whole gate: not run.

No command ran longer than 15 minutes.

## Own-work check

Requirement most likely unmet: the two added sentences could change a rule and not only give its reason. Check: read `git diff HEAD~1` scope (two files, one added sentence each); neither adds a duty or a case.

## Other places that state what changed

Searched over `git ls-files` without `docs/`: `return on condition`, `Back to refinement`, `changed source` and `source ... changed`. Every hit agrees with the entries; `task-cycle/skill/SKILL.md` step 1 (reconcile a source changed since acceptance) still holds, as the task's context gives. This step altered no count, name, list or path.

## Reach beyond the dispatch

`task-cycle/record_template.md`, section "Return step", for the fields above; WAY-293, to compare.

## Working copies

`.runs/author/` held an edit script and a test log; removed whole.

## Unread material

none

## Searches not found or unclear

none
