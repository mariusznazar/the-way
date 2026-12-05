# Handoff — the one author of the change (task cycle `long-check-alarm`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. You make the change; the orchestrator answers your questions from the task, its sources, the foundation and the code. Nothing you receive is that person's approval. Return your questions to the orchestrator; do not ask a human, do not push, do not open a request and do not start the next stage.

## Worktree and stage

- Worktree (your root for every command and every file): `the worktree's root`, branch `task/long-check-alarm`, base commit `a1037baf8e346d9c380299f8d77023628953950d`. This is the-way itself: the pinned the-way is the worktree's own files. The session's working directory is another checkout of the same repository (`the main checkout of the repository`); read and write nothing there.
- Read the worktree's `AGENTS.md` and `agent-instructions/README.md` for the rules of work on the-way; where they and your method differ about stages (review, request), your method and this handoff hold, since a task cycle runs.
- Stage: your method is `task-cycle/change/SKILL.md` of the worktree, variant "the whole change as the one author". You make the whole change, with its foundation entry, commit it and return before review.
- For the foundation step read `task-cycle/skill/foundation_step.md` of the worktree whole; read the `SKILL.md` of an element, at the path that file gives, when you write an entry of that element. Where a method names a skill by its name alone, read its file; you have no skill tool.
- You are kept for the fix of a review's findings and for the return step.

## Task

- Frozen task, read whole: `.runs/task-cycles/long-check-alarm/task.md` (copy taken 2026-12-05, `Status: ready for cycle`, independent task). Its text is the source of the requirements and values; its *To do*, *Questions to settle*, *Questions carried to cycle* and *Settlements to record* all bind. Line numbers it gives are approximate. The paths under `Notes/` and the session record it names are the author's private places: you do not need them.
- No spec and no plan: none is written for this task.

## Answers of the start of the cycle

- Trust boundary: no. `task-cycle/gate_times.py` is a trust boundary of the part map and already gives the time of a local run with the number of runs beside it; the change is not expected to alter it. Where you alter a file the part map names as a trust boundary, or add a script that takes in data from outside, say so in your report: the answer is then judged again and the review is told.
- Irreversible operation: no.
- Open design choice: none judged at the start. The two *Questions carried to cycle* — under which part of the request's description the alarm for a long check that was not stopped stands, and by what the cycle knows an open task of the backlog as one that speeds that check up — are choices of how to make what the task settles: you make them and name them in your report. How the cycle reads the start and the end of a CI check is such a choice too; the task settles what is counted (from the check's start to its end, without the time in a queue). If you meet a real open design choice, do as your method gives.
- No check was failing before the change.

## What you read

- Foundation, selected for this change (read each entry named here whole, from `foundations/decisions.md`): decisions WAY-255, WAY-160, WAY-350 (the task's *Decisions in play*), WAY-287, WAY-288, WAY-289, WAY-261, WAY-300, WAY-107, WAY-140, WAY-148, WAY-260, WAY-373, WAY-406, WAY-408, WAY-164, WAY-135, WAY-33, WAY-420, WAY-256, WAY-265, WAY-365, WAY-337, WAY-339. For the entry you write, select further as the element's `SKILL.md` gives. Where your change touches a script, also WAY-38, WAY-89 and WAY-344.
- Part map `foundations/part_map.md`: the entry of the part `task-cycle`, and of `decisions`.
- Glossary `foundations/glossary.md`: the entries `gate`, `binding sentence`, `foundation step`, `return step`, `open design choice`, `human action`.
- Invariants `foundations/invariants.md`: `outbound-link-reach`, `tracked-file-private-paths`, `test-method-citation`, `own-foundation-check-report`, `return-step-record`, `ci-checking-commands`, `blocked-request-wording`, `blocked-request-label`. Where your change touches a script or a test, also: `script-language`, `script-imports`, `script-subprocesses`, `cross-part-imports`, `function-and-file-size`, `ruff-blocking-rules`, `formatter-layout`, `command-runner-passes-exit-code`, `gate-times-refuses-impossible-entry`, `audit-series-script-paths`.
- Guidelines: where your change writes or changes code or a test, `guidelines/coding.md` and `guidelines/testing.md`, each whole, and a file `guidelines/coding-<kind>.md` where the row of the kind index in `guidelines/coding.md` matches your work.
- The files you change, as your method gives. Starting places, not a limit: `task-cycle/skill/SKILL.md` (steps 10, 12 and 13), `task-cycle/skill/request_template.md`, `task-cycle/record_template.md`, `task-cycle/change/SKILL.md`, `task-cycle/review/SKILL.md`, `task-cycle/skill/correction.md`, `project-level/backlog_place.md`, `task-cycle/gate_times.py`.

## Product data

The loop2 product named in the task is an example of the need; its repository is not part of this change, and you read nothing there.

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

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/long-check-alarm/` — other agents' handoffs, reports and findings — are not yours to read, save the files this handoff names (`task.md` and this handoff).

## Commits and environment

- Commit by path (`git add <file>…`), never `git add -A` or `git commit -a`; commit messages in English, as the history of the repository writes them. End each commit message with the line `Co-Authored-By: Claude <noreply@anthropic.com>` only where your harness asks for an attribution line.
- Windows; the shell is Git Bash. Do not run the whole gate (`python -B gate/run_tests.py` with no directory): the final gate is the CI run on the request. Focused checks are yours.

## Report

Write your full report, as your method gives it, to `.runs/task-cycles/long-check-alarm/reports/author-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits, a one-line check result naming what failed or did not run, and the report's path.
