FAIL b9a53266d011ae5be85f01360c3b9f74ff60470a

# Review of the whole change - 422a5664..b9a53266

## Critical

none

## Important

### 1. A plan the relation line only describes is reported as a conflict, not as unchecked

- Place: `project-level/plan_state.py`, `names_problem`, the branch `if named and (plan_file(named[0]) != supplied or named[1] != task.name)`; the same comparison in `of_another_plan`.
- What is wrong: `plan_file` returns None for a value that names no `.md` file. In the frozen copy that gives `unchecked` ("the plan cannot be established"). In the record's `Task relation:` the same None is compared with the supplied plan, differs, and gives `foreign`. Three cases, each run through the real command, each with exit code 1 and "human reconciliation required":
  - relation `plan item: the plan in the backlog — reports`, copy naming this plan;
  - the same relation, copy naming another plan: item 3 wants silence or, at most, doubt, and the conflict lands on this plan's task;
  - relation `plan item: plan.md (handed over 2026-10-02) — reports`, copy naming this plan: the line names this very plan file, and the message says it names another.
- Why it matters: item 4 of *To do* and the second paragraph this change adds to WAY-153 say that where the plan cannot be established the task stays unchecked. A description contradicts nothing. A conflict stops every proposal for the task, also where another commit proves it. At the base each of these three records gave `unchecked` and no conflict, so the change makes them worse.
- Weighed against it: WAY-308 and `task-cycle/skill/SKILL.md` say the reader "may then report a conflict" for a relation line that was cleaned. That sentence tells what the human may see, and it does not cover the third case. The author's report names the behaviour as a choice; that does not lower the grade. In loop2 none of the 277 distinct record versions with provenance fields has this form, so the 33 of 33 do not depend on it.
- Evidence: `reports/review-whole-probe-command.py` (the three cases through the command) and `reports/review-whole-probe.py` (more forms, through `provenance`). No test of the change covers a relation line that describes the plan.
- Contradiction: yes — WAY-153, second paragraph; *Questions to settle*, question 1; row 1 of *Settlements to record*

### 2. A section placed where `closure.md` says blocks the new readiness approval it asks for

- Place: `project-level/lead/skill/closure.md`, section 3, place 1: "In an approved definition the section goes before `## Approval record`, under a `###` heading, since `project-level/readiness_check.py` allows neither another `##` heading nor more lines in the approval record."
- What is wrong: the section directly before `## Approval record` is `## Projected foundation changes`, where the readiness check accepts no `###` heading but its five subsections. Without a switch the check only lists it (`listed: h`), which is what the author saw. The new approval that the paragraph above demands runs `--before-approval` (`project-level/skill/readiness_approval.md`, step 1), and there the heading is a finding with exit code 1.
- Why it matters: the human who chooses the addition is told the definition needs its approval again, and that approval then cannot pass until someone moves or removes the section. `readiness_approval.md` sends such a finding to the skill of decisions, which has nothing to do with it.
- The task mandates the placement (item 8), so this is a defect of the task that the change carries out. The task's words leave a way: any `###` heading at the end of an earlier section also stands before `## Approval record`. On the copy of the definition of project 3 the check with `--before-approval` found nothing with the section at the end of `Background`, `In scope`, `Inputs and constraints` or `Success`.
- Evidence: on a copy of `the definition of project 3 of loop2` with `Status: awaiting approval` and `### spotkanie-rzemieslnika` inserted before `## Approval record`, `python -B project-level/readiness_check.py --before-approval <copy>` printed `fail: h`, "is no heading the check reads", exit 1. The same copy without the section: nothing found.
- Contradiction: no

## Minor

none

## Out of scope

none

## Declined to judge

- The time the reader needs on a long crafted relation line: 0.8 s for a line of 42 kB in the expanded form. The pattern stood before the change.
- Frozen artifacts and records read as text with no Markdown structure: a limit of the reader from before the change.
- Two projects of one product with the same plan file name and task name: the weak point the task accepts.

## Parts neither checked nor named:

none. The first sentence of the new paragraph of WAY-153 is held by `test_cleaned_copy_is_tied_to_the_plan_task_by_names`, the second by `test_two_records_in_one_snapshot_are_unchecked_and_one_in_another_still_confirms` and by the invariant `project-plan-state-evidence`. Finding 1 is a case of the second sentence that these tests do not reach. The binding sentences of WAY-308 did not change.

## The task, item by item

- Item 1: met, save finding 1. Items 2 and 3: met; the other plan's record is passed over with a linked copy too, save the descriptive case of finding 1. Item 4: met for two records; not for a relation that describes the plan (finding 1).
- Item 5: met in the three places. My own search (`cannot anchor`, `anchor`, `four nested`, `not delivered`, `Task source`, `links the frozen copy`) found no other place that states the old behaviour.
- Items 6, 7 and 9: met. Item 8: the warning is met; the placement has finding 2.
- Acceptance criteria: met, measured again below.
- Rows 1 to 5 of *Settlements to record*: written where the task sends them.
- Both sides of the merge hold together: 422a5664 brought no change to the reader, to `closure.md` or to the passages of WAY-153 and WAY-308 this change edits.

Invariant tests changed: `test_unanchored_same_basename_provenance_remains_unchecked` is replaced by `test_two_records_of_one_snapshot_remain_unchecked` and `test_cleaned_record_with_an_untold_plan_remains_unchecked`. The task names the old test and gives the cause.

The author's own-work check names a requirement that was at risk and its test catches it. The two weakest places were others: the relation line that describes a plan, and the check with `--before-approval`.

## Structure

`plan_state.py` grew from 706 to 811 lines, under the 1200 of WAY-385. The invariant tests for size, linter and formatter pass on the head, so nothing went over a threshold and no code was moved for one.

## Checks

| Check | Result |
|---|---|
| `python -B -m unittest discover -s project-level -p "test_plan_state*.py"` | OK, 85 tests, 169 s |
| `python -B -m unittest agent-instructions/test_size_invariant.py agent-instructions/test_linter_invariant.py` | OK, 9 tests |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B task-cycle/change_file_sizes.py 422a5664 b9a53266` | the numbers above |
| the reader on my own copies of plans 2, 3 and 4 with a fresh clone of loop2 | exit 0 three times; 25 + 3 + 5 = 33 of 33 `done` tasks confirmed, no `conflict` or `unchecked` line on any of them; `samouczek` confirmed from different commits for plans 2 and 4 |
| `author-check-confirmations.py` run on my own output | the same file as the author's; 33 lines, each with a merged request. A check of mine on each line: the frozen copy names that plan and that task |
| `reports/review-whole-probe-command.py` | the three conflicts of finding 1 |
| `reports/review-whole-probe.py` on the head and on the reader of 422a5664 | the forms of finding 1: `foreign` on the head, `unchecked` on the base |
| a survey of the relation lines in loop2's records | 99 versions name the plan file and are cleaned, 6 leave it to the copy and are cleaned, none describes the plan |
| `readiness_check.py`, with and without `--before-approval`, on copies of the definition of project 3 | finding 2 |

Not run: the whole gate, which is the cycle's own run. No command ran longer than 15 minutes.

To run the probes again: `review-whole-probe-command.py` from the root of the worktree with `PYTHONPATH=project-level`; `review-whole-probe.py` from a directory two levels below the root, such as `.runs/review-whole`.

## Reach beyond the dispatch

- `project-level/readiness_check.py`, `project-level/skill/readiness_approval.md` and `project-level/definition_template.md`, in passages: to judge item 8.
- `project-level/lead/skill/SKILL.md`, step 1, and `project-level/plan/template.md`, the lines on the closing item: the callers of `closure.md`.
- `elements/decisions/template.md`, "Verification": the form of the two edited entries.
- `cycle.md` of this record. The handoff says it is not mine to read. When I was dispatched the handoff file did not exist yet, and I read `cycle.md` and the author's report to find out what had happened, before the handoff reached me. It gave me the course of the cycle and the orchestrator's choices Q1 and Q2; no finding rests on it.

## Working copies

All stood in `.runs/review-whole/`: a clone of loop2, copies of three plans and three definitions, the reader of 422a5664 with the modules it imports, the decision index, probes and outputs. The directory was removed. The two probes are kept in `reports/`. No original was changed and nothing was written to GitHub.

## Unread material

9 decisions of the index read whole: WAY-118, WAY-142, WAY-153, WAY-308, WAY-411, WAY-412, WAY-413, WAY-414 and WAY-415. Of the decisions that bear on the change, WAY-309, WAY-344, WAY-365, WAY-385 and WAY-419 were read by their binding sentences in the index alone. `guidelines/coding.md`, `guidelines/testing.md`, `guidelines/prose.md`, `guidelines/coding-check.md` and `guidelines/coding-measuring-report.md` were read whole. The `project-level` entry of the part map was read whole; the entries of `task-cycle` and `decisions` were not. Of the invariants, those of `project-level` and `every` were printed cut at 900 characters each; the three on the plan-state reader and its plan were read whole.

## Searches not found or unclear

- The handoff file was missing at the dispatch and appeared about a minute later.
- WAY-308 lets the reader report a conflict for a cleaned relation line, while the new paragraph of WAY-153 says unchecked where the plan cannot be established. Neither names the other. Finding 1 says how I read them.
