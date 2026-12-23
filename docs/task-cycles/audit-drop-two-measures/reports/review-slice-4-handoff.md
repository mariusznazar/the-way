# Handoff: review of slice 4

Method: `task-cycle/review/SKILL.md` in the worktree (review of a slice, number 4).
Range to review: 42b6b2c1..HEAD of the worktree (name the head in your report).
The author's report: `.runs/task-cycles/audit-drop-two-measures/reports/executor-4-report.md`.
Your directory for working copies: `.runs/review-slice-4/`
Report: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-4-report.md`

## Delegation and rules of this cycle

The person who requested this cycle has delegated intermediate choices to the orchestrator; return questions to it, never to the human, and never start the next stage. No handoff asks you to run the product's gate (`gate/run_tests.py` whole): run only focused tests. Start long runs in the background (`run_in_background`). Never run `process-audit/audit_count.py` without `--locations` naming a copy of the locations file whose key `audit_results` points to a directory in your own directory for working copies: without it the run overwrites the author's audit results outside the repository. Ruff is not installed on the system, and the invariant `formatter-layout` binds every Python file: before you commit Python, make a venv in your directory for working copies, install into it from `requirements-quality.txt`, and run its `ruff check` and `ruff format --check` on the files you changed.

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

The executor read WAY-416 only at its start and did not open WAY-437, the part map entry or `task-cycle/record_template.md` 68-99: judge those against the change. The range removes many tests: check that each removed test held only behaviour the task removes.

## The selection the executor got

## Answers of the two questions at start

- Trust boundary: yes — the audit scripts read records of cycles from git history; see the *Risk* of your slice.
- Irreversible operation: no.

The-way has no walk through a running product (WAY-437): where your slice changes a script that reads records of cycles, give in your report the result of its run on a real record, or why it was not run. Run long test files in the background (`run_in_background`).

## Your slice (copied from plan.md)

### Slice 4 — The audit reads no mark of contradiction and no reason of a discarded attempt

- **Goal:** The command does not read the item *Discarded attempt*: a record without it, or with any
  text in it, gives no unknown value for it. It takes nothing from a mark of contradiction. A
  sub-item of *Review rounds* that opens with ``findings `reports/<file>.md`:`` is a fix round, and
  an old sub-item with `, contradiction yes` or `, contradiction no` before the colon is the same
  round: a record with the marks and the same record without them give the same share of the cost in
  fix rounds and the same number of rounds. The forms `review` and `spec` are read as now, so a
  `spec` sub-item with a mark stays in no form. The code of Q1 goes from `record_items.py`,
  `record_reading.py` and the head of `audit_count.py`, with its tests. No file of `process-audit/`
  other than `process-audit/SKILL.md` names WAY-404 or WAY-405; a comment on the round of a spec
  names WAY-337, and each line `decision:` that quotes WAY-337 quotes a sentence as the foundation
  step left it. Slice 3 already removed Q1 from the groups of cycles. The change is run once on
  real records (WAY-437), with a locations file whose key `audit_results` names a directory made in
  the executor's own directory for working copies; the report gives the exit code and that *Fix
  rounds* and the share of each cycle equal those of a run on the slice's base. This slice leaves
  `elements/common/test_foundation_check.py` failing (`test_the_way_foundation_passes`); Slice 5
  makes it pass. The helpers of `process-audit/test_audit_count.py` that only `process-audit/test_process_versions.py` imported for gate fixtures (`GATE`, `GATE_HEADING`, `GATE_TABLE`, `gate_row`, `gate_file`) go once no file uses them.
- **Change:** `process-audit/record_items.py` · `process-audit/record_reading.py` ·
  `process-audit/audit_count.py` · `process-audit/test_record_items.py` ·
  `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:35-42` To do, item 2 ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:10008-10121` WAY-416 ·
  `foundations/decisions.md:8160-8195` WAY-437 · `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:68-99` Review rounds ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:430-499` ProcessPin ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** cheaper
- **Risk:** trust boundary — `process-audit/record_items.py`, `process-audit/record_reading.py` and
  `process-audit/audit_count.py`, which read records of cycles from git history
- **Checks:** first a test in `process-audit/test_audit_count.py`, failing before the change: a record
  with no item *Discarded attempt* gives no row of *Unknown values* for it. A test also compares the
  marked and the unmarked form of the same record. Then
  `python -B process-audit/test_record_items.py`; `python -B process-audit/test_record_reading.py`;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`, whose errors name only files that Slice 5
  changes; the two runs on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes each.
- **Depends on:** Slice 3 · Foundation entries, rows 2, 9, 10, 11 and 13

Rows of the task's *Settlements to record* that the section above names:
- Settlements to record, row 2 — Recenzent nie oznacza uwag jako sprzecznych z ustaleniami, a audyt nie pyta, czy sprzeczność wyszła dopiero po kodzie. — WAY-337

Rows of the plan's *Foundation entries* that the section above names:
- Foundation entries, row 2 — WAY-337: the reviewer marks no contradiction and the audit does not ask about one; *Rejected* takes the ways rejected in the row — WAY-337
- Foundation entries, row 9 — WAY-337: the round of the review of a spec is a fix round and how the record writes it, taken over from the second paragraph of WAY-404 without its sentence on the answer of the audit — WAY-337
- Foundation entries, row 10 — WAY-404: withdrawn, successor WAY-337 — WAY-404
- Foundation entries, row 11 — WAY-405: withdrawn, no successor — WAY-405
- Foundation entries, row 13 — WAY-416: the paragraph on `gate_times.md` and the item *Discarded attempt* go; its first paragraph stays — WAY-416

## Current ranges of the entries of your *Read* (they replace the line numbers above for foundations files)

- foundations/decisions.md:9607-9708 WAY-337
- foundations/decisions.md:9885-9963 WAY-416
- foundations/decisions.md:8160-8195 WAY-437
- foundations/part_map.md:131-145 process-audit

The frozen task is `.runs/task-cycles/audit-drop-two-measures/task.md`; read the passages of it your *Read* names. Choices of the plan that your slice names are under *Choices* in `.runs/task-cycles/audit-drop-two-measures/plan.md`; read that section alone where your *Goal* cites a choice.


