# Handoff: review of the whole change

You work for a task cycle of the-way. The user delegated the intermediate choices of this cycle to
the orchestrator; no answer you get is the user's own approval.

- Worktree (work from its root): `the task's worktree`
- Method: `task-cycle/review/SKILL.md`; your review is the review of the whole change, so read
  `task-cycle/review/whole_change.md` too. You made none of the change.
- Range: base `6f52d5afb282335459932b41a1c89cbcd7455891`, head `7416b83f` (branch
  `task/decisions-name-unchecked-parts`).
- The frozen task, read it whole: `.runs/task-cycles/decisions-name-unchecked-parts/task.md` (approved 2026-12-22).
- The author's report: `.runs/task-cycles/decisions-name-unchecked-parts/reports/author-report.md`.
- Spec and plan: none. One author made the change without a plan. No slice, no pin moved.
- Two questions at start: no trust boundary, no irreversible operation.
- You select your own foundation and guidelines, as `whole_change.md` gives.
- Your directory for working copies: `.runs/review-whole/`
- Report path: `.runs/task-cycles/decisions-name-unchecked-parts/reports/review-whole-report.md`. The report file is the input of the cycle's
  scripts (`task-cycle/remarks_check.py` reads it), so write it, also where your harness advises
  against report files.
- `cycle.md` and the other files of the record directory are not yours to read, save the task, this
  handoff and the author's report.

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
