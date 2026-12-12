# Handoff — the one author

## Delegation

Mariusz asked for this task cycle of the-way and delegated its intermediate choices to the
orchestrator. Nobody approves your steps on the way; the human judges the request.

## Where you work

- Worktree, the root of everything you read and write: the task's worktree,
  branch `task/audit-12-12-fixes`, base `c81d2fa3`. Do not read or write the-way in any other
  checkout or worktree.
- Commit your work on that branch. Do not push, open a request or merge.
- the-way has no `main`: `agent-instructions/README.md` gives the route, and `AGENTS.md` the rules of
  this repository.

## Your stage

Method: `task-cycle/change/SKILL.md`. Your variant: **the whole change as the one author**. Read that
file whole, and a file it names only when the step or variant that names it comes. Do the foundation
step with your code: `task-cycle/skill/foundation_step.md`, read it whole. You return before review.
You have no skill tool: a skill that a file names by name is read as its `SKILL.md`.

Do not run the whole gate (`python -B gate/run_tests.py` with no directory); the orchestrator or CI
runs it. Focused checks are yours.

## Task

Frozen task, read it whole:
`docs/task-cycles/audit-12-12-fixes/task.md`
(its original is a note of the author outside the repository; do not edit either). Line numbers in it
are given at the base `c81d2fa3`. No spec and no plan exist.

## Answers at the start

- Trust boundary: yes. The command that counts the audit reads records of cycles from git history of
  product repositories (files from outside): `process-audit/audit_count.py`,
  `process-audit/record_reading.py` and the modules the part map lists. A crafted or broken file there
  must not crash the count; the review checks this.
- Irreversible operation: no.
- Open design choice: none.
- Tests failing on the base: none (the final CI run of the merged cycle of the base was green).

## Foundation

Parts touched: `process-audit`, `task-cycle`, `decisions` (read their entries in
`foundations/part_map.md`).

Decisions (in `foundations/decisions.md`): changed by the task — WAY-339, WAY-416. In play — WAY-405,
WAY-417, WAY-406, WAY-114. Related to what you touch — WAY-134, WAY-337, WAY-344, WAY-350.

Invariants (in `foundations/invariants.md`): `audit-series-script-paths`, `test-method-citation`,
`function-and-file-size`, `formatter-layout`, `ruff-blocking-rules`, `script-language`,
`script-imports`, `cross-part-imports`, `tracked-file-private-paths`, `record-copy-image-files`,
`return-step-record`.

When you write an entry through its element's skill, select what that skill's step 1 gives.

## Guidelines, each whole

`guidelines/coding.md`, `guidelines/coding-measuring-report.md`, `guidelines/coding-shared-module.md`,
`guidelines/testing.md`.

## Working copies

Your directory: `.runs/author/` under the worktree. The rule, word for word:

> An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
> clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
> directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
> in the system's temporary directory, in the scratch directory of a session or in the main checkout
> of the repository. In a product, a worktree or checkout made to run checks gets its `.the-way`
> populated, and the dependencies those checks need installed as the product's own rules give,
> before they run; otherwise they fail for that reason. The screenshot that a screenshot tool, such as the Playwright server, saves by
> itself under its session's directory is moved into the agent's directory and the original removed,
> except a screenshot that is shown to the human: that one goes where `task-cycle/change/ui_check.md`
> says, to the place the product's foundation settles for screenshots, and into the agent's directory
> only where no such place is settled. The files that a product's own tools and tests make by
> themselves are no working copy of the agent and stay outside this rule. Before the agent returns,
> each time it returns, it removes its copy — a worktree with `git worktree remove --force`, then
> `git worktree prune` — keeps in `reports/` beside its report what the report needs, the input and
> command of a probe that shows a finding among them, and states in
> the report where each copy stood and that it was removed. Where a removal fails, the agent finishes
> all the same and names in the report the remainder, with its full path and the reason it stayed. It
> removes a copy, as any directory, by its path written out in full in the command, never through a
> shell variable: an empty variable turns the removal on the directory the shell stands in.

## Report

Write your full report to
`docs/task-cycles/audit-12-12-fixes/reports/author-report.md`,
as your method gives it, and return your status, your commits, a one-line check result and that path.
The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so
write it as a file.

`cycle.md` and the other files of the record directory `.runs/task-cycles/audit-12-12-fixes/` — other
agents' handoffs, reports and findings — are not yours to read, apart from `task.md` and this
handoff.
