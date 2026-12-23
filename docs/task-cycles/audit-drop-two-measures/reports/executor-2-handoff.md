# Handoff: executor of slice 2

Method: `task-cycle/change/SKILL.md` in the worktree; your variant: "a slice, or the retry of a slice".
Your slice starts at commit 3f276225: measure on it each test that fails for you. Make only your slice, commit it by path (English message), and return. Status: `done`, `done with concerns`, `questions`, `returned`, `reserved` or `blocked`.
Your directory for working copies: `.runs/executor-2/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-2-report.md`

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

### Slice 2 — The audit does not open `gate_times.md`

- **Goal:** The command reads no `gate_times.md`: a copy of a record without the file, with an empty
  one or with one that lacks a field gives no error line for it, no exit code 1 and no row of
  *Unknown values*. The section *Gate runs* is gone. A change of `task-cycle/gate_times.py` or of
  `gate/run_tests.py` makes no value of a cycle unknown and starts no series. The code, constants,
  fields of `Cycle` and tests that served only this go. The values of `stages.md` and
  `mechanism_measures.md`, their missing fields and the rule of a cycle that changed its own tool
  stay as they are. The test of the invariant `audit-series-script-paths` names the paths that its
  new sentence names. The head of `task-cycle/gate_times.py` and its two comments at the limits
  `MAX_DIRECTORIES` and `DIRECTORY_CAP` no longer say that the audit reads the file; its behaviour
  and the form of the file do not change. Each line `decision:` of
  `process-audit/test_audit_count.py` that quotes WAY-339 or WAY-416 quotes a sentence as the
  foundation step left it. Slice 1 already removed the comparisons of the gate times from the
  groups of cycles. The change is run once on real records (WAY-437), with a locations file whose
  key `audit_results` names a directory made in the executor's own directory for working copies;
  the report gives the exit code and that no line names `gate_times.md`. This slice leaves
  `elements/common/test_foundation_check.py` failing (`test_the_way_foundation_passes`); Slice 5
  makes it pass. The description at the head of `process-audit/audit_count.py` of the gate series, the total of a run and the comparison of gate runs, which Slice 1 removed, goes as well, and the docstring of `process-audit/test_audit_series_scripts.py` names no record of the gate times.
- **Change:** `process-audit/audit_count.py` · `process-audit/record_reading.py` ·
  `process-audit/version_analysis.py` · `process-audit/audit_report.py` ·
  `process-audit/test_audit_count.py` · `process-audit/test_audit_series_scripts.py` ·
  `task-cycle/gate_times.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:29-34` To do, item 1 ·
  `foundations/decisions.md:9672-9844` WAY-339 · `foundations/decisions.md:9846-9881` WAY-350 ·
  `foundations/decisions.md:10008-10121` WAY-416 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/decisions.md:2008-2052` WAY-03 ·
  `foundations/invariants.md:422-430` audit-series-script-paths ·
  `foundations/invariants.md:562-570` audit-count-refuses-record-links ·
  `foundations/part_map.md:106-118` task-cycle · `foundations/part_map.md:131-145` process-audit ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:556-898` Times and CraftedInput ·
  `process-audit/test_audit_count.py:2317-2973` the tests of the two files ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/coding-command-runner.md` ·
  `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** cheaper
- **Risk:** trust boundary — `process-audit/audit_count.py`, `process-audit/record_reading.py` and
  `task-cycle/gate_times.py`, which read text from git history and from the gate's output
- **Checks:** first a test in `process-audit/test_audit_count.py`, failing before the change: a
  `gate_times.md` that lacks a column gives exit code 0, no error line and no row of *Unknown
  values*, and so do an empty file and a missing one. Then
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B process-audit/test_audit_series_scripts.py`;
  `python -B process-audit/test_record_reading.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B task-cycle/test_gate_times.py`;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`, whose errors name no WAY-339 and no WAY-416 in
  `process-audit/`; the run on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes for both
  repositories.
- **Depends on:** Slice 1 · Foundation entries, rows 1, 12, 13 and 16

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 1 — Audyt nie czyta i nie porównuje czasów testów; cykl dalej je zapisuje, a do porównania można wrócić, bo dane zostają. — WAY-350

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 1 — WAY-350: the record and the registry of runs stay; the audit does not compare the times and the comparison can come back, since the data stay; the question follows the new content — WAY-350
- Foundation entries, row 12 — WAY-339: the times of the gate, the script that records them and the test runner go, as a measure and as the start of a series; an incomplete cost enters no comparison — WAY-339
- Foundation entries, row 13 — WAY-416: the paragraph on `gate_times.md` and the item *Discarded attempt* go; its first paragraph stays — WAY-416
- Foundation entries, row 16 — `audit-series-script-paths`: the script that records the gate times and the test runner leave the sentence; its check is `process-audit/test_audit_series_scripts.py`, changed by Slice 2; *Part* follows — invariant audit-series-script-paths

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9710-9847 WAY-339
- foundations/decisions.md:9849-9883 WAY-350
- foundations/decisions.md:9885-9963 WAY-416
- foundations/decisions.md:8160-8195 WAY-437
- foundations/decisions.md:2008-2052 WAY-03
- foundations/invariants.md:422-430 audit-series-script-paths
- foundations/invariants.md:562-570 audit-count-refuses-record-links
- foundations/part_map.md:106-118 task-cycle
- foundations/part_map.md:131-145 process-audit

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.

