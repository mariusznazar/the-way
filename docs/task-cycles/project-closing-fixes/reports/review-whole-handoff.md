# Handoff — reviewer of the whole change

The person who requested this task cycle of the-way delegated intermediate choices to the orchestrator; never present a choice as that person's approval.

- Worktree (work from its root): the task's worktree, branch task/project-closing-fixes.
- Method: task-cycle/review/SKILL.md, the review of the whole change.
- Range to review: 422a5664..b9a53266. 422a5664 is origin/foundations, merged into the branch after the author's one commit 29ed24f5 (author's base d4770acb). The merge had no conflict. Judge also whether the two sides still hold together: the merged commits change foundations/decisions.md, task-cycle/skill/SKILL.md, the decisions template and other texts.
- Frozen task, read whole: .runs/task-cycles/project-closing-fixes/task.md. No spec, no plan.
- Author's report: .runs/task-cycles/project-closing-fixes/reports/author-report.md, with author-confirmations.txt, author-measure.sh and author-check-confirmations.py beside it.
- Trust boundary: yes, project-level/plan_state.py. Check crafted input there (record text, frozen task copies, plan files, git output). No irreversible operation.
- Report path: .runs/task-cycles/project-closing-fixes/reports/review-whole-report.md. The report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), the case the note about report files leaves open.
- Your directory for working copies: .runs/review-whole/. For a measurement again, clone https://github.com/mariusznazar/loop2.git there; plans and definitions of loop2 lie in the folder of loop2's notes:  — never change an original, write nothing to GitHub.
- cycle.md and the other files of the record's directory are not yours to read, save those named here.
- The task's *Questions to settle* and *Settlements to record* settle the choices; no open design choice was found at the start.

## Working copies

The paragraph below is copied from the cycle's skill.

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
