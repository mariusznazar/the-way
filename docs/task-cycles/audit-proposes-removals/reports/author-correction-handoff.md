# Handoff - a correction for the human's remarks

Variant of `task-cycle/change/SKILL.md`: "a correction for the human's remarks".

- Remarks: `reports/correction-1-remarks.md` of the record directory, the file as given. They bind. It is in Polish.
- What to correct: the part under "Do poprawki w tym pull requeście", item 2 of the request (the finding M3 of `reports/review-whole-report.md`). Items 1 and 3 are let through with no task, and items 4-14 are accepted.
- The remarks accept a departure from the wording of point 8 of *To do* in the frozen task.
- Correct every place that states the old limit, WAY-436 with its rationale and pair among them, as far as they state it.
- Head: 0759e017. The range of the correction runs from it.
- Worktree, delegation, frozen task and working copies: as your first handoff gives; the directory is again `.runs/author/`.
- Report: `.runs/task-cycles/audit-proposes-removals/reports/author-correction-report.md`. That file is the input of the cycle's scripts.
- Do not run the product's full gate. Run the checks the correction affects. Take the return step's comparison for what the correction touches.
