# Handoff: executor of slice 1

Method: `task-cycle/change/SKILL.md` in the worktree; your variant: "a slice, or the retry of a slice".
Your slice starts at commit 2b7e1d7b: measure on it each test that fails for you. Make only your slice, commit it by path (English message), and return. Status: `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`.
Your directory for working copies: `.runs/executor-1/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-1-report.md`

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

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 1 — The audit compares no gate times

- **Goal:** The groups of cycles hold no measure of the gate times. No series of gate times, no row
  of a gate measure per version, no image and no comparison before and after a fix of one stands in
  *Measure versions*, and its text does not describe them. The mechanism measures keep every value,
  row and reason they have now. The code that served only the gate times goes from
  `series_summary.py`, `version_analysis.py` and `audit_report.py`, with its tests. The reading of
  `gate_times.md`, the section *Gate runs*, and `GATE_SCRIPT`, `GATE_TEST_RUNNER`, `GATE_SCRIPTS`
  and `TOOL_GROUPS` of `version_analysis.py` stay: Slice 2 removes them with the invariant's test.
  Each line `decision:` of `process-audit/test_process_versions.py` that quotes WAY-339 or WAY-417
  quotes a sentence as the foundation step left it. The lines there that name WAY-404 and WAY-405
  stay for Slice 3. This slice leaves `elements/common/test_foundation_check.py` failing
  (`test_the_way_foundation_passes`); Slice 5 makes it pass. The quotations of WAY-339 in `process-audit/test_series_summary.py`, and the line of `process-audit/test_process_versions.py` that quotes the removed sentence of WAY-350, are brought to the entries as they stand or go with the test that held them.
- **Change:** `process-audit/version_analysis.py` · `process-audit/series_summary.py` ·
  `process-audit/audit_report.py` · `process-audit/test_process_versions.py` ·
  `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:29-34` To do, item 1 ·
  `foundations/decisions.md:9672-9844` WAY-339 · `foundations/decisions.md:9846-9881` WAY-350 ·
  `foundations/decisions.md:10123-10166` WAY-417 · `foundations/part_map.md:131-145` process-audit ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** first a test in `process-audit/test_process_versions.py`, failing before the change:
  records that hold a `gate_times.md` give a result with no series, row or comparison of gate times,
  while their mechanism measures stand. Then
  `python -B process-audit/test_series_summary.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B process-audit/test_audit_series_scripts.py`;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`, whose errors name no WAY-339 and no WAY-417 in
  `process-audit/test_process_versions.py`.
- **Depends on:** Foundation entries, rows 1, 12 and 14

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 1 — Audyt nie czyta i nie porównuje czasów testów; cykl dalej je zapisuje, a do porównania można wrócić, bo dane zostają. — WAY-350

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 1 — WAY-350: the record and the registry of runs stay; the audit does not compare the times and the comparison can come back, since the data stay; the question follows the new content — WAY-350
- Foundation entries, row 12 — WAY-339: the times of the gate, the script that records them and the test runner go, as a measure and as the start of a series; an incomplete cost enters no comparison — WAY-339
- Foundation entries, row 14 — WAY-417: Q1 and the fall of a gate time go; Q2 and Q3 keep their names; the median cost leaves out incomplete costs; the relation to WAY-404 goes — WAY-417

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9710-9847 WAY-339
- foundations/decisions.md:9849-9883 WAY-350
- foundations/decisions.md:9965-9996 WAY-417
- foundations/part_map.md:131-145 process-audit

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

