# Handoff: the fix of a review's findings

- Worktree: `the task's worktree`, branch `task/audit-followup-fixes`
- Method: `task-cycle/change/SKILL.md`; your variant is "the fix of a review's findings".
- Findings file: `reports/review-whole-findings.md` (under
  `.runs/task-cycles/audit-followup-fixes/`). The probe of finding 1:
  `.runs/task-cycles/audit-followup-fixes/reports/review-whole-probe.md`.
- The fix's range runs from the reviewed head `82df83c27084efae4cd3408a7394dcf5781b8c7e`. Commit, do
  not push, do not run the whole gate.
- Report file: `.runs/task-cycles/audit-followup-fixes/reports/author-fix-report.md`.
- Finding 1 and the task: item 2 gives the command as text. The orchestrator's choice: you may change
  that text to fix the finding, as long as what item 2 says the command does and its acceptance
  criterion (214 lines on the two named counts) stay true. State in the report each line of the
  command that differs from the task's.
- What bound your first run binds this one: a trial of `audit_count.py` goes with `--locations` on a
  copy whose `audit_results` is under `.runs/author/`; the saved counts are read only; the main
  checkout is not touched; check that 5 GB of memory is free before a heavy test run.
