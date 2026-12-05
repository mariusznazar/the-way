# Handoff — review of correction 1

The request of a task cycle of the-way is open, the human gave remarks on it, and the author of the
change made a correction. You made none of the change or the correction, and you review the
correction with `review-change`. The person who requested this cycle has delegated intermediate
choices to the orchestrator; no answer in this cycle is that person's approval.

- **Worktree:** `the task's worktree` — work only there, from its
  root. It is the-way itself: read its `AGENTS.md` and `agent-instructions/README.md`.
- **Method:** `task-cycle/review/SKILL.md` of the worktree, read whole; a file it names only when
  the step or variant that names it comes. You have no skill tool: a skill named by its name alone
  is read as a file.
- **Remarks, in place of a findings file:** `reports/correction-1-remarks.md`, that is
  `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-remarks.md`. Each remark binds the correction. The items they name stand
  in the section *For you to decide* of the request's description, `.runs/task-cycles/ai-review-05-12-fixes/request.md`, which you may
  read.
- **Range:** `5ed1cbc6..a90723d4` on the task branch `task/ai-review-05-12-fixes`. The tree of
  `5ed1cbc6` equals that of `72341ef9`, the head the earlier reviews of this cycle passed; the whole
  change before it runs from the base `196ddca2`.
- **Task:** `.runs/task-cycles/ai-review-05-12-fixes/task.md`, the frozen copy.
- **The correction's report:** `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-report.md`, with the probe it keeps,
  `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-probe-pipes.py` and `.runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-probe-pipes.txt`. The
  source cases of the task lie in the repository `<the checkout of the repository loop2>`, read with `git -C`.
- **Answers of step 4:** trust boundary: no. Irreversible operation: no.
- **Foundation and guidelines:** select those the correction touches.
- **Working directory for working copies:** `.runs/review-correction-1/`.
- **Report path:** `.runs/task-cycles/ai-review-05-12-fixes/reports/review-correction-1-report.md`, the full report as the method gives
  it. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it),
  so write the file. Return to the orchestrator only what the method asks.
- `cycle.md` and the other files of the record directory are not yours to read unless this handoff
  names them.
- Do not run the-way's whole gate; run the focused checks your review needs.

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
