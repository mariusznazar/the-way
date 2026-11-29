# Report — the fix of the Minor findings of the review of the whole change

**Status:** done

Range of the fix: `26756f33..744e8b98`. All fifteen findings are fixed; none is contested.

## Commits

- `df95b1e3` — finding 9 (script and its tests).
- `8b85663e` — findings 1, 10, 11, 12.
- `cb3b62a6` — findings 2, 3, 4.
- `6b9dd7a3` — findings 13, 14.
- `744e8b98` — findings 5, 6, 7, 8, 15 (foundation entries and the `decision:` lines of the tests of the script).

## Each finding

1. Fixed in `8b85663e`: `task-cycle/skill/SKILL.md` (line 717) and `task-cycle/skill/request_template.md` (line 48) now say "the four checks on the copy". `grep -n "three checks" task-cycle/skill/*.md` gives nothing.
2. Fixed in `cb3b62a6`: `process-audit/record_items.py` (`round_of`, `read_rounds` docstrings: "three forms", "in none of its forms") and `process-audit/SKILL.md` ("with a sub-item in none of its forms"). The same stale words stood in comments and labels of the tests (`process-audit/test_record_items.py`: a class docstring, one comment, one subTest label; `process-audit/test_process_versions.py`: one comment); they were changed too, wording only. `grep -rn "neither form\|two forms" process-audit/` gives nothing.
3. Fixed in `cb3b62a6`: `test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no` now carries `decision: WAY-404 "Among the rounds, the audit of the process reads for its answer"`; `test_a_round_of_a_code_review_marked_yes_beside_a_spec_round_answers_yes` carries the same line. The foundation check (no switch) exits 0.
4. Fixed in `cb3b62a6`: new test `SpecRound.test_a_spec_sub_item_that_ends_after_its_path_is_in_its_form` (a sub-item `spec \`reports/spec-findings.md\`` with nothing after the path is read as a spec round and answers `no`). Mutation: `(?=:|$)` changed to `(?=:)` in `SPEC_ENTRY` makes it fail (`FAILED (failures=1)`); restored, it passes.
5. Fixed in `744e8b98`: WAY-404 *Verification*: the clause now reads "…and from no text of a record, and that a sub-item that opens with the word `spec` … is a fix round …, and that one that carries a mark is in no form."
6. Fixed in `744e8b98`: WAY-339 *Verification* `tests:` gained the part "that the cost and the total time of a run of the gate stand apart for each repository in the image of a series, in its comparison before and after a fix and in its rows per version, so that no median of either joins two products' cycles".
7. Fixed in `744e8b98`: WAY-337 *Rationale*: "a fix round stays tied to its findings file", "The price: the item holds three forms, the third being that of the round of a spec's review (WAY-404), and a reader of it tells the sub-items of the fix rounds from those of the reviews that passed by their first word." Binding sentences untouched.
8. Fixed in `744e8b98`. WAY-148: a clause `tests:` in *Verification* (the script ends with an error where a number named after `row` has no line with the words of its row, prints the lines missing, writes them into the block with `--fix`, takes the identifier for no part of the check) and the line `decision: WAY-148 "Where the section of the plan that a slice's handoff carries"` at ten tests of `task-cycle/test_handoff_rows_check.py` (the three of the first checks, the two `--fix` tests, my four new ones and the existing test of a section with no block). WAY-120, WAY-136, WAY-295: a clause each in the pair (below). I held the tests of the numbers read after `row` (ranges, joiners), of the line ends and of the exit 2 cases to hold no sentence of WAY-148 (details of the script's description), so they carry no line.
9. Fixed in `df95b1e3`, both parts, tests first. (a) `block_end` ends the block at the first line under the marker that is neither a list item nor blank, so `--fix` writes the missing line right after the last list line and text under the block (the "Current ranges" line) is neither read as part of the block nor moved. (b) Every line that opens with `### Slice ` is a copied section with its own marker and block (`copied_sections`, `section_lacks`); `--fix` writes into each section's block, from the last section to the first. I chose reading every section over exit 2: a reviewer of a group of slices (WAY-136) then needs no split of its handoff, and the check stops at none of the sections; exit 2 would only send the orchestrator to split a handoff the plan allows. For a handoff with more than one section the listing prints, before each section's lines, `Under "<its opening line>":`; for one section the output is as before. The docstring of the script says all this. The probe of the review (`reports/review-whole-probe/`: `handoff.md`, `group.md`, `task.md`) ran on a copy: `--fix` wrote `- row 3 — Third row words.` right under the row 2 line, before "Current ranges"; `group.md` listed rows 1 (Slice 4) and 2, 3 (Slice 5).
10. Fixed in `8b85663e`: `task-cycle/record_template.md` says "each naming one file of `reports/`" (true of all three forms).
11. Fixed in `8b85663e`: `task-cycle/skill/planning.md` says to run the script from the worktree's root, in a product with the path starting `.the-way/`, with HANDOFF the handoff and TASK the frozen task of the record.
12. Fixed in `8b85663e`: the four passages are re-wrapped to 100 columns, no word changed — `process-audit/SKILL.md` (the paragraph of step 3 from the line of the inserted passage), `task-cycle/plan/SKILL.md` (the *Checks* bullet), `task-cycle/skill/spec_review.md` (the paragraph tail), `task-cycle/skill/request_template.md` (the tail of the *Checks* paragraph).
13. Fixed in `6b9dd7a3` by the sentence in the section's text, not the row in the image. Why smaller: a row would change `gate_image`, which names the plan's "once for each repository whose runs the group holds" and a test that pins the empty image (`test_a_series_with_no_run_gives_no_total_since_no_repository_has_a_run`), and would need a label for a row that belongs to no repository; the sentence changes no code and no test. It stands in `process-audit/SKILL.md`, step 3 point 4: "An image of the gate times of a series that holds no run has no row, only the header, and the rows per version, with the reason in *Unknown values*, say that no run gave a time."
14. Fixed in `6b9dd7a3`: new test `GateComparison.test_the_totals_of_the_comparison_stand_in_the_order_of_their_keys_not_of_their_labels` (keys `a b` and `a`). Mutation: `sorted(..., key=total_measure)` in `gate_comparison` makes it fail; restored, it passes.
15. Fixed in `744e8b98`: WAY-339 now ends "…so that no median of either joins two products' cycles." The line `decision: WAY-339 "Only the cost and the total time …"` of the 13 tests still stands at the start of the sentence; the foundation check exits 0.

## Pairs of examples added (the entries WAY-120, WAY-136 and WAY-295 are now `the cycle's`)

WAY-120 (*Verification*), added to *complies* after "…before presenting corrected proposals and open questions;":
> the audit of the process, once every matter that will carry a recommendation is prepared, sends all its recommendations with the rows they rest on to one fresh critic before it shows the first;

added to *violates* after "…the merge of a change to the foundation waits for a critique of its diff;":
> the audit of the process shows its first recommendation before one critic has read them all, or leaves the critique to the human's asking.

WAY-136, added to *complies* after "…giving the base result of each,":
> and reports an error of the check of the foundation that the check shows on its base too as no failing check of its slice;

added to *violates* after "…its report gives no base result of a test it excuses;":
> the executor of a slice takes an error of the check of the foundation that the check shows on its base too for a failing check of its slice, and is retried for it;

WAY-295, added to *complies* after "…and the request's section for the human's decisions names it;":
> the script that checks the item *Review rounds* lists a sub-item that is in its form, the orchestrator names what shows it, the record is archived, and the process remarks and the request hold the case as a case of that script;

added to *violates* after "…it holds a listing wrong with no evidence it can name;":
> the orchestrator changes the script that checks the item *Review rounds* in the same cycle, or holds the archive back until that script stops listing.

WAY-148 got a `tests:` clause and `decision:` lines, no pair, so it stays `row 1`. WAY-339 (finding 15, one phrase of the row-5 sentence, and a `tests:` part) stays `row 5`; WAY-337 and WAY-404 hold only non-binding changes (WAY-404: the clause of *Verification*).

## Checks

| Command | Exit |
|---|---|
| `python -B task-cycle/test_handoff_rows_check.py` | 0 (24 tests) |
| `python -B process-audit/test_record_items.py` | 0 (42 tests) |
| `python -B process-audit/test_series_summary.py` | 0 (64 tests) |
| `python -B gate/run_tests.py task-cycle` | 0 (617 tests, 2 skipped, both Windows-only) |
| `python -B gate/run_tests.py process-audit` | 0 (375 tests) |
| `python -B gate/run_tests.py agent-instructions` | 0 (53 tests; holds the ruff, format and size invariants) |
| `python -B gate/run_tests.py product-guidelines` | 0 (14 tests) |
| `python -B elements/common/foundation_check.py` | 0 (`0 errors`), run without the switch |
| `ruff format --check` and `ruff check --ignore-noqa` (the main checkout's `quality-venv`) on the changed Python files | 0 |

The two test files of slices 7 and 8 (`process-audit/test_process_versions.py`, changed by a comment only, and `process-audit/test_series_summary.py`) ran inside the process-audit gate; the series file also alone. No gates ran at the same time. Nothing failed and nothing did not run.

## Tests failing on the base of the fix (`26756f33`)

Written first in `task-cycle/test_handoff_rows_check.py` and run on the unchanged script: `python -B task-cycle/test_handoff_rows_check.py` gave `FAILED (failures=6)` of 24 — the tests named below failed on an assertion (the subtest of the first counts twice):
- `test_fix_writes_the_missing_line_right_after_the_last_list_line_of_the_block` (both separators)
- `test_a_list_line_that_stands_after_text_under_the_block_is_no_line_of_the_block`
- `test_the_rows_named_by_the_second_section_of_a_handoff_are_read_too`
- `test_each_section_of_a_handoff_has_its_rows_checked_against_its_own_block`
- `test_fix_writes_the_lines_into_the_block_of_each_section_that_lacks_them`

After the script change: exit 0, 24 tests. The tests of findings 4 and 14 passed on the unchanged code (they pin existing behaviour); each is seen failing on a one-line mutation of the code (findings 4, 14) and passing after the code is restored. The `decision:` lines (3, 8) are held by the foundation check.

## Own-work check

The requirement most likely not met: the fix must make the script read every section and write each section's missing line in the right place, with the earlier output of a one-section handoff unchanged. Check: the probe of the review on copies (`group.md`, `handoff.md`, `task.md`, taken from `reports/review-whole-probe/`) — `group.md` exit 1 listing both sections' rows under their own lines; `handoff.md` with `--fix` exit 0 and the new line right after the last list line; the 19 old tests of the one-section output passed unchanged. A second check: the three-forms wording and four-checks wording searched by grep (above).

## Reaches beyond the handoff

- `elements/decisions/skill/read.md` and `decide_entry.md` (named by `elements/decisions/skill/SKILL.md` steps 1 and 2) and `elements/common/way_of_working.md`, `elements/common/rules.md`: read to follow the skill; the handoff named only `SKILL.md`, `foundation_step.md`, `template.md`.
- `guidelines/coding-check.md`: read, since the script is a check (it names no rule, `none — WAY-386`).
- Each decision entry I changed was read whole (WAY-120, 136, 148, 295, 337, 339, 404); no other entry was reached.

## Choices

- Finding 9: every section read, not exit 2 (above). Rejected: exit 2; cost if wrong: a group handoff with a block under only one section now exits 1 instead of passing silently, which is the intended signal.
- Finding 13: a sentence, not a row (above). Cost if wrong: the empty image stays a bare header in the table.
- Finding 8: for WAY-120, 136 and 295 a clause in the pair, not a test (the sentences are rules of what the orchestrator and the executor do; the tests of the-way check no agent's conduct, WAY-401).
- Finding 2: stale words changed in the tests' comments and labels too, so that the grep of the finding gives nothing.

## Working copies

Probe copies stood in `.runs/fix-whole/` (the-way worktree) and held the copies of the review's probe files, the gate outputs and a copy of two Python files for the mutations; the directory was removed with `rm -rf` by its full path. The probe of the review itself remains in `reports/review-whole-probe/`. No remainder.

## Unread material

none (each file the handoff names was read whole; the task, the findings file, the handoff, `change/SKILL.md`, `change/fix.md`, `guidelines/coding.md`, `guidelines/testing.md`, `decisions/skill/SKILL.md`, `foundation_step.md`, `decisions/template.md` whole; `plan.md` was not read, nothing in the fix needed it).

## Searches not found or unclear

none
