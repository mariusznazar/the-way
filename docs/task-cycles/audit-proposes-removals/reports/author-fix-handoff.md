# Handoff - the fix of a review's findings

Variant of `task-cycle/change/SKILL.md`: "the fix of a review's findings".

- Findings file: `reports/review-whole-findings.md` of the record directory. Fix both findings in it.
- The fix's range runs from 826cf35a, the reviewed head.
- Worktree, delegation and working copies: as your first handoff gives; the directory is again `.runs/author/`.
- Report: `.runs/task-cycles/audit-proposes-removals/reports/author-fix-report.md`. That file is the input of the cycle's scripts.
- Do not run the product's full gate. Run the checks the fix affects.
