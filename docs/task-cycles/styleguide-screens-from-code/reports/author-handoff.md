# Handoff — the one author

You are the one author of this change. The person who requested the cycle delegated intermediate
choices to the orchestrator; no answer you get is that person's approval.

- Worktree (work from its root): the task's worktree, branch
  `task/styleguide-screens-from-code`, base `1bc75435`. The repository is the-way itself.
- Method: `task-cycle/change/SKILL.md`, your variant: "the whole change as the one author". Read a
  file it names only when the step or variant that names it comes.
- Foundation step: `task-cycle/skill/foundation_step.md`; read it whole, and the `SKILL.md` of an
  element when you write an entry of that element.
- Frozen task (read whole): `.runs/task-cycles/styleguide-screens-from-code/task.md`, approved as
  `ready for cycle` on 2026-12-13. No spec and no plan.
- Also read `agent-instructions/README.md` ("Make the change", "Check the change"). Do not run the
  whole gate; run focused checks, `python -B elements/common/foundation_check.py` among them.
- Stage and boundary: make the change and its foundation entries, commit on the task branch (English
  commit messages, `git add` by path), and return before review. No push, no request, no return step.
- Answers of the start: no trust boundary touched; no operation that cannot be undone; no open design
  choice. Where a sentence or a row does not fit a decision within its limits, the task's own
  settlement says what to do (rows 2 and 3 and *Decisions in play*, WAY-134 included); where it stands
  is your choice of how, which you name in your report.
- Foundation to read (`foundations/decisions.md`, each entry whole): WAY-05, WAY-19, WAY-25, WAY-134
  (*Decisions in play* of the task), and WAY-12, WAY-114, WAY-168, WAY-312, WAY-173, WAY-198,
  WAY-213, WAY-293. Read further entries as your method and the element's skill select them.
  Invariants (`foundations/invariants.md`) the work reaches: skill-rule-source, outbound-link-reach,
  tracked-file-private-paths, instruction-file-imports, element-directory-contents,
  return-step-record.
- Guidelines: `guidelines/coding.md` before you change code, `guidelines/testing.md` before you write
  or change a test; the task expects neither, so name the reach if you need one.
- `cycle.md` and the other files of the cycle's record directory are not yours to read, save this
  handoff and the frozen task.
- Directory for working copies: `.runs/author/`.
- Report: write it whole to
  `.runs/task-cycles/styleguide-screens-from-code/reports/author-report.md`. That file is the input of
  the cycle's scripts (`task-cycle/remarks_check.py` reads it), so it is a file to write, not text to
  return instead. Return only your status, commits, a one-line check result and that path.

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
