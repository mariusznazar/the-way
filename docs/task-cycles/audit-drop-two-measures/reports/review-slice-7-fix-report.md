PASS 80f90dc242c31e67acb8bb06a34600aea3519b40

# Review of the fix of slice 7

Range `2573ea22..80f90dc2` (one commit). `git rev-parse HEAD` of the worktree gave the head above.

Counts: 0 blocking, 1 Minor (new in the fix diff), 0 out of scope.

## Findings of the findings file

**I1. The share after a review reads `0.0%` although the record has a review round: fixed.**

- The probe `reports/review-slice-7-probe.py`, run from a checkout of the new head, now gives `['0.009000', '2', 'unknown', '66.7%']`. The reason is "every turn of the rounds after a review also serves a correction, and is counted after the human's remarks".
- The condition at `process-audit/record_reading.py`, `fix_rounds_shares`, is a round that does not open with a file of remarks together with `serving <= after_remarks`. I checked by reading that each turn that points to a round is in `serving`, by all three ties. So a non-empty first share cannot be hidden by it.
- The cases where `0.0%` is right keep it: corrections alone, *Review rounds* reading `none`, reviews that passed alone.
- The new test `Cost.test_a_review_round_whose_turns_all_count_after_the_remarks_gives_no_zero` holds the behaviour. Its `decision:` line quotes WAY-337 word for word, and its expected values are worked out in its comment.

## Minor, new in the fix diff

**N1. "Such a round" in `process-audit/SKILL.md` has no clear antecedent.**
The new sentence reads "The share after a review is `unknown` where the record names such a round and no turn is left to count in it, each also serving a correction." The last round named before it is the one that opens with `reports/correction-<n>-remarks.md`, so a reader can take "such a round" to mean a correction. The words meant are "a round that counts after a review". The head of `process-audit/audit_count.py` says it clearly. The code and the reason it prints are right, so this blocks nothing.

## What else the fix could break

- A place that states what the fix altered and was left unchanged: none found. The text of *Cost* in `process-audit/audit_report.py:411` and WAY-337 stay true, and the reason of the new unknown stands in *Unknown values*.
- Code that passes a test without meeting the requirement: none. The condition is made from the sets of turns and from the rounds, with no value of a test in it.
- Invariant tests and existing expected values: unchanged. The test diff only adds one test.

## Declined to judge

None.

## Checks

All runs were in worktrees of `80f90dc2` under my own directory.

| Command or method | Result |
|---|---|
| `python -B process-audit/test_record_items.py` | exit 0, 20 tests |
| `python -B process-audit/test_record_reading.py` | exit 0, 6 tests |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B process-audit/test_audit_count.py` (background) | exit 0, 201 tests, 315 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background) | exit 0, 51 tests, 197 s |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | exit 0 both, 15 files formatted |
| Dash check of WAY-434 on the added lines of the range | no dash |
| The probe of I1 | `unknown` with its reason |
| Three mutations of `record_reading.py`, the four tests of the zero cases run against each | each turned a test red: no unknown set, no condition on a review round, no reason given |

Not run: the run on real records, which the review of a fix does not repeat (WAY-437); the first review saw no real cycle with this corner. The product's gate (the handoff of this review asks for focused tests only). No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- A search of the tracked files, without `.runs`, `docs` and tests, for "every other turn", "share after a review", "two add up" and "split the cost": to find places the fix left unchanged.

## Working copies

All stood under `.runs/review-slice-7/`: the worktrees `head` and `mutant` (removed with `git worktree remove --force`, then pruned), a venv, a script of mutations and a log. The whole directory is removed.

## Unread material

The findings file, the fix report, `task-cycle/review/fix.md` and the fix diff were read whole. None unread.

## Searches not found or unclear

- none
