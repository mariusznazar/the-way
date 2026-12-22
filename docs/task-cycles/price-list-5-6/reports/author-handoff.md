# Handoff — the one author

The person who requested this cycle has delegated the intermediate choices to the orchestrator, who
answers your questions. Nothing here is that person's approval.

- Worktree (work from its root): the task's worktree, branch `task/price-list-5-6`, base `277034d5cf479e9d1c1d164aa5d844b1b1a82149`.
- Method: `task-cycle/change/SKILL.md`, read whole. Your variant: "the whole change as the one author".
- Stage and boundary: make the change, commit it, check it, return before any review. Do not push, do not open a request, do not run the whole gate (`gate/run_tests.py`).
- Frozen task, read whole: `.runs/task-cycles/price-list-5-6/task.md` (status `ready for cycle`, copied 2026-12-23 from the task's note). There is no spec and no plan.
- Step 4 of the cycle: trust boundary — no; irreversible operation — no.
- Foundation: WAY-337 and WAY-339 in `foundations/decisions.md`, and the section `## process-audit` of `foundations/part_map.md`. The task changes no decision and has no settlement to record.
- Guidelines: `guidelines/prose.md`, whole (the file you edit is a text of the-way).
- Directory for your working copies: `.runs/author/`.
- Report: `.runs/task-cycles/price-list-5-6/reports/author-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. Do not read `cycle.md` or other files of the record directory.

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

## Notes on the acceptance run

- The pages are read anew today (`date` gives the day). Read the numbers from the pages themselves, not from memory and not from the task's *Context*; where a page differs from the file or from *Context*, the page holds and your report names the difference. If a page cannot be read, return `blocked` rather than fill a number from another source.
- The count: run `process-audit/audit_count.py` of this worktree (read its docstring first for its options), with `--locations` naming a copy of the user's locations file `~/.the-way/locations.json`. Keep that copy in `.runs/author/`. In it, `audit_results` of `the-way` names a temporary directory outside every repository: use the temporary results directory in the session's scratch directory. This one directory outside the worktree is the task's acceptance criterion and overrides the rule above for it alone; remove it by its full path before you return, after keeping in your report the lines that show the result: the cost in dollars of each of the four cycles, and every line with "the price list gives no price for model".
- Nothing under the real `audit_results`, the problem register or any other place of the user's notes may be written. Before and after the run, list the file names and modification times of the real `audit_results` directory and show in the report that they did not change.
- The run takes about 4 minutes. Run it with `run_in_background`, as any long run.
- The content and the paths of the locations file enter no file of the repository and no report: name the keys.
