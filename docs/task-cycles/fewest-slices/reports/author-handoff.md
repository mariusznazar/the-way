# Handoff — the one author

The user delegated intermediate choices to the orchestrator. You are the one author of this change,
without a plan.

- Worktree: the task's worktree, the repository's root (branch task/fewest-slices, base ccb57793d32db7f505843ea9d707b1420f4a6d3c). Work only there; start every command from its root.
- Method: `task-cycle/change/SKILL.md`, read whole; variant "the whole change as the one author".
  You write the foundation entries too: read `task-cycle/skill/foundation_step.md` whole.
- Stage boundary: code, texts and foundation entries committed, your own-work check done; return
  before any review. Do not push, do not open a request, do not run the product's gate.
- Frozen task, read whole: `.runs/task-cycles/fewest-slices/task.md` (approved, `Status: ready for cycle`,
  frozen 2026-12-29 from the author's note). No spec, no plan: step 4 found no open design choice.
- Answers of step 4: trust boundary: no. Irreversible operation: no.
- Foundation (by identifier): decisions WAY-05, WAY-136, WAY-148, WAY-229, WAY-365; the part map's
  entries `decisions` and `task-cycle`; the glossary entry `slice`. Item 7 of the task asks for a new
  decision; the highest number in the log is WAY-439.
- Guidelines, each whole: `guidelines/prose.md`.
- Checks: only focused ones, never the whole gate (CI on the request is the gate). Run test
  directories with `python -B gate/run_tests.py --jobs 2 <directory>`, a longer batch in the
  background, several directories together where that helps.
- Keep the process light: no extra probes beyond what the method requires.
- `cycle.md` and the other files of `.runs/task-cycles/fewest-slices/` are not yours to read, apart
  from `task.md` and this handoff.
- Directory for working copies: `.runs/author/`.
- Report path: `.runs/task-cycles/fewest-slices/reports/author-report.md`. That file is the input of
  the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. Your answer is
  only: status, commits, a one-line check result, the report's path.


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
