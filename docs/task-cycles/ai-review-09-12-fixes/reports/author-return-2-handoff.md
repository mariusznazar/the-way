# Handoff — the return step (the one author, resumed)

You are the one author of this change, resumed to repeat the return step after correction 1 (step 11 of the task cycle; the correction changes a decision, so it is repeated). The
person who requested the cycle has delegated intermediate choices to the orchestrator; no answer you
get is that person's approval.

## Where you work

- The worktree and the root of every path below: `the task's worktree`,
  branch `task/ai-review-09-12-fixes`; head you start from: `d741a1d6`. Your directory for working
  copies: `.runs/author/`.
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/author-return-2-report.md`. The report
  file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that the
  refusal of a write of a file whose name starts with `report` leaves open; if the harness refuses it
  all the same, return the report whole.
- Other files of `.runs/task-cycles/ai-review-09-12-fixes/` are not yours, except this handoff, the
  frozen task (`task.md`) and your own reports.

## Method

Read `task-cycle/skill/return_step.md` whole and follow it. It sends you, for entries, to
`task-cycle/change/SKILL.md` section 1 (WAY-420) and, for an entry of an element, to that element's
`SKILL.md` only when you write one. The change is the commits `1c4e3df4..d741a1d6`: `b347b850` and its fix `233eaec5` (both reviewed, `PASS`), and correction 1, `d741a1d6`, made for the human's remarks (`reports/correction-1-remarks.md`, reviewed: `PASS d741a1d6`), which rewords WAY-33 and two places that state the same rule (`elements/common/way_of_working.md`, `agent-instructions/README.md`). Your earlier return report found nothing to correct on the first two; compare again what the correction changed.

## What to compare

The change now changes one decision, WAY-33 (the sentence on who repeats the search), and adds no code. Compare with the files of the repository, as the
return step gives: the entries the task names (*Decisions in play*: WAY-420; also WAY-33 and the
part-map entry `task-cycle`), the entries your own search finds, and the part map of the touched part,
and correct what no longer matches in this change. The rows of *Settlements to record* of the frozen
task (rows 1 and 2) go to two skill files; say where each was written, as the record's *Return step*
asks: row 1 `task-cycle/change/SKILL.md`, row 2 `task-cycle/review/SKILL.md`, no foundation entry.

Compare WAY-33 as reworded, the decisions and invariants that derive from it or name it, the glossary, and the part map, with the code and the files of the repository; where a place still states the old rule ("the search is not repeated before the merge") or contradicts the new sentence, correct it in this change. The return step writes no invariant and no new decision.

Report, as the method gives its report: the entries compared and what no longer matched, Decisions /
Invariants / Environment facts / Glossary terms / Part-map changes / Projected entries written (each
`none` where none), the rows of *Settlements to record* and the place each went to, **Defects left
uncorrected**, **Unread material**, **Searches not found or unclear**, and **Other places that state what
changed**.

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

Do not run the product's gate and do not open a request. If you commit anything, commit by path and
return the range of your commits; if you commit nothing, say so. Return your status, commits, a
one-line check result and the report path.
