# Correction 1: the human's remarks on the request

- **Status:** done
- **Commit:** `73241729` (on `1cfc317f`)

## The remark, and how

> Fix or let through, 1 (on the closed-request return the document's `Status:` lags behind the line and the row until a refiner's turn) — fix in this request. A cycle started in that interval runs on the old description, and the repair is the same order of writes this change already gives the new route (document status first, then the line, then the row), so in `project-level/lead/skill/task_return.md` the leading agent sets the document's `Status:` to `refining` in the same move. A separate task would cost a whole cycle for one sentence.

Made in `project-level/lead/skill/task_return.md`: the move now runs in the order document `Status:` to `refining`, the task's line, the removal of the cycle's trace, the plan's row with its change-log line, with one sentence of the reason (no cycle starts on the old description before a refiner takes it up). The four steps of the trace removal are unchanged.

Choice: the two writes stand before the removal of the trace, not between the removal and the row. Rejected: removal first — an interrupted move would leave, for that stretch, no trace and a ready document, the state the remark is about. The row stays last, and after the removal, as WAY-269 gives. Cost if wrong: two clauses to move.

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| project-level/lead/skill/task_return.md | 6 | 5 |

## Checks (on `73241729`)

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors"
- `python -B gate/run_tests.py project-level` — exit 0, 302 tests
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests
- `elements/common`, `task-cycle`, `gate` and the whole gate: not run; the correction changes one instruction text in `project-level/`.

No command ran longer than 15 minutes.

## Own-work check

Requirement most likely unmet: a second place still says the document or the line moves in another order on this return. Check: the search below; none does.

## Return step of the correction

- Foundation compared with the files: WAY-269 (it has the trace removed and then the row moved, which the new order keeps; it says nothing of the `Status:` or the line), WAY-425 (another route, unchanged), WAY-153, WAY-124, and WAY-154 (the orchestrator writes the header line `Status:`, not the body, which alone is the refiner's); the part map's project-level entry. No mismatch.
- Decisions, invariants, environment facts, glossary terms, part map, projected entries, rows of *Settlements to record*: none written or changed by this correction.
- Choice binding after the merge: the order of writes on this return — an instruction for how an agent works, held by one skill file, so it stands there with its reason and gets no entry (WAY-293).

## Other places that state what changed

Searched, over `git ls-files` without `docs/` and without the decision log and tests: `returns to refinement` / `refining`, `task_return`, `closed request` / `closed draft request`, `human closed`, `blocked request`; and `WAY-269` over `foundations`, `project-level`, `task-cycle`. Read and left, still true: `lead/skill/SKILL.md` (points to `task_return.md`), `task/skill/draft.md` (the status returns to `refining`, without naming who writes it), `task_line.md` "Back to refinement", `plan/template.md`, `task-cycle/skill/reserved_return.md`. No other place gives the order of writes of this return.

## Defects left uncorrected

none

## Reach beyond the dispatch

none

## Working copies

none

## Unread material

none

## Searches not found or unclear

none
