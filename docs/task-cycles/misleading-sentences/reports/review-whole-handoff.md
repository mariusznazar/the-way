# Handoff - review of the whole change

**Delegation.** The person who requested this cycle has delegated intermediate choices to the orchestrator. No go-ahead you get is that person's approval.

**Worktree.** the task's worktree, branch `task/misleading-sentences`. Work from its root. You change no file of the branch.

**Method.** `task-cycle/review/SKILL.md` in this worktree, read whole, with `task-cycle/review/whole_change.md` as it names it.

**Stage and range.** The review of the whole change: `d4770acb..d4f8ec41`. The change was made by one author without a plan, so no slice had a review of its own. You select your own foundation and guidelines by the parts of the change. You do not run the whole gate (`gate/run_tests.py` without a directory); CI on the request is the final gate.

**Task.** Frozen copy: `.runs/task-cycles/misleading-sentences/task.md`. Read it whole. No spec, no plan. To do item 17 was added after the task was accepted, by the day advisor in the name of the task's owner; it binds like the other items.

**Author's report.** `.runs/task-cycles/misleading-sentences/reports/author-report.md`, with what it appended after being resumed.

**Answers of the start.** Trust boundary: no. Irreversible operation: no.

**Working copies.** An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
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

Your directory for working copies: `.runs/review-whole/`.

**Not yours to read.** `cycle.md` and the other files of `.runs/task-cycles/misleading-sentences/`, save `task.md`, this handoff, the author's report and your report.

**Report.** Write it to `.runs/task-cycles/misleading-sentences/reports/review-whole-report.md`, in the form `task-cycle/review/SKILL.md` gives. The file is the input of the cycle's script `task-cycle/remarks_check.py`, so it must be a file; return to me only the first line of the report, the counts of findings by grade and the report's path. A run of a check that has not finished 30 minutes after its start is stopped and reported as unfinished.
