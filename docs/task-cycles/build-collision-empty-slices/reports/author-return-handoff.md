# Handoff — the return step

The person who requested this cycle has delegated intermediate choices to the orchestrator.

- Worktree (work from its root): the task's worktree
- Stage and boundary: take the return step of the change bbcd3b94..7d695928, then return. No push, no request.
- Read task-cycle/skill/return_step.md, whole. Your method stays task-cycle/change/SKILL.md.
- Findings taken over: none.
- Your directory for working copies stays .runs/author/
- Tests, where you run any: at most 2 processes (`--jobs 2`); not the whole gate.
- Report path: .runs/task-cycles/build-collision-empty-slices/reports/author-return-report.md . The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. It holds **Unread material** and **Searches not found or unclear**, each with its items or `none`.
- The working-copy rule of your first handoff holds.

## Working copies (copied word for word)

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
