# Report — correction 1 after the human's remarks

**Status:** done

Range of the correction: `16f4bb0d..4672bacf`. Commits:

- `5a433cb4` — Read an indented list line as a line of the handoff block and quote the sentence each test holds
- `4672bacf` — Name the file of the human's remarks in the messages of a correction and of its review

## Remark 1 — both Minor findings (commit `5a433cb4`)

- `task-cycle/handoff_rows_check.py`: `block_end` takes a line whose stripped text starts with `- ` as a list
  line (`lines[index].strip().startswith("- ")`), as `covers` reads it. The description at the head of the
  script says "a list item, indented or not". No other behaviour changed.
- `task-cycle/test_handoff_rows_check.py`, three new tests, written before the change:
  - `test_a_block_whose_list_lines_are_indented_holds_those_lines`: an indented `- row 2 — …` line under the
    marker is a line of the block; exit 0, no output.
  - `test_fix_writes_no_row_twice_into_a_block_whose_list_lines_are_indented`: `--fix` on a block holding
    row 2 indented and missing row 3 writes row 3 once, after the indented line, leaves row 2 as it stands;
    a run after it exits 0.
  - `test_an_indented_list_line_after_text_under_the_block_is_no_line_of_the_block`: an indented list line
    that follows text under the block stays outside it (no false listing); row 3 is printed as missing.
- The `decision: WAY-148 "…"` lines: each test that holds the script's error, its printing of the lines
  missing, its `--fix` or its not checking the identifier now quotes the start of the second sentence of
  the second paragraph of WAY-148, `"Before the orchestrator sends such a handoff it runs on it"` (11 tests,
  the three new ones among them). The two tests that hold the handoff's carrying a block for a
  section that names rows (`test_the_rows_named_by_the_second_section_of_a_handoff_are_read_too`,
  `test_each_section_of_a_handoff_has_its_rows_checked_against_its_own_block`) keep the start of the first
  sentence, `"Where the section of the plan that a slice's handoff carries"`.

## Remark 2 — the messages of a correction and of its review (commit `4672bacf`)

- `task-cycle/skill/correction.md` (lines 44-48): one sentence added in the paragraph that has the correction
  dispatched with `make-change` and reviewed with `review-change`: the message that dispatches or resumes
  the agent of the correction, and the one of its review, name `reports/correction-<n>-remarks.md` by its path
  in `reports/`, as the message of a fix names its findings file, so that the audit ties their turns to the
  round (WAY-337).
- Contradicting sentence corrected too: `task-cycle/skill/SKILL.md:246-250` said the messages of a fix and of
  its review name the findings file "and no other message does". It now adds "as do the message of a
  correction after the human's remarks and the one of its review, which name the file of the remarks,
  `reports/correction-<n>-remarks.md`", and keeps "no other message does".
- `task-cycle/record_template.md` (the *Review rounds* item, lines 63-89) already opens a correction's
  sub-item with the remarks file as the findings file; it says nothing opposite, no change. The sub-item
  text of *Review rounds* in `task-cycle/skill/SKILL.md` (lines 843-863) says nothing opposite either.

## Remark 3

Nothing to do.

## Checks

| Command | Exit code |
|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` (after the change: 27 tests OK) | 0 |
| `python -B gate/run_tests.py task-cycle` (620 tests, 2 skipped: Windows has no signal number) | 0 |
| `python -B gate/run_tests.py product-guidelines` (14 tests) | 0 |
| `python -B gate/run_tests.py agent-instructions` (53 tests) | 0 |
| `python -B elements/common/foundation_check.py` (after the `decision:` lines changed; `0 errors`) | 0 |

Each gate was run alone, after `git add` of the changed files. The full suite was not run (the cycle's run).

## Failing tests on the base of the correction

The test run before the change in `block_end`, same command as the first row above, exit 1, 2 failed of 27:

- `test_a_block_whose_list_lines_are_indented_holds_those_lines`: result `(1, '- row 2 — Second settlement, plain.\n', '')`
  instead of `(0, '', '')`.
- `test_fix_writes_no_row_twice_into_a_block_whose_list_lines_are_indented`: the file after `--fix` held row 2
  written again as an unindented line, `- row 2 — Second settlement, plain.` plus `- row 3 …`, instead of
  the original indented row 2 followed by row 3.

`test_an_indented_list_line_after_text_under_the_block_is_no_line_of_the_block` passed on the base too: it
guards the no-false-listing side so that the change does not extend the block past text.

## Own-work check

Requirement most likely not met: `--fix` writes no row twice for a hand-edited (indented) block, and the
change leaves a list line after text outside the block. Checked by the second and third new tests above (the
second failed on the base as shown, both pass now), and by the run after `--fix` that must exit 0. A CRLF
handoff goes through `strip()` as before; the existing test of line ends still passes.

## Reach beyond the dispatch

Read `task-cycle/skill/SKILL.md:234-250` and `:844-863`, `task-cycle/record_template.md:55-89` and
`elements/decisions/template.md` "Verification" (lines 268-296) to check the contradiction and WAY-12's
rule; the handoff names them.

## Unread material

none

## Searches not found or unclear

none

## Choices

- Which sentence each test holds: error, printing, `--fix` and not checking the identifier, all in the second
  sentence; the two tests of several sections hold the first sentence (a block under each section that names
  rows). Rejected: two lines on one test. Cost if wrong: the line quotes the other sentence of the same
  paragraph; the foundation check does not read which.
- The quotation is `"Before the orchestrator sends such a handoff it runs on it"`, short enough to keep the
  comment under 100 columns.

## Working copies

none made; `.runs/correction-1/` held only outputs of check runs and was removed.
