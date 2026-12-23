# Handoff - the one author

**Delegation.** The person who requested this cycle has delegated intermediate choices to the orchestrator. No go-ahead you get is that person's approval.

**Worktree.** the task's worktree, branch `task/misleading-sentences`, base `d4770acb` (foundations). Work from its root. Commit on this branch, by path. Do not push.

**Method.** `task-cycle/change/SKILL.md` in this worktree, read whole. You make **the whole change as the one author**. You also write the entries the task carries, as `task-cycle/skill/foundation_step.md` gives; read it whole. You have no skill tool: a skill a method names is the `SKILL.md` you read as a file.

**Stage and boundary.** The change, its foundation entries and its commits. You return before review. You do not run the whole gate (`gate/run_tests.py` without a directory); run the tests of the directories your change reaches.

**Task.** Frozen copy: `.runs/task-cycles/misleading-sentences/task.md`. Read it whole. No spec, no plan. To do item 17 was added after the task was accepted, by the day advisor in the name of the task's owner; it binds like the other items.

**Answers of the start.** Trust boundary: no. Irreversible operation: no.

**The task against the merged state** (its *Context* asks for this; #183-#185 merged since its quotes were taken):
- The sentences *Decisions in play* quotes stand unchanged in the log, and the places *To do* names still exist, at lines that may have moved.
- A decision you alter takes the form of *Verification* that the template of decisions now gives, without a description of tests; WAY-300 still has a clause `tests:`.
- `task-cycle/review/SKILL.md` and `task-cycle/review/whole_change.md` gained text on parts of binding sentences (WAY-419).
- Compare the wording of To do 16 with what `elements/decisions/template.md`, `task-cycle/skill/return_step.md` and WAY-419 now say.
- Read WAY-30 and WAY-113 whole before you change them.
- The task gives no other rule to add or remove than those of *To do* (its acceptance criterion).

**Foundation entries to read** (each whole, from `foundations/decisions.md` unless named otherwise): WAY-05, WAY-07, WAY-09, WAY-27, WAY-30, WAY-33, WAY-34, WAY-100, WAY-102, WAY-113, WAY-114, WAY-134, WAY-138, WAY-174, WAY-300, WAY-361, WAY-364, WAY-403, WAY-419; the invariant `return-step-record` in `foundations/invariants.md`. Read the binding sentences you need of WAY-11, WAY-44, WAY-123, WAY-140, WAY-150, WAY-168, WAY-227, WAY-229, WAY-287, WAY-402, WAY-431 to WAY-434. Where you write an entry by an element's `SKILL.md`, that file selects the further reading.

**Guideline files** (each whole): `guidelines/prose.md`; `guidelines/testing.md` and `guidelines/coding.md` before you change a test or a script.

**Working copies.** An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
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

Your directory for working copies: `.runs/author/`.

**Not yours to read.** `cycle.md` and the other files of `.runs/task-cycles/misleading-sentences/`, save `task.md`, this handoff and your report.

**Report.** Write it to `.runs/task-cycles/misleading-sentences/reports/author-report.md`, in the form `task-cycle/change/SKILL.md` gives. The file is the input of the cycle's script `task-cycle/remarks_check.py`, so it must be a file; return to me only the status, the commits, a one-line check result and the report's path. A run of a check that has not finished 30 minutes after its start is stopped and reported as unfinished.
