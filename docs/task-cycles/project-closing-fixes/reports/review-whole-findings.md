# Findings of the review of the whole change — 422a5664..b9a53266

In the reviewer's words.

## 1. A plan the relation line only describes is reported as a conflict, not as unchecked

Important. Contradiction: yes — WAY-153, second paragraph; *Questions to settle*, question 1; row 1 of *Settlements to record*.

- Place: `project-level/plan_state.py`, `names_problem`, the branch `if named and (plan_file(named[0]) != supplied or named[1] != task.name)`; the same comparison in `of_another_plan`.
- What is wrong: `plan_file` returns None for a value that names no `.md` file. In the frozen copy that gives `unchecked` ("the plan cannot be established"). In the record's `Task relation:` the same None is compared with the supplied plan, differs, and gives `foreign`. Three cases, each run through the real command, each with exit code 1 and "human reconciliation required":
  - relation `plan item: the plan in the backlog — reports`, copy naming this plan;
  - the same relation, copy naming another plan: item 3 wants silence or, at most, doubt, and the conflict lands on this plan's task;
  - relation `plan item: plan.md (handed over 2026-10-02) — reports`, copy naming this plan: the line names this very plan file, and the message says it names another.
- Why it matters: item 4 of *To do* and the second paragraph this change adds to WAY-153 say that where the plan cannot be established the task stays unchecked. A description contradicts nothing. A conflict stops every proposal for the task, also where another commit proves it. At the base each of these three records gave `unchecked` and no conflict, so the change makes them worse.
- Weighed against it: WAY-308 and `task-cycle/skill/SKILL.md` say the reader "may then report a conflict" for a relation line that was cleaned. That sentence tells what the human may see, and it does not cover the third case.
- Evidence: `reports/review-whole-probe-command.py` (the three cases through the command) and `reports/review-whole-probe.py` (more forms, through `provenance`). No test of the change covers a relation line that describes the plan.

## 2. A section placed where `closure.md` says blocks the new readiness approval it asks for

Important. Contradiction: no.

- Place: `project-level/lead/skill/closure.md`, section 3, place 1: "In an approved definition the section goes before `## Approval record`, under a `###` heading, since `project-level/readiness_check.py` allows neither another `##` heading nor more lines in the approval record."
- What is wrong: the section directly before `## Approval record` is `## Projected foundation changes`, where the readiness check accepts no `###` heading but its five subsections. Without a switch the check only lists it (`listed: h`). The new approval that the paragraph above demands runs `--before-approval` (`project-level/skill/readiness_approval.md`, step 1), and there the heading is a finding with exit code 1.
- Why it matters: the human who chooses the addition is told the definition needs its approval again, and that approval then cannot pass until someone moves or removes the section. `readiness_approval.md` sends such a finding to the skill of decisions, which has nothing to do with it.
- The task mandates the placement (item 8), so this is a defect of the task that the change carries out. The task's words leave a way: any `###` heading at the end of an earlier section also stands before `## Approval record`. On a copy of the definition of project 3 the check with `--before-approval` found nothing with the section at the end of `Background`, `In scope`, `Inputs and constraints` or `Success`.
- Evidence: on a copy of `the definition of project 3 of loop2` with `Status: awaiting approval` and `### spotkanie-rzemieslnika` inserted before `## Approval record`, `python -B project-level/readiness_check.py --before-approval <copy>` printed `fail: h`, "is no heading the check reads", exit 1. The same copy without the section: nothing found.
