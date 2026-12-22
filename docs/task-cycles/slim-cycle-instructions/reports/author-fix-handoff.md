# Handoff — the fix of the review's findings

The person who requested this cycle has delegated intermediate choices to the orchestrator. Your
report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write
it at the report path below.

- **Worktree:** `the task's worktree`, branch
  `task/slim-cycle-instructions`, reviewed head `1c8a770d`. The fix's range starts there.
- **Method:** `task-cycle/change/SKILL.md`, variant "the fix of a review's findings".
- **Findings:** `reports/review-whole-findings.md` in
  `.runs/task-cycles/slim-cycle-instructions/`: one Important finding, which blocks, and one Minor
  finding within the task. Fix both. The reviewer's probe stands beside it,
  `reports/review-whole-probe.py`.
- **Report path:** `.runs/task-cycles/slim-cycle-instructions/reports/author-fix-report.md`, with
  **Defects left uncorrected**, **Unread material**, **Searches not found or unclear**, the line on
  your working copies and each check with its command and exit code.
- **Working copies:** `.runs/author/`, under the rule of your first handoff.
- Run the focused tests of what you touch and `python -B elements/common/foundation_check.py`, never
  the product's whole gate. Commit by path; do not push.
