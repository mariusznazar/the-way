PASS b2ca6b4ea8798c0454294cb43cd1da7ecbc8f373

# Review of the whole change

Range `d1746f45..b2ca6b4e`, four commits, one author, no plan. `git rev-parse HEAD` is the head given.

## Blocking findings

none

## Minor findings

**M1. Two places still count three checks on the record, and the change adds a fourth.**
`task-cycle/skill/SKILL.md:747` ("in the same edit fill in under *Checks* the runs of the three checks
on the record") and `task-cycle/skill/request_template.md:47` ("also fills in *Checks* with the runs of
the three checks on the record and its copy, which did not exist when the description was first
written"). The change makes *Checks* also name the last run of the check of unread material on the
original (`request_template.md:557`), and that run is made in step 1 of "The record before it is
committed", so it too does not exist when the description is first written. An orchestrator that
follows the count fills in three runs and can leave the fourth out. Both sentences speak of the record
as well as of its copy, so the author's reason for leaving them (the new check does not run on the
copy) does not hold. WAY-420 has the one author change every place that states a count the change
alters. Step 7 of "The record before it is committed" (`SKILL.md:978`) speaks of the copy alone and is
right as it stands. Within the task. Evidence: the lines named.

**M2. A test takes the source of its expected value from the task document.**
`task-cycle/test_unread_material_check.py:119`: "The task's To do 1: the report of the reviewer of the
whole change has no exception." WAY-394 lets a test take its expected value from the foundation, the
glossary, the templates and skills, or the description of the script, "and from no other document". A
reader of the test cannot open the task. The value follows from WAY-442, "The section counts as empty
where its first entry begins with `none`", and from the description of the script. Within the task.

**M3. Two rules in the description of the script have no test.**
`task-cycle/unread_material_check.py:113-117`: under a heading that names unread material alone, the
lines above the first label count as well. With `end = first` replaced by `continue`, all 17 tests
pass, and a gap written there would then pass with exit 0 whenever the label below reads `none`.
`task-cycle/unread_material_check.py:81-83`: a bold label with neither colon nor full stop opens a
section only at the start of a paragraph. With the condition replaced by `if False:`, all 17 tests
pass. The code does both rules correctly today. Within the task. Evidence: the probe of mutants under
*Checks run*.

## Findings outside the task's scope

**O1. Minor, beyond the task. A block at the margin that holds an indented fence is now cut short.**
`task-cycle/request_check.py:119`. The closing marks are now taken at any indent, so a fenced block at
the margin that quotes a list with a code block indented by four spaces or more ends at the inner
opening marks, and the inner code is counted. Before the change such a block was skipped whole. The
task asks for "przy dowolnym wcięciu" and accepts a near case of the same kind, so this follows from
what it settled. None of the 30 real records I extracted holds such a task document; the share fell in
4 of them and rose in none. Input and result:

    Zdanie po polsku jest tutaj.

    ```markdown
    - item

        ```
        the and of the
        ```
    ```

    Dalej po polsku jest zdanie.

`request_check.english_share` gives 0.286 of 14 words at the head and 0.0 of 10 words with the old
pattern; the threshold is 0.2.

## The task, item by item

- *To do* 1: met. The script, its tests, the row in `guidelines/coding-check.md`, the form in
  `task-cycle/record_template.md` for both tables, and the run on a real record in the author's report.
- *To do* 2: met. The text stands as given, joined to a pointer to the new section, with the call and
  the exit codes there; the second run stands in step 1 of "The record before it is committed", before
  the copy.
- *To do* 3 and 4: met word for word.
- *To do* 5: met. Both new tests fail on the old pattern.
- *Settlements to record*, row 1: met by WAY-442. It adds nothing to the settlement and to the answers
  to questions 1, 2, 3 and 5, and its *Rejected* holds only ways the task keeps. The measurements in
  its *Rationale* agree with the task's *Context*.
- The change to `task-cycle/remarks_check.py` moves code into functions with no change of behaviour.
- No invariant test is changed. No reserved choice is taken. No code is made for the input of a test.

## Author's own-work check

It fits the weakest place, the forms of the section. I repeated it on 30 records: no report in which
the script finds no section holds a line with "unread" or "read in part".

## Considered, no finding

- A sentence in place of the *Slices* table counts as no slices, while a missing or empty *Slices*
  section gives exit 2. Two of the 30 records hold such a sentence, both of one author, for which no
  entry belongs in *Slices*. In a planned cycle the reports would still be listed with exit 1, so no
  missing entry passes.
- Five of the 30 records, all of one author, have no *Slices* section and end with exit 2. The template
  gives the table in every record, so the message names a real gap.
- An entry that begins with `none` and goes on to name files read in part counts as empty. The task
  settles this (question 1).

## Declined to judge

- The nested fence of O1, as a change of the pattern the task settled.

**Parts neither checked nor named:** none. In WAY-442 the tests hold which reports are listed, that the
script writes nothing, the report without the section and the reading of `none`; *Verification* names
the times of the runs, the decision and its reason as unchecked.

**Checks the product gives this review:** `guidelines/testing.md` was read whole.

- Level of each test: run by reading. The new tests are files tests, or unit tests in
  `test_request_check.py`.
- Source of each expected value, and values written out: run by reading; M2.
- Changed expected values, weakened or removed tests: run by reading; none in the range.
- Assertions on behaviour, not on implementation: run by reading; no finding.
- Trust boundaries that are only the configuration of another's service: the change touches none.
- From `guidelines/coding.md`, linter comments, sizes, comments, start and end of a script, a missing
  field: run by reading and by the tests below; no finding.
- From `guidelines/prose.md`, the new and altered sentences, with its search for dashes: run. The only
  dashes stand in the form of a decision's heading and of the table of files.
- Mutation tool: none is given (WAY-402).

## Checks run

In a worktree of the head, with 15.4 to 16 GB of memory free:

| Command | Exit |
|---|---|
| `python -B -m unittest task-cycle/test_unread_material_check.py` | OK, 17 tests |
| `python -B -m unittest task-cycle/test_remarks_check.py` | OK, 77 tests |
| `python -B -m unittest task-cycle/test_request_check.py` | OK, 76 tests |
| `python -B -m unittest task-cycle/test_slice_size.py` | OK, 30 tests |
| `python -B -m unittest agent-instructions/test_size_invariant.py` | OK, 4 tests; no function or file over a threshold |
| `python -B -m unittest agent-instructions/test_linter_invariant.py` | 0, 5 tests |
| `python -B -m unittest agent-instructions/test_script_invariants.py` | 0, 13 tests |
| `python -B -m unittest process-audit/test_record_items.py` | 0, 21 tests |
| `python -B -m unittest process-audit/test_record_reading.py` | 0, 6 tests |
| `python -B -m unittest elements/part-map/test_cross_part_imports.py` | 0, 40 tests |
| `python -B -m unittest task-cycle/test_tracked_files_private_paths.py` | 0, 1 test |
| `python -B elements/common/foundation_check.py` | 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | 0, 0 errors, 0 warnings |
| `python -B task-cycle/change_file_sizes.py d1746f45 b2ca6b4e` (reviewed worktree) | wrote its table; the exit code was not read apart |

For the first five the output was read ("OK") and not the exit code. The check of the instruction
files ran in the worktree of the head, not in the reviewed worktree; both stand on the same commit.

- `python -B task-cycle/unread_material_check.py` on 30 real records from git history: 25 ended with
  exit 1 and 5 with exit 2 (see *Considered, no finding*). On `fewer-test-reruns` the result is the one
  the author reports.
- Ten mutants, each put into the head's worktree and taken back, with the test file of the script run
  on each: the old `FENCED_TEXT`; `all` for `any` in `needs_entry`; `rows` alone and `rows or body` in
  `table_cells`; the exit code moved by a report without the section; the tables read with no report in
  need; the cut at the next entry dropped; the cells of *Events* dropped. These eight were caught. The
  two of M3 were not.

Not run:

- `python -B gate/run_tests.py`, the whole gate: held back by the handoff. CI runs it on the request.
- `process-audit/test_audit_count.py` and `elements/common/test_foundation_check.py`: the author
  reports both passing, the functions they use from `remarks_check.py` are unchanged, and CI runs them.

No check ran longer than 15 minutes.

## Sizes

`remarks_check.py` 531 to 554 lines, `request_check.py` 760 and 760, `unread_material_check.py` 209
new, `skill/SKILL.md` 963 to 987. No code is left without a user. The reading of sections is shared
with `remarks_check.py` and not repeated.

## Reaches beyond the dispatch

- `process-audit/` and `project-level/plan_state.py`, by search: whether a script that reads records
  would misread the new entries in *Slices* and *Events*. None reads those cells for paths of reports.
- 30 records of earlier cycles from git history: real input for the script and for the language check.
- `elements/decisions/template.md`: the form of WAY-442. Read up to its section *Examples*.

## Working copies

`.runs/review-whole/` of the reviewed worktree held a worktree of the head, the extracted records, the
index files and the probe scripts. The worktree was removed with `git worktree remove --force` and
`git worktree prune`, and the directory was deleted. `.runs/index.md` and `.runs/sections.md` are not
mine and were left.

**Unread material:** The index of my selection lists 52 decisions in full and 89 by heading alone. I
read 11 of the 52 whole (WAY-05, 148, 160, 288, 294, 344, 419, 420, 437, 439, 442), and two of the
others (WAY-150, WAY-394). WAY-385 was read in part, without the end of its *Rejected*. No decision
that bears on the change stayed unread beyond that. The guideline files `coding.md`, `coding-check.md`,
`coding-shared-module.md`, `testing.md` and `prose.md` were read whole. `task-cycle/skill/SKILL.md` was
read in the passages the change touches, not whole.

**Searches not found or unclear:** none
