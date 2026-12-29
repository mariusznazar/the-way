# Handoff - the return step

- Worktree (work from its root): `the task's worktree`, branch `task/full-run-in-ci`, head `14f71f9a`, task base `9614d4fd`.
- Your stage: the return step. Method: `task-cycle/skill/return_step.md`, and `task-cycle/change/SKILL.md`; it writes as `task-cycle/skill/foundation_step.md` writes.
- Frozen task: `.runs/task-cycles/full-run-in-ci/task.md`.
- Keep it short: the task is small and the human asked for a light cycle. Reuse the searches of your two earlier reports and search only for what they did not cover. Commit only where something no longer matches.
- Tests: no full run; only what a change of yours touches.
- Directory for working copies: `.runs/author/` (remove it before you return).
- Report: `.runs/task-cycles/full-run-in-ci/reports/author-return-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
