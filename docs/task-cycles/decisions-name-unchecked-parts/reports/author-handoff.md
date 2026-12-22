# Handoff: the one author

You work for a task cycle of the-way. The user delegated the intermediate choices of this cycle to
the orchestrator; no answer you get is the user's own approval.

- Worktree (work from its root): `the task's worktree`
- Branch: `task/decisions-name-unchecked-parts`, base `6f52d5afb282335459932b41a1c89cbcd7455891`
- Method: `task-cycle/change/SKILL.md`, your variant: "the whole change as the one author".
  The foundation step is part of your work: `task-cycle/skill/foundation_step.md`.
- Stage and boundary: make the whole change with its foundation entries, commit it, and return
  before review. Do not take the return step, do not push, do not open a request, do not run the
  product's gate (`python -B gate/run_tests.py`); run the focused tests of what you change.
- The frozen task, read it whole: `.runs/task-cycles/decisions-name-unchecked-parts/task.md`
  (task approved 2026-12-22, `Status: ready for cycle`). It follows the merged task that slimmed
  the cycle's instructions (#182), so check the places it names against the files as they stand now.
- Spec and plan: none. No open design choice stood at the start; the task's answers and its rows
  of *Settlements to record* settle the entries.
- Two questions at start: no trust boundary, no irreversible operation.
- Your directory for working copies: `.runs/author/`
- Report path: `.runs/task-cycles/decisions-name-unchecked-parts/reports/author-report.md`. The
  report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write
  it, also where your harness advises against report files.
- `cycle.md` and the other files of the record directory are not yours to read, save the task and
  this handoff.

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

Foundation entries of `foundations/decisions.md`, each whole:

- changed by the task: WAY-12, WAY-419, WAY-03;
- touched: WAY-02, WAY-05, WAY-07, WAY-11, WAY-18, WAY-19, WAY-22, WAY-30, WAY-114, WAY-134,
  WAY-161, WAY-162, WAY-263, WAY-364, WAY-420.

Reach further where the change needs it (your own search of the foundation included) and name each
reach in the report.

The part map, `foundations/part_map.md`: the entries `decisions` and `task-cycle`.

Guidelines, each whole: `guidelines/coding.md`, `guidelines/testing.md` (the lines `decision:` of
`elements/common/test_foundation_check.py` quote WAY-12 and WAY-03), `guidelines/prose.md`.

Also `agent-instructions/README.md`, sections "The form of the foundation" and "Make the change".
