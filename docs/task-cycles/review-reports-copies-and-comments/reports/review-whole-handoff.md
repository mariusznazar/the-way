# Handoff — review of the whole change

**Delegation.** The person who requested this task cycle has delegated intermediate choices to the orchestrator. Return your questions to the orchestrator; never label an answer as the user's approval.

**Worktree.** `the task's worktree`, branch `task/review-reports-copies-and-comments`. Work from this root. The product is the-way itself.

**Stage and method.** The review of the whole change, by `task-cycle/review/SKILL.md` of the worktree, read whole; then `task-cycle/review/whole_change.md` as the skill gives. You did not make the change. You review; you do not edit the code.

**Range.** Base `f9f03314` to head `0fb25a46` (commits `e793c8ff`, `8af1fa28`, `d9e7c521`, `0fb25a46`). One author, no plan, no slices: the review of the whole change is the one review of the change.

**Task.** Frozen: `.runs/task-cycles/review-reports-copies-and-comments/task.md`; read it whole. Check every item (1-6), both rows of *Settlements to record*, and the answers of *Questions to settle*.

**The author's report:** `.runs/task-cycles/review-reports-copies-and-comments/reports/author-report.md` (and its probe `reports/author-probe.py`).

**Answers at start.** Trust boundary: yes — the part map names `task-cycle/gate_times.py`, `task-cycle/markdown_cell.py`, `task-cycle/cycle_stages.py`, `project-level/plan_state.py`, `process-audit/audit_count.py` and others the change touches; check crafted input at that boundary, the text a script prints from input it does not control among it. Irreversible operation: no. No pin was moved. No check fails on the base.

**Selection.** You select your own foundation and guidelines by the parts the change touches, as the method gives. Decisions the task names: WAY-363, WAY-161, WAY-168, WAY-420, WAY-424.

**Working copies.** Your directory is `.runs/review-whole/`. Make a working copy (a worktree of a commit, a script) only there, never in the system's temporary directory or the main checkout; remove it before you return with `git worktree remove --force` and `git worktree prune`, by its full path, and state in the report where each copy stood and that it was removed.

**Do not read** `cycle.md` or other files of the cycle's record directory beside this handoff, `task.md` and the author's report. Do not run the product's full gate.

**Report.** Write to `.runs/task-cycles/review-whole-handoff.md`'s sibling: `.runs/task-cycles/review-reports-copies-and-comments/reports/review-whole-report.md`; its first line is `PASS <sha>` or `FAIL <sha>`. It is the input of the cycle's scripts (`task-cycle/remarks_check.py`), so write it as a file. Include **Unread material** and **Searches not found or unclear** as the method gives. Return the first line, the report path, and a one-line check result.
