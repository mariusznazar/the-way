PASS a90723d455bbdec9383546f07ad80728024f434b

# Review — correction 1 for the human's remarks (task ai-review-05-12-fixes)

Range `5ed1cbc6..a90723d4` on `task/ai-review-05-12-fixes`; `git rev-parse HEAD` in the worktree is
`a90723d455bbdec9383546f07ad80728024f434b`, the head given. Commits: `6ac24b0e` (the fix with its
tests), `a90723d4` (the `decision:` line of the third test). Files: `task-cycle/handoff_rows_check.py`
(+10 −4), `task-cycle/test_handoff_rows_check.py` (+38). Trust boundary: no. Irreversible operation: no.

## Findings

### Critical

none

### Important

none

### Minor

none

## Remarks, as made or not

1. Item 1 of *Fix or let through* (the changed script never walked through in a real large change) —
   let through, no task. **Made**: the range changes nothing for it, which is what the remark asks.
2. Item 2 of *Fix or let through* (a settled point whose text holds an escaped vertical bar is cut at
   that bar, and the script reports success) — fix in this request, the script keeping the whole
   text, with a test on a point holding `\|`. **Made.**
   - `task-cycle/handoff_rows_check.py:119-123`: `cells` splits only on a pipe with no backslash
     before it (`CELL_DIVIDER`, line 90), takes off the opening bars and a closing bar that is not
     itself escaped (`OUTER_PIPES`, line 89), and turns `\|` into `|` in the cell's words. The task's
     table (`settlements`, line 152) and the plan's (`entry_sources`, line 165) both read through it;
     the plan's earlier step that replaced `\|` with a space is gone.
   - The same splitting is the one `project-level/plan_check.py:91` and `:457` already use
     (`(?<!\\)\|`, then `\|` read as `|`), so the-way now reads an escaped pipe one way in both checks.
   - Tests: `test_a_block_line_cut_at_a_pipe_of_the_cell_does_not_count_for_its_row`
     (`task-cycle/test_handoff_rows_check.py:541`), `test_fix_writes_the_whole_words_of_a_cell_that_holds_pipes`
     (`:549`), `test_a_pipe_that_ends_a_line_with_no_closing_bar_stays_in_the_words` (`:560`). All
     three fail on the base's script and pass on the head's (checks below); each part of the fix is
     guarded by at least one of them (mutation runs below).
   - The probe of the author reproduces byte for byte; my own edge probe shows the head's reading
     whole where the base cut it, and the plans' `From` cells of the three cited cycles unchanged.
3. Items 3–7 under *You accept by merging* — accepted. **Made**: nothing in the range undoes any of
   them. One count item 7 states is now stale (see *Declined to judge*).

## Review of the correction's diff

- Description at the head (`task-cycle/handoff_rows_check.py:17-18`): in the source `\\|`, in the
  docstring as read `\|`; it says what `cells` does. Compiled with `-W error::SyntaxWarning`: no
  warning.
- WAY-344 (the coding guidelines point to it for a script's reading of files): the correction reworks
  the reading of the task's and the plan's tables; each of their fields — the two headings, the two
  tables, the columns `#`, `Settlement` and `From` — keeps its test of a missing field (the seven
  `..._exits_two_and_names_...` tests, all passing at the head). Complies.
- WAY-148: the block line gives "the words of that row"; with the fix the words are whole, and the
  statement of the decision and of `task-cycle/skill/planning.md:48-59` stays true. No other place in
  the tree states how the script reads a cell (searched `handoff_rows_check` outside the records).
- WAY-394 / testing guidelines: the expected values are written out in the tests (`PIPE_TASK`,
  `PIPE_LINE`, the literal in the third test) and come from the description at the head (exit 1, the
  missing line printed; `--fix` writes it and changes nothing else) and from WAY-148; the comments
  follow the file's convention (`decision: WAY-148 "…"`). No existing test was changed.
- The tests pass for the right reason: mutation 3 (backslash kept) and mutation 1 (every pipe
  divides) turn them red, so none passes by the code computing its own expected value. No code in the
  script exists only for a test's input (WAY-409): the special case of a pipe that ends a line is the
  escaped-pipe rule applied at the end of the line, not a branch for the test.
- Size and lint: the script stays under the thresholds (size invariant test passes); ruff check and
  format pass.

## Declined to judge

- `.runs/task-cycles/ai-review-05-12-fixes/request.md`: item 2 of *Fix or let through* and *Findings
  outside the task's scope* still say the cut is unfixed, and item 7 speaks of ten tests tied to
  WAY-148 where there are now thirteen — the orchestrator's file, outside the tracked tree and the
  range; the author's report flags it for the orchestrator. Thirteen guard tests also differ from the
  ten the human accepted by item 7; the request should say so when it is rewritten.
- `task-cycle/handoff_rows_check.py:29` (105 characters) and `:279` (101 characters), lines of
  descriptions over the paragraph width — outside the diff, already listed by the request as a Minor
  finding of the earlier review.

## Checks run

| Check | Exit / result |
|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` at the head | 0 — 49 tests, OK |
| the head's test file against the base's script (`git show 5ed1cbc6:task-cycle/handoff_rows_check.py`, in a working copy) | 1 — 49 tests, 3 failures: exactly the three new tests |
| mutation 1, `CELL_DIVIDER = re.compile(r"\|")` (every pipe divides), the head's tests | 1 — 4 failures: the three new tests and `test_a_cell_that_holds_an_escaped_pipe_does_not_move_the_cell_from` |
| mutation 2, `OUTER_PIPES = re.compile(r"^\|+|\|+$")` (an escaped closing pipe taken off), the head's tests | 1 — 1 failure: `test_a_pipe_that_ends_a_line_with_no_closing_bar_stays_in_the_words` |
| mutation 3, `return [part.strip() for part in parts]` (backslash kept in the words), the head's tests | 1 — 3 failures: the three new tests |
| the author's probe, `python -B .runs/task-cycles/ai-review-05-12-fixes/reports/correction-1-probe-pipes.py <the checkout of the repository loop2>`, output compared with `correction-1-probe-pipes.txt` | 0 — identical byte for byte |
| my edge probe, `python -B <reports>/review-correction-1-edge-probe.py <the checkout of the repository loop2>` from the worktree root (output path inside the script pointed at the working directory; output kept as `review-correction-1-edge-probe.txt`) | 0 — `\|` right against the closing bar, `\\|`, two escaped pipes together, `||` opening and an escaped pipe with trailing spaces each read whole by the head (the base cut each); the plans of `katalog-przedmiotow`, `pierwsze-narzedzie` and `samouczek` hold no escaped pipe and their `From` cells read the same by both scripts |
| `ruff check --ignore-noqa` and `ruff format --check` on both files (`<Ruff of the main checkout's .runs/quality-venv>`) | 0, 0 |
| `python -B elements/common/foundation_check.py` | 0 — 0 errors |
| `python -B -W error::SyntaxWarning -c "import ast; ast.parse(...)"` on the script | 0 |
| `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"` | 0 — 4 tests |
| `python -B -m unittest discover -s agent-instructions -p "test_linter_invariant.py"` | 0 — 5 tests |

Manual check: `\\|` (a backslash, then an escaped pipe) is read by the head as one cell with `\|` in
its words. This matches `project-level/plan_check.py`, whose splitting is the same; I did not check it
against a renderer of Markdown tables, so how a renderer shows that rare form is unverified.

Not run: the whole gate (the cycle's own run). No check ran longer than 15 minutes.

## Reach beyond the dispatch

- `project-level/plan_check.py:91`, `:457` and its head line 21 — how the-way reads an escaped pipe
  elsewhere, to judge the consistency of the new splitting.
- `foundations/decisions.md`, WAY-148, WAY-344 and WAY-394, each whole — the decision the script
  serves and that the tests cite, the rule for a reworked reading of a file, and the source of a
  test's expected value.
- `guidelines/coding.md`, `guidelines/testing.md`, `guidelines/coding-check.md`, each whole — the
  guidelines of the touched part and of the script's kind (selected as the handoff asks).
- `task-cycle/skill/planning.md:48-59` — the one place outside the script that describes its run.
- `<the checkout of the repository loop2>`, `docs/task-cycles/<task>/plan.md` at `53a0988`, `4a29928`, `9b0a108`, by
  `git show` — the plans' `From` cells before and after.

## Working copies

All stood in `.runs/review-correction-1/`: the
base's script with the head's test file (`old/`), the three mutations with the head's test file
(`mut/`), the mutation script, the edge probe and its output, the rerun of the author's probe, the
extracts of WAY-148, WAY-344 and WAY-394 and the output of the foundation check. The directory was
removed; none remains. No worktree or clone was made, and nothing was written in loop2. Kept beside
this report: `review-correction-1-mutate.py` (usage `python -B <it> SOURCE TARGET_DIR NUMBER`),
`review-correction-1-edge-probe.py` and `review-correction-1-edge-probe.txt`.

**Unread material:** none

**Searches not found or unclear:** none
