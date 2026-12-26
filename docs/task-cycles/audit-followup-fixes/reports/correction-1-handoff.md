# Handoff: a correction for the human's remarks

- Worktree: `the task's worktree`, branch `task/audit-followup-fixes`,
  head `506f049f0e94474084dc516cc71a9ba2dff7584e`; the target branch has nothing new.
- Method: `task-cycle/change/SKILL.md`; your variant is "a correction for the human's remarks".
- Remarks, word for word: `reports/correction-1-remarks.md`, under
  `.runs/task-cycles/audit-followup-fixes/`. They bind. Their points 2 and 3 are let through; touch
  the two long sentences only where your change alters them anyway. Make no task.
- Commit, do not push, do not run the whole gate.
- Report file: `.runs/task-cycles/audit-followup-fixes/reports/author-correction-report.md`; it is
  the input of `task-cycle/remarks_check.py`, so write it as a file.
- What bound your first run binds this one: the saved counts are read only; prepared copies and
  every other working copy go under `.runs/author/`; a trial of `audit_count.py`, if any, goes with
  `--locations` on a copy whose `audit_results` is under `.runs/author/`; the main checkout is not
  touched; check that 5 GB of memory is free before a heavy test run.
