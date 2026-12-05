# Handoff — the return step of correction 1 (the one author, resumed)

The review of your correction passed (`PASS a90723d4`). You take the return step again, for what
the correction touches.

- **Worktree:** `the task's worktree`, branch
  `task/ai-review-05-12-fixes`, head `a90723d4`; the correction's range is `5ed1cbc6..a90723d4`.
- **Stage:** the return step, as `task-cycle/skill/return_step.md` and
  `task-cycle/skill/foundation_step.md` of the worktree give it, repeated for what the correction
  touches; `agent-instructions/README.md`, section "Make the change", holds for the-way itself.
- **Remarks:** `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-remarks.md`. **Task:** `.runs/task-cycles/ai-review-05-12-fixes/task.md`.
- **Boundary:** commit on the task branch what the step changes, then return before any review of
  it. No push, no request. Do not run the-way's whole gate; run the focused checks of what you
  change.
- **Working directory for working copies:** `.runs/author/`.
- **Report path:** `.runs/task-cycles/ai-review-05-12-fixes/reports/return-correction-1-report.md`, the full report as the method gives
  it, with what the item *Return step* of `task-cycle/record_template.md` asks. The report file is
  the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write the file.
  Return to the orchestrator only what the method asks.
- `cycle.md` and the other files of the record directory are not yours to read unless this handoff
  names them; the task and your own reports are yours.

## Working copies (word for word from `task-cycle/skill/SKILL.md`)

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
