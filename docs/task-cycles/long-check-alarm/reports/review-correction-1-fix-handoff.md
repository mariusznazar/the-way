# Handoff — the fix of the finding of the review of correction 1 (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. Nothing you receive is that person's approval, save the remarks of correction 1, which bind. Return your questions to the orchestrator; do not ask a human, do not push and do not edit the request.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`.
- Stage: your method is `task-cycle/change/SKILL.md` of the worktree, variant "the fix of a review's findings". You are the author of the change, resumed; you keep your class.
- Findings file: `reports/review-correction-1-findings.md` of the record directory, that is `.runs/task-cycles/long-check-alarm/reports/review-correction-1-findings.md`. It holds one blocking finding, Important, with the reviewer's mark of a contradiction with the settlements. Fix it, and answer with evidence a finding you hold wrong.
- The fix's range runs from the reviewed head `f502cffcd0619c207629e92eec295a52e91b1f59`. This is the one fix the review gets; one review of it follows.

## What you read

- The findings file, and the remarks of correction 1, `.runs/task-cycles/long-check-alarm/reports/correction-1-remarks.md`.
- Foundation: WAY-160, WAY-114, WAY-30, WAY-263, as the finding names them or the entry it concerns; for an entry you reword, select further as the element's `SKILL.md` gives.

## Working copies

Your directory for working copies is `.runs/author/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

`cycle.md` and the other files of the cycle's record directory are not yours to read, save the files this handoff names (`task.md`, `reports/correction-1-remarks.md`, `reports/review-correction-1-findings.md`, your own handoffs and reports, and this handoff).

## Report

Write your full report of the fix, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/review-correction-1-fix-report.md`; keep in it, for each foundation entry you reword, its meaning in English and in Polish as it now reads. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits, a one-line check result naming what failed or did not run, and the report's path.
