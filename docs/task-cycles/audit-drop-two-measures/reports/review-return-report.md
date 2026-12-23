PASS c17bfa040d5bf2e197abba84bc5264eadbf590c8

# Review of the return step

Range: `9cb5f728..c17bfa04` (one commit). `git rev-parse HEAD` gave the head of the range.

## Findings

### Critical

none

### Important

none

### Minor

**M1. Comments and docstrings still count what the change removed.** The return step corrects every
place that states as what holds today what the change altered, a comment included (WAY-420). The
author's search used the names of the removed things ("Q1", "gate times"), and these places name
only their number or their answers:

- `process-audit/version_analysis.py:930-931`, docstring of `process_versions`: "answer the three
  questions of each version". Q1 is gone, and Q2 and Q3 are two.
- `process-audit/test_process_versions.py:1352`, docstring of `SeriesImages`: "each of the four
  kinds". The kinds are now the cost, the count of remarks and the mechanism measures; the tuple
  `KINDS` of `SeriesComparisons` and its docstring say three. The same docstring cites WAY-350 as a
  source of the images, and WAY-350 now says that no times are compared.
- `process-audit/test_process_versions.py:1717-1718`, comment of
  `test_the_count_of_remarks_gives_the_two_sides_and_no_answer_of_its_own`: "a (yes) and b (no)",
  "c (unknown) and d (no)". These are the answers Q1 of the four cycles. The test asserts only Q2,
  which is `no` on both sides, so a reader takes them for a contradiction with the expected rows.
- `process-audit/test_audit_count.py:689`, `:702` and `:705`: "the files of the other two groups",
  "the two other files". Beside `stages.md` one file is left, `mechanism_measures.md`; the second
  was `gate_times.md`.

Evidence: the lines at the head; at the base `d4770acb` the same words stood while Q1, the gate
times and their file were still read. Why it matters: a reader looks for a question, a kind and a
file that do not exist. No value and no assertion depends on them, so the grade is Minor.

**M2. The head of `audit_count.py` says too little about when the audit reads handoffs.**
`process-audit/audit_count.py:280-281`: "the audit reads of a copy the handoffs of its `reports/`
alone, where a round lacks a turn (WAY-438)". It reads them also where every round has its turns,
when the copy holds a file of the human's remarks that no message names: `unseen_corrections`
(`process-audit/record_reading.py`, called from `add_cost`) reads them to judge whether the cost is
incomplete (WAY-337). The head of `process-audit/record_reading.py:5-6` has the same gap: "the
handoffs of `reports/` that tie a turn to its round (WAY-438)". Evidence:
`Cost.test_a_correction_that_a_message_or_a_handoff_names_leaves_the_cost_complete`, case "the
handoff": both turns name the findings file, so no round lacks a turn, and the content of the
handoff decides the mark. Why it matters: the sentence tells which untrusted files the command
opens. The paragraph on the incomplete cost in the same docstring does name the handoff file, so
the head contradicts itself rather than hides it: Minor.

## What was compared

- **`foundations/decisions.md`.** The range changes only the field *Verification* of WAY-337, 339,
  350, 417 and 438; it alters no binding sentence and takes away no invariant. I compared each part
  of the binding sentences with the tests that carry a line `decision:` for it, and opened the tests
  of the WAY-337 and WAY-438 lines in `test_audit_count.py` and those named below.
  - WAY-337: the unchecked parts are named rightly: the fix of a red gate or red CI among the
    rounds, and the reviewer who marks no contradiction. The other parts have a test with its line.
  - WAY-438: the unchecked parts are named rightly: that only the messages of the fix and its review
    name the file, and that the record names each round by it. The three rules of the tie and the
    unknown shares are held.
  - WAY-339: the part on the incomplete cost left *Verification*, and
    `SeriesComparisons.test_an_incomplete_cost_enters_no_median_no_q3_and_neither_side_of_a_fix`
    holds it with its line.
  - WAY-350: the part "neither reads nor compares" left *Verification*, and two tests hold it with
    their lines. The count of the other runs has no test with a line, so naming it unchecked follows
    the template. The invariant `gate-times-refuses-impossible-entry` holds the deletion of an
    impossible entry and derives from other decisions.
  - WAY-417: `none` is right. Q2 with its sums, Q3, the fall, the image and the median without
    incomplete costs each have a test with its line.
  - The pairs of examples left cover only the unchecked parts.
- **The four added lines `decision:` at tests of WAY-337, the four of WAY-438 and the one of
  WAY-350.** Each quotation stands in its entry (`foundation_check.py`, 0 errors) and each test
  holds the part. The image test holds "does not ask" by its exact row of the count of remarks,
  which has no cell of Q1.
- **Printed texts.** *Fix rounds* is now "the number of rounds the record's *Review rounds* names",
  which agrees with `cycle.rounds = len(rounds)`. The reason "the round that opens with ..." is true
  for a findings file, a spec's findings file and the human's remarks alike.
- **The head of `audit_count.py`.** The new definition of a fix round agrees with WAY-337 and with
  the forms that `record_items.py` reads. M2 is about a passage the range did not change.
- **Renamed tests.** Each of them asserts both shares. No tracked file refers to an old name. No
  assertion changed. No invariant's test changed.
- **Part map.** `process-audit` keeps `gate` in *Depends on*. The tests of the part still name
  `gate/run_tests.py`, so the entry is not false.
- **Settlements.** Rows 1 to 7 stand in WAY-350, WAY-337 and WAY-438, and the return step writes no
  new entry. Row 8 stands at `task-cycle/skill/correction.md:106`.
- **The author's own-work check.** Its requirement fits the weakest place of this step, a part taken
  out of *Verification* with no test. I repeated its break and made five more (below).
- **Guidelines, prose.** The range adds no dash. No departure that I would report.
- **Reserved choice, trust boundary, operation that cannot be undone, code made for a test:** the
  range changes no logic; none.

## Declined to judge

- `unseen_corrections` and `tie_by_handoff` can each read one handoff, twice for a cycle, which the
  author names as left: code from before this range, and no value depends on it.
- The unchecked part of WAY-416: the range does not change it.
- The reasons in `process-audit/record_items.py` that say "findings file" of the file a sub-item
  opens with: code from before this range, and they follow the record's template.

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B process-audit/test_audit_count.py GateTimesNotRead DiscardedAttemptNotRead Cost Locations` | exit 0, 102 tests, 195 s |
| `python -B -m unittest` in `process-audit`: the image test, the test of the incomplete cost and the test of the count of remarks of `test_process_versions`, and `test_record_items` whole | OK, 23 tests, 14 s |
| `git diff --quiet d4770acb c17bfa04 -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py` | exit 0 |
| `git diff 9cb5f728..c17bfa04` searched for added lines with a dash | none |
| `git grep` of each old test name at the head | none found |

A script broke one place at a time in the scratch worktree and ran a class of `test_audit_count.py`
(16 minutes for the six runs one after another):

| Break | Class | Tests that failed |
|---|---|---|
| `is_handoff_file` returns `True` | `Cost` | 12 test methods (the author counts 17 failures, subtests included) |
| the report rule accepts an earlier turn (`!=` for `<`) | `Cost` | 1, `test_a_later_turn_naming_the_report_...` |
| a turn of both kinds counts also after a review | `Cost` | 5 |
| a findings file the record does not name is let pass | `Cost` | 2, one of them with the added line of WAY-438 |
| one turn is enough for a round | `Cost` | 6, one of them with the added line of WAY-438 |
| the word `List date` replaced by another | `Locations` | 2, neither with the added line: this break leaves the refusal in place, so it says nothing about that test |

That `test_a_price_list_that_is_missing_or_wrong_...` holds the date of the price list I judged by
reading: it gives a list with no date and asserts a refusal that names `List date`.

Not run: the gate whole (the handoff excludes it), the whole `process-audit` tests (the author's
run, 342 tests, exit 0, is relied on as the handoff says), Ruff (the author's result is relied on),
and `audit_count.py` on real records, since the range changes no computation.

A long command: the six breaks together took 16 minutes. They ran one after another in one process,
each about 3 minutes; I saw nothing of whether the test file can run in parallel. It is a check of
this review, not of the product.

## Reaches beyond the dispatch

- `elements/decisions/template.md`, "Verification" and "Decision or invariant": the form of the field
  the range rewrites.
- `guidelines/prose.md`, whole: the range changes texts, and `AGENTS.md` asks for it.
- `foundations/invariants.md`: `audit-series-script-paths` and `gate-times-refuses-impossible-entry`,
  to see what holds the parts of WAY-339 and WAY-350.
- `foundations/part_map.md`: the entry `process-audit`, for the author's claim about `gate`.
- `process-audit/record_reading.py`, `record_items.py`, `audit_report.py`, `version_analysis.py` and
  `SKILL.md`, in part: what the changed texts describe.
- The base `d4770acb` of `version_analysis.py`, of the two test files and of WAY-350: whether the
  words of M1 were true before the change.

## Working copies

All stood in
`.runs/review-return/`: a git worktree of
`c17bfa04` in `wt`, the script of the breaks and three logs. Removed, with `git worktree prune`. The
directory is gone and nothing remains.

## Unread material

- `foundations/decisions.md`: read WAY-337, 339, 350, 417 and 438 whole, *Verification* of WAY-416.
- `guidelines/coding.md` and `guidelines/testing.md` were not read; the dispatch names neither.

## Searches not found or unclear

none
