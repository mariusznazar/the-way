# Executor report — slice 4: the count reads the round of the review of the spec

**Status:** done
**Commit:** `f87397d4` on `task/ai-review-28-11-fixes` (base `8173cdea`)
**Files changed (added / removed):**
- `process-audit/record_items.py` (+28 / -17 approx., reader and docstring)
- `process-audit/test_record_items.py` (+65 / -0; new class `SpecRound`, six tests)
- `process-audit/audit_count.py` (+10 / -6; docstrings of *Fix rounds* and Q1)
- `process-audit/SKILL.md` (+9 / -4; step 3, point 1 on the share, point 4 on Q1)
- `foundations/decisions.md` (+1 / -1; WAY-404 *Verification*: "in neither form" becomes "in none of its forms", as the orchestrator asked)

Note: `foundations/decisions.md` is not in the slice's *Change* list. I changed it because the orchestrator's addition assigns that wording update to this slice.

## Checks (command, exit code)

1. Before any code change, with the new tests only on the base code: `python -B -m unittest discover -s process-audit -p "test_record_items.py"`. Result: `FAILED (failures=8)`. The failing tests are the new `SpecRound` ones. The output I kept shows these three as failing on the base:
   - `test_the_findings_file_of_a_spec_round_stands_among_the_fix_rounds`
   - `test_a_round_of_a_code_review_marked_yes_beside_a_spec_round_answers_yes`
   - `test_a_spec_findings_file_named_again_leaves_the_item_unread`
   The other five failing subtests (the Q1 `no` case and the spec-round subtests) were cut from the captured tail and are not listed one by one. The exit code of that run was not captured cleanly: the `EXIT=0` I printed came from `tail`, not from unittest.
   `test_a_spec_sub_item_with_a_field_of_contradiction_or_another_path_is_in_no_form` passed on the base, since those sub-items were already in neither form. It is a guard, not a failing test.
2. After the change: `python -B -m unittest discover -s process-audit -p "test_record_items.py"` — exit 0, `Ran 41 tests … OK`.
3. `python -B gate/run_tests.py process-audit` — exit 0, `Ran 349 tests in 341.340s … OK`. This run takes about six minutes; it was run in the background.
4. `python -B gate/run_tests.py agent-instructions` — exit 0, `Ran 53 tests … OK`.
5. `python -B elements/common/foundation_check.py` — first run exit 1: `process-audit/test_record_items.py:741: the quotation does not begin a sentence of WAY-404`. I changed that test's `decision:` line to quote the sentence's opening, `The round of the review of a spec — the fix of a spec whose review failed`. Rerun: `0 errors`, exit 0.
6. After the last comment-only edit, `python -B -m unittest …test_record_items.py` was rerun: exit 0, 41 tests OK. The gate runs of steps 3 and 4 ran before that comment change, which is not a code change.

## What changed

- `record_items.py`: a new form `SPEC_ENTRY` (`spec `reports/<file>.md`` followed by the end of the text or a colon) gives a `Round` of kind `SPEC` with no contradiction. A `contradiction` field after the path puts the sub-item in no form. `review_rounds` now includes SPEC files. The duplicate check covers FINDINGS and SPEC together. `read_contradiction` skips SPEC rounds in its "no mark" check, so a spec round never makes Q1 `unknown`. The messages for "in none of its forms" and for "named twice" keep their old keywords, which the tests check.
- The spec form uses no unbounded repetition: `[^`\n]{1,200}` with a lookahead, like the file's other patterns.

## Choices

- Choice: the spec round is a separate kind, `SPEC`, rather than a `FINDINGS` round with a flag. Way rejected: a flag on `FINDINGS`. Cost if wrong: the Q1 skip has to be re-checked wherever `contradiction is None` is read. Only `read_contradiction` reads it, and I checked that.
- Choice: the `decision:` line of the Q1 test quotes the same sentence as the reader test, since the other sentence in WAY-404 begins mid-sentence and the foundation check rejects that. Way rejected: a quote of "spec stays out of that answer." Cost if wrong: none; the check passes.

## Unread material

- `decisions.md` WAY-12, WAY-405, WAY-416, WAY-417, WAY-48, WAY-344, WAY-385, WAY-391, WAY-394: not read whole (passages copied in the handoff were used). WAY-404 and WAY-337 were read whole.
- `foundations/invariants.md` 561-570 and 451-480: not read; the gate's `process-audit` and `agent-instructions` runs cover them.
- `foundations/part_map.md` 129-144: not read.
- `guidelines/coding.md`, `testing.md`, `coding-shared-module.md`, `coding-measuring-report.md`: read whole.
- `process-audit/record_reading.py`: read whole, outside the named ranges.
- `task-cycle/record_template.md` 55-89: read.

## Searches not found or unclear

- A search for "Among the rounds, the audit" in `decisions.md` found nothing. That sentence is not in the foundation text; I did not need it.
- `record_form_check.py` and the *Discarded attempt* check are slice 6 and not touched.

## Own-work check

- Requirement most likely not met: a spec sub-item whose trailing text has no colon (for example `spec `reports/x.md` the fix`) is in no form and leaves Q1 `unknown`. That is the rule the plan gives, but a reviewer may expect a looser form.
- Check: `test_a_spec_sub_item_with_a_field_of_contradiction_or_another_path_is_in_no_form`, which covers that case, plus the `foundation_check` run. Result: the test passed, and the foundation check passed after the quote fix.

## Working copies

None made. The check outputs are in the session scratchpad (`ri.txt`, `pa.txt`, `ai.txt`, `fc.txt`), not in the worktree.
