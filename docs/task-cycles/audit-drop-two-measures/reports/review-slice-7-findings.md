# Findings of the review of slice 7 (reviewer's words; fix range starts at 2573ea22)

## Important (blocking)

**I1. The share after a review reads `0.0%` although the record has a review round.**

- Place: `process-audit/record_reading.py:728-731`, `fix_rounds_shares`. The sentence that the code does not keep is restated at `process-audit/audit_count.py:111`.
- What is wrong: the first share is `serving - after_remarks`. Where each turn of each review round also serves a correction round, that set is empty. The command prints `0.0%` and no reason.
- Why it matters: WAY-337, written by this task, says "A share is `0.0%` only where the record says that the cycle had no round of its kind". *To do* 4 of the task and the slice's *Goal* say the same. A reader takes `0.0%` to mean that no review sent work back.
- Evidence: `reports/review-slice-7-probe.py`, run from a checkout of the head. The record holds `ONE_ROUND` and a correction round, and both turns name both files. The row is `['0.009000', '2', '0.0%', '66.7%']` with no unknown reason.
- How likely: the corner did not occur in the 315 real cycles (no row has `0.0%` after a review, rounds above zero and a share above zero after the remarks).
- Judgment on the executor's concern 2: the two rules of the *Goal* do not force `0.0%`. The turns can still count once, in the second share, while the first is `unknown` with its reason. That happens where the record names a round that does not open with remarks and `serving - after_remarks` is empty. A test for it goes beside the zero tests.
- The price of that way: in this corner the two known figures no longer add up to the old share. The other way is to amend the sentence of WAY-337 and the head of `audit_count.py`, which changes what *To do* 4 asks. I recommend the first.
