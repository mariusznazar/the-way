# Handoff — the fix of the findings of the review of the whole change

Delegation as in `reports/author-handoff.md`. Worktree: the task's worktree, branch task/slice-size-range-beyond-file, head `6aae64d2`.
Method: `task-cycle/change/SKILL.md`, variant "the fix of a review's findings". Read it whole.
Findings file (in the reviewer's words): `.runs/task-cycles/slice-size-range-beyond-file/reports/whole-review-findings.md`
— one blocking finding (I1) and two Minor findings within the task (M1, M2); fix all three.
Frozen task: `.runs/task-cycles/slice-size-range-beyond-file/task.md`. Files: only `task-cycle/slice_size.py` and `task-cycle/test_slice_size.py`.
Ruff exists: `the Ruff of the quality environment of the main checkout` (Ruff 0.17.1). Check your work with
`ruff format --check --diff --config ruff.toml task-cycle/slice_size.py task-cycle/test_slice_size.py`,
`ruff check --ignore-noqa --config ruff.toml --no-cache` on the same files, and
`python -B -m unittest agent-instructions/test_linter_invariant.py` and `python -B gate/run_tests.py task-cycle`; give each command and exit code.
Working copies: only in `.runs/author-fix/` of the worktree, removed by full path before you return. Commit by path, message in English.
Report to `.runs/task-cycles/slice-size-range-beyond-file/reports/author-fix-report.md` with **Unread material**, **Searches not found or unclear**, **Defects left uncorrected** and the own-work check.
