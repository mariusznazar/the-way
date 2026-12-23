# Handoff: fix of the Minor findings of the review of the whole change

Method: `task-cycle/change/SKILL.md` in the worktree; your variant is "the fix of a review's findings".
Findings file: `.runs/task-cycles/audit-drop-two-measures/reports/review-whole-findings.md`. Fix all fourteen, or answer with evidence a finding you hold wrong.
Start commit: 3e4e803e (clean tree).
Your directory for working copies: `.runs/fix-whole/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/fix-whole-report.md`, with every section a report needs: checks with command and exit code, **Defects left uncorrected**, **Unread material**, **Searches not found or unclear**, the own-work check and **Other places that state what changed**.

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

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; the plan is `.runs/task-cycles/audit-drop-two-measures/plan.md`. The review's report is `.runs/task-cycles/audit-drop-two-measures/reports/review-whole-report.md`, with a probe beside it (`reports/review-whole-probe.py`).

Notes on the findings:
- `task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` must not change.
- Finding 1 changes what is counted: if you drop the condition, run the audit on the real records before and after your change (results in your own directory) and report every cycle whose value differs. The acceptance criteria of the task (the eight gains, the two marked cycles, the sums) must still hold.
- Findings 2 and 14 ask for tests: show each new test failing with the part it holds removed.
- Leave the *Verification* fields of the foundation to the return step, which comes after you.
- A changed line `decision:` or a changed test of an invariant is named in your report.

Checks after your last edit: `python -B -m unittest discover -s process-audit -p 'test_*.py'` (about 13 minutes, in the background), `python -B -m unittest discover -s agent-instructions -p 'test_*.py'`, `python -B elements/common/foundation_check.py`, ruff check and format check. Commit by path with an English message.
