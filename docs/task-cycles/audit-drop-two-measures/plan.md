# Plan — the way: usunąć z audytu dwa pomiary i naprawić udział poprawek w koszcie

- Task: `.runs/task-cycles/audit-drop-two-measures/task.md`
- Spec: none
- Base: d4770acb

## Foundation entries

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

## Slices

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

### Slice 3 — The groups of cycles give no Q1

- **Goal:** No series, version or side of a comparison gives an answer Q1. The column and the text of
  Q1 go from *Process versions*, and the code that counted it for a group goes from
  `series_summary.py` and `version_analysis.py`, with its tests. Q2 and Q3 keep their names, their
  values and their columns. `process-audit/test_process_versions.py` no longer tests how a mark of
  contradiction or a marker of *Discarded attempt* gives an answer, names neither WAY-404 nor
  WAY-405, and holds no assertion that rests on the row *Discarded attempt* of *Unknown values*:
  Slice 4 removes that row together with the reading of the marks. This slice leaves
  `elements/common/test_foundation_check.py` failing (`test_the_way_foundation_passes`); Slice 5
  makes it pass. The quotations of the removed sentence of WAY-417 on Q1 in `process-audit/test_series_summary.py` go with the tests that held them, so that no quotation of a changed sentence stays in that file. The fixtures of `process-audit/test_process_versions.py` that build a `gate_times.md`, its gate-run rows or a change of `task-cycle/gate_times.py`, which tested a reading Slice 2 removed, go or are reduced to what their test still checks, with the import of `GATE`, `gate_file` and `gate_row` from `process-audit/test_audit_count.py`.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/test_process_versions.py` ·
  `process-audit/test_series_summary.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:35-42` To do, item 2 ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:10123-10166` WAY-417 ·
  `foundations/part_map.md:131-145` process-audit · `guidelines/coding.md` ·
  `guidelines/coding-measuring-report.md` · `guidelines/coding-shared-module.md` ·
  `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** cheaper
- **Risk:** none
- **Checks:** first the expected header and rows of the count of remarks in
  `process-audit/test_process_versions.py` without Q1, failing before the change. Then
  `python -B process-audit/test_series_summary.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`, whose errors name no line of
  `process-audit/test_process_versions.py`; a search
  `git ls-files -z -- process-audit | xargs -0 rg -n "Q1"`, whose matches lie only in files that
  Slices 4 and 5 change.
- **Depends on:** Slice 2 · Foundation entries, rows 2, 10, 11 and 14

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

### Slice 5 — The instructions drop the two measures, and a correction counts its stages again

- **Goal:** No instruction describes what Slices 1-4 removed from the audit: the reading and
  comparison of the gate times, the answer Q1, the mark of contradiction and the fixed reasons of
  *Discarded attempt*.
  - `process-audit/SKILL.md` leads the session with Q2, Q3 and the mechanism measures, names no
    section *Gate runs* and no error of `gate_times.md`, and keeps the reading of *Review rounds* and
    *Discarded attempt* as plain text. `process-audit/price_list.md` and
    `process-audit/problem_register.md` name no series of gate times; the price list's date and
    prices do not change.
  - `task-cycle/review/SKILL.md` asks for no mark of contradiction; the grades of findings and what
    blocks stay as they are. `task-cycle/skill/SKILL.md` carries no mark into the findings file or
    the record.
  - `task-cycle/record_template.md` opens the sub-item of a round with
    ``findings `reports/<file>.md`:``, for a correction with
    ``findings `reports/correction-<n>-remarks.md`: …``; the forms `review` and `spec` keep their
    openings. *Discarded attempt* reads `none` or gives the reason in plain words and the other
    facts of the attempt that it lists now.
  - The places that point to WAY-405 in `task-cycle/skill/SKILL.md`, `task-cycle/skill/correction.md`
    and `task-cycle/skill/reserved_return.md` still say to record the attempt and its reason, with
    no marker and no withdrawn decision.
  - In "Verification" of `task-cycle/record_template.md` and in step 10 of
    `task-cycle/skill/SKILL.md` the row on a final gate in CI stays, and the clause "so that the
    audit … tells this cycle from one whose measuring script failed" goes. The cycle goes on
    recording gate times, which "Long checks" reads (WAY-421).
  - Settlements to record, row 8: in `task-cycle/skill/correction.md`, the paragraph "Before the
    record's copy is prepared, add the correction's line" also says that `stages.md` and
    `mechanism_measures.md` are counted again, with the sessions of the correction, before the new
    copy. It points to step 12 of `task-cycle/skill/SKILL.md` for the call and for a script that
    fails, and does not repeat them. The requirement that a message names the file of remarks stays.

  The description of the share of the cost in fix rounds in `process-audit/SKILL.md` stays, except
  its reference to WAY-404, which becomes WAY-337: Slices 7 and 9 change the rest.
- **Change:** `process-audit/SKILL.md` · `process-audit/price_list.md` ·
  `process-audit/problem_register.md` · `task-cycle/review/SKILL.md` · `task-cycle/skill/SKILL.md` ·
  `task-cycle/record_template.md` · `task-cycle/skill/correction.md` ·
  `task-cycle/skill/reserved_return.md`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:29-42` To do, items 1 and 2 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:67-70` To do, item 6 ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:9672-9844` WAY-339 ·
  `foundations/decisions.md:9846-9881` WAY-350 · `foundations/decisions.md:10008-10121` WAY-416 ·
  `foundations/decisions.md:10123-10166` WAY-417 · `foundations/decisions.md:9181-9254` WAY-421 ·
  `foundations/decisions.md:10168-10202` WAY-435 · `foundations/decisions.md:10204-10231` WAY-436 ·
  `foundations/part_map.md:106-118` task-cycle · `foundations/part_map.md:131-145` process-audit ·
  `guidelines/prose.md`
- **Model:** same — the change crosses the instructions of several parts of the process
- **Risk:** none
- **Checks:** `python -B elements/common/test_foundation_check.py
  FoundationCheckTest.test_the_way_foundation_passes`, which the earlier slices left failing;
  `python -B elements/common/foundation_check.py`; `python -B task-cycle/test_remarks_check.py` and
  `python -B project-level/test_blocked_request_line.py`, which read the template; from the root in
  a POSIX shell, reading the matches and not the exit code,
  `git ls-files -z -- ':!.the-way' ':!foundations' | xargs -0 rg -nU "contradiction\s+with\s+the\s+settlements|mark\s+of\s+(a\s+)?contradiction|contradiction\s+came\s+out|whose\s+measuring\s+script\s+failed"`,
  whose matches are only tests of the old sub-item form and, in `process-audit/`, sentences on a
  missing `mechanism_measures.md`;
  `git ls-files -z -- process-audit | xargs -0 rg -nUi "gate\s+times?|gate\s+runs|\bQ1\b"`, with no
  match that says the audit reads or compares them.
- **Depends on:** Slice 4 · Foundation entries, rows 1, 2 and 8-14

### Slice 6 — A turn is tied to its round also where its message did not name the round's file

- **Goal:** The command ties a subagent's turn to a fix round by three more rules, and the one share
  of the cost in fix rounds uses them. A review's findings file is a file with `findings` in its
  name, as now; the human's `correction-<n>-remarks.md` is none.
  - First rule: a review's findings file that stands only in the text of a round's sub-item, its
    continuation lines and nested lines included, belongs to that round and is no longer a file the
    record does not name.
  - Second rule, only for a round that fewer than two turns point to: a turn also counts whose
    handoff file names a file of that round, also where its message names the file of another round.
    A handoff file is a file of `reports/` that the message names and that has `handoff` in its name.
  - Third rule, only for a round that exactly one turn points to after the second: each later turn
    also counts whose message names a report given in the round's text and names no findings file,
    neither a review's nor the human's remarks. Choice 4: "A report given in the round's text is each
    file of `reports/` named there that is neither a findings file, nor the human's remarks, nor a
    handoff."
  - Where a round still has fewer than two turns, or a findings file remains that the record does
    not name, the share is unknown with its reason, as now.

  Handoff files are read from the copy of the record in git history with the safeguards of its other
  files: a regular file of the copy only, at most `MAX_BYTES`, UTF-8, no link followed, a git
  failure giving a reason and never a crash. Each is read at most once for a cycle and only where a
  rule needs it, and each search of a text costs no more than its length. Choice 5: "A handoff file
  that cannot be read names no file for the second rule." No known share changes.
  Each test that holds a sentence of WAY-337 carries its line `decision:`.
  The function
  `fix_rounds_share` is divided so that each function stays under the threshold of WAY-385. The
  change is run once on real records (WAY-437), with a locations file whose key `audit_results`
  names a directory made in the executor's own directory for working copies; the report compares the
  shares with a run on the slice's base. The rules of the tie stand in WAY-438 now: each test that holds one of its sentences carries its line `decision:` for WAY-438.
- **Change:** `process-audit/record_items.py` · `process-audit/record_reading.py` ·
  `process-audit/audit_count.py` · `process-audit/test_record_items.py` ·
  `process-audit/test_record_reading.py` · `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:43-49` To do, item 3 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:99-111` Context ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:10008-10121` WAY-416 ·
  `foundations/decisions.md:8160-8195` WAY-437 · `foundations/decisions.md:12481-12527` WAY-385 ·
  `foundations/invariants.md:562-570` audit-count-refuses-record-links ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:68-99` Review rounds ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:749-898` CraftedInput ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — new rules that tie turns to rounds cross the reading and counting modules of a trust boundary, near the limit of reading
- **Risk:** trust boundary — `process-audit/record_items.py`, `process-audit/record_reading.py` and
  `process-audit/audit_count.py`, which now also read handoff files from git history
- **Checks:** first a failing test for each rule: a findings file only in the round's text; a turn
  tied by its handoff; a later turn tied by the round's report. Tests also show that the second and
  third rules change nothing where two turns already point to the round, and that a handoff that is a
  symbolic link, too large or not UTF-8 ties no turn and ends the run in no error. Then
  `python -B process-audit/test_record_items.py`; `python -B process-audit/test_record_reading.py`;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the two runs on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes each, in which
  no known share differs from the base.
- **Depends on:** Slice 4 · Foundation entries, row 6

### Slice 7 — Two shares in place of one

- **Goal:** The section *Cost* gives two shares for each cycle in place of one. Choice 1: "The columns
  are `Share of the cost in fixes after a review` and `Share of the cost in corrections after the
  human's remarks`; in *Unknown values* the values are `Share after a review` and `Share after the
  human's remarks`."
  - The second share takes the rounds whose sub-item opens with
    `reports/correction-<n>-remarks.md`; the first takes every other fix round, the fix of a red gate
    and the round of a spec's review included. A turn that serves rounds of both kinds counts once,
    in the second. The sum is the share the command gave before.
  - `0.0%` stands only where the record says that the cycle had no round of that kind.
  - Where the copy holds a file `reports/correction-<n>-remarks.md` and no sub-item of a round opens
    with it, the second share is unknown; its reason says that the record of the cycle and the
    report of its stages do not agree, and names the file. The first share stays given.
  - A correction that *Corrections after the request opened* gives as `target-branch · none` alone
    does not make it unknown.
  - Where the rounds cannot be tied to their turns, both shares are unknown with the reason the one
    share has now. The rules that tie a turn, those of Slice 6 included (the findings file in the
    round's text, the handoff file, the later turn with the round's report), do not change.

  No version, series or comparison gets a share or a median of one, and *Fix rounds* stays one
  number of all rounds. A cycle that changed the script that measures the cost has both shares
  unknown for that reason. The head of `audit_count.py` and `process-audit/SKILL.md` describe the
  two shares and the rules that tie a turn to a round. Each test that holds a sentence of WAY-337
  carries its line `decision:`. The test
  `Cost.test_the_stage_report_cycle_stages_writes_gives_the_share` keeps its name, by which WAY-400
  and `guidelines/testing.md` name it as the exemplar of its level. The change is run once on real records
  (WAY-437), with a locations file whose key `audit_results` names a directory made in the
  executor's own directory for working copies. The sentence of the result at `process-audit/audit_report.py` on which turns the share counts ("given one of those findings files") says the tie as WAY-438 gives it since Slice 6.
- **Change:** `process-audit/record_items.py` · `process-audit/record_reading.py` ·
  `process-audit/audit_count.py` · `process-audit/audit_report.py` ·
  `process-audit/version_analysis.py` · `process-audit/SKILL.md` ·
  `process-audit/test_record_items.py` · `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:50-59` To do, item 4 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:87-92` the second question ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:68-99` Review rounds ·
  `task-cycle/record_template.md:264-275` Corrections after the request opened ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:640-746` a changed stage script ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — two shares cross the reading, counting and report modules near the limit of reading
- **Risk:** trust boundary — `process-audit/record_items.py`, `process-audit/record_reading.py` and
  `process-audit/audit_count.py`, which read records of cycles from git history
- **Checks:** first a failing test: a record with a round after a review, a round after the human's
  remarks and a turn that serves both gives the two shares, worked out by hand. Tests also cover each
  zero, a remarks file that no round opens with, and the exception of `target-branch · none`, also
  beside another pair. Then `python -B process-audit/test_record_items.py`;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the run on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes.
- **Depends on:** Slice 5 · Slice 6 · Foundation entries, rows 3, 4 and 7

### Slice 8 — A cost that lacks a whole correction is marked incomplete

- **Goal:** Where the copy of a record holds `reports/correction-<n>-remarks.md` and `stages.md` holds
  no turn whose message or handoff file names it, the cost of the cycle is incomplete. Each correction
  is checked apart.
  - A correction given as `target-branch · none` alone in *Corrections after the request opened* does
    not count. Where the files that the turns were given cannot be read from `stages.md` — an older
    form, or a turn that reads `unknown` — nothing is marked. Choice 6: "Where a handoff file that a
    turn names cannot be read, the cost is not marked incomplete for a correction that no turn is
    seen to name."
  - Choice 2: "The cell of the cost reads `<amount> (incomplete)`, and *Unknown values* gives the
    reason under the value `Complete cost`, naming the file of the correction." Both shares, the one
    of the fixes after a review and the one of the corrections after the human's remarks that Slice 7
    brought, are unknown with the same reason. This holds before any tie of turns to rounds is
    judged.
  - A cycle that changed the script that measures the cost has its cost unknown and no mark.
  - The working time and the mechanism measures of the cycle are not marked.

  Slice 9 takes the incomplete cost out of the medians and the comparisons and describes the mark in
  `process-audit/SKILL.md`. Each test that holds a sentence of WAY-337 carries its line `decision:`.
  The change is run once on real records (WAY-437), with a locations file whose key `audit_results`
  names a directory made in the executor's own directory for working copies; the report names the
  cycles marked, of which the task expects `wiedza` and `odrzucony-zapis-bez-utraty` alone.
- **Change:** `process-audit/record_reading.py` · `process-audit/audit_count.py` ·
  `process-audit/version_analysis.py` · `process-audit/audit_report.py` ·
  `process-audit/test_audit_count.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:60-66` To do, item 5 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:81-86` the first question ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/invariants.md:562-570` audit-count-refuses-record-links ·
  `foundations/part_map.md:131-145` process-audit ·
  `task-cycle/record_template.md:264-275` Corrections after the request opened ·
  `process-audit/test_audit_count.py:1-346` helpers ·
  `process-audit/test_audit_count.py:640-746` a changed stage script ·
  `process-audit/test_audit_count.py:1095-1510` the fix rounds of Cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — the incomplete cost crosses the reading, counting and report modules near the limit of reading
- **Risk:** trust boundary — `process-audit/record_reading.py` and `process-audit/audit_count.py`,
  which read records of cycles from git history
- **Checks:** first a failing test: a copy with a remarks file that no turn names gives the marked
  cost and both shares unknown with the reason. Tests also cover a handoff that names the file, the
  exceptions, and two corrections of which one is missing. Then
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the run on real records in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes.
- **Depends on:** Slice 7 · Foundation entries, row 5

### Slice 9 — An incomplete cost enters no median, and the shares are compared on real records

- **Goal:** A cost that Slice 8 marks incomplete, because the report of the stages holds no turn of a
  correction after the human's remarks, enters no median of the cost, no Q3 and no comparison before
  and after a fix. Choice 3: "Each table that gives a median cost has the column `Cycles left out,
  cost incomplete` beside it, `0` where none was left out." `Cycles with a known cost` counts the
  costs of the median alone. The head of `audit_count.py`, the text of the result and
  `process-audit/SKILL.md` describe the mark `(incomplete)`, the value `Complete cost` of *Unknown
  values*, the column and what the session says of them. Each test that holds a sentence of WAY-337,
  WAY-339 or WAY-417 carries its line `decision:`.

  The executor then makes the comparison of the acceptance criteria once, on the real records of
  the-way and loop2, and gives its result in the report. It sets the command as the change leaves it
  against the command at the plan's base, d4770acb, both with today's price list, each with a
  locations file whose key `audit_results` names a directory of its own in the executor's directory
  for working copies. Nothing is written into the directory of the audit's results, and the report
  names the keys and no path that they hold. It shows that:
  - for each cycle whose share is known at the base, the sum of the two shares, or the share after a
    review alone where the one after the human's remarks is unknown, equals that share, compared as
    unrounded values;
  - eight cycles gain a share: `mapy`, `przyciecie-komentarzy`, `siedziba-i-postac`,
    `testy-karty-i-python`, `ci-przy-pr`, `przywrocic-decyzje-drogi-agenta`, `spotkanie-rzemieslnika`
    (after a review alone) and `installer-preview-ignores-line-endings`;
  - exactly `wiedza` and `odrzucony-zapis-bez-utraty` are marked incomplete.

  A cycle whose record came after 2026-12-22, when the task counted these lists, is reported apart.
  A difference among the earlier cycles is reported with its cause and is never settled by a name of
  a cycle in the code. `task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` are not
  changed.
- **Change:** `process-audit/series_summary.py` · `process-audit/version_analysis.py` ·
  `process-audit/audit_report.py` · `process-audit/audit_count.py` · `process-audit/SKILL.md` ·
  `process-audit/test_series_summary.py` · `process-audit/test_process_versions.py`
- **Read:** `.runs/task-cycles/audit-drop-two-measures/task.md:43-66` To do, items 3-5 ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:72-86` Acceptance criteria and the first question ·
  `.runs/task-cycles/audit-drop-two-measures/task.md:99-111` Context ·
  `foundations/decisions.md:9608-9670` WAY-337 · `foundations/decisions.md:9672-9844` WAY-339 ·
  `foundations/decisions.md:10123-10166` WAY-417 · `foundations/decisions.md:8160-8195` WAY-437 ·
  `foundations/part_map.md:131-145` process-audit ·
  `process-audit/test_process_versions.py:1-160` helpers ·
  `process-audit/test_process_versions.py:1895-2030` CostFalls and the helpers of SeriesImages ·
  `process-audit/test_process_versions.py:2202-2362` the comparisons of the cost ·
  `guidelines/coding.md` · `guidelines/coding-measuring-report.md` ·
  `guidelines/coding-shared-module.md` · `guidelines/testing.md` · `guidelines/prose.md`
- **Model:** same — the comparison on real records asks for a diagnosis of every difference
- **Risk:** trust boundary — `process-audit/audit_count.py`, of which only the description at its
  head changes
- **Checks:** first a failing test in `process-audit/test_series_summary.py`: a median, a Q3 and a
  comparison leave the marked cycle out and count it. Then
  `python -B process-audit/test_series_summary.py`;
  `python -B -m unittest discover -s process-audit -p test_process_versions.py` in the background;
  `python -B process-audit/test_audit_count.py` in the background;
  `python -B agent-instructions/test_size_invariant.py`;
  `python -B elements/common/foundation_check.py`; the two runs of the comparison in the background
  (`python -B process-audit/audit_count.py --locations <file>`), about five minutes each;
  `git diff --quiet d4770acb -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py`.
- **Depends on:** Slice 8 · Foundation entries, rows 5, 12 and 14

## Coverage

| What the task requires | Slices or entries |
|---|---|
| *To do* 1: no comparison, series or list of gate times; the mechanism measures unchanged | Slices 1, 2 |
| *To do* 1: `gate_times.md` is not opened and gives no error | Slice 2 |
| *To do* 1: the head of `task-cycle/gate_times.py` | Slice 2 |
| *To do* 1: WAY-350, WAY-339, WAY-416, WAY-417, WAY-421, `audit-series-script-paths` and its test | Foundation entries, rows 1 and 12-16; Slice 2 |
| *To do* 1: `process-audit/SKILL.md`, `task-cycle/record_template.md` and the same clause in step 10 | Slice 5 |
| *To do* 2: no Q1; Q2 and Q3 keep their names; the old form is read | Slices 3, 4 |
| *To do* 2: the reviewer, the orchestrator, the template, the reasons of a discarded attempt | Slice 5 |
| *To do* 2: WAY-404, WAY-405, WAY-417, WAY-337 | Foundation entries, rows 2, 9-11 and 14 |
| *To do* 3: the three rules and the reading of handoff files | Slice 6; Foundation entries, row 6 |
| *To do* 4: two shares, zero, unknown, the exception, no median | Slice 7; Foundation entries, rows 3, 4 and 7 |
| *To do* 5: the incomplete cost, its exceptions, the medians, both shares | Slices 8, 9; Foundation entries, rows 5, 12 and 14 |
| *To do* 6: the new count before the new copy | Slice 5; Foundation entries, row 8 |
| Acceptance criteria: the comparison on real records, nothing written into the results | Slice 9 |
| Acceptance criteria: `cycle_stages.py` and `stage_transcripts.py` unchanged | Slice 9 |
| Settlements to record, rows 1-7 | Foundation entries, rows 1-7; the slices that each row names |
| Settlements to record, row 8 | Slice 5 |

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| 1. The columns are `Share of the cost in fixes after a review` and `Share of the cost in corrections after the human's remarks`; in *Unknown values* the values are `Share after a review` and `Share after the human's remarks`. | One column with two numbers in a cell, which no table reader can sort or compare | A rename in the report, the skill and the tests |
| 2. The cell of the cost reads `<amount> (incomplete)`, and *Unknown values* gives the reason under the value `Complete cost`, naming the file of the correction. | The whole reason in the cell, which makes the table hard to read | The place of a text moves |
| 3. Each table that gives a median cost has the column `Cycles left out, cost incomplete` beside it, `0` where none was left out. | A note under a table only where something was left out: a reader must match it to its row | A column more in three tables |
| 4. A report given in the round's text is each file of `reports/` named there that is neither a findings file, nor the human's remarks, nor a handoff. | Only a file with `report` in its name: the names of reports differ between cycles | A turn is tied to a round it did not serve; the comparison of Slice 9 shows a changed or an unexpected share |
| 5. A handoff file that cannot be read names no file for the second rule. | The share unknown at once, although the turns may suffice without it | A share stays unknown with the reason of too few turns |
| 6. Where a handoff file that a turn names cannot be read, the cost is not marked incomplete for a correction that no turn is seen to name. | Marking it all the same: the mark would claim a missing cost that nobody established | An incomplete cost enters a median unmarked |
| 7. The two removals and the incomplete cost each take two slices, one for the groups of cycles and one for the reading. | One slice for each: its files exceed the limit of reading | More handoffs |
| 8. The withdrawals stand in the foundation step, and the check of the foundation fails until Slice 5. | Withdrawing WAY-404 and WAY-405 in the last slice that names them: the entries and WAY-337 would contradict each other until then | A foundation fault of Slices 1-4 is seen only by its error lines, which their *Checks* read |
| 9. No part of a file moves out ahead of the additions. `record_reading.py` has 1066 lines; Slices 2 and 4 take about 300 away and Slices 6-8 add about 250, so it stays under 1200. | A new module for the ties of turns to rounds: a further file of the trust boundary with no threshold that asks for it | A move at the slice that passes the threshold, by WAY-365 |
| 10. Each slice that changes how records are read runs the command once on real records. | One run in Slice 9 alone: WAY-437 asks it of the author of each such change | About five minutes of a background run for each |
