# Handoff — the review of correction 1 (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You made none of this change. Return your questions to the orchestrator; do not ask a human, change no tracked file, do not push and do not edit the request. Nothing you receive is that person's approval, save the remarks named below, which were given on the request and bind.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`. This is the-way itself: the pinned the-way is the worktree's own files. The session's working directory is another checkout of the same repository; read and write nothing there.
- Read the worktree's `AGENTS.md` and `agent-instructions/README.md` for the rules of work on the-way; where they and your method differ about stages, your method and this handoff hold.
- Stage: your method is `task-cycle/review/SKILL.md` of the worktree; this is the review of a correction after the human's remarks on the open request. Where it names a skill or a file, read it under the worktree; you have no skill tool.
- Range to review: `9ab95ff97fa5e0d93a5aeddfd156a28bf0209c1c..f502cffcd0619c207629e92eec295a52e91b1f59` (one commit).

## The remarks, the task and the reports

- The human's remarks, word for word, which stand in place of a findings file: `reports/correction-1-remarks.md` of the record directory, that is `.runs/task-cycles/long-check-alarm/reports/correction-1-remarks.md`.
- The description the remarks answer: `.runs/task-cycles/long-check-alarm/request.md` (its item 1 under *Fix or let through* and its *Minor findings*).
- The report of the correction: `.runs/task-cycles/long-check-alarm/reports/correction-1-report.md`.
- The frozen task: `.runs/task-cycles/long-check-alarm/task.md`; the paths under `Notes/` it names are the author's private places: you do not need them.
- Earlier reviews passed `30811e6d` (the whole change), `704a25f8` (the fix of its Minor findings) and `4b2325c2` (the return step).

## What you read

- Foundation: in `foundations/decisions.md`, WAY-160 (which the correction alters), WAY-421, WAY-255, WAY-287, WAY-261, WAY-420, WAY-30, WAY-114, WAY-33, WAY-82, WAY-364, WAY-12, WAY-419; in `foundations/environment_facts.md`, the fact `github-check-run-times`; the part map entries `task-cycle`, `decisions`, `environment-facts` and `agent-instructions`; the invariants `outbound-link-reach`, `tracked-file-private-paths` and `own-foundation-check-report`; the template of an environment fact, `elements/environment-facts/template.md`.
- The files of the range.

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/long-check-alarm/` — other agents' handoffs, reports and findings — are not yours to read, save the files this handoff names (`task.md`, `request.md`, `reports/correction-1-remarks.md`, `reports/correction-1-report.md` and this handoff).

## Report

Write your full report, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/review-correction-1-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your report's first line, a one-line check result naming what failed or did not run, and the report's path.
