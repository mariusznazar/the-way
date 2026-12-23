# Handoff — fix of the review's findings

You are resumed as the author of this change. The person who requested the cycle delegated intermediate choices to the orchestrator; never present a choice as that person's approval.

- Worktree (work from its root): the task's worktree, branch task/project-closing-fixes.
- Method: task-cycle/change/SKILL.md — variant "the fix of a review's findings".
- Findings file: reports/review-whole-findings.md, in the record's directory .runs/task-cycles/project-closing-fixes/. The probes it names lie beside it.
- The fix's range starts at b9a53266 (your commit 29ed24f5 plus a merge of origin/foundations 422a5664, which you did not make and which had no conflict).
- Frozen task: .runs/task-cycles/project-closing-fixes/task.md. No spec, no plan.
- Report path: .runs/task-cycles/project-closing-fixes/reports/fix-report.md. The report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), the case the note about report files leaves open.
- Your directory for working copies: .runs/author/, under the same rule of working copies as in your first handoff.
- cycle.md and the other files of the record's directory are not yours to read, save those named here.

## On finding 2

Item 8 of the task asks for the section before `## Approval record` under a `###` heading. A place at the end of an earlier section keeps both of those words. Choose a section where the added text is read by no script as something else (project-level/plan_check.py numbers the list items of `In scope`; project-level/readiness_check.py reads several sections), check the choice with `--before-approval` and with plan_check on a copy or a fixture, and name the choice in your report.

Run the tests of the directories you touch, not the whole gate.
