# Report: fix of the review of slice 7

**Status:** done

## Findings

**I1. The share after a review reads `0.0%` although the record has a review round.** Fixed, the first way the finding gives.

- `process-audit/record_reading.py`, `fix_rounds_shares`: the first share is now unknown where the record names a round that does not open with a file of remarks and `serving <= after_remarks`. `add_cost` gives the reason: "every turn of the rounds after a review also serves a correction, and is counted after the human's remarks". The second share is given as before.
- Test beside the zero tests: `Cost.test_a_review_round_whose_turns_all_count_after_the_remarks_gives_no_zero`, with the line `decision:` of WAY-337.
- The reviewer's probe `reports/review-slice-7-probe.py` on the fixed code gives `['0.009000', '2', 'unknown', '66.7%']` with that reason.
- As the finding says, in this corner the two known figures no longer add up to the old share.

## Commit and files

Commit `80f90dc2` "Give the share after a review as unknown where no turn is left for a review round" (on `2573ea22`), 34 lines added and 8 removed (`git show --stat`, lines changed per file below).

| File | Lines changed |
|---|---|
| `process-audit/record_reading.py` | 15 |
| `process-audit/test_audit_count.py` | 12 |
| `process-audit/SKILL.md` | 11 |
| `process-audit/audit_count.py` | 4 |

## Checks

| Command | Result |
|---|---|
| New test before the fix: `python -B -m unittest discover -s process-audit -p test_audit_count.py -k gives_no_zero` | failed: `'unknown'` expected, `'0.0%'` given. A first form of the test stopped on unpacking the missing reason (an error, not an assertion), so I reshaped it before counting the failure |
| `python -B process-audit/test_audit_count.py` (background) | exit 0, 201 tests, 387 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background) | exit 0, 51 tests |
| `python -B process-audit/test_record_items.py` | exit 0, 20 tests |
| `python -B process-audit/test_record_reading.py` | exit 0, 6 tests |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `ruff check process-audit` (venv from `requirements-quality.txt`) | exit 0 |
| `ruff format --check process-audit` | exit 0 |
| `python -B .runs/task-cycles/audit-drop-two-measures/reports/review-slice-7-probe.py` | row and reason as above |

After those runs started, no code changed; the only later edit was a line break in `process-audit/SKILL.md`, made while the two background runs were going.

Not run: the product's gate (the handoff forbids it), and the run on real records, which a fix of a review's findings does not repeat (WAY-437). The finding says no row of the 315 real cycles shows the corner. The-way has no walk through a running product.

## Own-work check

Requirement most likely missed: the new unknown must not reach the cases where `0.0%` is right. Check: the existing tests of a cycle with corrections alone (`0.0%` after a review), of `Review rounds` reading `none` and of reviews that passed alone, all in the full run of `test_audit_count.py`: all pass.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The condition is that no turn is left for the first share, not that its cost is zero. | Testing the cost: turns of a review round that are priced at zero would read as unknown though they are measured | none seen |
| The sentence "the two add up to the cost of the fix rounds" in the head of `audit_count.py` now reads "the two split the cost of the fix rounds", with a sentence on the new unknown. | Keeping it: the printed shares do not add up in this corner | wording only |

## Defects left uncorrected

- `process-audit/test_record_items.py:47`: the `decision:` line quotes the WAY-337 sentence on correction rounds, but the test under it is about the old contradiction mark (from commit `1447912d`, before this slice).

## Other places that state what changed

Searched the tracked files for `add up to`, `split the cost`, `shares are unknown`, `shares are `unknown``, `Both are `unknown``, `every other turn` and `` `0.0%` `` (tests of `test_audit_count.py` left out).

- Changed: the head of `process-audit/audit_count.py`, the docstring of `fix_rounds_shares`, the description of the two shares in `process-audit/SKILL.md`.
- Left as true: `process-audit/audit_report.py:411` ("holds every other turn of a round; `unknown` has its reason in *Unknown values*"); `foundations/decisions.md:9612-9620` and `:9659` (WAY-337: the shares split the cost, and `0.0%` stands only where there was no round of the kind; the fix keeps both). WAY-337 does not name this case of an unknown first share.
- No code was taken over.

## Reaches beyond the dispatch

- `reports/review-slice-7-probe.py`, the evidence the findings file names.

## Working copies

`.runs/executor-7/` held the venv, edit scripts and logs; removed. No worktree was made.

## Unread material

The findings file and `task-cycle/change/fix.md` read whole. `process-audit/record_reading.py` was read whole when the slice was made, and here again around the changed functions. `process-audit/audit_count.py`, `SKILL.md` and `test_audit_count.py`: the passages changed, not whole. The probe was read and run.

## Searches not found or unclear

- none
