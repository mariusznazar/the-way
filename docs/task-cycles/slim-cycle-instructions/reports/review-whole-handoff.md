# Handoff — review of the whole change

The person who requested this cycle has delegated intermediate choices to the orchestrator. Your
report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write
it at the report path below.

- **Worktree (work from its root):** `the task's worktree`, branch
  `task/slim-cycle-instructions`. The repository is the-way itself.
- **Method:** `task-cycle/review/SKILL.md`, the review of the whole change (`whole_change.md`
  included).
- **Range:** base `49639a42` to head `1c8a770d`. The one author made the whole change; there is no
  spec, no plan and no slice.
- **Task (frozen, read whole):** `.runs/task-cycles/slim-cycle-instructions/task.md`. Its line
  numbers refer to the base commit.
- **Author's report:** `.runs/task-cycles/slim-cycle-instructions/reports/author-report.md`.
- **Answers of step 4:** no trust boundary is touched and no operation is irreversible.
- **Task sources, outside the repository, read only the passages you need:** the appendix with the
  full quotes of the repeated descriptions (its Z4, Z20, Z21, Z22 and Z23 are point 5 of *To do*),
  `the appendix of the review of the foundation, in the author's notes`.
  No path into these notes goes into any file of the repository.
- You select your own foundation and guidelines.

## Working copies

Your directory for working copies: `.runs/review-whole/`.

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

## Checks and report

- Never run the product's whole gate (`python -B gate/run_tests.py` with no directory). A long run
  goes with `run_in_background`; wait for it before you return.
- `cycle.md` and the other files of `.runs/task-cycles/slim-cycle-instructions/` are not yours to
  read, save the files this handoff names.
- **Report path:** `.runs/task-cycles/slim-cycle-instructions/reports/review-whole-report.md`, with
  the sections the method gives, **Unread material** and **Searches not found or unclear** (`none`
  where nothing) among them, and the line on your working copies.
