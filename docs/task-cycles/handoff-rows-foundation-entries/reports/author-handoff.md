# Handoff — author of the whole change

The person who requested this cycle has delegated intermediate choices to the orchestrator; no answer of the orchestrator is that person's approval.

- Worktree (work from its root): the worktree's root, branch `task/handoff-rows-foundation-entries`, base `52807c1de54ade1e5e255c543d21555fb4b7aa81`
- Method: `task-cycle/change/SKILL.md`, variant "the whole change as the one author". Read it whole.
- Stage and boundary: make the whole change, the foundation step included (`task-cycle/skill/foundation_step.md`, read whole), commit, and return before any review. Do not push, do not open a request, do not take the return step yet.
- Frozen task, read whole: `.runs/task-cycles/handoff-rows-foundation-entries/task.md`. No spec and no plan.
- Answers at start: no trust boundary, no operation that cannot be undone, no open design choice.
- Your directory for working copies: `.runs/author/`
- Report: `.runs/task-cycles/handoff-rows-foundation-entries/reports/author-report.md`. This report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
- `cycle.md` and the other files of the cycle's record directory — other agents' handoffs, reports and findings — are not yours to read unless this handoff names them.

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

## What to read

- Foundation (`foundations/decisions.md`): WAY-148 (the decision the change rewords), WAY-05 (limits of a decision entry and the split into a new decision), WAY-19, WAY-33, WAY-114, WAY-134 (settlement rows 1 and 2), WAY-12 (lines `decision:` of tests), WAY-344, WAY-394, WAY-424, WAY-150, WAY-420.
- Invariants (`foundations/invariants.md`): script-imports, ruff-blocking-rules, formatter-layout, function-and-file-size, own-foundation-check-report, tracked-file-private-paths, test-method-citation.
- Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-check.md`, `guidelines/testing.md`.

## Environment

- The linter and formatter of the repository is the pinned Ruff of the quality environment of the main checkout: `the pinned Ruff of the quality environment of the main checkout` (`ruff.toml` at the root). Run its `format --check` and `check` on the Python files you change.
- Tests of one directory: `python -B gate/run_tests.py task-cycle`. Do not run the whole gate.
