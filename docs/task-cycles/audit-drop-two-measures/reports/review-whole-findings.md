# Findings of the review of the whole change (reviewer's words; 0 blocking; fix range starts at 3e4e803e)

## Minor, within the task

1. `process-audit/record_reading.py`, `tie_by_report` (line 932, the condition at 953-955): a turn
   whose message names the file another round opens with is left out of the third rule even where
   that file has no `findings` in its name. WAY-438 excludes only a turn that names a review's
   findings file, which it defines by the name, or the human's remarks. The result is `unknown` and
   never a wrong share. Evidence: `reports/review-whole-probe.py` prints turns `[2, 3]` for the
   round, and `[2]` once the last turn also names such a file. Drop `path in openings`, or tell the
   human that the decision needs the case.
2. The same condition has two halves that no test holds. With `is_findings_file(path)` removed, and
   apart from that with `path in openings` removed, `test_audit_count.py -k Cost.` still passes. The
   first half is the sentence "names neither a review's findings file" of WAY-438, which only the
   pair of examples holds now. Add a case to
   `test_a_later_turn_is_not_tied_by_a_report_where_the_rule_does_not_reach_it`; otherwise the return
   step must keep that part named as unchecked (WAY-419).
3. `process-audit/record_reading.py:661-664`: a cycle marked incomplete whose *Review rounds* cannot
   be read gets *Fix rounds* `unknown` with no reason in *Unknown values*, because the reason that
   `review_rounds` returns is dropped. The report says that each `unknown` has its reason there.
4. `process-audit/record_reading.py:1001-1013`, `handoff_reader`: a git failure on a handoff is
   taken as a handoff that names nothing, and the reason in *Unknown values* does not say that a
   handoff was not read. The reader then looks for the fault in the record.
5. `process-audit/SKILL.md:228`: "The share after a review is `unknown` where the record names such a
   round" follows two sentences on corrections, so "such a round" reads as a correction. Say "a round
   that counts after a review".
6. `process-audit/SKILL.md:223` and the text of *Cost* in `process-audit/audit_report.py:417` say that
   a turn serves a round where its message names "a findings file" of it. A correction opens with the
   human's remarks, which is no findings file by WAY-438. Name both, as the next clause does.
7. `process-audit/test_record_items.py:47`: the line `decision:` quotes the sentence of WAY-337 on
   corrections, while the test checks that an old mark `, contradiction` is no part of the round. The
   line claims a check that is not there. Quote the sentence on the contradiction or remove the line.
8. `process-audit/audit_count.py`, head, near line 282: "and no `gate_times.md`, whatever it holds
   (WAY-339)". The decision that says so is now WAY-350.
9. `process-audit/record_reading.py`, comment over `MEASURES_FILE` (line 129): it calls this file the
   one the count reads of a record, while the count also reads `cycle.md`, `stages.md` and handoffs.
   Say "for the mechanism measures", as the head of `audit_count.py` does.
10. `task-cycle/skill/SKILL.md:213`, `task-cycle/skill/correction.md:48` and
    `task-cycle/skill/spec_review.md:13` cite WAY-337 for how a turn is tied to its round. That rule
    now stands in WAY-438. (`task-cycle/cycle_stages.py:69` has the same reference and must stay: a
    change of that file starts a new series of the cost, WAY-339.)
11. `process-audit/test_audit_series_scripts.py:5`: a long dash in a sentence the change rewrote,
    against `guidelines/prose.md`.
12. `task-cycle/gate_times.py:80`: the comment on `MAX_DIRECTORIES` repeats what the code does and
    gives no reason for the limit.
13. Lines left unwrapped after an edit: `foundations/decisions.md:9317`,
    `process-audit/SKILL.md:226` and `:245`, `process-audit/audit_count.py:136` and `:268`,
    `process-audit/audit_report.py:420`, `process-audit/version_analysis.py:16` (and the short lines
    10 and 12 there). Wrap them at the width of their file.
14. Branches with no test: a reason that shortens a list of files with "and N more", and a copy that
    holds a file of remarks while its `cycle.md` cannot be read.
