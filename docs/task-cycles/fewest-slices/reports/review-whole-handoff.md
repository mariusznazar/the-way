# Handoff — the review of the whole change

The user delegated intermediate choices to the orchestrator. You made none of this change.

- Worktree: the task's worktree, the repository's root (branch task/fewest-slices). Start every command from its root.
- Method: `task-cycle/review/SKILL.md`, read whole. This is the review of the whole change of a one-author change.
- Range to review: ccb57793d32db7f505843ea9d707b1420f4a6d3c..6e7e165a
- Frozen task, read whole: `.runs/task-cycles/fewest-slices/task.md`. No spec, no plan.
- The author's report: `.runs/task-cycles/fewest-slices/reports/author-report.md`
- Answers of step 4: trust boundary: no. Irreversible operation: no.
- Foundation and guidelines: you select them yourself by the parts of the change.
- The author read the Rationale and Rejected of WAY-05, WAY-229 and WAY-365 only in part.
- Checks: only focused ones, never the whole gate (CI on the request is the gate). Test directories run
  with `python -B gate/run_tests.py --jobs 2 <directory>` (one directory per call), in the background
  where long; run them in pairs side by side if you run several. Keep the review light.
- `cycle.md` and the other files of `.runs/task-cycles/fewest-slices/` are not yours to read, apart
  from those named here.
- Directory for working copies: `.runs/review-whole/`.
- Report path: `.runs/task-cycles/fewest-slices/reports/review-whole-report.md`. That file is the input
  of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. Your answer is
  only: status (the report's first line), a one-line check result, the report's path.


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
