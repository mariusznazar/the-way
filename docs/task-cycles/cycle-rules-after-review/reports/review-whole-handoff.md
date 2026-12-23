# Handoff — the review of the whole change

The person who requested this cycle has delegated intermediate choices to the orchestrator. Its answers are never that person's approval.

- Worktree (your root): the root of the worktree
- Method: task-cycle/review/SKILL.md, the review of the whole change. Read it whole; read a file it names only when the step that names it comes.
- Range: 829b05d3f1cfefe7d5989f0adc33475828d86b9a..e964a999 (branch task/cycle-rules-after-review), one author, no plan, no spec.
- Frozen task (read whole): .runs/task-cycles/cycle-rules-after-review/task.md
- Author's report: .runs/task-cycles/cycle-rules-after-review/reports/author-report.md
- Trust boundary: no. Irreversible operation: no.
- The author's report says under Unread material that it read only the start of the index of selected decisions. Select your own foundation and guidelines by the parts of the change, as your method gives.
- Do not run the product's gate (all directories of gate/run_tests.py).
- Your directory for working copies: .runs/review-whole/
- Report path: .runs/task-cycles/cycle-rules-after-review/reports/review-whole.md — the report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), so write it as a file. Write it in English.
- Do not read cycle.md or other files of .runs/task-cycles/cycle-rules-after-review/ than the ones named here.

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
