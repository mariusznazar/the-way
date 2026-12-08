# Handoff: the return step

You are the one author of this change, resumed for the return step.

- Worktree: `the task's worktree`, branch
  `task/ai-review-08-12-fixes`, base `06d828db`, head `2e254178`. Work from its root.
- Stage: the return step. Read `task-cycle/skill/return_step.md` and
  `task-cycle/skill/foundation_step.md` whole; the method of commits and report stays
  `task-cycle/change/SKILL.md`.
- Frozen task: `.runs/task-cycles/ai-review-08-12-fixes/task.md`.
- Entries the task names: WAY-420, WAY-148, WAY-12, WAY-99; part map entries `task-cycle` and
  `glossary`.
- Boundary: commit by path only what the step corrects or writes, and return; where nothing is to be
  corrected, commit nothing. No push, no request, no run of the gate `gate/run_tests.py` without a
  directory.
- Your directory for working copies: `.runs/author/`.
- Report path: `.runs/task-cycles/ai-review-08-12-fixes/reports/author-return-report.md`, with the
  own-work check of section 3 of the method, **Other places that state what changed**, **Unread
  material** and **Searches not found or unclear**. The report file is the input of the cycle's
  scripts (`task-cycle/remarks_check.py` reads it).
- Other files of the record directory are not yours to read, save your own handoffs, reports and the
  findings file you were given.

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
