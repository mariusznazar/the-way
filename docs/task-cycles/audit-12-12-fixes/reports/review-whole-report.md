PASS 5306a5fdfdfef46131e6fd3bab9c7c4c182083ee

# Review of the whole change — audit-12-12-fixes

Range `c81d2fa3..5306a5fdfdfef46131e6fd3bab9c7c4c182083ee`, two commits (`1982c00a`, `5306a5fd`),
one author, no spec, no plan, no slices. `git rev-parse HEAD` in the reviewed worktree gives the
head named in the dispatch.

## Findings

### Critical

none

### Important

none

### Minor

1. `task-cycle/skill/SKILL.md:440-442` — within the task (its *To do* 3 and 4, answer A2). The
   orchestrator's own instruction for a slice that proves too large ends "Record it under *Slices
   returned too large*." with no pointer to the form `task-cycle/record_template.md:53-59` now gives,
   while its twin for a discarded attempt a few lines above (`task-cycle/skill/SKILL.md:426-429` and
   `:436-438`) says "as `task-cycle/record_template.md` gives it, a sub-item of its own where the
   cycle discarded an attempt before, that attempt rewritten as a sub-item too". Why it matters: after
   this change the first slice returned too large is written beside the colon; when a second one comes
   later in the same cycle, an orchestrator that only appends it as a line under the first leaves text
   beside the colon, and `read_too_large` (`process-audit/record_reading.py:584-588`) then counts the
   whole item as one slice with no reason and no `unknown` — a silent undercount of Q2, the shape the
   task accepted only for several slices written on one line (answer A2). The template's sentence
   ("Where more than one slice was returned too large, nothing after the colon …") holds the rule,
   but the step that writes the item does not send the orchestrator to it, nor say that the first
   slice is to be rewritten as a sub-item. Evidence: the two passages quoted; the reading of
   `read_too_large` at the head (text beside the colon returns `1, None` before the lines under it
   are looked at), held by `process-audit/test_record_reading.py`
   `test_the_lines_under_that_text_are_details_of_the_one_slice`, case "sub-items".

2. `foundations/decisions.md:9220-9221` (WAY-339, binding sentence) — within the task (its
   *Settlements to record* row 4, *To do* 6 and 7). Row 4, which goes to "sentence of WAY-339",
   carries "a spadek liczony jest względem tego samego repozytorium"; the rewritten binding sentence
   says only that the three measures "stand apart for each repository wherever shown, so no median of
   them joins two products' cycles". A fall of one repository's median set against another
   repository's median of the previous version joins no median, so the sentence alone does not
   forbid it; the clause stands only in *Verification* (`foundations/decisions.md:9256-9260`, "a fall
   and the answer Q3 being set against the same repository"), and in the tests
   (`process-audit/test_process_versions.py`
   `test_each_repository_has_its_own_mechanism_rows_and_its_own_fall`,
   `process-audit/test_series_summary.py`
   `test_each_repository_has_its_own_pairs_set_against_its_own_side`). The code does what the row
   says, so this is no departure of the code from the entry; it is the row's clause left out of the
   binding part, which the author names in its *Choices* as a cut forced by the limit of 600 words of
   binding sentences (WAY-339 now stands at exactly 600). The cost's Q3 was in the same state before
   the change. Minor because tests and *Verification* hold the clause and a later change that broke
   it would fail them.

3. `process-audit/version_analysis.py:781` — within the task (*To do* 6). The comment of
   `NO_MEASURE` still reads "the measure cell of the one row of a version that gives no value"; after
   the change the mechanism measures write that row for a repository on a version
   (`process-audit/version_analysis.py:843-844`), and only the gate times keep it for a version
   (`:899-900`). A comment that stopped being true; no behaviour depends on it.

## Declined to judge

- A text beside the colon of *Slices returned too large* that means no slice in other words — `0`,
  `no`, `n/a` — is now counted as one slice (`process-audit/record_reading.py:587-588`), where before
  it gave `unknown`. The task settles that any text beside the colon is one slice (*To do* 3, answer
  A2) and puts a check of the field's form out of scope; the 134 records of the-way's own history
  that hold the item all write `none` (search below), so I set it aside.
- How readable the longer tables of the mechanism measures (15 rows for each repository in the image,
  the comparison and each version) are to the human in the session of the audit: a matter of the
  answer A4, which accepted more rows, not of this change's correctness.

## Against the task

| Point | Where it is met | Verdict |
|---|---|---|
| *To do* 1 | `process-audit/record_reading.py:125-127`, `:789-807`, `:1049-1057`; `process-audit/audit_count.py:297-301`; tests `test_a_gate_file_of_no_byte_is_read_as_a_copy_without_it_and_says_it_is_empty`, `test_a_gate_file_that_holds_a_byte_and_no_table_is_still_a_missing_field`, `test_an_empty_gate_file_of_a_cycle_that_changed_the_gate_says_the_tool_changed` | met; zero bytes told by the size `git ls-tree -l` gives, white space and a byte order mark alone stay a missing field (answer 1), the changed-tool reason still wins (*Context* A1) |
| *To do* 2 | `process-audit/SKILL.md:142-145`, `:223-226` | met |
| *To do* 3 | `process-audit/record_reading.py:576-599`; `process-audit/test_record_reading.py` | met: text beside the colon is 1 with or without lines under it, `none` alone 0, `none` with lines `unknown`, sub-items with nothing beside the colon one each |
| *To do* 4 | `task-cycle/record_template.md:53-59` | met, on the pattern of *Discarded attempt* |
| *To do* 5 | `task-cycle/change/fix.md:3-4`, `:17-18`; `task-cycle/change/SKILL.md:25` | met, agent's side, WAY-406 cited |
| *To do* 6 | `process-audit/series_summary.py` (`mechanism_image`, `mechanism_comparison`), `process-audit/version_analysis.py` (`mechanism_rows`, `repository_measure_rows`, `falls_answer`), `process-audit/audit_report.py` (headers and the printed text), `process-audit/audit_count.py:209-248`, `process-audit/SKILL.md:238-341` | met: the three tables start with *Repository*, pairs only for a repository with cycles on both sides, a repository with no value has one `—` row on a version, falls against the same repository |
| *To do* 7 | `foundations/decisions.md:9220-9221`, `:9256-9260`, `:9311-9321`, `:9361-9366` | met, save the clause of Minor 2; *Rationale* and *Rejected* no longer say the mechanism measures stay common, the count of remarks stays common |
| *To do* 8 | `foundations/decisions.md:9559-9564`, `:9582-9586`, `:9616-9622`, `:9637-9643` | met: sentence, *Verification*, reason and price in *Rationale*, the variants of A1 (b, c) and 1 (b) in *Rejected* |
| *To do* 9 | `task-cycle/skill/foundation_step.md:33-35` | met word for word |

*Settlements to record*: rows 1 and 4 in WAY-416 and WAY-339 (row 4 save Minor 2), rows 2, 3 and 5 in
the files the rows name. Nothing taken from the task's sources is altered or invented that I found:
the *Rejected* of WAY-416 and WAY-339 add only the variants the task's *Not chosen* gives.
*Decisions in play*: WAY-405, WAY-417, WAY-406 and WAY-114 unchanged, and the change agrees with each.

## Against the foundation and the guidelines

- WAY-416 as written: the code gives no `Error:` and no change of the exit code for a file of zero
  bytes, a reason that says it is empty, and a missing field for white space or a byte order mark
  alone — the three tests above hold each part; WAY-344's general rule is untouched.
- WAY-339 as written: image, comparison and rows per version of the mechanism measures stand for each
  repository; the cost and the gate totals unchanged. The 16 lines `decision: WAY-339 "Only the cost,
  the total time of a gate run"` quote the new sentence's start.
- Trust boundary (`process-audit/record_reading.py`, `process-audit/audit_count.py`): the new branch
  in `read_optional` acts only after `read_file` returned text, so a symbolic link or a non-regular
  entry of size 0 is still refused as "no regular file" before the size is looked at; the invariant
  `audit-count-refuses-record-links` holds. Probe below.
- No invariant test changed. No reserved choice. No screenshot, no user interface.
- `guidelines/coding.md`: the size rule — no function or file newly over a threshold (run on base and
  head below); the field-missing rule — WAY-416 prevails for the command and is kept. Linter and
  formatter invariants pass on the head.
- `guidelines/testing.md`: the new `process-audit/test_record_reading.py` is a unit test of a rule
  over lines, the lowest level that catches it; its expected values are written out with their source
  (the task's *To do* 3) in a comment; changed expectations in the three changed test files each name
  their cause on the side of the requirement (the task's *To do* 1 and 6). The tests fail when the
  behaviour breaks: the author's report gives the runs written first and failing for the expected
  reason, and I found no branch, value or comparison in the code made for a test's input (WAY-409).
- The author's own-work check (point 6, the width of every table on a real history under two keys)
  fits where the change is widest; the walk was not performed for the stated reason that the-way
  settles no way to a running product of its own, with three cases drawn from the task's
  requirements, each unchecked with that reason (WAY-406, WAY-407).

## The structure of the code the change leaves

`python -B task-cycle/change_file_sizes.py c81d2fa3 5306a5fd…` (exit 0): `record_reading.py`
1052 → 1066, `version_analysis.py` 1095 → 1119, `audit_report.py` 686 → 706, `audit_count.py`
904 → 915, `series_summary.py` 394 → 400. The size invariant's test passes on both the base and the
head worktree, so the change pushed nothing over a threshold. `mechanism_rows` was divided, the body
for one repository moved into `repository_measure_rows`. Code with no user after the change: the
import of `measure_number` in `version_analysis.py` was replaced by `measure_values`; nothing left
unused that I found. A name that stopped being true: Minor 3.

## Checks run

| Check | Where | Result |
|---|---|---|
| `git rev-parse HEAD` | reviewed worktree | `5306a5fd…`, the dispatch's head |
| `python -B task-cycle/change_file_sizes.py c81d2fa3 5306a5fdfdfef46131e6fd3bab9c7c4c182083ee` | reviewed worktree | exit 0 |
| `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"` | worktree of the base | 4 tests, OK |
| same | worktree of the head | 4 tests, OK |
| `python -B -m unittest discover -s agent-instructions -p "test_*invariant*.py"` (linter, formatter, size, scripts) | worktree of the head | 22 tests, OK |
| `python -B -m unittest discover -s process-audit -p "test_record_reading.py"` | worktree of the head | 6 tests, OK |
| `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` | worktree of the head | 66 tests, OK |
| `python -B -m unittest test_audit_count.GateRunsMeasures test_process_versions` (in `process-audit/`) | worktree of the head | exit 0: 92 tests, OK, 244 s (started 13:04:57, ended 13:09:01) |
| `python -B instruction-files/check_instructions.py` | reviewed worktree | exit 0: 0 error, 0 warn, 5 info |
| `python -B elements/common/foundation_check.py` | reviewed worktree | exit 0, 0 errors |
| probe `python -B <worktree>/.runs/review-whole/probe_empty_gate.py` (in `process-audit/` of the head worktree): `gate_times.md` as a symbolic link with an empty target, as a link to an empty file outside the record, and as an empty file of mode 100755 | worktree of the head | 3 tests, OK: both links "`gate_times.md` of the copy is no regular file", the executable file "… is empty: a run stopped before it wrote a row"; no finding |
| search of the-way's own history for the forms of *Slices returned too large*: `git grep` of `^- Slices returned too large:` in every commit `Add the record` reachable from `c81d2fa3` | reviewed worktree | 132 × `none`, 2 × `none.`; no other form |
| repeat of the author's search for other places: `git grep` for "cost and the total time", "stay common", "no median of either", "mechanism", "Slices returned too large", "returned too large", "into its *Relations*", "the cycle's", "repeat the walk", "no walk", "empty", "zero bytes" | reviewed worktree | no place left saying the old thing; `task-cycle/skill/SKILL.md:442` gives Minor 1 |
| manual: the diff read whole against the task, WAY-339, WAY-416 and the guidelines | — | as above |

Not run: the whole gate (the dispatch leaves it to the orchestrator or CI). No check ran longer than
15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/SKILL.md:420-450` — where the orchestrator records *Slices returned too large*
  and *Discarded attempt*, to see whether the new form reaches the step that writes it (Minor 1).
- `task-cycle/skill/request_template.md:318-330` — where entries marked `the cycle's` reach the
  human, to check that *To do* 9 leaves no other list of the links that mark an entry.
- `task-cycle/change/ui_check.md:15` — the sentence *To do* 5 takes as its pattern.
- `foundations/invariants.md`, the entries `audit-count-refuses-record-links`,
  `audit-series-script-paths`, `test-method-citation`, `script-language`, `script-imports`,
  `script-subprocesses` — the trust boundary and the invariants of the touched parts.
- `process-audit/test_audit_count.py:175-198`, `:795-810`, `:2371-2410` — the helpers and the
  boundary test the probe reuses.

## Working copies

- `.runs/review-whole/base` — worktree of `c81d2fa3`:
  removed with `git worktree remove --force`, then `git worktree prune`.
- `.runs/review-whole/head` — worktree of `5306a5fd`:
  removed the same way.
- `.runs/review-whole/` — the index of decisions
  (`index.md`, `sections.md`), the probe `probe_empty_gate.py` and the log of the long test run:
  removed with the directory. The probe showed no finding, so nothing of it is kept in `reports/`.

## Unread material

Decisions of the index read whole: 6 (WAY-114, WAY-339, WAY-405, WAY-406, WAY-416, WAY-417). No
decision bearing on the change stayed unread; the others of the index (WAY-16, WAY-38, WAY-55,
WAY-63, WAY-89, WAY-160, WAY-344, WAY-164, WAY-255, WAY-260, WAY-261, WAY-365, WAY-373, WAY-375,
WAY-376, WAY-407, WAY-408, WAY-410, WAY-420, WAY-330, WAY-337, WAY-350, WAY-404) were read in the
index by their binding sentences, and the headings outside the selected sections were run through.
Guideline files read whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md`,
`guidelines/coding-shared-module.md`, `guidelines/testing.md`. Part map read whole; glossary read by
its headings and the entries *agent's way to the running product*, *binding part*, *binding
sentence*, *foundation step*, *gate*, *return step*, *slice*, *projected entry*.

## Searches not found or unclear

none
