# Handoff — the review of the fix of your finding on correction 1 (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You made none of this change. Return your questions to the orchestrator; do not ask a human, change no tracked file, do not push and do not edit the request.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`.
- Stage: your method is `task-cycle/review/SKILL.md` of the worktree; this is the one review of the fix of the finding of your review of correction 1. You are that reviewer, resumed.
- Findings file the fix was given: `reports/review-correction-1-findings.md` of the record directory `.runs/task-cycles/long-check-alarm/`.
- Fix range: `f502cffcd0619c207629e92eec295a52e91b1f59..6defe3b736607fd6ac6a35f31a7ea7cd292a7047` (one commit).
- The report of the fix: `.runs/task-cycles/long-check-alarm/reports/review-correction-1-fix-report.md`.

## What you read

The findings file, the fix report, the remarks of correction 1 and your own reading of the foundation, as your method gives for the review of a fix.

## Working copies

Your directory for working copies is `.runs/review-correction-1/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

`cycle.md` and the other files of the cycle's record directory are not yours to read, save the files this handoff names (`task.md`, `reports/correction-1-remarks.md`, `reports/review-correction-1-findings.md`, `reports/review-correction-1-fix-report.md`, your own handoff and report, and this handoff).

## Report

Write your full report of this review, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/review-correction-1-fix-review-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your report's first line, a one-line check result naming what failed or did not run, and the report's path.
