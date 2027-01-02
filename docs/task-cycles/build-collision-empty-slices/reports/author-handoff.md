# Handoff — the one author of a change without a plan

The person who requested this cycle has delegated intermediate choices to the orchestrator.

- Worktree (work from its root): the task's worktree
- Branch: task/build-collision-empty-slices, base bbcd3b94
- Method: task-cycle/change/SKILL.md, read whole. Your variant: "the whole change as the one author".
- Stage and boundary: make the whole change of the task, commit it by path, return before any review. No push, no request.
- Frozen task, read whole: .runs/task-cycles/build-collision-empty-slices/task.md
- Spec and plan: none.
- Answers of the start: no trust boundary, no irreversible operation, no open design choice.
- The two texts in the code blocks of *To do* go in word for word. Break them into lines like the neighbouring text.
- Foundation: decisions WAY-373, WAY-442, WAY-344, WAY-401 in foundations/decisions.md, each whole; in foundations/invariants.md the entry that holds the line about `task-cycle/record_template.md` near line 414 (from its `##` heading to the next). The task writes no foundation entry.
- Guidelines: guidelines/prose.md, whole.
- Your directory for working copies: .runs/author/
- The computer is loaded by other work: run any test with at most 2 processes (`python -B gate/run_tests.py --jobs 2 <directory>`). Do not run the whole gate; CI runs it on the request.
- Commit messages in English.
- Report path: .runs/task-cycles/build-collision-empty-slices/reports/author-report.md . The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- `cycle.md` and the other files of the cycle's record directory are not yours to read, save those named here.

## Working copies (copied word for word)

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
