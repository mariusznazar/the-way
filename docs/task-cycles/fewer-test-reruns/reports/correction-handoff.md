# Handoff: correction 1

You are the author of the change, resumed. Your first handoff (`reports/author-handoff.md`) still holds:
the worktree, the frozen task, the working copies rule and the rule on running tests.

- Method: `task-cycle/change/SKILL.md`. Your variant: "a correction for the human's remarks".
- Remarks, binding: `reports/correction-1-remarks.md` (in `.runs/task-cycles/fewer-test-reruns/`). The
  remarks name two items of the request's description, `request.md` in the same directory: its items 1
  and 2 under *Fix or let through*, which you may read.
- Start of the correction's range: `7ee877981bb1d4e6e3aac85a20efd48679d7b0e0`.
- The frozen task's *Context* left `task-cycle/plan/` and `task-cycle/skill/planning.md` to another task.
  The second remark prevails: that task is merged (pull request 194) and its text is on your base.
- The-way has no walk through a running product (WAY-437).
- Working copies directory: `.runs/author/`.
- Report path: `.runs/task-cycles/fewer-test-reruns/reports/correction-1-report.md`, written as a file,
  since `task-cycle/remarks_check.py` reads it.
- Commit the correction, run the affected checks. Do not push.
