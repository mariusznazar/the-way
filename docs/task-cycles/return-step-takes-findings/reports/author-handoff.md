# Handoff: the one author

The person who requested this cycle delegated the intermediate choices to the orchestrator. Send
questions to the orchestrator and return at your boundary.

- Worktree, work from its root: the task's worktree (branch task/return-step-takes-findings, base
  05c7b2724b8d246d007518ad38d3e955c977fef8). the-way is the product itself, so there is no `.the-way`:
  every path below is from the root of this worktree.
- Method: task-cycle/change/SKILL.md. Your variant: "the whole change as the one author".
- Foundation step: task-cycle/skill/foundation_step.md, read it whole.
- Boundary: make the whole change, its foundation entries included, commit it, and return before any
  review. The return step and the review are later stages.
- Frozen task, read whole: .runs/task-cycles/return-step-takes-findings/task.md
- No spec and no plan: no open design choice. The exact wording of the reviewer's fixed line, of the
  report lines and of the description's lines is yours to choose and to name in your report.
- Start answers: no trust boundary, no operation that cannot be undone.
- Foundation entries to read (foundations/decisions.md): WAY-162 (the task changes it; read whole
  with rationale and Rejected), WAY-161, WAY-419, WAY-420, WAY-263, WAY-11, WAY-289, WAY-160,
  WAY-229. Invariants (foundations/invariants.md): blocked-request-label, blocked-request-wording,
  function-and-file-size, and those of part `every` that your change reaches. Parts: task-cycle and
  decisions (foundations/part_map.md). The orchestrator's selection is not a limit: your searches of
  section 1 and of the foundation may reach further; name a reach in the report.
- Guidelines: guidelines/prose.md whole. If you change code or a test (for one,
  task-cycle/test_request_check.py quotes WAY-162 and task-cycle/request_check.py checks the
  description's form), also guidelines/coding.md and guidelines/testing.md, and the kind file of
  coding.md whose condition matches.
- The repository's AGENTS.md and agent-instructions/README.md bind the work. Commit messages are in
  English; add files by path.
- Running tests: four other agent sessions run on this computer. Run only the tests that concern your
  change (for example `python -B gate/run_tests.py task-cycle`, or a single test module), never the
  whole gate; CI on the request runs the whole set. Before each test run check that at least 5 GB of
  memory is free (PowerShell:
  `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB` gives GB) and wait if it is not.
  The foundation check elements/common/foundation_check.py is to be run too.
- Working copies directory: .runs/author/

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

- Do not read cycle.md or other files of the record directory except those this handoff names.
- Write your full report, as your method gives it, to
  reports/author-report.md . That report file is the
  input of the cycle's scripts (task-cycle/remarks_check.py reads it), so write it as a file. Return
  your status, commits, a one-line check result naming what failed or did not run, and the report's
  path.
