# Handoff: the return step

- Delegation: the person who requested this cycle has delegated intermediate choices to the orchestrator.
- Worktree: the task's worktree (work from its root). Head 8c797a677faeca41bfd3c7082ce7361358a62192; the change of the task is cfe0e8e63988eb3113541e14ee4177e36050af6b..8c797a67.
- Stage: the return step. Read `task-cycle/skill/return_step.md` and `task-cycle/skill/foundation_step.md`, each whole, and follow them.
- Frozen task, parts and foundation entries: as in your first handoff.
- Boundary: commit what you correct and return before any review. Do not push, do not run the whole gate. Each check with its command and exit code.
- Your directory for working copies: `.runs/author/`.
- Report path: `.runs/task-cycles/return-accepted-task-to-refinement/reports/return-report.md`. This report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file, with its sections **Unread material** and **Searches not found or unclear**.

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
