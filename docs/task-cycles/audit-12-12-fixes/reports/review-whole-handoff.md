# Handoff — review of the whole change

## Delegation

Mariusz asked for this task cycle of the-way and delegated its intermediate choices to the
orchestrator. Nobody approves your steps on the way; the human judges the request. You made none of
the change.

## Where you work

- Worktree, the root of everything you read: the task's worktree, branch
  `task/audit-12-12-fixes`. Do not read or write the-way in any other checkout or worktree. The
  review is read-only: change no tracked file.
- the-way has no `main`: `agent-instructions/README.md` gives the route.

## Your stage

Method: `task-cycle/review/SKILL.md`, the review of the whole change. Read that file whole, and a
file it names only when the step or variant that names it comes (`whole_change.md` comes for you).
You have no skill tool: a skill that a file names by name is read as its `SKILL.md`.

Do not run the whole gate (`python -B gate/run_tests.py` with no directory); the orchestrator or CI
runs it. Focused checks are yours.

## What you review

- Range: `c81d2fa3..5306a5fdfdfef46131e6fd3bab9c7c4c182083ee` (two commits; the base is the task's
  base).
- Task, read it whole:
  `docs/task-cycles/audit-12-12-fixes/task.md`
  (line numbers in it are given at `c81d2fa3`). No spec and no plan exist; the change has no slices,
  one author made it.
- The author's report:
  `docs/task-cycles/audit-12-12-fixes/reports/author-report.md`

## Answers at the start

- Trust boundary: yes. The command that counts the audit reads records of cycles from git history of
  product repositories (files from outside): `process-audit/audit_count.py`,
  `process-audit/record_reading.py` and the modules the part map lists. Check crafted input at that
  boundary.
- Irreversible operation: no.
- Tests failing on the base: none (the final CI run of the merged cycle of the base was green).

Your own selection of foundation and guidelines is yours to make, as your method gives it.

## Working copies

Your directory: `.runs/review-whole/` under the worktree. The rule, word for word:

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

The pinned Ruff, where a check needs it, lies in `.runs/quality-venv` of the main checkout
the main checkout; running it on files of your worktree writes nothing outside it.

## Report

Write your full report to
`docs/task-cycles/audit-12-12-fixes/reports/review-whole-report.md`,
as your method gives it, and return its first line, a one-line check result and that path. The report
file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a
file.

`cycle.md` and the other files of the record directory `.runs/task-cycles/audit-12-12-fixes/` — other
agents' handoffs, reports and findings — are not yours to read, apart from `task.md`, the author's
report and this handoff.
