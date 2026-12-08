# Handoff: the one author

You are the one author of the whole change of one task of the-way, in a task cycle. The person who
requested the cycle has delegated intermediate choices to the orchestrator; no answer of the
orchestrator is that person's approval.

- Worktree: the directory `the task's worktree`, branch
  `task/ai-review-08-12-fixes`, base `06d828db98251f6433149fa2faf33df354b0a15a`. Work from its root.
  The session's own checkout, `the session's main checkout`, is not yours to read or change.
- Method: read `task-cycle/change/SKILL.md` of the worktree whole. Your variant: "the whole change
  as the one author".
- Foundation step: read `task-cycle/skill/foundation_step.md` whole. Both rows of *Settlements to
  record* go to skill or instruction files.
- Stage and boundary: make the whole change, commit it by path (messages in English, in the form of
  the repository's commits), and return before review. Do not push, do not open a request, do not
  run the gate `gate/run_tests.py` without a directory.
- Frozen task, read it whole: `.runs/task-cycles/ai-review-08-12-fixes/task.md` (written in Polish).
  No spec and no plan.
- Answers at the start: trust boundary - no; operation that cannot be undone - no.
- The acceptance criterion concerns a run of the command in a product that pins the-way as the
  submodule `.the-way`; where you probe it, build the probe in your own directory.
- Foundation entries to read, each whole: `foundations/decisions.md:7602-7703` WAY-420 ; `foundations/decisions.md:6551-6698` WAY-148 ; `foundations/decisions.md:767-838` WAY-12 ; `foundations/decisions.md:2532-2578` WAY-99
- Part map entries `task-cycle` and `glossary` of `foundations/part_map.md`; invariants
  `skill-entry-points`, `outbound-link-reach`, `tracked-file-private-paths`,
  `elements-pending-marker` of `foundations/invariants.md`.
- Guideline files: none selected; the change is to instruction text. Where you change code or a
  test, read `guidelines/coding.md` and `guidelines/testing.md` first and name the reach.
- Your directory for working copies: `.runs/author/`.
- Report path: `.runs/task-cycles/ai-review-08-12-fixes/reports/author-report.md`, as the method
  gives it. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py`
  reads it), so write it as a file.
- `cycle.md` and the other files of the record directory - other handoffs, reports and findings -
  are not yours to read.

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
