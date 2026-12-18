# Handoff — the one author, `make-change`

Variant of `make-change`: **the whole change as the one author**.

## Delegation and place

The person who requested this cycle has delegated intermediate choices to the orchestrator; you ask no human. Your worktree is `the root of the task's worktree` (branch `task/readiness-check-length-limits`, base `389d57f1`). Work from its root; commit there, by path (`git add <path>`, never `git add -A`/`.`), commit messages in English. Do not run the whole gate (`gate/run_tests.py` without a directory): its run is the orchestrator's or CI's. Run focused checks: `python -B gate/run_tests.py <directory>` for the directories you touch, and `python -B elements/common/foundation_check.py`.

The files of the cycle's record directory (`.runs/task-cycles/readiness-check-length-limits/`) other than this handoff, the frozen task and your report path are not yours to read.

## Method

Read `task-cycle/change/SKILL.md` whole, and a file it names only when the step or variant that names it comes. The foundation step is `task-cycle/skill/foundation_step.md` and the return step `task-cycle/skill/return_step.md`: read each whole when its moment comes; the `SKILL.md` of an element (`elements/decisions/skill/SKILL.md`, `elements/invariants/skill/SKILL.md`) when you write an entry of it.

## The task

The frozen task is `.runs/task-cycles/readiness-check-length-limits/task.md` (read it whole). Answers of the orchestrator to the two questions at start: trust boundary **yes** — `project-level/readiness_check.py` is a trust boundary of the part project-level (it reads a definition file from outside); keep crafted input in mind (a definition with no `### Decisions` subsection, malformed headings, empty paragraphs, very long ones, headings of unexpected shape) — the script must never crash on them and must read them as the task's *Description* gives; irreversible operation **no**. There is no spec and no plan: the task's *To do* settles each choice. Question 1 is answered (c) in the task; questions 2 and 3 are answered "no" in the task (do not extend the limits to invariants, glossary or environment facts, and do not touch `project-level/plan_check.py`).

## What to read besides the task

Guidelines, each whole: `guidelines/coding.md`, `guidelines/testing.md`, and the files of the `guidelines/coding-*.md` family that apply to what you write (`coding-check.md` for a script that checks a file, `coding-shared-module.md` for the shared module; the others — command runner, generator, measuring report, repository changer — only if they apply, read their first lines to decide).

Foundation: select as "Reading the foundation" in `elements/common/way_of_working.md` gives. The parts touched: `project-level`, `elements-common` (and `decisions`/`invariants` for the entries you write). Decisions named by the task: WAY-05, WAY-118, WAY-344 (their full wording is in `foundations/decisions.md`; read each whole). Run `python -B elements/common/decision_index.py --section "Project definition" --section "Scripts and the gate" --section "Decision entries and the decision log" --part project-level --part elements-common --output .runs/author/index.md` and read the index; open whole each decision whose question bears on the work. The invariant the task names: `project-readiness-check` in `foundations/invariants.md` (and its test `project-level/test_readiness_check.py`).

## What you do

Carry out items 1–5 of the task's *To do* and the one settlement row of *Settlements to record* (row 1: a sentence of WAY-118 saying that the readiness approval is also stopped by a projected decision over the limits of WAY-05, and that in an already approved definition such a decision is only printed — write it by the foundation step; keep the meaning, choose the wording). Update the invariant `project-readiness-check` where it lists what the script rejects, with its test, as the invariants' skill gives. Write tests for the new reading by `guidelines/testing.md`. The limits and the counting of sentences and words stay exactly what `foundation_check.py` uses today — the move into one shared code must not change what `foundation_check.py` reports (its existing tests stay green and unchanged in meaning). Where the shared code lives (the part map assigns `elements/common/foundation_text.py`, "the module that reads the text of an entry", and `foundation_check.py` to `elements-common`; `project-level` may depend on `elements-common`) is your choice within those assignments; settle which and why in your report. Do not change the limits (WAY-05) or the decisions template's rules; do not fix projected decisions of any product's definitions (out of scope).

Then the return step, as `task-cycle/skill/return_step.md` gives it (the other places that state what the readiness script checks, the part map's sentences if they no longer hold, etc.). Search the whole foundation once for the entries the change touches (WAY-33).

## Working copies (word for word from the cycle's skill)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. Your directory is `.runs/author/`. Before you return, each time you return, remove your copy (`git worktree remove --force`, then `git worktree prune`), keep in `reports/` beside your report what the report needs, and state in the report where each copy stood and that it was removed.

## Report

Write your full report to `.runs/task-cycles/readiness-check-length-limits/reports/author-report.md` (that file is the input of the cycle's scripts, `task-cycle/remarks_check.py` reads it; the name starts with the role and not with `report`). Its first line is yours; it holds, as `make-change` gives: status, commits, checks with command and exit code, own-work check, **Unread material** (or `none`), **Searches not found or unclear** (or `none`), **Other places that state what changed**, **Defects left uncorrected** where it applies, the entries you wrote each marked `row 1`, `projected` or `the cycle's` with one sentence of its meaning in English and one in Polish (the task's language), the shared-module choice with its reason. Return your status, commits, one-line check result and the report's path.
