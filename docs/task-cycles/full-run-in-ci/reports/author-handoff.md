# Handoff - one author, whole change

The person who asked for this cycle delegated intermediate choices to the orchestrator.

- Worktree (work from its root): `the task's worktree`, branch `task/full-run-in-ci`, base `9614d4fdd5249fff1970fb3b9b08330b78cdff22`.
- Method: `task-cycle/change/SKILL.md` in that worktree. Your variant: "the whole change as the one author". The foundation step: `task-cycle/skill/foundation_step.md`.
- Frozen task, read it whole: `.runs/task-cycles/full-run-in-ci/task.md` (accepted 2026-12-29). No spec, no plan.
- Foundation to read: WAY-16, WAY-160, WAY-418 (`foundations/decisions.md`); invariants `installation-agents-md-warnings`, `installation-claude-guidance`, `repository-changer-acts-only-when-told` (`foundations/invariants.md`); the entry `installation` in `foundations/part_map.md`.
- Guidelines, each whole: `guidelines/coding.md`, `guidelines/coding-repository-changer.md`, `guidelines/testing.md`, `guidelines/prose.md`.
- Trust boundary: yes - `installation/install.py` is one by the part map; the change alters only the text it writes. Irreversible operation: none.
- One choice made by the orchestrator, from the task's answer to question 1 (what counts as no result is what WAY-160 says, the host not answering included): the sentence of the block that lists the causes of no result (To do 1, third text) also names the host not answering, and the new paragraph of WAY-16 stays consistent with that wording. The rest of the three texts goes in word for word.
- Tests: do not run the full run (`python -B gate/run_tests.py` with no directory); CI on the request does it, the human asked so. Run the tests of the directories your change touches or that read what it changes, batched into larger runs, in the background, with `--jobs 2` (the docstring of `gate/run_tests.py` says how to name directories).
- Directory for working copies: `.runs/author/`.
- Report: `.runs/task-cycles/full-run-in-ci/reports/author-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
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
