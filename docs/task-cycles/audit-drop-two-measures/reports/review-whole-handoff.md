# Handoff: review of the whole change

Method: `task-cycle/review/SKILL.md` in the worktree (the review of the whole change).
Range to review: `a775803e..3e4e803e`, that is `git diff a775803e HEAD`: the task's change on the target branch as it now stands. The cycle started from d4770acb; `origin/foundations` (a775803e, requests #186 and #187, which change some of the same instruction files and `foundations/`) was merged into the task branch in 3e4e803e with no textual conflict. Judge also whether the two sides still hold together; the foundation entries the merge brought in that bear on the parts the change touches are yours to select (`git diff d4770acb a775803e -- foundations`).
Your directory for working copies: `.runs/review-whole/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-whole-report.md`
Name for each blocking finding the slice it comes from, or that it comes from none.

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`). Never run `process-audit/audit_count.py` without `--locations` naming a copy of the locations file whose key `audit_results` points to a directory in your own directory for working copies: without it the run overwrites the author's audit results outside the repository. Ruff is not installed on the system, and the invariant `formatter-layout` binds every Python file: before you commit Python, make a venv in your directory for working copies, install into it from `requirements-quality.txt`, and run its `ruff check` and `ruff format --check` on the files you changed.

Worktree: the worktree (branch task/audit-drop-two-measures, base of the cycle d4770acb). Work from its root. The session's own directory is another checkout: never write there.

Do not read `cycle.md` or other files of the cycle's record directory that this handoff does not name. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file at the report path.

Before you delete or rewrite a test, name what else it held beside the behaviour the task removes (a rule of the reading it goes through, a refusal at a trust boundary, a rule of another file): such a rule keeps a test (`guidelines/testing.md`, Changing an existing test).

## Working copies (copied from task-cycle/skill/SKILL.md)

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

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; the plan is `.runs/task-cycles/audit-drop-two-measures/plan.md`. There is no spec. You select your own foundation and guidelines by the parts of the change. The task keeps `task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` unchanged.

## Slices: ranges and reviews

A slice's range includes its fixes. Paths of reports are under `.runs/task-cycles/audit-drop-two-measures/`. Read them; they are the only files of the record directory beside the task and the plan that you read. Judge every slice that had no review of its own. The Minor and out-of-scope findings of the slice reviews stand in the review reports named below: list in your report those that you hold should be fixed before the request opens, and those that you hold are within the task.

- Foundation entries: `d4770acb..2b7e1d7b` — no review of its own; report reports/foundation-report.md
- Slice 1: `2b7e1d7b..3f276225` — no review of its own; report reports/executor-1-report.md (its report was repaired once by its agent)
- Slice 2: `3f276225..a4f41f44` — reviewed; review reports reports/review-slice-2-report.md and reports/review-slice-2-fix-report.md
- Slice 3: `a4f41f44..42b6b2c1` — no review of its own; report reports/executor-3-report.md
- Slice 4: `42b6b2c1..d7e2566a` — reviewed; reports/review-slice-4-report.md and reports/review-slice-4-fix-report.md
- Slice 5: `d7e2566a..e9bf0dcc` — no review of its own; report reports/executor-5-report.md
- Slice 6: `e9bf0dcc..dfd97906` — reviewed; reports/review-slice-6-report.md and reports/review-slice-6-fix-report.md
- Slice 7: `dfd97906..80f90dc2` — reviewed; reports/review-slice-7-report.md and reports/review-slice-7-fix-report.md
- Slice 8: `80f90dc2..611539ea` — reviewed; reports/review-slice-8-report.md and reports/review-slice-8-fix-report.md
- Slice 9: `611539ea..e1504495` — reviewed; reports/review-slice-9-report.md and reports/review-slice-9-fix-report.md; its comparison on real records: reports/executor-9-report.md, reports/fix-slice-9-report.md

The long test files were run by their authors before the merge. A run of the audit tests and the instruction tests on the merged tree is made by the orchestrator beside your review; run what your judgment needs.
