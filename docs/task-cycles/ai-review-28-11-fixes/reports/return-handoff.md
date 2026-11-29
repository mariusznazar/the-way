# Handoff — the return step

You take the return step (step 11 of the cycle) of a task cycle of the-way, with `make-change`
(`task-cycle/change/SKILL.md`, in the worktree, read whole). Your stage is neither a slice nor a fix: take none of
the variant rows; follow `task-cycle/skill/return_step.md` (read whole) and, since the return step writes as the
foundation step writes, `task-cycle/skill/foundation_step.md` (read whole) and the `SKILL.md` of an element
(`elements/decisions/skill/SKILL.md`, `elements/glossary/skill/SKILL.md`, `elements/part-map/skill/SKILL.md`) when
you write or correct an entry of that element. The person who requested this cycle has delegated intermediate
choices to the orchestrator; you never ask a human.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, target branch `foundations`), head `744e8b98`. Work from its root; commit by path,
  English messages.
- Your directory for working copies: `.runs/return/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/return-report.md` (the file is the input of the cycle's scripts).
- Files of the record other than those named here are not yours to read.

## What you compare

- The change: `git diff 6ed3cb36..744e8b98` — the foundation entries (`c6066e61`), eight slices and two fixes.
- The task, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/task.md` (its *Settlements to record*:
  seven rows; its *Decisions in play*). The plan: `.runs/task-cycles/ai-review-28-11-fixes/plan.md`
  (*Foundation entries* and *Choices*).
- The reports that say what the entries are: `.runs/task-cycles/ai-review-28-11-fixes/reports/foundation-report.md`
  (the entries written, their marks and the pair added to WAY-419) and `.../reports/fix-whole-report.md` (the
  entries changed after the review: WAY-148, WAY-120, WAY-136, WAY-295, WAY-337, WAY-339, WAY-404 and the pairs
  added to WAY-120, WAY-136, WAY-295).
- The entries to compare with the code, each whole: WAY-148, WAY-419, WAY-404, WAY-295, WAY-287, WAY-339, WAY-120,
  WAY-136, WAY-337, WAY-363/WAY-364 (the decision WAY-419 narrows), and the part map entries of `task-cycle`,
  `process-audit` and `elements-common` (`foundations/part_map.md`; the slice 6 commit added `process-audit` to
  the dependencies of `task-cycle`: check the part map's descriptions against the new scripts
  `task-cycle/handoff_rows_check.py` and `task-cycle/record_form_check.py`). Then your own one search of the whole
  foundation by the names and words the code adds: `handoff_rows_check`, `record_form_check`, `spec-findings`,
  the form `spec` of a *Review rounds* sub-item, the per-repository tables of the audit, the creation of the output
  directory of `decision_index.py` (including every place in `elements/common/way_of_working.md` and the skills
  that tell an agent to make the directory first).
- Correct in the same change whatever no longer matches. Do not change what the review of the whole change and its
  fix settled; the remaining Minor findings of the review of the fix (the block of `handoff_rows_check.py` ended by
  an indented list; the quotations of WAY-148's `decision:` lines) are not yours.
- You write no code of the change and run no gate. Run `python -B elements/common/foundation_check.py` (without the
  switch) after each correction; exit 0 is required.

## Return

Return the status, your commits (`none` where you changed nothing), a one-line check result naming what failed or
did not run, and the report's path. The report gives, as `task-cycle/record_template.md` ("Return step") lists
them: *Foundation compared with code*, *Decisions written or changed*, *Invariants written or changed*,
*Environment facts*, *Glossary terms*, *Part-map changes*, *Projected entries written whole or in part*, *Rows of
Settlements to record written* (row number and identifier, or the place for a row that goes elsewhere); each
check with its command and exit code; **Unread material**; **Searches not found or unclear** (`none` where
nothing); and the line on working copies.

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
