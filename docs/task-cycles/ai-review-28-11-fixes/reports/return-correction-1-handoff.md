# Handoff — the return step of correction 1

You take the return step again, for correction 1 only, with `make-change` (`task-cycle/change/SKILL.md`, read
whole; take none of the variant rows), following `task-cycle/skill/return_step.md` and
`task-cycle/skill/foundation_step.md` (both read whole). The person who requested this cycle has delegated
intermediate choices to the orchestrator; you never ask a human.

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`), head `4672bacf`. Commit by path, English messages. Your directory for working
  copies: `.runs/return-correction-1/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/return-correction-1-report.md`.
- What to compare: the correction's range `16f4bb0d..4672bacf` (`git diff 16f4bb0d..4672bacf`): the block of
  `task-cycle/handoff_rows_check.py`, the `decision:` lines of WAY-148 in `task-cycle/test_handoff_rows_check.py`,
  one sentence in `task-cycle/skill/correction.md` and one in `task-cycle/skill/SKILL.md`. The human's remarks:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/correction-1-remarks.md`; the correction's report:
  `.../reports/correction-1-report.md`.
- Compare with the code, each entry whole: WAY-148 (its paragraph on the block and its *Verification* `tests:`
  clause), WAY-337 (the sentence on which messages name the round's file and the *Rationale*), WAY-404 and WAY-12
  where they bear on it; the part map entry of `task-cycle`. Your own one search of the foundation by the words
  the change adds: `remarks`, `correction-<n>-remarks`, `indented`, `block_end`. Correct in the same change
  whatever no longer matches (no binding sentence of WAY-337 changes: the task names it unchanged — say in your
  report whether its binding sentence now reads true of a correction's messages, which name the remarks file in
  place of a findings file). Run `python -B elements/common/foundation_check.py` (without the switch; exit 0
  required) after each correction. You write no code of the change and run no gate.
- Return the status, your commits (`none` where nothing changed), a one-line check result, and the report's
  path; the report gives the fields of the record's *Return step* (*Foundation compared with code*, *Decisions
  written or changed*, *Invariants*, *Environment facts*, *Glossary terms*, *Part-map changes*, *Projected
  entries*, *Rows of Settlements to record written*), each check with command and exit code, **Unread
  material**, **Searches not found or unclear** (`none` where nothing) and the line on working copies.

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
