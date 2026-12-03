# Handoff — the one author of the change (task cycle `ai-review-01-12-fixes`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You make the change; the orchestrator answers your questions from the task, its sources, the foundation and the code. Nothing you receive is that person's approval. Return your questions to the orchestrator; do not ask a human, do not push, do not open a request and do not start the next stage.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/ai-review-01-12-fixes`, base commit `45802dc2`. This is the-way itself: the pinned the-way is the worktree's own files. The session's working directory is another checkout of the same repository; read and write nothing there.
- Stage: your method is `task-cycle/change/SKILL.md` of the worktree, variant "the whole change as the one author". You make the whole change, with its foundation entries, and return before review.
- For the foundation step read `task-cycle/skill/foundation_step.md` of the worktree whole; read the `SKILL.md` of an element, at the path that file gives, when you write an entry of that element. Where a method names a skill by its name alone, read its file; you have no skill tool.
- You are kept for the fix of a review's findings and for the return step.

## Task

- Frozen task, read whole: `.runs/task-cycles/ai-review-01-12-fixes/task.md` (copy taken 2026-12-03, `Status: ready for cycle`, independent task). Its text is the source of the requirements and values; its *To do*, *Questions to settle* and *Settlements to record* all bind. The line numbers it gives are approximate and were read on the base commit.
- No spec and no plan: none is written for this task.

## Answers of the start of the cycle

- Trust boundary: no. The change touches none of the files the part map names as a trust boundary.
- Irreversible operation: no.
- Open design choice: none judged at the start. If you meet one, do as your method gives.
- No check was failing before the change.

## What you read

- Foundation, selected for this change (read each entry named here whole, from `foundations/decisions.md` unless another file is named): decisions WAY-406 (the task changes it), WAY-407, WAY-136, WAY-148, WAY-408, WAY-164, WAY-229, WAY-260, WAY-410, WAY-161, WAY-162, WAY-33, WAY-135, WAY-256, WAY-265, WAY-373, WAY-419. For an entry you write, select further as the element's `SKILL.md` gives.
- Part map `foundations/part_map.md`: the entries of the parts `task-cycle` and `decisions`.
- Glossary `foundations/glossary.md`: the entries `binding sentence`, `slice`, `foundation step`, `return step`, `files test`.
- Invariants `foundations/invariants.md`: `outbound-link-reach`, `tracked-file-private-paths`, `test-method-citation`, `own-foundation-check-report`, `return-step-record`, `skill-rule-source`.
- Guidelines, each whole: `guidelines/coding.md` and `guidelines/testing.md`.
- The files you change, as your method gives.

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/ai-review-01-12-fixes/` — other agents' handoffs, reports and findings — are not yours to read, save the files this handoff names (`task.md` and this handoff).

## Report

Write your full report, as your method gives it, to `.runs/task-cycles/ai-review-01-12-fixes/reports/author-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits, a one-line check result naming what failed or did not run, and the report's path.
