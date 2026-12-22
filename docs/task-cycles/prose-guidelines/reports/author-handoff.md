# Handoff: author of the whole change, task `prose-guidelines`

## Delegation

The person who requested this task cycle delegated intermediate choices to the orchestrator. An
answer you get from the orchestrator is never that person's approval. You do not ask the human; you
return your questions to the orchestrator.

## Where you work

- Worktree, and your only place of writing: `the root of the worktree`, branch
  `task/prose-guidelines`, base `ac0cfe5503c4be7ee9cbfb33e7a7eab79caccd9d`. Run every command from
  its root. This is the-way itself: the root of the worktree is the-way, there is no pin.
- Method of your stage: `task-cycle/change/SKILL.md`. Your variant: "the whole change as the one
  author".
- The foundation step, which you do with your change: `task-cycle/skill/foundation_step.md`. Read it
  whole, and the `SKILL.md` of an element at the path it gives when you write an entry of that element.
- Your directory for working copies: `.runs/author/`.
- Your report: `.runs/task-cycles/prose-guidelines/reports/author-report.md`. The report file is the
  input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file.
- `cycle.md` and the other files of `.runs/task-cycles/prose-guidelines/` are not yours to read,
  save the two this handoff names: the frozen task and this handoff.
- Do not run the product's full gate (`python -B gate/run_tests.py` with no directory). Run the
  focused checks of what you change.

## Stage and boundary

Make the whole change of the task, write the foundation entries of its *Settlements to record*
(rows 1-5, all `decision`), commit, and return before review. No plan, no spec. Do not push, open a
request or edit the task document or the backlog.

## Task

Frozen task: `.runs/task-cycles/prose-guidelines/task.md` (approved with status `ready for cycle`,
updated 2026-12-22). Read it whole. It is written in Polish.

## Answers of the two questions at start

- Trust boundary: no.
- Irreversible operation: no.
- No open design choice and no reserved choice.

## Foundation to read

Decisions of `foundations/decisions.md`: WAY-09, WAY-05, WAY-19, WAY-27, WAY-100, WAY-128, WAY-129,
WAY-130, WAY-133, WAY-134, WAY-167, WAY-168, WAY-173, WAY-213, WAY-288, WAY-424, WAY-16; and what
your element skill has you read. WAY-09 is the one the task changes.

Invariants of `foundations/invariants.md`: foundation-file-kinds, repository-file-location,
foundation-change-merge-route, return-step-record, outbound-link-reach, tracked-file-private-paths,
skill-rule-source, instruction-file-imports, root-claude-md-import.

`foundations/part_map.md` whole (the task changes the entry `agent-instructions`), and the entries of
`foundations/glossary.md` for the terms you use.

## Guidelines

Read whole: `guidelines/coding.md`, `guidelines/testing.md`. The template of the form of a guidelines
file, which the task's point 1 names: `product-guidelines/template.md`.

## Sources of the rules

Row 4 of the settlements and WAY-100 have the decision describe what was taken from private sources,
without pointing to them (WAY-27). The sources, to read and never to name by path or title in the
repository:

- `a team repository's rules for agents that write Polish text` (revision 4a52128);
- `the author's private note on his own style`, the
  sections "Tekst publiczny" and "Różnica wobec domyślnego głosu modelu" alone.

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

## Git

Commit messages in English. Stage files by path, never `git add -A` or `git add .`. A new file must
be added to git before the command of the task's point 5 sees it.
