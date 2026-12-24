# Handoff — the one author

The person who requested this cycle delegated intermediate choices to the orchestrator.

- **Worktree:** `` (branch `task/agent-handoff-notes`, base `88eec3e7`). Work from its root. Do not touch another checkout.
- **Method:** `task-cycle/change/SKILL.md` in the worktree. Your variant: "the whole change as the one author".
- **Foundation step:** `task-cycle/skill/foundation_step.md`. The task carries one settlement: row 1 of its *Settlements to record*, a sentence of WAY-148.
- **Frozen task:** `.runs/task-cycles/agent-handoff-notes/task.md`. Read it whole. No spec and no plan.
- **Boundary:** make the whole change of the task and commit it by path on the task branch. No push, no request, no return step yet, no review.
- **Questions at start:** no trust boundary, no irreversible operation, no open design choice.
- **Foundation to read:** WAY-148 (whole, with its *Rejected*), WAY-16, WAY-160, WAY-368, WAY-370, WAY-381, WAY-433; the part map entries of the parts you change. Choose the invariants the change reaches.
- **Guidelines, each whole:** `guidelines/prose.md`, `guidelines/coding.md`. The change writes no code and no test.
- **Checks:** the focused checks of what you change, for example `python -B gate/run_tests.py agent-instructions` and `python -B elements/common/foundation_check.py`. Do not run the full gate. Run the dash check of `guidelines/prose.md`.
- **Directory for working copies:** `.runs/author/`.
- **Report:** `.runs/task-cycles/agent-handoff-notes/reports/author-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- `cycle.md` and the other files of the cycle's record directory, other than this handoff, the frozen task and your report, are not yours to read.

## Working copies (word for word)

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
