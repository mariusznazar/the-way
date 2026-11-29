# Handoff — the fix of the Minor findings of the review of the whole change

You are a fresh agent of the cycle's fix, with `task-cycle/change/SKILL.md` (`make-change`), variant "the fix of
a review's findings" (read `task-cycle/change/fix.md` when its step comes). The person who requested this cycle
has delegated intermediate choices to the orchestrator; you never ask a human; send each question to the
orchestrator in your report.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, target branch `foundations`). The fix's range starts at the head `26756f33`.
  Work from its root; read every file from it. Commit by path, English commit messages, as many commits as
  suit (one per kind of change is fine).
- Your directory for working copies: `.runs/fix-whole/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/fix-whole-report.md` (the file is the input of the cycle's
  scripts).
- Files of the record other than those named here are not yours to read.

## What you fix

- The findings file: `.runs/task-cycles/ai-review-28-11-fixes/reports/review-whole-findings.md` — fifteen Minor
  findings of the review of the whole change, in the reviewer's words, each with its place and the reviewer's
  proposed fix. The review passed (no blocking finding), and the cycle fixes all fifteen in one fix (WAY-161).
  Fix each; where you hold one wrong, answer it with evidence in your report instead of changing it.
- The frozen task, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/task.md`; the plan:
  `.runs/task-cycles/ai-review-28-11-fixes/plan.md`. Fixes stay inside the task: change nothing the task does not
  carry, and no wording of a passage the task gives word for word (To do 1, 3, 7) except its wrapping.
- Foundation entries (WAY-148, WAY-120, WAY-136, WAY-295, WAY-337, WAY-339, WAY-404): findings 5, 6, 7, 8 and 15
  change decisions. Follow `elements/decisions/skill/SKILL.md` and `task-cycle/skill/foundation_step.md`
  (read both whole), and `elements/decisions/template.md` where it gives the form of *Verification*. Changes of
  the binding sentences stay as small as the finding asks (finding 15 is a change of one phrase of WAY-339's new
  sentence). A pair of examples you add to a decision (finding 8) makes that entry `the cycle's`: keep each added
  pair word for word in your report, for the description to quote. WAY-337's *Rationale* (finding 7) and the
  *Verification* clauses are non-binding text. A decision's binding sentences stay within the limits
  (`elements/common/foundation_check.py` reports them): WAY-339 stands near the limit.
- Finding 13: choose the smaller of the reviewer's two ways (a `—` row in the image, or a sentence in the
  section's text) and say which and why in your report.
- Finding 9: the script `task-cycle/handoff_rows_check.py` — fix both parts, with tests written first that fail
  on the current code (`task-cycle/test_handoff_rows_check.py`); where a handoff holds more than one
  `### Slice ` section, read every one of them (the reviewer proposes also exit 2; choose one and say which).
- Checks to run: the tests of each file you change (the test file of the script; `process-audit/test_record_items.py`
  and the two test files of slices 7 and 8 where you change them), `python -B gate/run_tests.py task-cycle`,
  `python -B gate/run_tests.py process-audit`, `python -B gate/run_tests.py agent-instructions` and
  `python -B gate/run_tests.py product-guidelines` where you change files they check,
  `python -B elements/common/foundation_check.py` (without the switch; exit 0). Do not run two of the gates at the
  same time on the machine (an earlier run failed once from the load).
- Read `guidelines/coding.md` and `guidelines/testing.md` whole before you change code or a test.

## Return

Return the status, your commits, a one-line check result naming what failed or did not run, and the report's
path. The report holds, for each finding number 1–15, what you changed (file and commit) or why you hold it wrong;
each check with its command and exit code; for each failing test its result on the base of your fix; the pairs of
examples you added; **Unread material**; **Searches not found or unclear** (`none` where nothing); your own-work
check; and the line on working copies.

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
