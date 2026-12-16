# Handoff — the one author

The person who requested this task cycle delegated intermediate choices to the orchestrator. Nothing here is that person's approval.

- **Worktree (work from its root):** the task's worktree, branch `task/comments-duplicates-rejected-data`, base `58f27efd`.
- **Method:** `task-cycle/change/SKILL.md`, variant "the whole change as the one author". Read it whole; read a file it names only when the step that names it comes.
- **Foundation step:** `task-cycle/skill/foundation_step.md`; read it whole, and the `SKILL.md` of an element at the path it gives when you write an entry of that element.
- **Stage and boundary:** the whole change with its foundation entries, committed on the branch; return before review. Push nothing, open no request, do not run the whole gate (`gate/run_tests.py` with no directory); focused checks are yours.
- **Frozen task (read whole):** `.runs/task-cycles/comments-duplicates-rejected-data/task.md` (accepted 2026-12-16). Its *To do*, *Questions to settle* and *Settlements to record* bind. It names files in a private vault; you need none of them.
- **Start answers:** trust boundary — yes, `task-cycle/cycle_measures.py` and `task-cycle/gate_times.py`: you change their comments and docstrings only, no behaviour. Irreversible operation — no. No spec; no open design choice.
- **Files under the report's commits:** commit messages are in English, files are added by path (never `git add -A` or `.`).
- **Your directory for working copies:** `.runs/author/`.
- **Report path:** `.runs/task-cycles/comments-duplicates-rejected-data/reports/author-report.md`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file; return only your status, commits, a one-line check result and that path.
- Do not read `cycle.md` or any other file of the record directory but this handoff and `task.md`.

## Foundation to read

Decisions (read by `foundations/decisions.md`, each whole): WAY-420, WAY-235, WAY-360, WAY-379, WAY-392, WAY-168, WAY-173, WAY-198, WAY-02, WAY-13 (the task's *Decisions in play*); and WAY-05, WAY-07, WAY-21, WAY-114, WAY-172, WAY-199, WAY-251, WAY-312, WAY-365, WAY-385, WAY-386, WAY-387, WAY-388, WAY-389, WAY-390, WAY-391, WAY-394, WAY-418. Select further ones for an entry you write as the element's skill gives. New decisions take the next free numbers (the log holds WAY-422 last).

Invariants of `foundations/invariants.md`: ruff-blocking-rules, formatter-layout, function-and-file-size, skill-entry-points, tracked-file-private-paths, elements-pending-marker, skill-rule-source, command-runner-passes-exit-code, repository-changer-acts-only-when-told, generator-writes-only-with-write, shared-module-import-runs-nothing, cycle-measures-refuses-nested-line, gate-times-refuses-impossible-entry.

Part map (`foundations/part_map.md`): product-guidelines, task-cycle, elements-common, agent-instructions, relation-model, decisions.

Task-cycle texts that may state the rule of copies (the settlement row 3 and *To do* 4): `task-cycle/change/SKILL.md`, `task-cycle/change/slice.md`, `task-cycle/change/fix.md`, `task-cycle/skill/planning.md`, `task-cycle/skill/correction.md`, `task-cycle/skill/SKILL.md`.

## Guidelines to read, each whole

`guidelines/coding.md`, `guidelines/coding-check.md`, `guidelines/coding-measuring-report.md`, `guidelines/coding-generator.md`, `guidelines/coding-repository-changer.md`, `guidelines/coding-command-runner.md`, `guidelines/coding-shared-module.md`, `guidelines/testing.md`.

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

