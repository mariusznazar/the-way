# Handoff — the review of the whole change

You are the reviewer of the whole change of a task cycle of the-way, with `review-change`
(`task-cycle/review/SKILL.md`, in the worktree, read whole; a file it names when the step that names it comes).
You made none of it. The person who requested this cycle has delegated intermediate choices to the
orchestrator; you never ask a human.

## Where you work

- Worktree: `the worktree's root` (the-way itself, branch
  `task/ai-review-28-11-fixes`, target branch `foundations`). Work from its root; read every file from it.
- Range: `6ed3cb36..26756f33` (the task's base to the head). Review the full diff.
- Your directory for working copies: `.runs/review-whole/`. Your report:
  `.runs/task-cycles/ai-review-28-11-fixes/reports/review-whole-report.md`; its first line is `PASS <sha>` or
  `FAIL <sha>`. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it).
  Write the index of your foundation selection, the way "Reading the foundation" in
  `elements/common/way_of_working.md` gives, and state in your report how many decisions you read whole
  (WAY-150); create `.runs/review-whole/` first.
- The files in `.runs/task-cycles/ai-review-28-11-fixes/` that this handoff does not name are not yours to read.

## What the change carries out

- The frozen task, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/task.md` (the task document,
  `Status: ready for cycle`). Cover every item of its *To do* (1–7), every row of *Settlements to record*
  (seven rows) and the *Questions carried to cycle*; check source fidelity against the task's words.
- The plan, which you read whole: `.runs/task-cycles/ai-review-28-11-fixes/plan.md` (eight slices and the
  *Foundation entries*; the orchestrator raised slices 6, 7, 8 to class `same`).
- Answers of step 4: trust boundary: yes — `process-audit/audit_count.py`, `record_items.py`,
  `problem_register.py`, `record_reading.py` and `audit_shared.py` are a trust boundary of the part
  `process-audit`; slices 4, 7 and 8 change some of them; check crafted input at that boundary (the lines of a
  record are untrusted). Irreversible operation: no.
- Select your own foundation and guidelines by the parts of the change (task-cycle, process-audit,
  elements-common, decisions, part-map; the guidelines `guidelines/coding.md`, `testing.md` and the kind
  files).

## The commits, by stage and by slice

| Stage | Range | Review of its own |
|---|---|---|
| Foundation entries (agent of the plan's *Foundation entries*) | `6ed3cb36..c6066e61` | none: judged by you |
| Slice 1 — `decision_index.py` makes its output directory | `6ed3cb36..0bc5863f` (starts at the base shared with the entries, so it covers them) | none: judged by you |
| Slice 2 — four skill sentences | `0bc5863f..f2aa9461` | none: judged by you |
| Slice 3 — `handoff_rows_check.py` and `planning.md` | `f2aa9461..8173cdea` | none: judged by you |
| Slice 4 — the count reads the spec round | `8173cdea..f87397d4`, fix `f87397d4..6fa2d56c` | yes: `FAIL f87397d4`, fix, then `PASS 6fa2d56c` |
| Slice 5 — template and spec texts | `6fa2d56c..392f02f0` | none: judged by you |
| Slice 6 — `record_form_check.py`, part map, process texts | `392f02f0..b2434c4c` | none: judged by you |
| Slice 7 — cost by repository | `b2434c4c..6b0588ef` | yes: `PASS 6b0588ef` |
| Slice 8 — gate total by repository | `6b0588ef..26756f33` | yes: `PASS 26756f33` |

Reports (in `.runs/task-cycles/ai-review-28-11-fixes/reports/`):

- for the stages you judge: `foundation-report.md` (the entries and their marks; the agent of the foundation
  step), `executor-1-report.md`, `executor-2-report.md`, `executor-3-report.md`, `executor-5-report.md`,
  `executor-6-report.md`, and each report's mechanical-check mismatch below;
- for the reviewed slices: `executor-4-report.md`, `executor-4-fix-report.md`, `reviewer-4-report.md`,
  `reviewer-4-fix-report.md`, `executor-7-report.md`, `reviewer-7-report.md`, `executor-8-report.md`,
  `reviewer-8-report.md`.

## The Minor and out-of-scope findings of the slice reviews (the reviewers' words are in their reports)

- `reviewer-4-report.md`, Minor 2, 3, 4 (two-forms wording left in `process-audit/record_items.py` and
  `process-audit/SKILL.md`; the test of WAY-404's Q1 sentence quotes the other sentence and one test has no
  `decision:` line; no test of the end-of-text spec form) and `reviewer-4-fix-report.md` (one Minor);
- `reviewer-7-report.md` (one Minor, outside the scope: WAY-339's *Verification* `tests:` list does not name the
  repository-apart sentence);
- `reviewer-8-report.md` (two Minor: the empty image of the gate times; the order of the totals in the comparison).

## What the orchestrator passes on (information, no finding)

- Mechanical-check mismatches: slice 4's range changes one line of `foundations/decisions.md` (WAY-404
  *Verification*), asked for in its handoff, which its fix then extended.
- `task-cycle/skill/SKILL.md:717` and `task-cycle/skill/request_template.md:48` say "the three checks on the copy"
  where slice 6 names four checks beside the remarks check in the steps of "The record before it is committed".
- Unread material that executors left, carried to you: slice 2 did not read whole `elements/common/critique/SKILL.md`,
  `elements/decisions/template.md:270-295` and WAY-12, 321, 136, 263, 364, 120 — compare its four inserted passages
  with them; slice 3 did not open `task-cycle/plan/SKILL.md:114-160`, `foundations/part_map.md:105-117` and WAY-419;
  slice 6 did not read WAY-44, WAY-294, WAY-287 and the glossary range; slice 3 chose how to read the task's
  *To do* 2 wording and the marker rule (reports' *Searches not found or unclear*).
- The lines of the passages inserted into `process-audit/SKILL.md`, `task-cycle/plan/SKILL.md` and
  `task-cycle/skill/spec_review.md` are not rewrapped at the width of their paragraphs.
- Foundation step: it cut 32 words of approved text from WAY-339 to fit row 5 (a parenthesis that WAY-416 states and
  a clause that the *Rationale* keeps), marked WAY-404 `the cycle's` for the first word `spec` of the sub-item,
  added a pair of examples to the new decision WAY-419, and left WAY-337's *Rationale* ("the item holds two
  forms") and WAY-404's other text unchanged since the task names WAY-337 "bez zmiany". The return step will
  reword WAY-337's *Rationale* and WAY-339's *Verification*; say in your report whether you find the cuts lose meaning.
- `task-cycle/skill/correction.md:44-46` gives a correction's reviewer the remarks file in place of a findings file;
  no item of the task names `correction.md`, so it is unchanged here; a correction round's cost share may stay
  `unknown` until a later change.
- The plan's reading of WAY-417 for the rows per version (a repository's row is compared with the same repository's
  row of the previous version, `unknown` where that version has none) is the planner's choice; the task carries no
  sentence for another reading.

## Return

Return under the cycle's file-transfer contract: the report's first line, a one-line check result naming what
failed or did not run, and the report's path. Your report names for each blocking finding the slice it comes
from, or that it comes from none, marks each finding that contradicts the settlements (`Contradiction: yes`),
and holds the checks you ran with command and exit code, **Unread material**, **Searches not found or unclear**
and the line on working copies.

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
