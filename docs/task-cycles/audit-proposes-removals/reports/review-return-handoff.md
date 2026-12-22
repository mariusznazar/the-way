# Handoff - review of the return step

The person who requested this cycle has delegated intermediate choices to the orchestrator; never label an answer as that person's approval.

- Worktree: `the task's worktree`, branch `task/audit-proposes-removals`. Work from its root. You make no change to the branch.
- Method: `task-cycle/review/SKILL.md` of the worktree (`review-change`). Read it whole.
- Stage: the review of the return step. You made none of the change.
- Range: `cdb2053b..b45ad53f`, one commit.
- Author's report: `.runs/task-cycles/audit-proposes-removals/reports/author-return-report.md`.
- Frozen task: `.runs/task-cycles/audit-proposes-removals/task.md`; read what bears on the entries the step writes or corrects.
- Foundation to read: WAY-120 whole (the entry the step corrects), WAY-435 and WAY-436; `guidelines/prose.md` whole.
- Your directory for working copies: `.runs/review-return/`.
- Report: `.runs/task-cycles/audit-proposes-removals/reports/review-return-report.md`. That report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. `cycle.md` and the other files of the record directory are not yours to read.
- Do not run the product's full gate.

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
