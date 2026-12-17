PASS 732417299fc34e0f4ae6fe09f5d25e55b139ca95

# Review of correction 1: return-accepted-task-to-refinement

- Range: `1cfc317f6a78af21bc31fc054750afc74a8a59b2..732417299fc34e0f4ae6fe09f5d25e55b139ca95`, one
  commit `73241729`; `git rev-parse HEAD` gives the head named in the handoff.
- Bounded by `reports/correction-1-remarks.md` (one remark).
- Counts: blocking 0; Minor 0; out of scope 0.

## The remark

- **Remark 1 — made.** The remark asks that on the return from a closed request the leading agent
  set the document's `Status:` to `refining` in the same move, in the order this change gives the
  new route (document, line, row), in `project-level/lead/skill/task_return.md`.
  `task_return.md:8-12` now reads: "Make the move in this order: the task document's `Status:` to
  `refining`; the task's line in the task place, as "Back to refinement" of
  `project-level/task_line.md` gives; the removal of the cycle's trace, as below; last the plan's
  row, with its change-log line. The document comes first so that no cycle starts on the old
  description before a refiner takes it up." Document first, line second, row last: the order the
  remark names. The removal of the trace stands between the line and the row; WAY-269 has the trace
  removed before the row moves, which this keeps, and the four steps of the removal are unchanged.

## Review of the correction's diff

- Against WAY-269: it says nothing of the document's `Status:` or of the line; the row still moves
  last, after the removal, with its change-log line naming the request (`task_return.md:8`). No
  departure.
- Against WAY-154: the orchestrator writes the document's header line `Status:`, not its body, as it
  already does at acceptance; no refiner's write is taken.
- Against the rest of the change: `task_line.md` "Back to refinement" (the orchestrator moves a plan
  task's line in the writes that return its row) and `draft.md` (the status returns to `refining`,
  without naming who writes it) stay true; `orchestrated_mode.md:78` lets a refiner keep `refining`.
  The gap that my earlier finding M2 named, a `to refine` row over a `ready for cycle` document, no
  longer arises on this route. An interrupted move now leaves a document reading `refining` under a
  row still `ready for cycle`, which the new check of step 1 of `lead/skill/SKILL.md` shows the
  human, or under a row `in cycle`, whose trace still stands; neither lets a cycle start on the old
  document.
- Other places: `git grep` for "refining" and "Status:" in `task-cycle/skill/reserved_return.md`,
  `task-cycle/skill/blocked_finding.md` and `project-level/lead/conversation_template.md` finds no
  statement of who writes the document's status on this return; the author's search agrees.
- No line of the diff runs past the width of the surrounding text.

## Declined to judge

none

## Checks run

- `git rev-parse HEAD` — `732417299fc34e0f4ae6fe09f5d25e55b139ca95`.
- `git diff 1cfc317f..73241729`, `git log --oneline 1cfc317f..73241729` — read whole.
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B instruction-files/check_instructions.py` — exit 0, "0 error, 0 warn, 5 info".
- `python -B gate/run_tests.py product-guidelines` — exit 0 (the test of pointers in the skills of
  project-level; the new text points to "Back to refinement" of `task_line.md`).
- Not rerun: `project-level` tests — the author ran them on `73241729` (exit 0, 302), and the change
  is one paragraph of an instruction text.
- `git status --short` after the runs — clean.

No check ran longer than 15 minutes.

## Reach beyond the dispatch

none

## Working copies

None made; `.runs/review-whole/` was
not created for this review.

## Unread material

none

## Searches not found or unclear

none
