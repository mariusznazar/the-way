# Handoff - fix of the review's findings

- Worktree (work from its root): `the task's worktree`, branch `task/full-run-in-ci`, reviewed head `b04e0087`.
- Method: `task-cycle/change/SKILL.md`, variant "the fix of a review's findings".
- Findings: `reports/fix-1-findings.md` (in `.runs/task-cycles/full-run-in-ci/`).
- On finding 1: the task gives these two sentences word for word; the orchestrator decides that the smallest change of wording the finding proposes is made all the same ("that CI run" and "Then"), with the meaning unchanged. Carry it into the expected texts of the tests and into `installation/README.md` if it repeats the words.
- Tests: no full run. Run `installation` and the foundation check, in the background; other directories only where your change touches what they read.
- Directory for working copies: `.runs/author/` (remove it before you return).
- Report: `.runs/task-cycles/full-run-in-ci/reports/author-fix-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
