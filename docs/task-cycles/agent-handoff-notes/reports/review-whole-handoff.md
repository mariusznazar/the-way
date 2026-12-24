# Handoff — review of the whole change

The person who requested this cycle delegated intermediate choices to the orchestrator.

- **Worktree:** `` (branch `task/agent-handoff-notes`). Work from its root. Do not touch another checkout.
- **Method:** `task-cycle/review/SKILL.md` in the worktree.
- **Stage and boundary:** review the whole change. You made none of it. Change no tracked file.
- **Range:** `88eec3e7..d1d76a08`.
- **Frozen task:** `.runs/task-cycles/agent-handoff-notes/task.md`. Read it whole. No spec and no plan.
- **Author's report:** `.runs/task-cycles/agent-handoff-notes/reports/author-report.md`. The one author made the change and wrote the entry of row 1 of *Settlements to record*.
- **Questions at start:** no trust boundary, no irreversible operation, no open design choice.
- **Selection:** select your own foundation and guidelines by the parts of the change.
- **Checks:** run the focused checks you need. Do not run the full gate.
- **Directory for working copies:** `.runs/review-whole/`.
- **Report:** `.runs/task-cycles/agent-handoff-notes/reports/review-whole-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- `cycle.md` and the other files of the cycle's record directory, other than this handoff, the frozen task, the author's report and your report, are not yours to read.

## Working copies (word for word)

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
