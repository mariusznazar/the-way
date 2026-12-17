# Handoff: the one author

- Delegation: the person who requested this cycle has delegated intermediate choices to the orchestrator. Do not ask the human; send questions back in your report.
- Worktree: the task's worktree (work from its root), branch task/return-accepted-task-to-refinement, base cfe0e8e63988eb3113541e14ee4177e36050af6b.
- Stage and method: read `task-cycle/change/SKILL.md` whole and follow it. Your variant: "the whole change as the one author".
- Boundary: make the whole change of the task, write the foundation entries it carries, commit, and return before any review. Do not push, do not open a request, do not run the whole gate.
- Frozen task (read whole): `.runs/task-cycles/return-accepted-task-to-refinement/task.md` (accepted 2026-12-16; independent task). No spec, no plan.
- Foundation step: read `task-cycle/skill/foundation_step.md` whole; the two rows of *Settlements to record* are yours to write (row 1 a new decision, row 2 a sentence of WAY-153).
- Answers of step 4: trust boundary: no. Operation that cannot be undone: no. Open design choice: none.
- Parts touched: project-level, and decisions (the log).
- Foundation entries to read: decisions WAY-269, WAY-153, WAY-154, WAY-124, WAY-142, WAY-144, WAY-315, WAY-107, WAY-134; in `foundations/part_map.md` the entries project-level and decisions; in `foundations/invariants.md` project-plan-form, project-plan-check, project-plan-state-evidence; the glossary entries of the terms your text uses (`foundations/glossary.md`). The element skill you write an entry with adds its own reading.
- Guidelines: none selected; the change writes no code and no test. If it comes to touch code or a test, read `guidelines/coding.md` / `guidelines/testing.md` and name the reach.
- Files the task names: `project-level/plan/template.md`, `project-level/lead/skill/SKILL.md`, `project-level/task_line.md`. Related passages: `project-level/lead/skill/task_return.md`, `project-level/task/skill/draft.md`.
- Checks: run the focused checks your method gives (at least the test directories that read these texts and the foundation check), each with its command and exit code.
- Your directory for working copies: `.runs/author/`.
- Report path: `.runs/task-cycles/return-accepted-task-to-refinement/reports/author-report.md`. This report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- Do not read `cycle.md` or other files of the record directory that this handoff does not name.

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
