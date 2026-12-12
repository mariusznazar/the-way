# Handoff — the one author, resumed for the fix

## Delegation

As in `author-handoff.md`: Mariusz delegated the intermediate choices to the orchestrator; the human
judges the request.

## Where you work

Worktree the task's worktree, branch `task/audit-12-12-fixes`, head
`5306a5fdfdfef46131e6fd3bab9c7c4c182083ee`. Commit your fix there. Do not push.

## Your stage

Method: `task-cycle/change/SKILL.md`. Your variant: **the fix of a review's findings**. Read a file it
names only when the step or variant that names it comes (`task-cycle/change/fix.md` comes for you).

The review of the whole change passed. Fix the Minor findings in
`.runs/task-cycles/audit-12-12-fixes/reports/review-whole-findings.md`; answer with evidence any you
hold wrong. The fix's range runs from `5306a5fd`.

Do not run the whole gate; the orchestrator or CI runs it. Focused checks are yours.

## Task, selection and answers

As in `author-handoff.md`: the frozen task `.runs/task-cycles/audit-12-12-fixes/task.md`, the trust
boundary (yes), the decisions, invariants and guidelines it names. For finding 2 read WAY-339 as it
stands at the head; for finding 1, the decision WAY-405 and `task-cycle/record_template.md`.

## Working copies

Your directory: `.runs/author/` under the worktree, by the rule `author-handoff.md` copies word for
word.

## Report

Write your full report to
`docs/task-cycles/audit-12-12-fixes/reports/author-fix-report.md`
and return your status, commits, a one-line check result and that path. The report file is the input
of the cycle's scripts, so write it as a file.
