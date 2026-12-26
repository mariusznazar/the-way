# Handoff: the one author

The person who requested this cycle has delegated intermediate choices to the orchestrator. You are
the author of the whole change.

- Worktree (work from its root, commit on its branch): `the task's worktree`
- Branch: `task/audit-followup-fixes`, base commit `76a0803ebf259960c55a529541f9cd87d0f88561`
- Method: `task-cycle/change/SKILL.md` in the worktree. Your variant is "the whole change as the one
  author". You take the foundation step: read `task-cycle/skill/foundation_step.md` whole.
- Stage and boundary: make the change and its foundation entry, commit, and return before review.
  Do not open a request, do not push, do not take the return step now, do not run the whole gate
  (`gate/run_tests.py` without a directory).
- Frozen task, read whole: `.runs/task-cycles/audit-followup-fixes/task.md`. No spec and no plan.
- Report file: `.runs/task-cycles/audit-followup-fixes/reports/author-report.md`. This file is the
  input of the cycle's script `task-cycle/remarks_check.py`, so write it as a file. Commit nothing
  under `.runs/`.
- The other files of `.runs/task-cycles/audit-followup-fixes/` (`cycle.md` among them) are not yours
  to read.
- Your directory for working copies: `.runs/author/`.

## Answers at the start

- Trust boundary: yes — `process-audit/audit_count.py` and `process-audit/record_reading.py`. The
  task changes their comments and descriptions alone; no behaviour there changes.
- Irreversible operation: no.
- Open design choice: none; the task settles every way.

## What binds this run beyond the task

- Every trial of `process-audit/audit_count.py` runs with `--locations` naming a copy of
  `the user's locations file` whose `audit_results` is a directory under `.runs/author/`. Without it
  the script overwrites the author's real results. The same holds for any agent you might brief.
- The acceptance command of item 2 only reads `count-2026-12-22.md` and `count-2026-12-26.md` from
  the directory that `audit_results` names in `the user's locations file`. Take the command from the
  skill's text as you wrote it, run it in Git Bash, and report the number of lines by kind. Write
  nothing into that directory, and put no line of those files and no absolute path of it into a
  tracked file.
- Do not execute the task's section "Po scaleniu": it is not part of the cycle.
- Never switch the branch of the main checkout, and write nothing there.
- Another task cycle runs on this machine: before a heavy test run, check that at least 5 GB of
  memory is free.

## What to read

- Decisions, each whole, in `foundations/decisions.md`: WAY-436, WAY-437, WAY-435, WAY-438,
  WAY-337, WAY-339, WAY-350, WAY-424.
- Part map (`foundations/part_map.md`): the entries `decisions`, `process-audit`, `task-cycle`.
- Invariants (`foundations/invariants.md`): `tracked-file-private-paths`, `test-method-citation`,
  `audit-count-refuses-record-links`, `audit-series-script-paths`, `formatter-layout`,
  `ruff-blocking-rules`, `function-and-file-size`.
- Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md`,
  `guidelines/coding-shared-module.md`, `guidelines/testing.md`, `guidelines/prose.md`.

## Working copies (word for word from the cycle's skill)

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

