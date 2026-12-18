PASS 147eb9acc87634b5e83e6c5f9ba646503ede0ee8

# Review of correction 1 — readiness-check-length-limits

Range: `919afbed..147eb9ac` (one commit, `147eb9ac`). `git rev-parse HEAD` in the reviewed worktree
is `147eb9acc87634b5e83e6c5f9ba646503ede0ee8`, the head given. `git diff fd0fc7cc 919afbed` is empty
for every tracked file, so the range holds the whole correction. The human's remarks in
`reports/correction-1-remarks.md` take the place of a findings file, as `task-cycle/review/fix.md`
gives.

Counts: blocking 0; Minor 2; outside the task's scope 0. Both Minor findings lie within the remarks.

## The remarks, one by one

- **(a) — made.** In `read_decisions` (`project-level/readiness_check.py:393`) the branch for odd
  headings now takes every line under `### Decisions` that begins with `#` outside a fence and is no
  decision heading. Before it took only `#### ` lines. A level-five heading, `####(new) — …` and a
  level-one line inside an entry are now each an h finding that names the line and the form
  expected. In an approved definition each is a `listed:` line, and the exit code is unchanged. The
  test `test_a_line_beginning_with_a_hash_under_decisions_is_a_finding_that_names_it` replaces the
  test that held the level-five quiet pass. With `readiness_check.py` of `919afbed` put back, that
  test fails (`FAILED (failures=3)`). The probe below also shows a lone `#` and a line `#tag …` in
  the binding text are findings, and a `#` line inside a fence is not.
- **(b) — made.** `quoted_spans` (`elements/common/foundation_text.py:94-110`) now finds each opener
  and its closer with `str.find` from the opener. It remembers a kind of closer once it is found
  missing, so every character is scanned a bounded number of times. Its result is identical to that
  of the old pattern: 100000 random paragraphs of straight and curly marks, `’`, full stops and words
  gave 0 differences from `QUOTED.finditer` with the pattern of `389d57f1`. Eight adversarial
  paragraphs of 200000 openers or pairs each took between 0.10 s and 0.41 s through `excess`. The
  case the remark names, a stray `”` before 200000 unclosed `„`, took 0.29 s (262.5 s at
  `fd0fc7cc`). The docstring's claim is now true. See Minor 1 for the tests.
- **(c) — made.** `project-level/task/skill/read_sources.md:15-20` says a `listed:` line names a
  decision over a limit or a heading under which the check cannot read a decision, and says where
  each goes. The `awaiting approval` row of `project-level/definition_template.md:82` names the
  heading case. The template's item on the limits (`:355-357`) and the description at the head of
  `readiness_check.py:33-35` now say "any other line … that begins with `#`", matching the code.
- **Outside the task, item 1 — made.** `guidelines/coding-shared-module.md:15-16` gains
  `elements/common/foundation_text.py` and `elements/common/command_line.py`, each `copy` with
  `—` as its decision.
  - `command_line.py` is imported by scripts of `task-cycle`, `process-audit` and `project-level`.
    `foundation_text.py` is imported by `project-level/readiness_check.py`.
  - The status agrees with `product-guidelines/coding/kinds.md:21-22`: `do not copy` is for a file
    that breaks a rule, and `copy` is for every other file of the kind.
  - The kind's one rule (WAY-391, "importing a file of the kind runs nothing") holds for both:
    their top level only imports, defines names and sets `sys.dont_write_bytecode`. Importing both
    with an empty input gives exit 0 and no output.
  - WAY-391 still names `relation-model/fingerprint.py` as the one `exemplar`, and its row is
    unchanged, so the violating example of WAY-391 ("another file takes the status `exemplar`") is
    not met.
  - The *Decision* column is `—` on non-exemplar rows, as `product-guidelines/coding/template.md:276-277`
    gives.
  - `elements-common` stands in the file's *Applies to* and `elements/common/` in its *Where in code*.
  - The foundation check, which checks the paths a guidelines file names, reports 0 errors on the
    head tree.
  - See Minor 2 for the invariant's reach.
- **Items 2–5 — accepted.** Nothing to make; the correction changes none of them.

## New findings in the correction

No Critical or Important finding.

`foundation_check.py` reports exactly as before. In a worktree of `147eb9ac` I ran the base's
(`389d57f1`) `foundation_check.py` and `foundation_text.py` against the head's, on the same tree, and
compared the output with `cmp`:
- on the tree as it is: both exit 0 with the same output, "0 errors";
- with WAY-18 edited past every limit, and WAY-118 edited past every limit with a closed straight
  quote, a stray `”`, a `„…”` passage, an unclosed `“` and an unclosed straight `"`: both exit 1
  with the same output, "paragraph 2 … has 9 sentences" counted alike, 3 errors.

The trust boundary at `readiness_check.py` shows no crash and no hang:
- a 200000-character heading is read and reported;
- 100000 odd level-five headings give 100000 findings with no hang;
- all the probe cases ran in seconds.

The approved loop2 definitions stay green. Without `--before-approval` all five exit 0 with the
same `listed:` lines as before. With it they give the same counts as before: MVP2 3, MVP 1, the
others none, and no heading finding.

### Minor findings

1. Within remark (b). `elements/common/test_foundation_text.py`,
   `QuotedSpans.test_a_stray_closer_before_the_openers_ends_no_passage_and_costs_no_square`, and
   `project-level/test_readiness_check.py`,
   `DecisionLengths.test_a_closing_mark_before_many_openers_that_none_closes_is_measured_quickly`,
   assert only the result for 100000 openers, which the quadratic code also gives. A return to the
   quadratic scan would not turn them red: it would make each run take about a minute (measured
   262.5 s at 200000 on `fd0fc7cc`, so about 65 s at 100000) and nothing would fail. This is Minor
   because the result is correct either way and a bound in seconds would be a flaky test. A count of
   the characters scanned, made through a double of `str.find`, would hold linear time without a
   clock.
2. Within the item outside the task. `foundations/invariants.md`, `shared-module-import-runs-nothing`,
   names only `relation-model/fingerprint.py`. The rule `### Importing runs nothing` of
   `guidelines/coding-shared-module.md` names that invariant, but for the two new rows no test holds
   the rule. Only review does: I checked it once, and both modules import without running anything.
   The base gave these files no test, so WAY-419 does not reach this, and the remark asked only for
   the rows. Extending the invariant and its test to every file of the table is a separate change.

## Declined to judge

- A binding-text line that a writer wraps to begin with `#` (for example `#42`) is now a finding
  under `### Decisions`. The remark asks for every line beginning with `#`, and `foundation_check.py`
  also ends an entry's body at such a line, so the two agree.
- `QUOTED.sub` in `elements/common/foundation_check.py:268, 283`, quadratic on many unclosed `“`. It
  lies outside the range and outside the remarks; the author's report names it.
- Headings under `### Invariants` or other subsections are not judged. The remarks name only
  `### Decisions`.

## Checks run

- `git diff 919afbed 147eb9ac`, `git diff --stat fd0fc7cc 919afbed` (empty), `git rev-parse HEAD` —
  read.
- `python -B instruction-files/check_instructions.py` in the reviewed worktree — exit 0, "0 error,
  0 warn, 5 info".
- `python -B gate/run_tests.py project-level` (reviewed worktree, 16:42:03–16:45:26) — exit 0, 331
  tests, OK.
- `python -B gate/run_tests.py elements/common` (reviewed worktree, 16:45:26–16:49:25) — exit 0,
  329 tests, OK.
- `python -B gate/run_tests.py product-guidelines` (reviewed worktree, 16:49:25–16:49:26) — exit 0,
  14 tests, OK.
- `python -B -m unittest test_size_invariant test_linter_invariant test_script_invariants` in
  `agent-instructions/` of the head worktree — exit 0, 22 tests, OK.
- `python -B elements/common/foundation_check.py`, base code against head code on the same tree,
  plain and with the log edited — identical output (`cmp`), exit 0 and exit 1.
- Equivalence of `quoted_spans` with the old pattern on 100000 random paragraphs — 0 mismatches.
  Timing of eight adversarial paragraphs — at most 0.41 s each.
- Probe of 15 crafted headings and layouts through `readiness_check.check(text, True)` and
  `listed_lines` — results above.
- `python -B -m unittest test_readiness_check.DecisionLengths.test_a_line_beginning_with_a_hash_under_decisions_is_a_finding_that_names_it`
  with `readiness_check.py` of `919afbed` — exit 1, `FAILED (failures=3)`; restored afterwards.
- Importing `foundation_text` and `command_line` with an empty input — exit 0, no output.
- `readiness_check.py` with and without `--before-approval` on the five loop2 definitions — results
  above.
- No check ran longer than 15 minutes. The full gate was not run.

## Reaches beyond the dispatch

- `foundations/decisions.md` WAY-391, read whole, to judge the rows and their status.
- `product-guidelines/coding/kinds.md:5-32` and `product-guidelines/coding/template.md:94-110, 271-277`,
  for what `copy` and the *Decision* column mean.
- The importers of `command_line.py`, found by a search of the `.py` files.
- The five loop2 project definitions in the author's private notes, read only by the readiness check.

## Working copies

All under `.runs/review-correction-1/` of the reviewed worktree:
- the worktree `.runs/review-correction-1/head` (`147eb9ac`);
- the probes (`probe_spans.py`, `probe_headings.py`, `edit_log.py`) and the outputs of the runs.

I removed the worktree with `git worktree remove --force` and deleted the directory before
returning. The reviewed worktree, its index and its branch were not changed.

## Unread material

Decisions read whole for this review: 1 (WAY-391). The selection of the whole change stands in
`reports/review-whole-report.md`. Read whole: the remarks and the author's correction report.
`guidelines/coding-shared-module.md` was read whole in the review of the whole change and again in
its changed table.

Read in part: `product-guidelines/coding/kinds.md` (lines 1-32) and
`product-guidelines/coding/template.md` (the ranges on "Files of this kind").

Not read: the other files of `product-guidelines/coding/`. They lead the writing of coding
guidelines, not the edit of a row.

## Searches not found or unclear

none
