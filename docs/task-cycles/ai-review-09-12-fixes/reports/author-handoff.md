# Handoff — the one author

You are the one author of a change of the-way, dispatched by the orchestrator of the task cycle
(`task-cycle/skill/SKILL.md`). The person who requested this cycle has delegated intermediate
choices to the orchestrator; no answer you get is that person's approval.

## Where you work

- The worktree, and the root of every path below: `the task's worktree`
  (branch `task/ai-review-09-12-fixes`, base `1c4e3df4f2b9d2e30ab8a93d5345ad27b0ef5178`). Work only there.
- Your directory for working copies: `.runs/author/`.
- Your report: `.runs/task-cycles/ai-review-09-12-fixes/reports/author-report.md`. The report file is
  the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), the case that the
  refusal of a write of a file whose name starts with `report` leaves open; its name starts with
  the role, as that note asks. If the harness still refuses the write, return the report whole as
  your answer.
- `cycle.md` and the other files of `.runs/task-cycles/ai-review-09-12-fixes/` — other agents'
  handoffs, reports and findings — are not yours to read, except this handoff, the frozen task
  and your own report.

## Method and variant

Read `task-cycle/change/SKILL.md` whole, and a file it names, one beside it included, only when the
step or variant that names the file comes. Your variant: "the whole change as the one author".

## The task

The frozen task, read it whole: `.runs/task-cycles/ai-review-09-12-fixes/task.md` (the approved
document is the note named in its first lines; this copy is the one you work from). It is an
independent task. It requires two added sentences, one in each of two files of the part
`task-cycle`:

1. `task-cycle/change/SKILL.md`, section "1. Read", in the paragraph of WAY-420, after the sentence
   ending "a phrase broken across two lines is otherwise passed over." — *To do* item 1.
2. `task-cycle/review/SKILL.md`, section "1. Read", in the item "The author's report.", after the
   sentence "…never lowers a finding's grade." — *To do* item 2.

Both drafts in *To do* are accepted in sense; the task leaves the final wording to the cycle, to be
written by the-way's rules for writing instruction files. Its *Settlements to record* rows 1 and 2
are the two sentences' content, and *Questions to settle* gives the answers that bound them, with
what was not chosen. No spec and no plan: the task settles every open choice.

The two sentences must agree: the one in `task-cycle/review/SKILL.md` repeats a search that the one
in `task-cycle/change/SKILL.md` asks for, so a word that one uses for a thing, the other uses too.

## What to read, beyond the method and the frozen task

- Foundation: decision WAY-420 whole (`foundations/decisions.md`, the entry `### WAY-420 — …`); WAY-33
  as the *Decisions in play* of the task and the part-map entry `task-cycle` in
  `foundations/part_map.md` give it. The search of the whole foundation for the entries the change
  touches (WAY-33) is yours as `task-cycle/change/SKILL.md` section 1 gives it.
- Writing: `instruction-files/SKILL.md` (the skill that maintains instruction files and the skills
  of a process), for the rules the two new sentences are judged by; read the files it names only
  where its steps name them.
- Guidelines: none; the change holds no code and no test.
- The pinned the-way: none; this is the-way itself.

## Answers of the orchestrator at start

- Trust boundary: no. Irreversible operation: no.
- Route: one author without a plan; no spec.
- The change adds no foundation entry the task names. Where your search finds a foundation entry
  or another file that states the old thing, report it as the method gives; do not widen the task.
- Out of scope, as the task's section gives it: a change to the rule of searching for other places
  (WAY-420) and to the sentence on searching with any whitespace (`rg -U` with `\s+`); the second
  remark of the source case (about "a departure from loop").
- Two files carry the sentence's readers: `task-cycle/change/fix.md` and
  `task-cycle/skill/return_step.md` send to section "1. Read" of `task-cycle/change/SKILL.md`; the
  task says they need no edit. Check that this still holds and say so in the report.

## Working copies (word for word from `task-cycle/skill/SKILL.md`)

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

## Boundary

You make the change, do the foundation step if the method gives you one, commit by path, run your
own-work check as the method gives it, write the report and return before any review. Do not run the
product's gate: its run is the orchestrator's or CI's. Do not open a request.
