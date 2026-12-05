# Handoff — review of the fix (the reviewer of the whole change, resumed)

The author fixed the findings of your review. You review that fix once, with `review-change`.

- **Worktree:** `the task's worktree`.
- **Method:** `task-cycle/review/SKILL.md` of the worktree, with the file it names for the review of
  a fix when you come to it.
- **Range:** `41a80339..72341ef9`, the fix's range from the head you reviewed.
- **Findings file:** `reports/review-whole-findings.md`, that is
  `.runs/task-cycles/ai-review-05-12-fixes/reports/review-whole-findings.md`.
- **Fix report:** `.runs/task-cycles/ai-review-05-12-fixes/reports/author-fix-report.md`, with the probe it keeps,
  `.runs/task-cycles/ai-review-05-12-fixes/reports/author-fix-probe-forms.py` and `.runs/task-cycles/ai-review-05-12-fixes/reports/author-fix-probe-forms.txt`.
- **Your first report:** `.runs/task-cycles/ai-review-05-12-fixes/reports/review-whole-report.md`. **Task:** `.runs/task-cycles/ai-review-05-12-fixes/task.md`. The author's
  first report `.runs/task-cycles/ai-review-05-12-fixes/reports/author-report.md` stays yours to read.
- **Stage and boundary:** one review of the fix; you change no file of the change.
- **Working directory for working copies:** `.runs/review-whole/`.
- **Report path:** `.runs/task-cycles/ai-review-05-12-fixes/reports/review-fix-report.md`, the full report as the method gives it. The
  report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write
  the file. Return to the orchestrator only what the method asks.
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
