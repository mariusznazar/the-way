# Handoff — the one author

**Delegation.** The person who requested this task cycle has delegated intermediate choices to the orchestrator. Ask your questions of the orchestrator by returning them; never label an answer as the user's approval.

**Worktree.** `the task's worktree`, branch `task/review-reports-copies-and-comments`, base `f9f03314`. Work from this root only. The product is the-way itself: read its `AGENTS.md`; `agent-instructions/README.md` gives the integration route.

**Stage and method.** Read `task-cycle/change/SKILL.md` of the worktree whole; your variant is "the whole change as the one author". You make the code, its tests and the foundation entries (the foundation step), and you return before review. You do not open a request, push or merge. Commit your work on the task branch.

**Task.** Frozen copy: `.runs/task-cycles/review-reports-copies-and-comments/task.md` (approved, `updated: 2026-12-16`). Read it whole. Its six items and its two rows of *Settlements to record* are all yours.

**Answers at start.**
- Trust boundary: yes — the part map names among others `task-cycle/gate_times.py`, `task-cycle/markdown_cell.py`, `task-cycle/cycle_stages.py`, `project-level/plan_state.py` and `process-audit/audit_count.py`. A merged function that prints text from input the script does not control keeps its behaviour on crafted input.
- Irreversible operation: no.
- No spec and no plan. Where the merged code of item 3 goes is your choice of how; respect the *Depends on* of the part map and the invariants, and write the part-map line the change needs.

**Checks failing on the base.** None.

**Foundation entries to read, each whole** (`foundations/decisions.md`): WAY-363, WAY-161, WAY-168, WAY-420, WAY-424. In `foundations/invariants.md`: `script-imports`, `cross-part-imports`, `function-and-file-size`, `shared-module-import-runs-nothing`, the invariant about the paths of scripts whose history `process-audit/audit_count.py` reads to start a new series (near line 423 — a new module imported by a measuring script may belong in its list), and each invariant that the tests you alter cite. In `foundations/part_map.md`: the entries of `task-cycle`, `project-level`, `elements-common`, `process-audit`.

**Guideline files, each whole:** `guidelines/coding.md`, `guidelines/coding-shared-module.md`, `guidelines/coding-check.md`, `guidelines/coding-command-runner.md`, `guidelines/coding-repository-changer.md`, `guidelines/coding-measuring-report.md`, `guidelines/testing.md`.

**Do not read** `cycle.md` or other files of the cycle's record directory beside this handoff and `task.md`. Do not run the product's full gate; run the tests of the directories you touch.

**Your directory for working copies:** `.runs/author/`.

**Report.** Write it to `.runs/task-cycles/review-reports-copies-and-comments/reports/author-report.md`, as your method gives it. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. Return the status, the commits, a one-line check result and the report path.

**Working copies.**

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
