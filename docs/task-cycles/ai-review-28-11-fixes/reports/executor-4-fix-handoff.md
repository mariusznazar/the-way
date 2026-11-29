# Handoff — the fix of the findings of the review of slice 4 (resumed executor of slice 4)

You made slice 4 (commit `f87397d4`, base `8173cdea`). The review of it ended `FAIL` with one blocking
finding. Fix it, as the variant "the fix of a review's findings" of `task-cycle/change/SKILL.md` gives (read
that variant's file `task-cycle/change/fix.md` when its step comes).

- Worktree: `the worktree's root`, branch `task/ai-review-28-11-fixes`; the
  fix's range starts at `f87397d4`.
- Findings file (the reviewer's words): `.runs/task-cycles/ai-review-28-11-fixes/reports/review-4-findings.md`.
  It is the one blocking finding, with the reviewer's fix proposal and its mark `Contradiction: yes`.
  Fix that finding only; the reviewer's Minor findings are not yours to fix in this round. Where you hold the
  finding wrong, answer it with evidence in your report instead.
- The change is in `foundations/decisions.md`, WAY-404's *Verification* clause, which the finding names. It is
  a decision of the foundation: change only that clause, in the form the finding proposes, keep every binding
  sentence as it stands, and run `python -B elements/common/foundation_check.py` (exit 0 required) and the
  tests of slice 4's file `python -B -m unittest discover -s process-audit -p "test_record_items.py"`. The
  other checks of the slice are not rerun unless your change touches what they check.
- Your directory for working copies: `.runs/executor-4-fix/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/executor-4-fix-report.md`, in the form of the first (checks
  with command and exit code, **Unread material**, **Searches not found or unclear**, own-work check, working
  copies). Commit by path and return.
