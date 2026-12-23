# Report: executor of slice 7

**Status:** done with concerns

## Commits and files

Commit `2573ea22` "Give two shares of the cost in fix rounds in place of one" (base `dfd97906`).

| File | Added and removed lines (`git show --stat`) |
|---|---|
| `process-audit/record_reading.py` | 154 changed |
| `process-audit/record_items.py` | 32 added |
| `process-audit/audit_count.py` | 55 changed |
| `process-audit/audit_report.py` | 22 changed |
| `process-audit/version_analysis.py` | 7 changed |
| `process-audit/SKILL.md` | 21 changed |
| `process-audit/test_audit_count.py` | 227 changed |
| `process-audit/test_record_items.py` | 47 added |
| total | 433 added, 132 removed |

## Concerns

1. The two shares are rounded separately, so their sum can differ from the old value by 0.1. On the real records it does in 10 of 101 cycles. Slice 9 compares the sums and should allow for this.
2. Choice 1 and the definition of the second share leave one corner: where every turn of a review round also serves a correction round, the share after a review reads `0.0%` although the record has a review round. The *Goal* asks both that such turns count in the second share and that `0.0%` stands only where the record says there was no round of the kind. I followed the counting rule. I did not look for such a cycle among the real records.
3. `process-audit/test_record_items.py:47` (from an earlier slice, commit `1447912d`) carries a `decision:` line that quotes the WAY-337 sentence on correction rounds, but the test under it is about the old contradiction mark. I did not change it.

## Checks

All after the last edit of the code unless said otherwise.

| Command | Result |
|---|---|
| Failing run of the new tests first: `python -B -m unittest discover -s process-audit -p test_audit_count.py -k after_the_remarks -k after_them_unknown -k both_shares -k alone_has_a_zero` | 8 tests, 9 failures (subtests counted), each an assertion on the single share column |
| `python -B process-audit/test_record_items.py` | exit 0, 20 tests |
| `python -B process-audit/test_audit_count.py` (background) | exit 0, 200 tests, 375 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background) | exit 0, 51 tests |
| `python -B process-audit/test_record_reading.py` | exit 0, 6 tests |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | passed, 15 files formatted |
| `python -B process-audit/audit_count.py --locations <copy>` on slice code and on the base `dfd97906` | exit 0 both, 315 cycles in 2 of 2 repositories |

The unit tests of `refresh_only_remarks` in `test_record_items.py` were written after the function. Its behaviour through the command was seen failing first (the `target-branch · none` test).

Not run: the product's gate (the handoff forbids it).

## Walk

The-way has no walk through a running product. The change alters a script that reads records, so it ran once on real records, with `audit_results` in my own directory.

## Own-work check

Requirement most likely missed: the sum of the two shares equals the old share, and the share after a review equals it where the second is unknown. Check: the *Cost* tables of the base run and the slice run compared cycle by cycle (same columns before the share asserted equal for each cycle).

- 315 cycles. Old share unknown in 194, and both new shares unknown in each of them.
- Old share known in 121. In 101 both new shares are known and add up to the old one: exactly in 91, within 0.1 in 10. The second share is above zero in 41.
- In the other 20 the share after the human's remarks is unknown (copy holds `reports/correction-1-remarks.md`, no round opens with it), and the share after a review equals the old value in each.
- No mismatch above 0.1.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| `refresh_only_remarks` in `record_items.py` returns the remarks files of the corrections given as `target-branch · none` alone; backticks around a pair are ignored, as real records write them both ways. Slice 8 needs the same exception and can use it. | Deriving the file from the number `correction <n>` | A record that writes the line in another form gets the second share unknown |
| A missing or doubled item *Corrections after the request opened*, or a file given twice with different pairs, exempts nothing. | Exempting on any one matching line | An unknown where a share could stand |
| A review sub-item (`review ..., PASS`) that opens with a file of remarks does not count as a round that opens with it. | Counting it as named | An unknown second share |
| Where several files of remarks are unnamed, the reason names the first and the number of the others. | Naming all, which a crafted copy could make long | The reader opens the copy to see the rest |
| `record_reading.py` holds the shares: fields `share_after_review` and `share_after_remarks`, `fix_rounds_share` renamed `fix_rounds_shares`; the file is at 1001 lines, under the threshold of 1200. | A new module | A later move |

Changed existing tests (cause: the task replaces one share by two): the expected cost rows in `Cost` and in the tests of a changed stage script take a column more, with `0.0%` or `unknown` for the second share; the value names of *Unknown values* changed. No assertion was removed or loosened. The test of the stage report `cycle_stages.py` writes keeps its name.

## Reaches beyond the dispatch

- `task-cycle/change/slice.md`: the method file sends a slice there.
- `task-cycle/skill/correction.md` (the paragraph on the correction's line) and lines of real records in git history: the form of the pairs under *Corrections after the request opened*.
- WAY-385 by search: the thresholds of size.
- `~/.the-way/locations.json`: to copy it for the runs.

## Working copies

All stood under `.runs/executor-7/`: the worktree `base` of `dfd97906` (removed with `git worktree remove --force`, then pruned), the venv, edit scripts, locations copies, outputs and logs. The whole directory is removed.

The comparison is reproducible: run `audit_count.py` on `dfd97906` and on `2573ea22`, each with its own `audit_results`, and compare the column *Share of the cost in fix rounds* with the sum of the two new columns per (repository, record).

## Other places that state what changed

Searched the tracked files (without `.runs`) for `fix_rounds_share`, `fix_share`, `Share of the cost`, `share of the cost/fix`, `fix rounds`, `in fixes`, `findings files`, `one share`, `udział poprawek`, and `share` in `foundations/*.md` and `task-cycle/*.md`.

- Changed: the head and docstrings of `process-audit/audit_count.py`, `process-audit/record_reading.py`, `process-audit/audit_report.py` (text of *Cost*), `process-audit/SKILL.md` (three places on the forms of `stages.md`, the description of the two shares, step 4).
- Left as true: `task-cycle/record_template.md:89` ("fix rounds of the cost"), the glossary and part map lines that use "share" in other senses, `foundations/decisions.md` (written by the foundation step).
- No code was taken over from elsewhere.

## Unread material

`foundations/decisions.md` WAY-437, WAY-438, WAY-337 and the part map entry read whole. `process-audit/test_audit_count.py`: read the helpers, the changed-stage-script tests and the fix-round tests of *Cost*, not the whole file of over 4000 lines. `process-audit/version_analysis.py`, `audit_report.py` and `SKILL.md`: read the passages that state the share, found by search, not whole.

## Searches not found or unclear

- none
