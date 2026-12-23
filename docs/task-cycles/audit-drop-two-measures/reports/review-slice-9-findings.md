# Findings of the review of slice 9 (reviewer's words; fix range starts at 229ac336)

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

## Decision of the orchestrator (C13 of cycle.md)

Limit the second rule: the files it looks for in a handoff are the round's review findings files (`findings` in the name) and the human's remarks, not every file that opens a sub-item. Ground: the task's *To do* 3 says which file counts as a review's findings file in these rules, its *Acceptance criteria* ask for exactly eight gains, and a review that raised findings is no part of their fix round (WAY-337). Add a test, correct the sentence of WAY-438 in `foundations/decisions.md` and every text that states the rule, and run the comparison on real records again with your scripts beside your report: the eight named cycles gain, no other; sums and marks as before.
