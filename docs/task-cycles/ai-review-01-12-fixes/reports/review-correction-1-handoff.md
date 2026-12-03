# Handoff — the review of correction 1 (task cycle `ai-review-01-12-fixes`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You made none of this change. Return your questions to the orchestrator; change no tracked file, do not push and do not edit the request. Nothing you receive is that person's approval.

## Worktree and stage

- Worktree: `the worktree's root`, branch `task/ai-review-01-12-fixes`.
- Stage: your method is `task-cycle/review/SKILL.md` of the worktree; this is the review of a later change to the open request, a correction for the human's remarks. Read the file the method names for such a review.
- Range to review: `bdef356f..50d3c4bd` (one commit). `bdef356f` has the tree of the head your earlier reviews passed (`8d733437`). Nothing was merged from the target branch.
- The remarks the correction was given, in the place of a findings file: `.runs/task-cycles/ai-review-01-12-fixes/reports/correction-1-remarks.md`. They bind. They name findings by their number in the request's description: the findings outside the task's scope 1 to 5 are the five lines of "Declined to judge" of `reports/review-whole-report.md`, in their order, and Minor finding 1 is N1 of `reports/review-whole-fix-report.md`.
- The report of the correction: `.runs/task-cycles/ai-review-01-12-fixes/reports/correction-1-report.md`.
- Frozen task: `.runs/task-cycles/ai-review-01-12-fixes/task.md`.

## Answers of the start of the cycle

- Trust boundary: no. Irreversible operation: no. No check was failing before the change. The final gate of this correction is the CI run on the request.

## What you read

- Decisions, each whole, from `foundations/decisions.md` on the head: WAY-406, WAY-420, WAY-407, WAY-408, WAY-161, WAY-162, WAY-289, WAY-287, WAY-263, WAY-419, WAY-135, WAY-136, WAY-229, WAY-260, WAY-294, WAY-11, WAY-25, WAY-33.
- Part map `foundations/part_map.md`: the entries of `task-cycle` and `decisions`. Glossary `foundations/glossary.md`: `binding sentence`, `slice`, `foundation step`, `return step`, `files test`. Invariants `foundations/invariants.md`: `outbound-link-reach`, `tracked-file-private-paths`, `test-method-citation`, `own-foundation-check-report`, `return-step-record`, `skill-rule-source`.
- Guidelines, each whole: `guidelines/coding.md` and `guidelines/testing.md`.

## Working copies

Your directory for working copies stays `.runs/review-whole/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/ai-review-01-12-fixes/` are not yours to read, save the files this handoff names, your own handoffs and your own reports.

## Report

Write your full report to `.runs/task-cycles/ai-review-01-12-fixes/reports/review-correction-1-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your report's first line, a one-line check result naming what failed or did not run, and the report's path.
