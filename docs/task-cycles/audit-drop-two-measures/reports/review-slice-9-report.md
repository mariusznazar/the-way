FAIL 229ac336dd0cfd2114d231977ecceddf709f77fb

Range: `611539ea..229ac336dd0cfd2114d231977ecceddf709f77fb`, one commit.

The diff of the slice itself has no defect I found. The one blocking finding is in what the slice's
comparison checks: the acceptance criterion of eight gains is not met. Its cause is in the second
rule of the ties of turns to rounds (`process-audit/record_reading.py`), which this range does not
change.

## Findings

### Critical

None.

### Important

**I-1. `sciany-drabiny` gains a share that counts the turn of the review that raised the findings.**
Within the task. It blocks.

- Place: `process-audit/record_reading.py:889-922` (`tie_by_handoff`). The wanted files are all of
  `entry.findings`, the file that opens the sub-item included, whatever its name.
- What happens: the record of `sciany-drabiny` (loop2, copy at `9177bb6c`) opens a round with
  `findings reports/review-correction-1-report.md`. Only the message of the fix (stage 157) names
  that file, so the round lacks a turn. The second rule then adds every turn whose handoff names the
  file. `review-correction-1-handoff.md` names it as the path where that reviewer writes its report
  (line 53). So stage 155, the review of the correction that raised the findings, counts in the fix
  round beside the fix (157) and the review of the fix (159).
- Why it matters: WAY-337 makes a fix round the fix of a review's findings with its review, and the
  review that raised them is no part of it. The share after a review reads 14.23%, against 11.95%
  for the fix and its review alone. Stage 155 cost 6.11 of 267.86 USD. The task's Acceptance
  criteria ask for eight gains, and the command gives nine.
- Evidence: `reports/review-slice-9-probe-sciany.py`, run from the worktree root with
  `python -B <path>` (it reads loop2 with `git show` only). Output:
  - as counted: 14.234% after a review;
  - without the first review's handoff: 11.951%;
  - with the second rule limited to files named `findings` or the human's remarks: both shares
    unknown, the round tied to 1 turn.
- Reading of the rules: the code follows the words of WAY-438 and of the task's second rule ("a file
  of that round"). The task's sentence before it says which file counts as a review's findings file
  in these rules: one with `findings` in its name. Limited to such files and the remarks, this round
  stays unknown, which is what the task's count of eight expects. I did not rerun the eight other
  cycles with that limit. Their base reasons name a findings file or a file of remarks as the one
  that lacks a turn.
- What the executor said: it reports the ninth gain and its cause, stage 155 included, as the slice
  asks. It does not say that stage 155 is outside the round. Its guess about the prototype of the
  task agrees with the third line of the probe.
- Who decides: the orchestrator. A fix changes `tie_by_handoff`, a test of it and possibly a
  sentence of WAY-438. Keeping nine means accepting that the task's count was wrong and that a
  producing review may count in a round.

### Minor

None.

## The comparison of the report

The method holds. `executor-9-compare.py` runs `audit_count.main` of each checkout with its own
`--locations` and `--prices` and writes the values unrounded. `executor-9-analyse.py` compares the
sum, or the share after a review alone, with the base share by cycle key, and checks costs, losses,
gains and marks. `executor-9-analysis.txt` agrees with the report:

- 317 cycles on both sides;
- 114 known shares at the base, 109 of them earlier cycles, with no difference above 1E-20 and no
  loss;
- marked exactly `wiedza` and `odrzucony-zapis-bez-utraty`;
- nine gains (I-1);
- no cost differs;
- the six later cycles are reported apart.

I did not repeat the two runs.

The other results of the slice:

- each table with a median cost (image, comparison, rows per version) has the column, and
  `whole_costs` feeds each of the three medians;
- a cycle with a withdrawn cost loses its mark (`version_analysis.py:657-661`), so it is not counted
  as left out;
- the new tests take written-out values that change if the incomplete amount enters a median or if a
  cycle with no cost is counted as left out;
- the changed expected values add one `0` cell, or move an index, for the reason given (Choice 3),
  and no assertion is weakened;
- the head of `audit_count.py` is the only change in that file, so its trust boundary is untouched.

## Declined to judge

- The three *Verification* fields of WAY-337, WAY-339 and WAY-417 that now read wrong: outside the
  range, and the return step corrects them.
- The task's *Context* count of 19 cycles against the executor's 18: a count in the task's text that
  no acceptance criterion holds.

## Checks

All from the worktree root.

| Check | Result |
|---|---|
| `python -B process-audit/test_series_summary.py` | exit 0, 46 tests |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | exit 0, 52 tests, 206 s |
| `python -B process-audit/test_audit_count.py` | exit 0, 210 tests, 244 s |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `ruff check` and `ruff format --check` on the six changed Python files (venv from `requirements-quality.txt`) | exit 0 |
| `git diff --quiet d4770acb -- task-cycle/cycle_stages.py task-cycle/stage_transcripts.py` | exit 0 |
| Added lines with a dash in the range | only the `—` cell of expected table rows, a form |
| Search of tracked files outside `docs/task-cycles` for "known cost", "median cost" and `known_costs` | no stale place beyond the *Verification* fields |
| Probe of I-1 | as above |

- Run on a real record (WAY-437): the executor's comparison, judged above. My probe read one real
  record of loop2.
- Not run: the two comparison runs, as the handoff allows.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `foundations/decisions.md`, WAY-438: the gain the slice reports rests on its second rule.
- `process-audit/record_reading.py`, `add_cost`, `fix_rounds_shares`, `tied_turns` and
  `tie_by_handoff`: to check the cause of the ninth gain and how a cycle is marked.
- loop2, read only, commit `9177bb6c`: `cycle.md`, `stages.md` and two handoffs of `sciany-drabiny`.
- The author's locations file `~/.the-way/locations.json`: read to find the loop2 checkout.

## Working copies

`.runs/review-slice-9/` in the worktree held the Ruff venv, the probe script and a test log. I
removed it whole. The probe is kept as `reports/review-slice-9-probe-sciany.py`.

## Unread material

None of the handoff's selection that bears on the change. Read in part:
`process-audit/test_process_versions.py`, of which I read the diff of the range whole.
`process-audit/audit_count.py`: the diff and lines 120-138. WAY-437 and the part-map entry
`process-audit`: not opened; the handoff states what WAY-437 asks here.

## Searches not found or unclear

- "A file of that round" in WAY-438 does not say whether a report that opens a `findings` sub-item
  is one for the second rule (I-1).
