# Handoff: foundation entries of the plan

Stage: write the plan's *Foundation entries*, and nothing else — no code, no instruction file (row 18 is written by a later slice). Read `task-cycle/skill/foundation_step.md` whole and follow it; for each entry read the `SKILL.md` of its element (`elements/decisions/skill/SKILL.md`, `elements/invariants/skill/SKILL.md`) as that file gives. A skill named by its name alone is read as a file.
Commit your entries by path on the task branch (English message). Status at return: `done`, `done with concerns`, `questions` or `blocked`.
Your directory for working copies: `.runs/foundation/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/foundation-report.md` — with each entry's meaning sentences and mark, its row in the plan, **Unread material**, **Searches not found or unclear**, and in the report the places outside the files of your entries that still state what you altered (give each file and line; the orchestrator settles them by the plan).

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`).

Worktree: the worktree (branch task/audit-drop-two-measures, base d4770acb). Work from its root. The session's own directory is another checkout: never write there.

Do not read `cycle.md` or other files of the cycle's record directory that this handoff does not name. The report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it as a file at the report path.

## Working copies (copied from task-cycle/skill/SKILL.md)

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

## The plan's Foundation entries (copied from plan.md)

| Entry | Kind | From | What depends on it |
|---|---|---|---|
| WAY-350: the record and the registry of runs stay; the audit does not compare the times and the comparison can come back, since the data stay; the question follows the new content | decision, changed | Settlements to record, row 1; *To do* 1 | Slices 1, 2, 5 |
| WAY-337: the reviewer marks no contradiction and the audit does not ask about one; *Rejected* takes the ways rejected in the row | decision, changed | Settlements to record, row 2; *To do* 2 | Slices 3, 4, 5 |
| WAY-337: two shares in place of one; the definition of a fix round of *To do* 4; its *Rationale* says that the second number is work the human ordered | decision, changed | Settlements to record, row 3; *To do* 4 | Slice 7 |
| WAY-337: the share after the human's remarks is unknown with its reason where the record names no such round; the share after a review stays given | decision, changed | Settlements to record, row 4; *To do* 4 | Slice 7 |
| WAY-337: a cost that lacks a whole correction is shown as incomplete and stays out of medians and comparisons, with the number of cycles left out | decision, changed | Settlements to record, row 5; *To do* 5 | Slices 8, 9 |
| WAY-337: the three rules that tie a turn to a round | decision, changed | Settlements to record, row 6; *To do* 3 | Slice 6 |
| WAY-337: a turn that serves rounds of both kinds counts once, in the share after the human's remarks | decision, changed | Settlements to record, row 7; *To do* 4 | Slice 7 |
| `task-cycle/skill/correction.md`: `stages.md` and `mechanism_measures.md` are counted again before the new copy of the record; written by Slice 5, not by the agent of these entries | instruction file | Settlements to record, row 8; *To do* 6 | Slice 5 |
| WAY-337: the round of the review of a spec is a fix round and how the record writes it, taken over from the second paragraph of WAY-404 without its sentence on the answer of the audit | decision, changed | *To do* 2 | Slices 4, 5 |
| WAY-404: withdrawn, successor WAY-337 | decision, withdrawn | *To do* 2 | Slices 3, 4, 5 |
| WAY-405: withdrawn, no successor | decision, withdrawn | *To do* 2 | Slices 3, 4, 5 |
| WAY-339: the times of the gate, the script that records them and the test runner go, as a measure and as the start of a series; an incomplete cost enters no comparison | decision, changed | *To do* 1 and 5 | Slices 1, 2, 9 |
| WAY-416: the paragraph on `gate_times.md` and the item *Discarded attempt* go; its first paragraph stays | decision, changed | *To do* 1 and 2 | Slices 2, 4 |
| WAY-417: Q1 and the fall of a gate time go; Q2 and Q3 keep their names; the median cost leaves out incomplete costs; the relation to WAY-404 goes | decision, changed | *To do* 1, 2 and 5 | Slices 1, 3, 9 |
| WAY-421: only the clause of *Rejected* "as the audit compares the runs of the gate (WAY-350)" | decision, changed | *To do* 1 | none |
| `audit-series-script-paths`: the script that records the gate times and the test runner leave the sentence; its check is `process-audit/test_audit_series_scripts.py`, changed by Slice 2; *Part* follows | invariant, changed | *To do* 1 | Slice 2 |

A sentence that does not fit WAY-337 within the limits of WAY-05 goes into a new decision without a
question, as the task's *Context* allows; the entry that took it then stands for WAY-337 in the
slices below.

From the foundation step until Slice 5 is made, the check of the foundation reports references to
the withdrawn decisions and quotations of changed sentences in the files that Slices 1-5 change.

## Sources

- The frozen task `.runs/task-cycles/audit-drop-two-measures/task.md`: read whole. Its *Settlements to record*, rows 1-8, carry the meaning; *Decisions in play* quotes the entries as they stood at 6f52d5af and they still match.
- Since 6f52d5af: the *Verification* of a changed decision takes the form of WAY-419 (#183). WAY-437 (#185) applies to changes of scripts that read cycle records.
- Plan: `.runs/task-cycles/audit-drop-two-measures/plan.md`, *Choices* 1-10 — names the output columns and values that the entries may name.

## Foundation reading

Decision index: `.runs/task-cycles/audit-drop-two-measures/decision_index.md`. Read whole in `foundations/decisions.md`: WAY-337, WAY-339, WAY-350, WAY-404, WAY-405, WAY-416, WAY-417, WAY-421, WAY-419, WAY-05; invariant audit-series-script-paths in `foundations/invariants.md`; entries process-audit and task-cycle of `foundations/part_map.md`; glossary `foundations/glossary.md` for the words you use. Guidelines, whole: `guidelines/prose.md`, `guidelines/testing.md` (for *Verification*).
