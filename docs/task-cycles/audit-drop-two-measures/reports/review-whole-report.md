PASS 3e4e803ed966fecf2136514749c02eab188b9000

Range reviewed: `a775803e..3e4e803e`. The merge of `a775803e` in `3e4e803e` holds together with the
change: `process-audit/` did not differ between `d4770acb` and `a775803e`, and no text outside
`foundations/` still names the withdrawn WAY-404 or WAY-405.

## Critical

None.

## Important

None. No slice, those with no review of their own (Foundation, Slices 1, 3 and 5) included, gives a
blocking finding.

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

For the return step, no findings: *Verification* of WAY-337, 438, 339, 350 and 417 still says that
no test checks parts which tests of this change now hold. The step brings those lines up to date and
keeps named the columns part of WAY-339 and, unless finding 2 is fixed, its part of WAY-438. The part
map still lets process-audit depend on the gate, though only tests use it now.

For the request: it must name the tests whose line `decision:` was changed or removed and the changed
test of the invariant `audit-series-script-paths` (WAY-03).

For the orchestrator: executor 3 reported that its run on real records overwrote the author's own
latest result of the audit. It also wrote a dated result beside it. Both
come from the code as it stood in the middle of the change, so the human should know, and a run of the
audit after the merge writes the latest result anew.

## Outside the task

1. Records of older cycles whose corrections open with another name of the remarks file, such as
   `correction-remarks.md`, count after a review. WAY-337 gives the one name, so the count is right by
   the decision and low for the human's remarks in those cycles.

## Declined to judge

- Whether the *Rejected* options recorded in the foundation are the human's own words: the material
  I may read does not hold them.
- The number of cycles in the task's context (19 against 18 counted): it changes nothing in the code.

## Parts neither checked nor named:

none

## Checks

| Check | Result |
|---|---|
| `python -B task-cycle/change_file_sizes.py a775803e 3e4e803e` | exit 0; the changed scripts shrink except `record_reading.py`, 1066 to 1086 lines, under the threshold |
| `python -B agent-instructions/test_size_invariant.py`, head | exit 0, so none was run on the base |
| `ruff check` and `ruff format --check` on `process-audit task-cycle` | exit 0 |
| `python -B agent-instructions/test_linter_invariant.py` | exit 0 |
| `test_series_summary`, `test_record_items`, `test_record_reading`, `test_audit_series_scripts` of `process-audit` | exit 0 each |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | exit 0, 4 min 47 s |
| `task-cycle/test_remarks_check.py`, `project-level/test_blocked_request_line.py`, `elements/part-map/test_cross_part_imports.py` | exit 0 each |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py`, reviewed worktree | 0 errors, 0 warnings, 6 infos |
| Four mutations in a working copy | order of repositories and the third of Q2: caught, exit 1; the two of finding 2: not caught, exit 0 |
| `process-audit/audit_count.py` on the real records, base and head, with a copied locations file whose results lay in my directory | exit 0 both, about 9 minutes side by side |

The two real runs hold the same 318 cycles. No cost differs. Two costs are marked incomplete. Eight
cycles gain a share and none loses one. Wherever both runs give shares, the two new shares add up to
the old one within rounding. The output shrinks from 1.26 to 1.03 million characters.

Not run: `process-audit/test_audit_count.py` whole, which the orchestrator runs on the merged tree. I
ran only its class `Cost`, and only with the two uncaught mutations in place, where it passed. The
whole gate was not run, as the handoff says. No walk is due (WAY-437).

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- The locations file in the user's home directory, read by a script to make the two copies for the
  real runs; it printed key names and no values.
- The history of the repositories that file names, read by the two runs of the audit through git.

## Working copies

The directory `.runs/review-whole/` of the reviewed worktree with three git worktrees (`head`, `base`,
`mut`), a virtual environment, the copied locations files and the results of the two real runs. All
removed, and `git worktree prune` run. The probe `reports/review-whole-probe.py` stays as evidence.

## Unread material:

Of the 180 decisions of my selection's index I read 8 whole: WAY-337, 339, 350, 416, 417,
435, 436 and 438. Of WAY-419, 437, 385, 363, 30 and 114 I read the part from *Verification* on, and
their question and answer in part. Every other decision I read in the index alone, and I know of none
among them that bears on the change and is not carried by a file I read. The guideline files were
read whole. Of the part of the merge that came from `a775803e`
I read the changes to `task-cycle/`, `elements/`, `guidelines/` and `agent-instructions/`, with long
lines cut in the printout, and only parts of those to `foundations/`, `project-level/` and
`product-guidelines/`, which this change does not touch outside `foundations/`.

## Searches not found or unclear:

none
