# Handoff: the review of the whole change

You review a change you did not make, in a task cycle of the-way. The person who requested this cycle has delegated intermediate choices to the orchestrator; no answer you get is that person's approval.

- Worktree: `the task's worktree` (branch `task/plan-fact-correction`). Work from its root. It is the-way itself.
- Method of your stage: `task-cycle/review/SKILL.md`. Read it whole; read a file it names only when the step or variant comes. This is the review of the whole change.
- Range to review: `a9321276..af1664d3`.
- Frozen task, read whole: `.runs/task-cycles/plan-fact-correction/task.md` (approved 2027-01-01). No spec, no plan: one author made the change.
- The author's report: `.runs/task-cycles/plan-fact-correction/reports/author-report.md`.
- You select your own foundation and guidelines by the parts of the change.
- Answers at the start: no trust boundary is touched; no operation that cannot be undone.
- The task pins the wording of the paragraph and says who accepted which words; judge the change against the task and the repository.
- Do not run the product's full gate: CI runs it on the request.

## Report

Write your report to `.runs/task-cycles/plan-fact-correction/reports/review-whole-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it). The file `cycle.md` and the other files of the cycle's record directory (other agents' handoffs, reports and findings) are not yours to read unless this handoff names them.

Your directory for working copies: `.runs/review-whole/`.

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
