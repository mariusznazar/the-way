# Findings of the review of slice 6 (reviewer's words; fix range starts at a7bf1e8c)

## Important

### F1. No test holds that the handoff rule leaves a round with two turns alone while another round lacks a turn

- Place: `process-audit/test_audit_count.py:2141` (`test_a_round_that_two_turns_point_to_gains_none_by_a_handoff_or_a_report`); the code it should hold is `process-audit/record_reading.py:787` (`named = handoff_names(handoff) & wanted`).
- Wrong: in that test every round has two turns, so `wanted` is empty, `tie_by_handoff` returns at line 779 and no handoff is read. The other handoff tests have no handoff that names only the file of a full round. With `& wanted` replaced by the findings files of all rounds, `python -B process-audit/test_audit_count.py -k Cost.` ends with exit code 0. The handoff rule then adds turns to a full round in each cycle where some other round lacks a turn.
- Why it matters: the *Checks* of the slice ask for tests that show that the second rule changes nothing where two turns already point to the round. WAY-438 gives "the handoff rule adds a turn to a round that two turns already point to" as a violation, and the task's measurement gives 8 known shares, up to 7 points, as the price of that break.
- Evidence: `reports/review-slice-6-probe.txt`, F1: the head gives serving turns `[0, 1, 2]`, the broken code `[0, 1, 2, 3]`, and the tests pass on both. The code of the head is right.
- Fix direction: a case with one round that lacks a turn and one full round, where a handoff names only the full round's file and its turn has no other tie; the share must not count that turn.
