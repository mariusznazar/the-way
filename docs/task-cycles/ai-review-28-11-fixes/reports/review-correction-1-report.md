PASS 4672bacfcfb114991360e199adf1c317d68d0829

# Review of correction 1 after the human's remarks

Range `16f4bb0d..4672bacf` (two commits, `5a433cb4` and `4672bacf`); `git rev-parse HEAD` in the
worktree `the worktree's root` is
`4672bacfcfb114991360e199adf1c317d68d0829`, the head given. The human's remarks
(`reports/correction-1-remarks.md`) stand in place of a findings file, as `task-cycle/review/fix.md`
gives; the correction's report `reports/correction-1-report.md` read as claims.

## Each remark

1. **Fix or let through 1, Minor 1 — made.** `block_end` (`task-cycle/handoff_rows_check.py:147-153`)
   takes a line whose stripped text starts with `- ` as a list line, as `covers` reads it. The
   docstring says "neither a list item, indented or not, nor blank". The two tests the remark asks for
   stand: `test_a_block_whose_list_lines_are_indented_holds_those_lines` (no false listing: exit 0,
   nothing printed) and `test_fix_writes_no_row_twice_into_a_block_whose_list_lines_are_indented`
   (`--fix` writes row 3 once after the indented row 2 and leaves row 2 as it stands; the run after it
   exits 0). The report gives both as failing before the change; by reading, the old `block_end`
   ended the block at the indented line, which gives exactly the failures it quotes. The third test,
   `test_an_indented_list_line_after_text_under_the_block_is_no_line_of_the_block`, guards that the
   change does not carry the block past text. My probe of the review of the fix
   (`reports/review-whole-fix-probe/indented.md`) now exits 0, and `--fix` leaves the file byte for
   byte as it was.
   - The case the handoff asks about: a line under the block's list that begins with spaces and
     `- `, such as `  - see the ranges below`, is now part of the block. `--fix` writes a missing
     row after it, and the next run passes (probe, below). That is what the docstring says, and a
     line of text that starts at the margin still ends the block, as the earlier tests pin. A
     tab-indented row line in a file with CRLF line ends counts too (probe). No finding.

1. **Fix or let through 1, Minor 2 — made.** Eleven tests that hold the script's error, its printing
   of the missing lines, its `--fix` or its not checking the identifier now quote
   `decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"`, the start of the
   second sentence of WAY-148's second paragraph (`foundations/decisions.md:6549-6552`). The two tests
   that hold a block under each section that names rows keep the first sentence. That sentence is
   their own: a handoff "carries under that section … a block with one line for each such number".
   The foundation check accepts every quotation (exit 0, `0 errors`).

2. **Fix or let through 2 — made.** `task-cycle/skill/correction.md:44-49`: "the message that
   dispatches or resumes the agent of the correction, and the one of its review, name the file of the
   remarks, `reports/correction-<n>-remarks.md`, by its path in `reports/`, as the message of a fix
   names its findings file, so that the audit ties their turns to the round (WAY-337)". The one
   sentence that said the opposite, `task-cycle/skill/SKILL.md:246-251` ("…and no other message
   does"), now names those two messages beside the messages of a fix. I searched for any other
   sentence that says the opposite:
   - `task-cycle/record_template.md:65-70` opens the correction's sub-item with that file in the first
     form;
   - WAY-337 (`foundations/decisions.md:8872-8879`) ties a turn to a round by the findings file its
     message names, which only the messages of the round's fix and of its review name. The remarks
     file is the correction round's findings file, so this agrees;
   - `task-cycle/skill/spec_review.md:11` ("no other message names it") speaks of
     `reports/spec-findings.md` alone;
   - `correction.md:94-97`, which makes the findings named by an answer to item 8 the remarks the
     correction binds, keeps them in the same file.
   None contradicts the new sentence.

3. **You accept by merging 3–5 — accepted; nothing to make.**

## Findings in the correction's diff

### Critical / Important

none

### Minor

none

## Code that passes a test without meeting the requirement

None. The change to `block_end` is one general condition with no value made for a test's input.

## Declined to judge

none

## Checks run

| Check | Command | Exit | Result |
|---|---|---|---|
| head | `git rev-parse HEAD` | 0 | `4672bacf…` |
| tests of the handoff check | `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` in a worktree of `4672bacf` | 0 | 27 tests OK |
| foundation check | `python -B elements/common/foundation_check.py` (same worktree) | 0 | 0 errors |
| lines `decision:` of WAY-148 | `grep -c` of the two quotations in `task-cycle/test_handoff_rows_check.py` | 0 | 11 quote "Before the orchestrator sends …", 2 "Where the section of the plan …" |
| gate, agent-instructions (linter, formatter, size, entry points) | `python -B gate/run_tests.py agent-instructions` (same worktree) | 0 | 53 tests OK |
| gate, task-cycle | `python -B gate/run_tests.py task-cycle` (same worktree, run after the gate above had ended) | 0 | 620 tests OK, 2 skipped |
| probe, indented block | `python -B task-cycle/handoff_rows_check.py <probe>/indented.md <probe>/task.md`, then the same with `--fix` on a copy | 0; 0 | nothing listed; the copy unchanged (`cmp`) |
| probe, an indented line of text under the block | `python -B task-cycle/handoff_rows_check.py <probe>/spaced.md <probe>/task.md --fix` | 0 | row 3 written after `  - see the ranges below`, before "Current ranges" |
| probe, a tab-indented row line with CRLF line ends | `python -B task-cycle/handoff_rows_check.py <probe>/crlf.md <probe>/task.md` | 0 | the row counts |
| sentences on the remarks file | `grep -n "correction-<n>-remarks\|no other message"` over `task-cycle/skill/*.md`, `task-cycle/record_template.md`, `task-cycle/review/*.md`, `task-cycle/change/*.md` | 0 | the places named under remark 2 |

## Reaches beyond the dispatch

- `task-cycle/skill/correction.md:78-100`, `task-cycle/skill/spec_review.md:11`: to look for a sentence
  that says the opposite of the new one.

## Working copies

- `.runs/review-correction-1/head` (worktree of
  `4672bacf`) and `.runs/review-correction-1/` (the
  probe files and the run logs): the worktree removed with `git worktree remove --force`, then
  `git worktree prune`, and the directory removed with `rm -rf` on its full path; no remainder. No
  probe shows a finding, so none is kept in `reports/`.

## Unread material

none. I read the remarks, the correction's report and the whole diff of the range. I read WAY-148
and WAY-337 whole in the review of the whole change, and their passages again here.

## Searches not found or unclear

none
