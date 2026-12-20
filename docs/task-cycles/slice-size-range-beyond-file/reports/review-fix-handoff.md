# Handoff — review of the fix

Same reviewer, method `task-cycle/review/SKILL.md`. Range of the fix: `6aae64d2..7bc3a59d` in the task's worktree.
Findings the fix answers: `reports/whole-review-findings.md` (your own: I1, M1, M2). Fix report: `reports/author-fix-report.md`.
Gap carried from the fix report: its author did not read `task-cycle/change/fix.md` (the file of the fix variant); judge whether the fix meets what that file requires of a fix, reading it yourself.
Check I1 with the gate's formatter test and Ruff as before. Write the report to `reports/review-fix-report.md`, first line `PASS <sha>` or `FAIL <sha>`, with **Unread material** and **Searches not found or unclear**, and `Contradiction: yes|no` per blocking finding. Working copies only in `.runs/review-fix/`, removed before you return.
