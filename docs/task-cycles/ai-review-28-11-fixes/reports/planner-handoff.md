# Handoff — planner

You are the planner of a task cycle of the-way. The person who requested this cycle has delegated
intermediate choices to the orchestrator; you never ask a human. Send every question back to the
orchestrator in your report. No answer of the orchestrator is a human's approval.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, base `6ed3cb36`, target branch `foundations`). Work from its root; read
  every file from this worktree and no copy in another checkout.
- Your directory for working copies: `.runs/planner/` of that worktree.
- Your report: `.runs/task-cycles/ai-review-28-11-fixes/reports/planner-report.md`. The report file is
  the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it); write it there.
- The plan: `.runs/task-cycles/ai-review-28-11-fixes/plan.md`, and its size report
  `.runs/task-cycles/ai-review-28-11-fixes/plan-size.md`.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` other than those named here (`cycle.md`,
  other agents' handoffs, reports and findings) are not yours to read.

## Method and boundary

- Method: `task-cycle/plan/SKILL.md` (`plan-task`) in the worktree. Read it whole; read a file it
  names only when the step that names it comes. Stage boundary: the finished plan; return before any
  slice is made. You write no code, no test and no foundation entry.
- Frozen task, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/task.md`. No spec was
  written: the orchestrator judged that the task leaves no open design choice — its *Questions to
  settle* are answered and its *Questions carried to cycle* are choices of how to make what the task
  settles, which the plan takes and lists under *Choices* (WAY-135). Where you find that reading the
  code shows a real open design choice, return it as the skill gives.

## Answers of step 4 of the cycle

- Trust boundary: yes. The part map names `process-audit/audit_count.py`,
  `process-audit/record_items.py`, `process-audit/problem_register.py`,
  `process-audit/record_reading.py` and `process-audit/audit_shared.py` as the trust boundary of the
  part `process-audit`; the change touches some of them (items 5 and 6 of *To do*). A slice that
  changes any of those files is marked `trust boundary — <which>` in *Risk*. Mark no other slice.
- Irreversible operation: no.
- Execution route: planned slices (the change spans task-cycle, process-audit, elements-common and
  the decision log, with two new scripts with tests and seven foundation entries).
- Classes of the executors' models (WAY-229): `cheaper` is the default; the orchestrator's model is
  Sonnet-class, so `cheaper` means Haiku-class; `strongest` is Opus-class. Choose per slice by the
  skill's measure and give each class other than `cheaper` its reason.

## What you read (WAY-150, WAY-213)

- The frozen task whole.
- The foundation, by identifier: the decisions of the task's *Decisions in play* — WAY-12, WAY-321,
  WAY-136, WAY-148, WAY-150, WAY-263, WAY-364, WAY-294, WAY-295, WAY-337, WAY-404, WAY-339,
  WAY-350, WAY-417, WAY-120 — each whole. For the other decisions and invariants of the touched
  parts (`task-cycle`, `process-audit`, `elements-common`, `decisions`), select by "Reading the
  foundation" in `elements/common/way_of_working.md`: create `.runs/planner/` first, then write the
  index with `python -B elements/common/decision_index.py --output .runs/planner/index.md --sections`
  and the further runs that file gives; the script fails today when the directory of `--output` is
  missing, which is item 4 of the task. Read the part map entries of the touched parts
  (`foundations/part_map.md`) and the invariants whose *Part* names them.
- The guideline files, each whole: `guidelines/coding.md`, `guidelines/testing.md`,
  `guidelines/coding-check.md`, `guidelines/coding-measuring-report.md`,
  `guidelines/coding-shared-module.md` and `guidelines/coding-generator.md`. Say in your report
  which you found missing or uncertain.
- The code and tests the items touch, as far as is needed to name each slice's files and reading:
  among them `task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md`, `task-cycle/skill/planning.md`,
  `task-cycle/skill/SKILL.md`, `task-cycle/skill/spec_review.md`, `task-cycle/spec/SKILL.md`,
  `task-cycle/review/SKILL.md`, `task-cycle/record_template.md`, `elements/common/decision_index.py`
  and its test, `process-audit/SKILL.md`, `process-audit/audit_count.py`,
  `process-audit/record_items.py`, `process-audit/record_reading.py` and the modules that compose the
  sections *Process versions* and *Measure versions*, and the scripts of `task-cycle/` that the new
  scripts follow in shape.

## What the plan must carry

- *Foundation entries*: the seven rows of *Settlements to record*, each by its row number, with
  its kind (a sentence of a decision, a new decision). Rows 1, 3, 4, 5, 6, 7 are sentences added to
  WAY-148, WAY-404, WAY-295, WAY-339, WAY-120 and WAY-136; row 2 is a new decision that narrows
  WAY-364. The plan names them; it never words them. One agent writes them all in the foundation
  step, before slice 1.
- Every item of *To do* (1–7), each sentence the task dictates for a skill file, each script with
  its test, and the *Questions carried to cycle* — the choices of the plan under *Choices*.
- The texts that the task gives word for word go into the plan's slices only by the address of the
  task's *To do* item, never restated.
- The new scripts and the changes to existing scripts follow `guidelines/coding.md` and its kind
  files; the rule of size (WAY-365) applies where a slice adds to a function or file over its
  threshold.
- Where a slice changes a skill file whose description, name or entry point the invariant
  `skill-entry-points` ties together, run the command that skill-entry-point change names, as the
  skill's section 3 gives; the task adds no skill and changes no description, so ordinarily none.
- The slices run the focused checks, never the gate. A slice that writes or changes a test that
  carries a line `decision:` runs the foundation check among its *Checks*, as the task's *To do* 1
  itself says for the plans it will govern.

## Return

Return as the skill's section 5 gives, under the cycle's file-transfer contract: the status, the
plan's path, a one-line check result naming failed or unchecked work, and the report's path.
Your report holds **Unread material** and **Searches not found or unclear**, each `none` where
nothing. Name every working copy you made, where it stood and that you removed it.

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
