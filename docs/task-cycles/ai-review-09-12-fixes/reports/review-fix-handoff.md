# Handoff — the review of the fix (the same reviewer, resumed)

You are the reviewer of the whole change, resumed to review one fix once. You did not make the change
or the fix. The person who requested the cycle has delegated intermediate choices to the orchestrator;
no go-ahead you get is that person's approval.

## Where you work

- The worktree: `the task's worktree`. Your directory for working
  copies: `.runs/review-whole/` (as before; make a new one only if you need it, and remove it).
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/review-fix-report.md`. Its first line is
  `PASS <sha>` or `FAIL <sha>`. The report file is the input of the cycle's scripts
  (`task-cycle/remarks_check.py` reads it), the case that the refusal of a write of a file whose name
  starts with `report` leaves open; if the harness refuses it all the same, return the report whole.
- Other files of `.runs/task-cycles/ai-review-09-12-fixes/` are not yours, except this handoff, the
  frozen task, the findings file, the fix report and your own earlier report.

## Method

`task-cycle/review/SKILL.md`, the review of a fix: read `task-cycle/review/fix.md` and follow it: what
you read and what bounds the review.

## What you review

- Range of the fix: `b347b850..233eaec5` (`git rev-parse HEAD` must give
  `233eaec5`; compute the diff yourself). One commit, two files.
- The findings the fix answers: `reports/review-whole-findings.md` (full path
  `.runs/task-cycles/ai-review-09-12-fixes/reports/review-whole-findings.md`), the Minor findings M1
  and M2 of your review of the whole change, cut in your words.
- The fix report: `.runs/task-cycles/ai-review-09-12-fixes/reports/author-fix-report.md`, a set of
  claims to verify. M2 is answered there and not by the commit.
- The frozen task: `.runs/task-cycles/ai-review-09-12-fixes/task.md`.
- The out-of-scope finding O1 (WAY-33) is not fixed by design. Only a new Critical or Important
  finding in the fix fails this review (the fix is of Minor findings alone); a Minor one that remains
  or is new does not block.

## Working copies (word for word from `task-cycle/skill/SKILL.md`)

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

## Boundary

Read-only on the repository; commit nothing. Return the report's first line, your checks and the report path.
