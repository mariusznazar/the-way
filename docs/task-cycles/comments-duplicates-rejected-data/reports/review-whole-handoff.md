# Handoff — review of the whole change

The person who requested this task cycle delegated intermediate choices to the orchestrator. Nothing here is that person's approval.

- **Worktree (work from its root):** the task's worktree, branch `task/comments-duplicates-rejected-data`.
- **Method:** `task-cycle/review/SKILL.md`, for the review of the whole change. Read it whole; read a file it names only when the step or variant that names it comes.
- **Stage and boundary:** you made none of this change. Read-only for tracked files: fix nothing, commit nothing, push nothing; do not run the whole gate (`gate/run_tests.py` with no directory).
- **Range:** `58f27efd..27cb527f`. The route was one author without a plan: no spec, no plan, no slices.
- **Frozen task (read whole):** `.runs/task-cycles/comments-duplicates-rejected-data/task.md` (accepted 2026-12-16). It names files in a private vault; you need none of them.
- **Author's report:** `.runs/task-cycles/comments-duplicates-rejected-data/reports/author-report.md`; the script it keeps for one check is `reports/author-ast-equality.py` beside it.
- **Start answers:** trust boundary — yes: `task-cycle/cycle_measures.py` and `task-cycle/gate_times.py` are trust boundaries (files from outside). The change is meant to touch their comments and docstrings only; check that, and check crafted input at these boundaries. Irreversible operation — no.
- **Foundation and guidelines:** select your own, by the parts of the change.
- **Your directory for working copies:** `.runs/review-whole/`.
- **Report path:** `.runs/task-cycles/comments-duplicates-rejected-data/reports/review-whole-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file; return only your status (the report's first line), a one-line check result and that path.
- Do not read `cycle.md` or any other file of the record directory but this handoff, `task.md` and the author's files named above.
- Ruff stands in the main checkout: the main checkout's `.runs/quality-venv`.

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

