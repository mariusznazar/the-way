# Handoff: the fix of the review's findings

You are resumed for the fix. Your variant under task-cycle/change/SKILL.md is "the fix of a review's
findings". Read the method and change/fix.md as they stood at the base, under
in the checkout at the base: task-cycle/change/.

- Findings file: reports/review-whole-findings.md, at reports/review-whole-findings.md . It holds
  Minor findings alone. Keep each fix as small as the finding asks.
- The fix's range runs from the reviewed head 78ffe05ad1725d9d5cea67332ec8b78bcc4e400f. Commit the fix.
- What your earlier handoff gave still holds: the worktree, the limit on tests (only tests that concern
  the change, at least 5 GB of memory free, never the whole gate), the working copies rule with
  directory .runs/author/, English commit messages, files added by path.
- Write your report to reports/author-fix-report.md . It is the input of the cycle's scripts, so
  write it as a file. Return your status, the commit, a one-line check result and the report's path.
