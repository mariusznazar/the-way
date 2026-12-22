PASS 631ad9e6a3fa4b0708aed0b1745ea232eb67602e

# Review of the fix of the Minor findings, `25eca06e..631ad9e6`

## Findings of the findings file

- **m-1 — fixed.** `task-cycle/handoff_rows_check.py:383` strips the hyphen, the en dash and the em dash, as the head says. The probe's cases ` -`, ` –`, ` —` and ` ---` each give the warning with exit 0. The new test catches the return of the old strip.
- **m-2 — fixed.** `blocks_under` reads the first marker line of each block up to the next heading of level 1 to 3. In the probe, a filled second block below a line of text gives exit 0 and no output, and `--fix` leaves the file as it was. The head states the rule.
- **m-3 — fixed.** The three mutations that passed all tests before now fail: the table not compared, the guard after the identifier removed, the first block under the second not read.
- **m-4 — fixed.** The command and `no entry` each stand on one line of `task-cycle/skill/planning.md`; a word diff shows no changed word.

The author contests none.

## New findings in the fix diff

- **Critical:** none
- **Important:** none
- **Minor:** none

A wider search for a marker could have read a block of a later slice's section; it stops at the next heading, and removing that stop fails two tests. The new tests take their values from the head of the script or from WAY-429 and write them out. No code is made for a test's input. My own search for places that state what the fix altered found none left behind.

## Declined to judge

- A marker line quoted word for word in other text before the next heading would be read as a block: the author names this cost, and no handoff is known to hold such a quotation.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | 0 | 61 tests |
| `python -B reports/review-whole-probe.py <directory> task-cycle/handoff_rows_check.py` | 0 | m-1, m-2 as above |
| `python -B reports/review-fix-mutations.py <worktree of 631ad9e6>` | 0 | 5 of 5 mutations caught |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | not read apart (piped) | 0 error, 0 warn |
| `ruff.exe check task-cycle`; `ruff.exe format --check task-cycle` (pinned) | 0; 0 | clean |

Not run: the whole gate, which CI runs, and the whole `task-cycle` directory, for which the author reports exit 0 on the final state. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

`.runs/review-whole/`: a worktree of the head, the probe's files and a script that wrote the mutations. Removed, `git worktree prune` run. The mutations are kept as `reports/review-fix-mutations.py`.

## Unread material

none

## Searches not found or unclear

none
