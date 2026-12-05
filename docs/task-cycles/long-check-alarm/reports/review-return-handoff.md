# Handoff — the review of the return step (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You made none of this change. Return your questions to the orchestrator; do not ask a human, change no tracked file, do not push and do not open a request. Nothing you receive is that person's approval.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`. This is the-way itself: the pinned the-way is the worktree's own files. The session's working directory is another checkout of the same repository; read and write nothing there.
- Read the worktree's `AGENTS.md` and `agent-instructions/README.md` for the rules of work on the-way; where they and your method differ about stages, your method and this handoff hold.
- Stage: your method is `task-cycle/review/SKILL.md` of the worktree; this is the review of the return step. Where it names a skill or a file, read it under the worktree; you have no skill tool.
- Range to review: `704a25f81454e4f88662715a4a55939bb75b2777..4b2325c2` (one commit), against the task and the entries the return step writes or corrects.

## Task and reports

- Frozen task, read what the entries rest on: `.runs/task-cycles/long-check-alarm/task.md` — its *Description*, *Questions carried to cycle*, *Context* and *Settlements to record*. The paths under `Notes/` it names are the author's private places: you do not need them.
- The report of the return step: `.runs/task-cycles/long-check-alarm/reports/return-report.md`.
- Earlier reviews: the review of the whole change passed `30811e6d`, and the review of the fix of its Minor findings passed `704a25f8`.

## What you read

- Foundation: in `foundations/decisions.md`, WAY-421 (corrected by the step), WAY-255, WAY-160, WAY-350, WAY-287, WAY-107, WAY-300, WAY-12, WAY-82, WAY-95, WAY-419; in `foundations/environment_facts.md`, the new fact `github-check-run-times`; the part map entries `task-cycle`, `decisions` and `environment-facts`; the invariants `outbound-link-reach`, `tracked-file-private-paths`, `own-foundation-check-report` and `return-step-record`. The element's `SKILL.md` and template for the form of an environment fact (`elements/environment-facts/`), as your method gives for the grading of a form.
- The files of the range.

## Working copies

Your directory for working copies is `.runs/review-return/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/long-check-alarm/` — other agents' handoffs, reports and findings — are not yours to read, save the files this handoff names (`task.md`, `reports/return-report.md` and this handoff).

## Report

Write your full report, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/review-return-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your report's first line, a one-line check result naming what failed or did not run, and the report's path.
