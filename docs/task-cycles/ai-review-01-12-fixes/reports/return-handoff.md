# Handoff — the return step (task cycle `ai-review-01-12-fixes`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. Return your questions to the orchestrator; do not ask a human, do not push, do not open a request and do not start the next stage. Nothing you receive is that person's approval.

## Worktree and stage

- Worktree: `the worktree's root`, branch `task/ai-review-01-12-fixes`, head `8d733437` (your change and its fix, both reviewed). Task base `45802dc2`.
- Stage: the return step of the cycle, which is none of the variants of the table of `task-cycle/change/SKILL.md`. Read `task-cycle/skill/return_step.md` and `task-cycle/skill/foundation_step.md` of the worktree, each whole, since the return step writes as the foundation step writes; your method otherwise stays `task-cycle/change/SKILL.md`.

## Task

- Frozen task: `.runs/task-cycles/ai-review-01-12-fixes/task.md`. No spec and no plan.
- Entries your change writes or changes: WAY-406 and WAY-420. Entries the task names under *Decisions in play*: WAY-406, WAY-407, WAY-136, WAY-148.

## Working copies

Your directory for working copies stays `.runs/author/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

## Record directory

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/ai-review-01-12-fixes/` are not yours to read, save the files this handoff names (`task.md`, your own handoffs and your own reports).

## Report

Write your full report of the return step, as your method gives it, to `.runs/task-cycles/ai-review-01-12-fixes/reports/return-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits (or none), a one-line check result naming what failed or did not run, and the report's path.
