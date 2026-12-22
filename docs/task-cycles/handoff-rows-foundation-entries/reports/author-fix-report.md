# Author report — fix of the review's findings

**Status:** done

## Commits and files

- `631ad9e6` — Read a block that stands after text and warn of a line that ends in any dash (fix range starts at `25eca06e`)

| File | Added | Removed |
|---|---|---|
| `task-cycle/handoff_rows_check.py` | 13 | 11 |
| `task-cycle/skill/planning.md` | 14 | 13 |
| `task-cycle/test_handoff_rows_check.py` | 46 | 0 |

## Findings

All four fixed; none contested.

- **m-1, dashes.** The script now strips the hyphen, the en dash and the em dash, as its head says. Test `test_a_line_that_ends_in_a_dash_of_any_kind_after_its_words_is_warned_of` (` -`, ` –`, ` —`, ` ---`): failed before the fix for all but ` —`, passes now.
- **m-2, a block after text.** `blocks_under` now reads the first marker line of each block up to the next heading of level 1 to 3, so a filled second block below a line of text counts and is not written again. The head of the script says so. Test `test_a_block_that_stands_after_text_under_the_other_block_is_still_read` (both orders of the blocks, `--fix`, bytes unchanged): failed before, passes now.
- **m-3, untested behaviours.** Tests added for a line that names the other table under a marker (it holds the sentence of WAY-429 on the table named before the number, with a `decision:` line), for a cell `Entry` that opens with `D-416-x` or `D-416a`, and for the first block under the second (the m-2 test). The first two passed on the unfixed script as expected; each was seen failing against a mutated copy of the script.
- **m-4, the command in `planning.md`.** `python -B task-cycle/handoff_rows_check.py HANDOFF TASK PLAN` and `no entry` each stand on one line; the paragraph is re-wrapped with no change of words.

## Checks

| Command | Exit | Note |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py`, new tests on the script of `25eca06e` | 1 | 5 failing cases: three dash tails, both orders of the blocks |
| the same after the fix | 0 | 61 tests |
| the same test file against four mutated copies of the fixed script: the table not compared, the guard after the identifier removed, only the adjacent marker read, only the em dash stripped | 1, 1, 1, 1 | each caught |
| `python -B gate/run_tests.py task-cycle` | 0 | 659 tests, 2 skipped, final state |
| `ruff.exe format --check task-cycle`, `ruff.exe check task-cycle` | 0, 0 | final state |
| `python -B elements/common/foundation_check.py` | 0 | final state |
| `python -B -m unittest discover -s agent-instructions -p test_size_invariant.py` | 0 | final state |
| `python -B -m unittest discover -s agent-instructions -p test_linter_invariant.py` | 0 | final state |

Not run: the whole gate (kept from the author).

## Own-work check

- Requirement most likely unmet: that the wider search for a marker does not make `--fix` write a block in the wrong place or twice.
- Check: the m-2 test runs `--fix` on both orders with text between and compares bytes; the existing tests of `--fix` on one missing block, on both missing and on a second run run in the same file. All pass.

## Choices

- m-2 repaired in the reading rather than by stating in the head that the blocks must stand together. Cost of the rejected way: the duplicate line stays possible. Cost of the chosen way if wrong: a marker line quoted word for word in other text before the next heading would be read as a block.
- m-1 repaired in the code, not by narrowing the head to em dashes.

## Reaches beyond the dispatch

- `task-cycle/change/fix.md`: the reading of the fix variant.

I did not read the reviewer's probe or mutation scripts that the findings name; the mutations above are my own.

## Working copies

`.runs/author/` of the worktree (edit scripts, mutated copies of the script and the test file): removed.

## Other places that state what changed

- Searched across tracked files, whitespace allowed between words: "marker line", "spaces and dashes", "right under the", "block ends at".
- Changed: the head of the script and the docstring of `blocks_under`. The other hits stay true. WAY-429 and `planning.md` say the blocks stand under the section and are unchanged in meaning.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none
