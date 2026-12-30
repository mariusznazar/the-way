# Handoff — author: the whole change as the one author

You are the one author of this change (stage `make-change`, variant "the whole change as the one author"). The person who requested the cycle delegated intermediate choices to the cycle.

- Worktree (work from its root): the root of the task's worktree
- Branch: task/unread-material-decisions, base d1746f451396b8a38e49c22eb75156fcd703d8ed
- Method: `task-cycle/change/SKILL.md` in the worktree; foundation step: `task-cycle/skill/foundation_step.md`, the decision by `elements/decisions/skill/SKILL.md`
- Frozen task (read it whole): .runs/task-cycles/unread-material-decisions/task.md
- Answers at the start: trust boundary: no. Irreversible operation: no. No open design choice, no spec, no plan.
- Your directory for working copies: .runs/author/
- Report: .runs/task-cycles/unread-material-decisions/reports/author-report.md — it is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it). Do not read cycle.md or other files of the record beyond those named here.

## Read
- Guidelines, each whole: guidelines/coding.md, guidelines/coding-check.md, guidelines/testing.md, guidelines/prose.md
- Decisions (elements/common/way_of_working.md, "Reading the foundation", gives how to open one): WAY-148, WAY-160, WAY-164, WAY-260, WAY-294, WAY-288, WAY-344, WAY-437, WAY-439, WAY-38, WAY-89, WAY-420
- Invariants (foundations/invariants.md): script-language, script-imports, script-subprocesses, cross-part-imports, ruff-blocking-rules, formatter-layout, function-and-file-size, tracked-file-private-paths, repository-file-location, test-method-citation, return-step-record, derived-file-content
- foundations/part_map.md: the parts task-cycle, decisions, agent-instructions
- Code: task-cycle/remarks_check.py and task-cycle/test_remarks_check.py (the model of the new script), task-cycle/record_template.md, task-cycle/request_check.py and its tests

## Limits on this machine (from the person who started the cycle)
- Run only the tests your change touches, file by file (`python -B -m unittest`), or a directory with `--jobs 2`. Never the whole gate: CI runs it on the pull request.
- Two other deployments run beside this one: before every test run check that at least 5 GB of memory is free (PowerShell: `[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)`). If less, wait in a loop that checks again.
- Wait for a long command with a loop that checks for its result, not with one fixed sleep.
- Do not push. Commit by path, commit messages in English.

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

## For the real run of the new script (WAY-437)
Cycle records are not in the final tree; take one from history (the commit that adds it, e.g. bceb98ab) into your working directory.
