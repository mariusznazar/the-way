# Handoff — correction 1 of the open request, for the human's remarks (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. The remarks named below were given on the request and bind; nothing else you receive is that person's approval. Return your questions to the orchestrator; do not ask a human, do not push and do not edit the request.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`, head `9ab95ff97fa5e0d93a5aeddfd156a28bf0209c1c`, which is also the head of the open request and the correction's reset base. The target branch `foundations` still stands at the task's base `a1037baf`.
- Stage: your method is `task-cycle/change/SKILL.md` of the worktree, variant "a correction for the human's remarks". You are the author of the change, resumed; you keep your class.
- For a foundation entry you write or correct, read `task-cycle/skill/foundation_step.md` of the worktree and the `SKILL.md` of the element at the path it gives.

## The remarks

- The remarks, word for word: `reports/correction-1-remarks.md` of the record directory, that is `.runs/task-cycles/long-check-alarm/reports/correction-1-remarks.md`. They ask for two fixes of item 1 under *Fix or let through* and one fix of item 4 under *Minor findings* of the request's description, and accept items 2 to 8 under *You accept by merging*.
- The description the remarks answer: `.runs/task-cycles/long-check-alarm/request.md`. The findings it restates stand with their evidence in `.runs/task-cycles/long-check-alarm/reports/review-fix-report.md` (the new Minor finding) and `.runs/task-cycles/long-check-alarm/reports/review-return-report.md` (M1 and M2, the second with a probe beside it, `reports/review-return-probe-fact-context.py` and `.txt`).
- Places that say "CI did not answer" on the head, found by the orchestrator's search of `task-cycle/`, `agent-instructions/` and `foundations/`, as a starting point and not a limit: `task-cycle/skill/SKILL.md:774`, `task-cycle/skill/request_template.md:512`, `task-cycle/record_template.md:206`, `agent-instructions/README.md:124`, and in `foundations/decisions.md` the binding sentence of WAY-160 near line 2991 and its pair near line 3023.
- The first remark speaks of a CI check that started and has no result after 30 minutes. A run that does not start, stands in a queue or whose host does not answer it does not speak of. Whether an entry of the foundation has to change for the remark to hold is yours to judge; the remark is the human's own and reaches as far as its words. Where meeting it would need a change of an approved decision beyond what the remark and the task settle, return the question, as your method gives.

## What you read

- Foundation: in `foundations/decisions.md`, WAY-421, WAY-160, WAY-255, WAY-287, WAY-420, WAY-33, WAY-30, WAY-114, WAY-82, WAY-364, WAY-12, WAY-419; in `foundations/environment_facts.md`, the fact `github-check-run-times`; the part map entries `task-cycle`, `decisions`, `environment-facts` and `agent-instructions`; the invariants `outbound-link-reach`, `tracked-file-private-paths`, `own-foundation-check-report`. For an entry you reword, select further as the element's `SKILL.md` gives.
- The frozen task `.runs/task-cycles/long-check-alarm/task.md`, which you read at the first stage.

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

`cycle.md` and the other files of the cycle's record directory are not yours to read, save the files this handoff names (`task.md`, `request.md`, `reports/correction-1-remarks.md`, `reports/review-fix-report.md`, `reports/review-return-report.md` and its probe, your own handoffs and reports, and this handoff).

## Commits and environment

Commit by path, messages in English. The final gate is the CI run on the request; do not run the whole gate. Focused checks are yours.

## Report

Write your full report of the correction, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/correction-1-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits, a one-line check result naming what failed or did not run, and the report's path.
