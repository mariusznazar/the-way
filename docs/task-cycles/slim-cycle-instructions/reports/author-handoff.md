# Handoff — the one author of the change

The person who requested this cycle has delegated intermediate choices to the orchestrator. Your
report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write
it at the report path below.

- **Worktree (work from its root):** `the task's worktree`, branch
  `task/slim-cycle-instructions`, base `49639a42`. The repository is the-way itself.
- **Method:** `task-cycle/change/SKILL.md`, variant "the whole change as the one author". The
  foundation step is yours: `task-cycle/skill/foundation_step.md`, read whole.
- **Stage and boundary:** make the whole change of the task with its foundation entries, commit it on
  the task branch by path, check your own work, and return before review. Do not push, do not open
  a request, do not take the return step now.
- **Task (frozen, read whole):** `.runs/task-cycles/slim-cycle-instructions/task.md`. Its line
  numbers refer to the base commit. No spec, no plan.
- **Answers of step 4:** no trust boundary is touched and no operation is irreversible. No open
  design choice and no reserved choice: how to lay out the one procedure for a blocked stop, and the
  names of a flag, are yours to make; name each such choice in your report.
- **Task sources, outside the repository, read only the passages you need:** the appendix with the
  full quotes of the repeated descriptions (its Z4, Z20, Z21, Z22 and Z23 are point 5 of *To do*),
  `the appendix of the review of the foundation, in the author's notes`.
  No path into these notes goes into any file of the repository.

## What you read of the foundation

Decisions of `foundations/decisions.md`: the task changes WAY-160, WAY-260, WAY-294, WAY-295
(withdrawn), WAY-287 and WAY-300; it touches, without changing, WAY-136, WAY-162, WAY-261, WAY-269,
WAY-309, WAY-337, WAY-344, WAY-365, WAY-404, WAY-405 and WAY-410. Invariants of
`foundations/invariants.md`: `blocked-request-wording`, `repository-changer-acts-only-when-told`,
`function-and-file-size`, `script-imports`, `cross-part-imports`, `tracked-file-private-paths`. The
touched parts' entries of `foundations/part_map.md`: task-cycle, decisions, and process-audit for
what imports `remarks_check.py`.

## Guidelines, each whole

`guidelines/coding.md`, `guidelines/coding-check.md`, `guidelines/coding-repository-changer.md`,
`guidelines/coding-shared-module.md`, `guidelines/testing.md`, `guidelines/prose.md`.

## What your report gives beyond what the method gives

1. For each pair of merged descriptions (point 5 of *To do*, the five rules): a sentence-by-sentence
   comparison, each difference found and the place where it now stands. Where two descriptions
   contradict each other, the version that agrees with the foundation decision stays, and where the
   decision is silent, the version of the place point 5 names; list each such contradiction.
2. Each change of behaviour, the one of the blocked-request sentence included.
3. The size in bytes of the `.md` files under `task-cycle/` at `49639a42` and at your head, from
   `git ls-tree -r -l <commit> task-cycle`. It is 289 969 at the base; it must be smaller at the head.
4. What you checked for the acceptance criterion that the audit of the process reads earlier cycle
   records as before.

## Working copies

Your directory for working copies: `.runs/author/`.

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

## Checks, reports and records

- Never run the product's whole gate (`python -B gate/run_tests.py` with no directory); run the
  focused tests of the directories you touch and `python -B elements/common/foundation_check.py`.
  A long run goes with `run_in_background`.
- `cycle.md` and the other files of `.runs/task-cycles/slim-cycle-instructions/` are not yours to
  read, save this handoff and `task.md`.
- **Report path:** `.runs/task-cycles/slim-cycle-instructions/reports/author-report.md`. It holds
  the sections the method gives, **Unread material** and **Searches not found or unclear** (`none`
  where nothing) among them, the line on your working copies, and each check with its command and
  exit code. Return the short answer: status, commits, a one-line check result, the report path.
