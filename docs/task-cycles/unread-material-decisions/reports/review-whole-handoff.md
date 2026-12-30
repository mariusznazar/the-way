# Handoff — review of the whole change

You review a change you did not make (`task-cycle/review/SKILL.md` in the worktree). The person who requested the cycle delegated intermediate choices to the cycle.

- Worktree (work from its root): the root of the task's worktree
- Range to review: d1746f451396b8a38e49c22eb75156fcd703d8ed..b2ca6b4e (branch task/unread-material-decisions)
- Frozen task (read it whole): .runs/task-cycles/unread-material-decisions/task.md
- Author's report: .runs/task-cycles/unread-material-decisions/reports/author-report.md
- One author without a plan; no spec. Trust boundary: no. Irreversible operation: no.
- Select your own foundation and guidelines by the parts of the change.
- Your directory for working copies: .runs/review-whole/
- Report: .runs/task-cycles/unread-material-decisions/reports/review-whole-report.md — it is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it). Do not read cycle.md or other files of the record beyond those named here.

## Limits on the checks to run (from the person who started the cycle)
- Run only tests the change touches, file by file (`python -B -m unittest`), or a directory with `--jobs 2`.
- Held back: the whole gate (`python -B gate/run_tests.py`). CI runs it on the pull request, on Linux and Windows, after the request opens, and the orchestrator waits for its result. Any other check the product gives you that you do not run, list as not run with the reason.
- Two other deployments run on this machine: before every test run check that at least 5 GB of memory is free (PowerShell: `[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)`); if less, wait in a loop that checks again. Wait for a long command with a loop, not one fixed sleep.
- Do not push.

## Working copies (word for word from the cycle's skill)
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

