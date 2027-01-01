# Handoff: review of the whole change

The person who requested this cycle delegated the intermediate choices to the orchestrator.

- Worktree under review, work from its root: the task's worktree
- Range: 05c7b2724b8d246d007518ad38d3e955c977fef8..78ffe05ad1725d9d5cea67332ec8b78bcc4e400f
- Method: in the checkout at the base: task-cycle/review/SKILL.md (the checkout at the cycle's process
  pin, which is the base commit; the change under review edits the method, and this review follows
  the method as it stood at the base). A file the method names stands under the same root.
- This is the review of the whole change, of a one-author change without a spec or a plan.
- Frozen task, read whole: task.md
- Author's report: reports/author-report.md
- Start answers: no trust boundary, no operation that cannot be undone.
- You select your own foundation and guidelines by the parts of the change. The repository's
  AGENTS.md and agent-instructions/README.md bind the work.
- Checks limited on this computer, where four other agent sessions run: run only checks that concern
  the change (single test modules or `python -B gate/run_tests.py <directory>`, and
  elements/common/foundation_check.py). The whole gate `python -B gate/run_tests.py` is held back
  from you: CI runs it on the request, and the orchestrator waits for that run. Before each test run
  check that at least 5 GB of memory is free (PowerShell:
  `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB` gives GB).
- Working copies directory: .runs/review-whole/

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

- Do not read cycle.md or other files of the record directory except those this handoff names.
- Write your full report, as your method gives it, to reports/review-whole-report.md . That
  report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), so write it
  as a file. Return the report's first line, a one-line check result and the report's path.
