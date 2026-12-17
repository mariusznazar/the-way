# Handoff: review of the fix of the Minor findings

- Delegation: the person who requested this cycle has delegated intermediate choices to the orchestrator.
- Worktree: the task's worktree (work from its root).
- Stage and method: `task-cycle/review/SKILL.md` with `task-cycle/review/fix.md`, for the review of a fix.
- Range: base 8315a4a55373e61d8cb6b0ef8a77e67227bc1392, head 8c797a677faeca41bfd3c7082ce7361358a62192.
- Findings the fix answers: `reports/minor-findings.md`, that is `.runs/task-cycles/return-accepted-task-to-refinement/reports/minor-findings.md`. The fix report: `.runs/task-cycles/return-accepted-task-to-refinement/reports/fix-report.md`.
- Boundary: read-only review of this range. Do not push, do not run the whole gate.
- Frozen task, foundation and guidelines: your selection of the review of the whole change.
- Your directory for working copies: `.runs/review-whole/`.
- Report path: `.runs/task-cycles/return-accepted-task-to-refinement/reports/review-fix-report.md`. This report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.

## Working copies

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
populated, and the dependencies those checks need installed as the product's own rules give,
before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
itself under its session's directory is moved into the agent's directory and the original removed,
except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
says, to the place the product's foundation settles for screenshots, and into the agent's directory
only where no such place is settled. The files that a product's own tools and tests make by
themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
`git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
command of a probe that shows a finding among them, and states in
the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
all the same and names in the report the remainder, with its full path and the reason it stayed. It
removes a copy, as any directory, by its path written out in full in the command, never through a
shell variable: an empty variable turns the removal on the directory the shell stands in.
