# Handoff — author

You are the one author of this change in a task cycle of the-way. The person who requested the cycle delegated intermediate choices to the orchestrator; never present a choice as that person's approval.

- Worktree (work from its root): the task's worktree, branch task/project-closing-fixes, base d4770acb27daaa8365a165ec0531e5fe6bb3c9e4.
- Method: task-cycle/change/SKILL.md — variant "the whole change as the one author". The change includes the foundation step (task-cycle/skill/foundation_step.md) with the code. Stop before review.
- Frozen task, read whole: .runs/task-cycles/project-closing-fixes/task.md. There is no spec and no plan.
- Report path: .runs/task-cycles/project-closing-fixes/reports/author-report.md. The report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), the case the note about report files leaves open.
- Your directory for working copies: .runs/author/.
- cycle.md and the other files of the record's directory are not yours to read, save task.md and this handoff.

## Answers at start

- Trust boundary: yes, project-level/plan_state.py reads text it does not control (records, frozen copies, plans, git output). The review checks crafted input there.
- Irreversible operation: none.
- No open design choice: *Questions to settle* and *Settlements to record* of the task settle the choices.
- Compared with the task's commit 6f52d5af: plan_state.py, its tests, closure.md, task-cycle/skill/SKILL.md, record_template.md, WAY-153, WAY-308, WAY-411–415 and the invariant project-plan-state-evidence are unchanged. WAY-414 is still in the log, so item 9 names all five numbers. A foundation entry you edit or write takes the *Verification* form that elements/decisions/template.md now gives.

## What to read

- Decisions (foundations/decisions.md): WAY-153, WAY-308, WAY-309, WAY-411, WAY-412, WAY-413, WAY-414, WAY-415, WAY-118, WAY-142, WAY-147.
- Invariants (foundations/invariants.md): project-plan-state-evidence, project-plan-state-subprocesses.
- foundations/part_map.md: the parts project-level, task-cycle and decisions, and the surface project-plan-state-command.
- Guidelines, each whole: guidelines/coding.md, guidelines/coding-check.md, guidelines/testing.md, guidelines/prose.md.

## The measurement of the acceptance criteria

- loop2's plans and definitions: the folder of loop2's notes:  (files the plan of project {2,3,4} of loop2, the definition of project {2,3,4} of loop2 and what they link). Never change an original. Copy what the measurement needs into .runs/author/, keeping the relative layout the links need.
- Product repository: clone https://github.com/mariusznazar/loop2.git into .runs/author/ and give the script the clone, so that its fetch changes no checkout of the human. Do not write anything to GitHub; reading a pull request with `gh pr view` is allowed.
- Report the counts per plan and, for each confirmation, the record and the pull request you checked by hand, as the criteria give. The report and the commits of the-way may be public: name no absolute path and no note link of the author's notes in any committed file, tests included. Test fixtures are invented, not copied from loop2's notes.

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

## Questions

Return `questions` to the orchestrator for what you cannot settle from the task, its sources, the foundation and the code. Do not contact other sessions. A run you stop as unfinished 30 minutes after it started is reported so. Do not run the whole gate; run the tests of the directories you touch.
