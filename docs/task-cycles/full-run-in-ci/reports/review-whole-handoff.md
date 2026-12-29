# Handoff - review of the whole change

The person who asked for this cycle delegated intermediate choices to the orchestrator.

- Worktree (work from its root): `the task's worktree`, branch `task/full-run-in-ci`.
- Method: `task-cycle/review/SKILL.md` in that worktree.
- Range: `9614d4fdd5249fff1970fb3b9b08330b78cdff22..b04e0087`.
- Frozen task, read it whole: `.runs/task-cycles/full-run-in-ci/task.md`. No spec, no plan, no slices.
- The author's report: `.runs/task-cycles/full-run-in-ci/reports/author-report.md`.
- Select your own foundation and guidelines, by the parts of the change.
- Trust boundary: yes - `installation/install.py` is one by the part map; check crafted input at it (the change alters only the text it writes). Irreversible operation: none.
- Choice of the orchestrator: the block's list of causes of no result also names the host not answering, after the task's answer to question 1 and WAY-160.
- Do not run the full run of the tests (`python -B gate/run_tests.py` with no directory); CI on the request does it, the human asked so. Run a focused check in the background where a judgment needs one. The task is small and the human asked for a light cycle.
- Directory for working copies: `.runs/review-whole/`.
- Report: `.runs/task-cycles/full-run-in-ci/reports/review-whole-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
- `cycle.md` and the other files of the record directory that this handoff does not name are not yours to read.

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
