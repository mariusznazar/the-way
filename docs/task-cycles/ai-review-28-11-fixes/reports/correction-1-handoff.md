# Handoff — correction 1 after the human's remarks

You are a fresh agent of the cycle's correction, with `task-cycle/change/SKILL.md` (`make-change`), variant "a
correction for the human's remarks" (read its file `task-cycle/change/fix.md` or the file the variant names, when
its step comes). The person who requested this cycle has delegated intermediate choices to the orchestrator; you
never ask a human. The human's remarks bind; send each question to the orchestrator in your report.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, target branch `foundations`), head `16f4bb0d`; the target branch has nothing the
  branch lacks. The correction's range starts at `16f4bb0d`. Work from the root of the worktree; read every file
  from it. Commit by path, English messages.
- Your directory for working copies: `.runs/correction-1/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/correction-1-report.md` (the file is the input of the cycle's
  scripts).
- Files of the record other than those named here are not yours to read.

## The remarks (word for word, the human's)

The remarks are the file `.runs/task-cycles/ai-review-28-11-fixes/reports/correction-1-remarks.md`; read it
whole. Its three remarks, in short: (1) fix both Minor findings of the request's first item in this request — in
`task-cycle/handoff_rows_check.py` take a line whose stripped text starts with `- ` as a list line in
`block_end`, as `covers` already reads it, with a test of an indented block (no false listing, `--fix` writes no
row twice); and the `decision:` lines of WAY-148 in `task-cycle/test_handoff_rows_check.py` quote the start of the
sentence each test holds (the second sentence where the test holds it); (2) fix in this request, no task:
`task-cycle/skill/correction.md:44-46` says that the messages of a correction and of its review name
`reports/correction-<n>-remarks.md` by its path, so that the audit ties their turns to the round (WAY-337) — one
sentence; (3) nothing to do.

## What you do

- Remark 1, the script: write the test of an indented block first (it fails on the current code); then the
  change in `block_end`. Keep the script's other behaviour as it is; the tests of the script and of the
  earlier findings stay green.
- Remark 1, the `decision:` lines: for each test of `task-cycle/test_handoff_rows_check.py` that carries a line
  `decision: WAY-148 "…"`, give the start of the sentence of WAY-148's paragraph that the test holds (the entry is
  in `foundations/decisions.md`, section "The course of a task cycle"; read WAY-148 whole and WAY-12's rule for
  the line, `elements/decisions/template.md` "Verification"). Run `python -B elements/common/foundation_check.py`
  (without the switch; exit 0 required) after changing them.
- Remark 2: add the one sentence to `task-cycle/skill/correction.md` at the lines the remark names (the
  paragraph that has the correction dispatched with `make-change` and reviewed with `review-change`, "the remarks
  in place of a findings file"): the message that dispatches or resumes the agent of the correction, and the one
  of the review of the correction, name the file of the human's remarks, `reports/correction-<n>-remarks.md`, by
  its path in `reports/`, as the message of a fix names its findings file, so that the audit ties their turns to
  the round (WAY-337). Check that `task-cycle/skill/SKILL.md` (the paragraph that says which messages name a
  findings file, and the sub-item of the record's *Review rounds* for a round) and `task-cycle/record_template.md`
  do not say the opposite; where one does, correct that sentence too and name it in your report. No other change.
- Checks to run: `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"`,
  `python -B gate/run_tests.py task-cycle`, `python -B gate/run_tests.py product-guidelines`,
  `python -B gate/run_tests.py agent-instructions`, and the foundation check. Run one gate at a time.
- Read `guidelines/coding.md` and `guidelines/testing.md` whole before you change the script or its tests.

## Return

Return the status, your commits, a one-line check result naming what failed or did not run, and the report's
path. The report holds: for each remark what you changed (file and commit); each check with command and exit code;
for each failing test its result on the base of the correction; **Unread material**; **Searches not found or
unclear** (`none` where nothing); your own-work check; and the line on working copies.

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
