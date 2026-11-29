FAIL f87397d412d8cd13619947e7c53a71e668507388

# Review — slice 4: the count reads the round of the review of the spec

Range `8173cdea..f87397d4` (one commit, `f87397d4`); `git rev-parse HEAD` in the worktree is
`f87397d412d8cd13619947e7c53a71e668507388`, the head given.

## Findings

### Important

1. **`foundations/decisions.md:9158-9171` (WAY-404 *Verification*) states a rule for the round of a
   spec that the code and the tests of this slice break.** The slice changes this clause (the one
   phrase "no sub-item in neither form" → "in none of its forms") and leaves around it two parts that
   now restate WAY-404 differently from its own second paragraph (`decisions.md:9148-9153`) and from
   the code:
   - `decisions.md:9167-9169`: "no where every sub-item carries the mark of none and the item reads
     `none` …" — a spec sub-item carries no mark, yet the code answers `no`
     (`process-audit/record_items.py:359`; test
     `SpecRound.test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no`);
   - `decisions.md:9169`: "unknown where a sub-item carries no mark" — a spec sub-item is a sub-item
     with no mark, and the code gives no unknown for it.
   The clause also names no test of what the slice's tests now hold: that a sub-item opening with
   `spec` names a findings file counted among the fix rounds and stays out of the answer. WAY-12
   (`decisions.md:768-770`) makes *Verification* the place that gives "the parts of the sentences
   [the tests] hold in words". Why it matters: the *Verification* clause is what a later author or
   reviewer reads to know what the tests hold; read as written it says that a cycle whose only
   unmarked round is a spec round answers `unknown`, which is what the task's *Not chosen* rejected
   and the record template of slice 5 and the record check of slice 6 must not be built against. By
   section 3 of `review-change` (WAY-263), a change whose files restate an entry it changes
   differently, or without a qualification, is Important. Evidence: the lines quoted above against
   `record_items.py:359` and the test named; the probe
   `.runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-4-probe.py` (case "end of text": Q1
   `no` for a record whose only round is a spec round). Fix: narrow both parts to the rounds of the
   code reviews ("every sub-item of a code review's round carries the mark of none", "unknown where
   a sub-item of a code review's round carries no mark") and add the clause "that a sub-item that
   opens with the word `spec` and names a findings file, with no mark, is a fix round whose file is
   counted and stays out of the answer, and that one which carries a mark is in no form".
   Contradiction: yes — WAY-404 (its second paragraph, "the round of a spec stays out of that
   answer") and *Settlements to record* row 3, against the entry's *Verification* that the change
   writes.

### Minor

2. **Stale count of forms left in texts the slice was to update.** The slice's *Goal* says the
   docstrings of `record_items.py` and `process-audit/SKILL.md` step 3 say that there is a third
   form. Left saying two:
   - `process-audit/record_items.py:143`: `round_of` — "in one of the two forms";
   - `process-audit/record_items.py:159-161`: `read_rounds` — "each in one of its two forms … a
     sub-item is in neither form";
   - `process-audit/SKILL.md:266`: "(doubled, with a sub-item in neither form, …)", in the same
     paragraph where the slice changed line 275 to "in none of its forms".
   Why it matters: a reader of the function's docstring is told of two forms while the function
   reads three; no behaviour changes. Evidence: `Grep "neither form|two forms"` in
   `process-audit/`.

3. **The test that holds WAY-404's Q1 sentence quotes the other sentence.**
   `process-audit/test_record_items.py:741` (`test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no`)
   holds the second sentence of WAY-404's second paragraph, "Among the rounds, the audit of the
   process reads for its answer …" (`decisions.md:9150-9153`), but its line `decision:` quotes the
   first, "The round of the review of a spec — the fix of a spec whose review failed". WAY-12
   (`decisions.md:771-772`) has the line give "the start of that sentence", the one the test holds.
   The executor's report says a search for "Among the rounds, the audit" found nothing: the sentence
   is there, wrapped after "Among the" at line 9150, so a one-line search misses it; the start
   "Among the rounds, the audit of the process reads for its answer" is a start of a sentence and
   the foundation check would accept it. The test
   `test_a_round_of_a_code_review_marked_yes_beside_a_spec_round_answers_yes`, which holds the same
   sentence, carries no line `decision:` and no comment of where its values come from
   (`guidelines/testing.md`, "Where the expected value comes from"). Why it matters: a reader who
   follows the Q1 sentence to its tests finds none by its words. Minor: WAY-404 stays held, the
   foundation check passes, and WAY-419 does not reach it, since neither the base nor the foundation
   step gave that sentence a test.

4. **The end-of-text variant of the spec form has no test.** The plan's *Choices* and *Goal* give
   the form as "followed by the end of the text or a colon"; every spec sub-item of the tests in
   form ends in a colon (`spec_round`, `test_record_items.py:725-726`). Changing `(?=:|$)` to
   `(?=:)` in `SPEC_ENTRY` (`record_items.py:57`) would pass every test. The probe shows the
   variant read rightly today (case "end of text": rounds `['reports/spec-findings.md']`, Q1 `no`).
   Broader coverage that would be nice.

## The executor's own-work check

The executor named the sub-item `spec \`reports/x.md\` the fix` (text after the path with no
colon) being in no form. That is the form the plan's *Choices* row gives ("followed by the end of
the text or a colon"), and `test_a_spec_sub_item_with_a_field_of_contradiction_or_another_path_is_in_no_form`
holds it; the reading agrees with the plan. It was not where the change is weakest: that is
finding 1, the *Verification* clause of WAY-404 the slice edited, which its check (the foundation
check) cannot see, since that check reads the quotations of `decision:` lines, not whether a
*Verification* says what the code does.

## Trust boundary (WAY-48)

`record_items.py` and `audit_count.py` are on the part map's trust boundary
(`foundations/part_map.md:139-143`). The new pattern `SPEC_ENTRY = spec \`([^\`\n]{1,200})\`(?=:|$)`
is matched only at the start of the sub-item's text, its one repetition is bounded and excludes the
backtick that follows it, so a failed match backs off at most 200 characters once. The probe
(`reviewer-4-probe.py`) timed lines of 10^5 and 10^6 characters — an unclosed path, an over-long
path, a path followed by a run of colons, a run of backticks — at 0.000–0.005 s each, every one read
as no form except the path followed by colons, which is in form with a bounded path. A path with
`..` or odd characters is refused by `is_report_file` (test case `spec \`reports/../spec.md\``). A
findings file named twice by `spec` and `findings` sub-items, in either order, or by two `spec`
sub-items, leaves the item unread (test `test_a_spec_findings_file_named_again_leaves_the_item_unread`).
A `review` sub-item may name the same file as a `spec` sub-item and the item is read (probe case
"review then spec same file"); a `review` sub-item and a `findings` sub-item could already share a
file on the base, so this is no change of the slice. `audit_count.py` changes only in its docstring.

## Declined to judge

- A sub-item in form followed by a trailing blank (`spec \`reports/x.md\` `) is in no form (probe
  case "trailing blank"); the forms `findings` and `review` already behave so on the base, and the
  plan gives "the end of the text or a colon".
- WAY-337's *Rationale* ("the item holds two forms") is stale; the orchestrator leaves it to the
  return step.
- The record template (`task-cycle/record_template.md`) does not yet give the spec form; slice 5
  writes it.

## Checks run

- New tests on the base: worktree of `8173cdea` with the head's `process-audit/test_record_items.py`
  copied in, `python -B -m unittest discover -s process-audit -p "test_record_items.py"` — exit 1,
  `Ran 41 tests … FAILED (failures=8)`. Failing on the base:
  `test_the_findings_file_of_a_spec_round_stands_among_the_fix_rounds`;
  `test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no` (three subtests: `none`,
  `reason: \`size\``, `reason: \`reserved choice\``);
  `test_a_round_of_a_code_review_marked_yes_beside_a_spec_round_answers_yes`;
  `test_a_spec_findings_file_named_again_leaves_the_item_unread` (three subtests; on the base the
  reason is "names no findings file", not "names a findings file twice"). Passing on the base:
  `test_a_spec_sub_item_with_a_field_of_contradiction_or_another_path_is_in_no_form`, a guard of a
  refusal the base already gave.
- Same command in a worktree of `f87397d4` — exit 0, `Ran 41 tests … OK`.
- `python -B elements/common/foundation_check.py` at the head — exit 0, `0 errors`.
- `python -B gate/run_tests.py agent-instructions` at the head — exit 0, `Ran 53 tests … OK`
  (holds ruff-blocking-rules, formatter-layout, function-and-file-size).
- `python -B gate/run_tests.py process-audit` at the head, in the background — exit 0,
  `Ran 349 tests in 338.846s … OK`.
- Probe: `python -B -I .runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-4-probe.py <worktree of f87397d4>`
  — exit 0; its output is quoted above in findings 1 and 4 and in *Trust boundary*.

## Reaches beyond the dispatch

- `task-cycle/remarks_check.py:80` and `:109-158` (`MARKER`, `indent_of`, `reads_none`): to know
  what text `round_of` is given (trailing blanks kept).
- `process-audit/test_record_items.py:16-47` (helpers `q1`, `findings`, `SILENT`): to read the new
  tests.
- `guidelines/testing.md` was read whole as named; `foundations/decisions.md` WAY-386 to WAY-393 were
  read in passing in the range read for WAY-385 to WAY-394, not as part of the judgment.

## Working copies

- `.runs/reviewer-4/base` (worktree of `8173cdea`,
  with the head's test file copied in) and `.runs/reviewer-4/head`
  (worktree of `f87397d4`), with the run outputs `base_run.txt` and `pa.txt` in
  `.runs/reviewer-4/`: both worktrees removed
  with `git worktree remove --force`, then `git worktree prune`, and the directory
  `.runs/reviewer-4/` removed; no remainder.
- The probe kept for the findings: `.runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-4-probe.py`.

## Unread material

- `process-audit/record_reading.py`: read 590-754 (the named ranges 594-610 and 655-749 whole).
- `foundations/decisions.md` WAY-344 (3054-3153): not read; the slice adds no read of a field of a
  file, so it does not bear on the judgment.
- Every other file and passage the handoff names was read whole.

## Searches not found or unclear

- none
