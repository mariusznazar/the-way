FAIL 2573ea22808c18a4714d1012e26da2819264fa1e

# Review of slice 7: two shares in place of one

Range `dfd97906..2573ea22` (one commit). `git rev-parse HEAD` of the worktree gave the head above.

Counts: 1 blocking, 4 Minor, 1 out of scope (the line under Declined to judge).

## Important (blocking)

**I1. The share after a review reads `0.0%` although the record has a review round.**

- Place: `process-audit/record_reading.py:728-731`, `fix_rounds_shares`. The sentence that the code does not keep is restated at `process-audit/audit_count.py:111`.
- What is wrong: the first share is `serving - after_remarks`. Where each turn of each review round also serves a correction round, that set is empty. The command prints `0.0%` and no reason.
- Why it matters: WAY-337, written by this task, says "A share is `0.0%` only where the record says that the cycle had no round of its kind". *To do* 4 of the task and the slice's *Goal* say the same. A reader takes `0.0%` to mean that no review sent work back.
- Evidence: `reports/review-slice-7-probe.py`, run from a checkout of the head. The record holds `ONE_ROUND` and a correction round, and both turns name both files. The row is `['0.009000', '2', '0.0%', '66.7%']` with no unknown reason.
- How likely: the corner did not occur in the 315 real cycles (no row has `0.0%` after a review, rounds above zero and a share above zero after the remarks).
- Judgment on the executor's concern 2: the two rules of the *Goal* do not force `0.0%`. The turns can still count once, in the second share, while the first is `unknown` with its reason. That happens where the record names a round that does not open with remarks and `serving - after_remarks` is empty. A test for it goes beside the zero tests.
- The price of that way: in this corner the two known figures no longer add up to the old share. The other way is to amend the sentence of WAY-337 and the head of `audit_count.py`, which changes what *To do* 4 asks. I recommend the first.

## Minor

**M1. Two of the three descriptions of the tie can be read as leaving out the file of remarks.**
`process-audit/audit_report.py:405` and the new text of `process-audit/SKILL.md` say that a turn serves a round where its message names "a findings file" of the round. They then tell findings files from "the human's remarks". The code also ties a turn that names the file of remarks a correction opens with. The head of `audit_count.py` says so ("which is the file its sub-item opens with"). The other two texts do not.

**M2. The *Verification* of WAY-337 is now false.**
`foundations/decisions.md:9650` says that no invariant and no test checks any part of the decision but the sub-item of a review that passed. The new tests check the split, the zero, the unnamed file of remarks and the exception of `target-branch · none`, each under a `decision: WAY-337` line. This is a correction for the return step, if it is not already planned there.

**M3. With several unnamed files of remarks the reason names only the first.**
`process-audit/record_reading.py:666-675` writes the first name and "and N more". WAY-337 says the reason "names the file", and speaks of one file. The cycle can still be found by the reason.

**M4. A `decision:` line quotes a sentence that its test does not check (outside the range).**
`process-audit/test_record_items.py:47`, from commit `1447912d` of this task. The line quotes the WAY-337 sentence on correction rounds. The test is about the old contradiction mark. This is the executor's concern 3, and it is right.

## Judged and no finding

- Executor's concern 1 (the shares are rounded separately). The values add exactly, since both are `Decimal` sums over disjoint sets of turns. Only the display differs, by at most 0.1 in 10 cycles of 101. Slice 9 has to compare with that tolerance.
- For slice 9 too: where a cycle has a recorded correction round and a second, unnamed file of remarks, the share after a review is lower than the old share. The test "a second correction beside a recorded one" shows it (40.0% where the old share is 80%). This follows the definition of the two shares in WAY-337. The acceptance criterion "the old value equals the first" does not hold for such a cycle. None of the 20 real cycles with an unknown second share is one.
- Crafted input at the record reading. `refresh_only_remarks` took 200 000 sub-lines, 200 000 entries, two runs of a million blanks and a million digits in under 0.4 s each. It gave no exemption for any of them. The file names that reach a reason pass the fixed form `reports/correction-<digits>-remarks.md`, so no text of a copy gets into the report's Markdown.
- A missing, doubled, fenced or contradicting item *Corrections after the request opened* exempts nothing. A review sub-item with `PASS` that opens with a file of remarks does not count as its round. Both agree with WAY-337.
- The changed tests add a column or rename a value. No assertion is removed or loosened.
- The change alters no invariant test. No reserved choice. No screenshot among the commits.
- The executor's report gives the run on real records and says that the-way has no walk (WAY-437).

## Declined to judge

- Older records name the human's remarks otherwise (`correction-remarks.md`, `11-correction-remarks.md`, `remarks.md`). A round that opens with such a file counts after a review, and the second share reads `0.0%`. Outside the task: *To do* 4 and WAY-337 define the kind by the name `reports/correction-<n>-remarks.md`.

## Checks

All runs were in worktrees of the head and of the base under my own directory.

| Command or method | Result |
|---|---|
| `python -B process-audit/test_record_items.py` | exit 0, 20 tests |
| `python -B process-audit/test_record_reading.py` | exit 0, 6 tests |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B process-audit/test_audit_count.py` (background) | exit 0, 200 tests, 376 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background) | exit 0, 51 tests, 259 s |
| `ruff check process-audit`, `ruff format --check process-audit` (venv from `requirements-quality.txt`) | exit 0 both, 15 files formatted |
| Dash check of WAY-434 on the added lines of the range | no dash |
| `audit_count.py --locations <copy>` on the head and on `dfd97906`, each with its own `audit_results` in my directory | exit 0 both, 315 cycles in 2 of 2 repositories |
| Comparison of the two *Cost* tables, row by row | 194 old unknown, both new unknown; 91 sums exact; 10 within 0.1; 20 second unknown with first equal to old; 41 second above zero; no other mismatch |
| Six mutations of `record_reading.py`, the new `Cost` tests run against each | each turned a test red: handoff tie and report tie not counted after the remarks, a turn of both kinds counted twice, no check of unnamed files, no refresh exemption, first share unknown with the second |
| Probe of I1 | `0.0%` confirmed |

Not run: the product's gate (the handoff asks for focused tests only). No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `process-audit/record_items.py` outside the diff and `task-cycle/remarks_check.py` (`MARKER`, `indent_of`): to check the new reading on crafted input.
- `task-cycle/skill/correction.md:80-115`: the form of the correction's line and its pairs.
- Git history of this repository: the forms of real correction lines and the names of real files of remarks.
- WAY-438, whole: the slice's *Goal* and the sentence of the result rest on it.

## Working copies

All stood under `.runs/review-slice-7/`: the worktrees `head`, `base` and `mutant` (removed with `git worktree remove --force`, then pruned), a venv, two copies of the locations file, two directories of audit results and two scripts. The whole directory is removed. The probe of I1 stays at `reports/review-slice-7-probe.py`.

## Unread material

- `process-audit/test_audit_count.py`: read the diff of the range, not the helpers and classes outside it.
- `task-cycle/record_template.md`: read the passages *Review rounds* and *Corrections after the request opened*.
- *Choices* of `plan.md`: read Choice 1 as the slice's *Goal* quotes it.

The guideline files, WAY-337, WAY-437, WAY-438 and the part-map entry `process-audit` were read whole.

## Searches not found or unclear

- The handoff's section "The selection the executor got" is empty. I took the selection to be the *Read* list of the slice.
