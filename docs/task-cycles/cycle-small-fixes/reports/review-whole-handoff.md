# Handoff — the reviewer of the whole change

The person who requested this cycle delegated intermediate choices to the orchestrator; no answer of the orchestrator is that person's approval.

- Worktree: `the task's worktree` — work from its root. The main checkout `the main checkout` is used by another session: do not switch its branch or write in it.
- Method: `task-cycle/review/SKILL.md`; you are the reviewer of the whole change.
- Range: `41f4444b..1bdc014d` on `task/cycle-small-fixes`. One author without a plan made it; no slices, no spec. The pin did not move.
- Frozen task: `.runs/task-cycles/cycle-small-fixes/task.md`. Read it whole.
- Author's report: `.runs/task-cycles/cycle-small-fixes/reports/author-report.md`; its probe `reports/author-probe-row-readings.py` beside it.
- Answers at start: no trust boundary, no irreversible operation, no open design choice.
- Select your own foundation entries and guidelines by the parts of the change.
- Heavy tests: another cycle runs on this machine. Before you run the tests of a whole directory, check that at least 5 GB of memory is free (PowerShell: `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB`); wait if not. Do not run the full gate.
- Directory for your working copies: `.runs/review-whole/`.
- Report: write it to `.runs/task-cycles/cycle-small-fixes/reports/review-whole-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so a note that subagents should not write report files does not reach it.
- `cycle.md` and the other files of the record's directory are not yours to read, except the files this handoff names.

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
