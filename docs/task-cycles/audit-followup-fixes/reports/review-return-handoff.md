# Handoff: the review of the return step

The person who requested this cycle has delegated intermediate choices to the orchestrator. You are
a reviewer who made none of the change.

- Worktree (work from its root): `the task's worktree`, branch
  `task/audit-followup-fixes`
- Method: `task-cycle/review/SKILL.md` in the worktree; read it whole.
- Stage and boundary: review the return step and report. Change no tracked file, do not push, do
  not run the whole gate.
- Range: `3f191c558eb0554c8ee90a4d656a72f6a1ce6b0e..f878a59a8cb3032d68b866738567798ec7582416`
- Review it against the task, read whole (`.runs/task-cycles/audit-followup-fixes/task.md`), and the
  entry the return step corrects: WAY-436 in `foundations/decisions.md`.
- The author's report of the return step:
  `.runs/task-cycles/audit-followup-fixes/reports/author-return-report.md`
- Report file: `.runs/task-cycles/audit-followup-fixes/reports/review-return-report.md`; it is the
  input of `task-cycle/remarks_check.py`, so write it as a file. The other files of the record's
  directory are not yours to read.
- Guidelines: `guidelines/prose.md`, whole.
- Trust boundary: the range changes no script. Irreversible operation: none.
- Your directory for working copies: `.runs/review-return/`.

## Working copies (word for word from the cycle's skill)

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

