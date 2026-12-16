# Handoff: the return step

The person who requested this task cycle has delegated intermediate choices to the orchestrator; no answer you get is that person's approval.

- **Worktree:** the task's worktree, branch `task/cut-by-independent-part`, head `0c962f2851e5d8296cae20bdf3331b309c5a0acb`, base `87f1e64778ee95f109b37b682c639a2ef1ca163d`. Work from its root.
- **Stage:** the return step. Read `task-cycle/skill/return_step.md` whole, and `task-cycle/skill/foundation_step.md`, since this step writes as the foundation step writes. The method is `task-cycle/change/SKILL.md`, which you have read.
- **Boundary:** compare and correct, commit by path where anything no longer matches, return. No push, no request. The review findings are closed; this step does not fix them.
- **Frozen task:** `.runs/task-cycles/cut-by-independent-part/task.md`.
- **Answers at start:** trust boundary: no. Irreversible operation: no.
- **Directory for working copies:** `.runs/author/`.
- **Report:** write it to `.runs/task-cycles/cut-by-independent-part/reports/return-report.md`. That file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file. `cycle.md` and the other files of the record directory are not yours to read, save those this handoff names.

## Working copies

Copied word for word from the skill of the cycle:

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
