# Handoff — the one author

The person who requested this cycle delegated intermediate choices to the orchestrator; no answer of the orchestrator is that person's approval.

- Worktree: `the task's worktree` — work from its root; branch `task/cycle-small-fixes`, base `41f4444b`. The main checkout `the main checkout` is used by another session: do not switch its branch or write in it.
- Method: `task-cycle/change/SKILL.md`, variant "the whole change as the one author". Also read `task-cycle/skill/foundation_step.md`, since you write the foundation entries with your code.
- Stage and boundary: make the whole change of the frozen task, commit it on the task branch and return before review. Do not push, do not open a request, do not run the product's gate.
- Frozen task: `.runs/task-cycles/cycle-small-fixes/task.md` (accepted 2026-12-26). Read it whole. No spec, no plan.
- Answers at start: no trust boundary, no irreversible operation, no open design choice. The texts in the task's code blocks are accepted: take them word for word, breaking lines as the neighbouring text does. Where an accepted text and a guideline of prose differ, the accepted text holds.
- Foundation entries to read, selected for you: WAY-213, WAY-255, WAY-421, WAY-429 (the task changes these four), WAY-148, WAY-420, WAY-160, WAY-401, WAY-150, WAY-365, WAY-385, WAY-05, WAY-33, WAY-430 to WAY-434; invariants `function-and-file-size`, `ruff-blocking-rules`, `formatter-layout`; further entries as "Reading the foundation" reaches them through the parts task-cycle, product-guidelines and decisions.
- Guideline files, each whole: `guidelines/coding.md`, `guidelines/coding-check.md`, `guidelines/testing.md`, `guidelines/prose.md`.
- Heavy tests: another cycle (of a different product) runs on this machine. Before you run the tests of a whole directory, check that at least 5 GB of memory is free (PowerShell: `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB`); wait if not.
- Places of the 30 minutes: the task's item 1 lists places; search for others that state the same and treat them as your method gives (`task-cycle/record_template.md` mentions "stopped after 30").
- Directory for your working copies: `.runs/author/`.
- Report: write it to `.runs/task-cycles/cycle-small-fixes/reports/author-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so a note that subagents should not write report files does not reach it.
- `cycle.md` and the other files of the record's directory are not yours to read, except the files this handoff names.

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
