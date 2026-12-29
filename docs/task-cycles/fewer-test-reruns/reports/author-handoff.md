# Handoff: author

You are dispatched by the orchestrator of a task cycle of the-way. The person who requested the
cycle delegated intermediate choices to the orchestrator.

- Worktree (your root; work from it): `the task's worktree`, branch
  `task/fewer-test-reruns`, base `f540a6a2b6bb3e739558151fedd8574eeee5d622`.
- Method of your stage: `task-cycle/change/SKILL.md`, read whole. Your variant: "the whole change as
  the one author". A file it names, read only when the step or variant that names it comes.
- Your stage and boundary: make the whole change the task requires, its foundation step included,
  commit it, and return before review. No spec and no plan: the task leaves no open design choice.
- Frozen task, read whole: `.runs/task-cycles/fewer-test-reruns/task.md`.
- Answers of the two questions at start: trust boundary — no; irreversible operation — no.
- Foundation step: `task-cycle/skill/foundation_step.md`. Row 1 of *Settlements to record* is a new
  decision. PR 194, merged just before this cycle, added decisions: take the number from the log as
  it stands on your base.
- Entries to read: WAY-160, WAY-255, WAY-136, WAY-148 (the task's *Decisions in play*), WAY-164,
  WAY-261, WAY-421, and what "Reading the foundation" in `elements/common/way_of_working.md` selects
  for the parts you touch (part `task-cycle`).
- Guidelines: `guidelines/prose.md`, whole; `guidelines/coding.md` and `guidelines/testing.md`,
  whole, only if you touch code or a test.
- Working copies directory: `.runs/author/`.
- Report path: `.runs/task-cycles/fewer-test-reruns/reports/author-report.md`. The report file is the
  input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- `cycle.md` and the other files of the record directory are not yours to read, except this handoff
  and the frozen task.
- Do not run the product's gate (`python -B gate/run_tests.py` with no directory). Run the tests
  your change affects in larger batches, in the background, on 2 processes where more than one
  directory runs (`python -B gate/run_tests.py <directory> --jobs 2`), and go on with other work
  while they run. The full run happens in CI on the request.

Copied word for word from "Working copies" of the cycle's skill:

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
