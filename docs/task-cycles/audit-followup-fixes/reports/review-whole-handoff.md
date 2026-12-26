# Handoff: the review of the whole change

The person who requested this cycle has delegated intermediate choices to the orchestrator. You are
the reviewer of the whole change and you made none of it.

- Worktree (work from its root): `the task's worktree`, branch
  `task/audit-followup-fixes`
- Method: `task-cycle/review/SKILL.md` in the worktree; read it whole.
- Stage and boundary: review and report. Change no tracked file, do not push, do not run the whole
  gate (`gate/run_tests.py` without a directory); its final run is CI's.
- Range: `76a0803ebf259960c55a529541f9cd87d0f88561..82df83c27084efae4cd3408a7394dcf5781b8c7e`
- Frozen task, read whole: `.runs/task-cycles/audit-followup-fixes/task.md`. No spec and no plan.
  The change was made by one author without a plan.
- The author's report: `.runs/task-cycles/audit-followup-fixes/reports/author-report.md`
- Report file: `.runs/task-cycles/audit-followup-fixes/reports/review-whole-report.md`. This file is
  the input of the cycle's script `task-cycle/remarks_check.py`, so write it as a file. Commit
  nothing under `.runs/`.
- The other files of `.runs/task-cycles/audit-followup-fixes/` (`cycle.md` among them) are not yours
  to read.
- Your directory for working copies: `.runs/review-whole/`.
- You select your own foundation and guidelines, by the parts of the change.

## Answers at the start

- Trust boundary: yes - `process-audit/audit_count.py` and `process-audit/record_reading.py`. The
  task changes their comments and descriptions alone; check that no behaviour at that boundary
  changes and check crafted input there where the change reaches it.
- Irreversible operation: no.

## What binds this run beyond the task

- Every run of `process-audit/audit_count.py`, one by an agent you brief included, goes with
  `--locations` naming a copy of `the user's locations file` whose `audit_results` is a directory
  under `.runs/review-whole/`. Without it the script overwrites the author's real results.
- The counts in the directory that `audit_results` names are read only. Put no line of them and no
  absolute path of them into a tracked file.
- The task's section "Po scaleniu" is not part of the cycle and is no missing item of it.
- Never switch the branch of the main checkout, and write nothing there.
- Another task cycle runs on this machine: before a heavy test run, check that at least 5 GB of
  memory is free.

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

