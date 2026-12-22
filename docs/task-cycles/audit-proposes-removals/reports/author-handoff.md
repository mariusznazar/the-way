# Handoff — the one author

## Delegation

The person who requested this cycle has delegated intermediate choices to the orchestrator; never
label an answer as that person's approval.

## Where

- Worktree: `the task's worktree`, branch
  `task/audit-proposes-removals`, base `a093617b9faa9a810ca8d5ca44a62327edae5f1f`. Work from its
  root.
- Method: `task-cycle/change/SKILL.md` of the worktree (`make-change`). Your variant is "the whole
  change as the one author".
- The foundation step: `task-cycle/skill/foundation_step.md`. Read it whole; read the `SKILL.md` of
  an element, at the path that file gives, when you write an entry of that element.
- Frozen task (read it whole): `.runs/task-cycles/audit-proposes-removals/task.md`.
- Spec: none. Plan: none.
- Your directory for working copies: `.runs/author/`.
- Report: `.runs/task-cycles/audit-proposes-removals/reports/author-report.md`. That report file is
  the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
  `cycle.md` and the other files of the record directory are not yours to read.

Do not run the product's full gate. The tests of the directories you touch and the checks your method
gives are yours.

## Answers of step 4

- Trust boundary: no. Irreversible operation: no.
- No open design choice: the rows of *Settlements to record* and the answers under *Questions to
  settle* settle the ways. Rows 1 and 2 go into one new decision of `foundations/decisions.md`;
  rows 3-6 go into `process-audit/SKILL.md`.
- The question under *Questions carried to cycle* is answered: WAY-339's sentence "The audit shows
  each series as an image of all its cycles" binds the audit session too, since step 3 point 4 of
  `process-audit/SKILL.md` is where the audit shows a series. Change that sentence as point 8 of
  *To do* gives: the session shows the series that got a cycle since the earlier audit and names the
  others in one sentence; the count still gives each series. The consent the task quotes covers this
  change and no wider one.

## What to read

- Foundation: WAY-339 (whole, with its *Rejected*), WAY-330, WAY-417, WAY-120, WAY-113 (the
  binding sentences of these five as your index gives them, and whole where you change or answer
  one otherwise); the entries of the part map for `process-audit` and `agent-instructions`; the
  invariant `skill-entry-points`. Select the rest of the invariants and glossary terms your entry
  needs as the element's `SKILL.md` gives.
- Guidelines: `guidelines/prose.md`, whole. It binds every sentence you write or alter, the commit
  messages included.
- Code: `process-audit/SKILL.md`, whole. `instruction-files/judging.md`, the sections "Mechanisms
  that clean up" and "When to remove a rule". `task-cycle/record_template.md`, for the fields of the
  cycle record that the skill is to name.
- The acceptance criteria of the task bind: the change replaces the sentences that stop being true
  instead of adding exceptions beside them, and the text the skill has the human see speaks of the
  activity, not of a "mechanism".
- After you change the skill's description in its header, run
  `python -B agent-instructions/skill_entry_points.py --write` and commit what it writes.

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
