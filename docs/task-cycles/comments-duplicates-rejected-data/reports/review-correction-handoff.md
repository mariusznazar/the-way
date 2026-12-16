# Handoff — review of correction 1

The person who requested this task cycle delegated intermediate choices to the orchestrator. Nothing here is that person's approval, save the remarks themselves.

- **Worktree:** the task's worktree. Read-only for tracked files; do not run the whole gate.
- **Method:** `task-cycle/review/SKILL.md`, for a later change to an open request.
- **Range:** `a29d8507..3c6da583`.
- **Remarks, in place of a findings file:** `reports/correction-1-remarks.md`; **correction report:** `reports/author-correction-report.md` (both under `.runs/task-cycles/comments-duplicates-rejected-data/`). The "Minor findings, 2" of the remarks is let through.
- **Frozen task:** `task.md` in the same record directory.
- **Start answers:** trust boundary — yes: `task-cycle/cycle_measures.py`, `task-cycle/gate_times.py` and the new `task-cycle/markdown_cell.py`; this range changes code there, so check crafted input. Irreversible operation — no.
- **Note from the report:** two existing tests were changed; judge that change as any change of an existing test.
- **Your directory for working copies:** `.runs/review-correction/`.
- **Report path:** `.runs/task-cycles/comments-duplicates-rejected-data/reports/review-correction-report.md`; write it as a file, return only its first line, a one-line check result and the path.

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

