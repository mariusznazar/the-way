# Handoff: planner

Method: `task-cycle/plan/SKILL.md` in the worktree — read it whole.
Stage: plan the change into slices; write `plan.md` and the size report `plan-size.md` in `.runs/task-cycles/audit-drop-two-measures/`; no code, no slice is made.
Your directory for working copies: `.runs/planner/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/planner-report.md`

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`).

Worktree: the worktree (branch task/audit-drop-two-measures, base d4770acb). Work from its root. The session's own directory is another checkout: never write there.

Do not read `cycle.md` or other files of the cycle's record directory that this handoff does not name. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file at the report path.

## Working copies (copied from task-cycle/skill/SKILL.md)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.

## Answers of the two questions at start

- Trust boundary: yes — process-audit/audit_count.py, record_items.py, record_reading.py (also problem_register.py, audit_shared.py) read cycle records from git history; the change edits them and adds reading of handoff files from that history. Mark the Risk of each slice that touches them. task-cycle/gate_times.py is a boundary too; only its opening description changes.
- Irreversible operation: no.

No spec: the task leaves no open design choice. The move of no pin: the-way has none.

## Sources

- Frozen task, read whole: `.runs/task-cycles/audit-drop-two-measures/task.md`.
- Reconciliation of the task with foundations after #182-#185 (the task quotes 6f52d5af): the quoted decisions and the invariant still match. #183 gives the form of *Verification* of a changed decision (WAY-419). #185 adds WAY-437 (a change of a script that reads cycle records is run on a real record; report it) and unrelated text to `task-cycle/review/SKILL.md` and `task-cycle/skill/correction.md`. Step 10 of `task-cycle/skill/SKILL.md` ("so that the audit tells this cycle from one whose measuring script failed") holds the same statement the task lists for `record_template.md`: it is a place of the same change.
- Other deployments of the-way run in parallel and may merge first; the orchestrator merges foundations at the end. Keep changes to shared files narrow.
- The acceptance criteria ask the author to compare once, on real records of the-way and loop2, the shares before and after, writing nothing into the directory of audit results, and report the result. Put that run in the *Goal* and *Checks* of the slice that can do it.

## Foundation and guidelines

Decision index of the selection (part process-audit and the decisions named): `.runs/task-cycles/audit-drop-two-measures/decision_index.md`. Read whole from `foundations/decisions.md`: WAY-337, WAY-339, WAY-350, WAY-404, WAY-405, WAY-416, WAY-417, WAY-421, WAY-419, WAY-437; also WAY-344 and WAY-05 where your slices touch them. Invariants in `foundations/invariants.md`: audit-series-script-paths, audit-count-refuses-record-links. Part map: the entries process-audit and task-cycle in `foundations/part_map.md`.
Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md`, `guidelines/coding-shared-module.md`, `guidelines/testing.md`, `guidelines/prose.md`.
