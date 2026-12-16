# Handoff — correction 1 for the human's remarks

The person who requested this task cycle delegated intermediate choices to the orchestrator. Nothing here is that person's approval, save the remarks themselves.

- **Worktree:** the task's worktree, branch `task/comments-duplicates-rejected-data`, head `a29d8507`.
- **Method:** `task-cycle/change/SKILL.md`, variant "a correction for the human's remarks".
- **Remarks, which bind:** `reports/correction-1-remarks.md` (under `.runs/task-cycles/comments-duplicates-rejected-data/`). Its two "Fix or let through" points are to be made; its "Minor findings, 2" is let through and takes no change.
- **Boundary:** `task-cycle/cycle_measures.py` and `task-cycle/gate_times.py` are trust boundaries; merging the function changes code there, so keep its behaviour on every input. Commit on the branch, messages in English, files added by path; push nothing; do not run the whole gate.
- **Your directory for working copies:** `.runs/author/`.
- **Report path:** `.runs/task-cycles/comments-duplicates-rejected-data/reports/author-correction-report.md`; the file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it). Return only status, commits, a one-line check result and that path.

## Working copies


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

