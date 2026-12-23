# Handoff — the one author of the change

The person who requested this cycle has delegated intermediate choices to the orchestrator. Its answers are never that person's approval.

- Worktree (your root; work only here): the root of the worktree
- Branch: task/cycle-rules-after-review, base 829b05d3f1cfefe7d5989f0adc33475828d86b9a (tip of origin/foundations)
- Method: task-cycle/change/SKILL.md, variant "the whole change as the one author". Read it whole; read a file it names only when the step that names it comes. For the foundation entries read task-cycle/skill/foundation_step.md whole, and elements/decisions/skill/SKILL.md when you write a decision.
- Stage and boundary: make the whole change, foundation entries included, commit, and return before review. Do not push, do not open a request, do not run the product's gate (all directories of `gate/run_tests.py`); focused checks only.
- Frozen task (read whole): .runs/task-cycles/cycle-rules-after-review/task.md — source: the task document, status ready for cycle, dated 2026-12-22. It has no spec and no plan.
- Answers of the two questions at start: trust boundary no; irreversible operation no. Open design choice at start: none.
- Your directory for working copies: .runs/author/
- Report path: .runs/task-cycles/cycle-rules-after-review/reports/author-report.md — the report file is the input of the cycle's scripts (task-cycle/remarks_check.py reads it), so write it as a file. Write the report in English.
- Do not read cycle.md or other files of .runs/task-cycles/cycle-rules-after-review/ than task.md and this handoff.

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

## What changed in the-way since the commit 6f52d5af the task cites (merged tasks #182, #183, #184)

- WAY-34, WAY-154, WAY-155 and WAY-406 are unchanged since 6f52d5af.
- task-cycle/review/SKILL.md and task-cycle/skill/request_template.md changed (#183): read them as they stand now.
- #183 changed the form of a decision's *Verification*: no description of tests, and the unchecked part named briefly. Write the *Verification* of WAY-34, WAY-154, WAY-155, WAY-406 and of the new decision in that form (elements/decisions/template.md). Do not remove the existing pairs of examples; correct only those this change makes untrue.
- The task names sibling tasks in the author's notes; you need none of those notes.

## What to read

- Guidelines: guidelines/prose.md, whole, before you write any text. guidelines/testing.md or guidelines/coding.md only if you touch a test or code.
- Foundation (foundations/decisions.md), each entry whole: WAY-406, WAY-155, WAY-154, WAY-34 (changed by the task); WAY-113, WAY-164, WAY-407, WAY-408, WAY-426, WAY-427, WAY-430 (touched); and what elements/common/way_of_working.md ("Reading the foundation" and step 2, the search of the whole foundation) leads you to for the parts task-cycle, project-level, installation and decisions.
