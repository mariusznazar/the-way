# Handoff — review of the whole change

You made none of this change. The person who requested the cycle delegated intermediate choices to
the orchestrator; your verdict is not that person's approval.

- Worktree (work from its root): the task's worktree, branch
  `task/styleguide-screens-from-code`. The repository is the-way itself.
- Method: `task-cycle/review/SKILL.md`. Read a file it names only when the step or variant that names
  it comes.
- Stage and boundary: review the range `1bc75435..ca72e7ad`, the whole change of the task, made by one
  author without a plan and with no earlier review. Change no file of the repository, make no commit.
- Frozen task (read whole): `.runs/task-cycles/styleguide-screens-from-code/task.md`. No spec, no plan.
- The author's report: `.runs/task-cycles/styleguide-screens-from-code/reports/author-report.md`.
- Answers of the start: no trust boundary touched; no operation that cannot be undone. The task moved
  no pin.
- Select your own foundation and guidelines by the parts of the change, as your method gives.
- Do not run the whole gate; its final run is CI's.
- `cycle.md` and the other files of the cycle's record directory are not yours to read, save this
  handoff, the frozen task and the author's report.
- Directory for working copies: `.runs/review-whole/`.
- Report: write it whole to
  `.runs/task-cycles/styleguide-screens-from-code/reports/review-whole-report.md`. That file is the
  input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so it is a file to write, not
  text to return instead. Return only your status (the report's first line), your questions if any and
  that path.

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
