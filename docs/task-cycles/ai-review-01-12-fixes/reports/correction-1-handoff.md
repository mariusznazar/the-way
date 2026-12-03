# Handoff — correction 1 for the human's remarks (task cycle `ai-review-01-12-fixes`)

## Delegation

The person who requested this cycle has delegated the cycle's intermediate choices to the orchestrator. The remarks named below bind. Return your questions to the orchestrator; do not ask a human, do not push, do not edit the request and do not start the next stage.

## Worktree and stage

- Worktree: `the worktree's root`, branch `task/ai-review-01-12-fixes`. The correction starts from the head `bdef356f` (its tree equals that of the reviewed `8d733437`). The target branch `foundations` has not moved, so nothing was merged or renumbered.
- Stage: your method is `task-cycle/change/SKILL.md` of the worktree, variant "a correction for the human's remarks". Read the file the method names for that variant.
- For the foundation entries you change or write, read `task-cycle/skill/foundation_step.md` of the worktree whole, and the `SKILL.md` of an element, at the path that file gives, when you write an entry of that element.

## The remarks

- File of the remarks, word for word as the human's comment gave them: `.runs/task-cycles/ai-review-01-12-fixes/reports/correction-1-remarks.md`. The part "You accept by merging, 2–7 — accepted" asks for no change.
- The remarks name findings by their number in the request's description. The findings in the reviewer's words: the section "Declined to judge" of `reports/review-whole-report.md` (its five lines stand in the description as *Findings outside the task's scope* 1 to 5, in this order: 1 the fault a fix only names, 2 the check that a taken-over walk was walked, 3 the stale copy outside a fix's diff, 4 the pinned process in a product's search, 5 the two agents under no role) and the finding N1 of `reports/review-whole-fix-report.md` (*Minor findings* 1 of the description). Both files are in the record's directory beside this handoff.

## Task

- Frozen task: `.runs/task-cycles/ai-review-01-12-fixes/task.md`. No spec and no plan. The remarks widen the change beyond the task where they say so.

## Answers of the start of the cycle

- Trust boundary: no. Irreversible operation: no. No check was failing before the change.

## What you read

- Decisions, each whole: WAY-406, WAY-420, WAY-407, WAY-408, WAY-161, WAY-162, WAY-289, WAY-287, WAY-263, WAY-419, WAY-135, WAY-136, WAY-229, WAY-260, WAY-294, WAY-11, WAY-25, WAY-33. For an entry you write, select further as the element's `SKILL.md` gives.
- Part map `foundations/part_map.md`: the entries of `task-cycle` and `decisions`. Glossary and invariants as your first handoff (`reports/author-handoff.md`) names them.
- Guidelines, each whole: `guidelines/coding.md` and `guidelines/testing.md`.
- The files you change, as your method gives.

## Working copies

Your directory for working copies stays `.runs/author/` of the worktree. The rule, word for word from `task-cycle/skill/SKILL.md` ("Working copies"):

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

## Record directory

`cycle.md` and the other files of the cycle's record directory `.runs/task-cycles/ai-review-01-12-fixes/` are not yours to read, save the files this handoff names, `task.md`, your own handoffs and your own reports.

## Report

Write your full report of the correction, as your method gives it, to `.runs/task-cycles/ai-review-01-12-fixes/reports/correction-1-report.md`. This file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that a note refusing a subagent's report files leaves open. Return as your answer only your status, your commits, a one-line check result naming what failed or did not run, and the report's path.
