# Handoff — the review of the whole change (task cycle `ai-review-01-12-fixes`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You made none of this change. Return your questions to the orchestrator; do not ask a human, change no tracked file, do not push and do not open a request. Nothing you receive is that person's approval.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/ai-review-01-12-fixes`. This is the-way itself: the pinned the-way is the worktree's own files. The session's working directory is another checkout of the same repository; read and write nothing there.
- Stage: your method is `task-cycle/review/SKILL.md` of the worktree; this is the review of the whole change. Where it names a skill or a file, read it under the worktree; you have no skill tool.
- Range to review: base `45802dc2`, head `6ccbb12e` (three commits). The change was made by one author without a plan, so there are no slices and no slice reviews.

## Task and reports

- Frozen task, read whole: `.runs/task-cycles/ai-review-01-12-fixes/task.md` (copy taken 2026-12-03, `Status: ready for cycle`, independent task). The line numbers it gives are approximate and were read on the base commit.
- No spec and no plan were written.
- The author's report: `.runs/task-cycles/ai-review-01-12-fixes/reports/author-report.md`.

## Answers of the start of the cycle

- Trust boundary: no. The change touches none of the files the part map names as a trust boundary.
- Irreversible operation: no.
- Open design choice: none judged at the start.
- No check was failing before the change. The final gate of this cycle is the CI run on the request, not a run of yours.

## What you read

You select your own foundation and guidelines, as your method gives. Write the index of your selection into your directory for working copies.

## Working copies

Your directory for working copies is `.runs/review-whole/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/ai-review-01-12-fixes/` — other agents' handoffs, reports and findings — are not yours to read, save the files this handoff names (`task.md`, `reports/author-report.md` and this handoff).

## Report

Write your full report, as your method gives it, to `.runs/task-cycles/ai-review-01-12-fixes/reports/review-whole-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your report's first line, a one-line check result naming what failed or did not run, and the report's path.
