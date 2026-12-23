# Findings of the review of slice 4 (reviewer's words; fix range starts at afdeb67b)

## Important

### I1. Removed tests held behaviour the task keeps: how `item_texts` cuts an item

- **Place:** `process-audit/test_record_items.py`, the removed class `DiscardedAttemptReason`, among it `test_an_item_in_a_code_fence_is_not_read` and `test_a_line_at_the_margin_ends_the_item_and_a_continuation_written_there_is_not_read`. The code they held is `process-audit/record_items.py`, `item_texts`.
- **What is wrong:** these tests read through `read_contradiction`, but they also held two rules of `item_texts`. An item in a code fence is not read. A line at the left margin, after a bare CR too, ends the item. `item_texts` stays, and `record_reading.py` reads the items *Plan* and *Slices returned too large* through it, which give the answer Q2. No test holds either rule now.
- **Why it matters:** `record_items.py` is a named trust boundary and reads untrusted text from git history. A later change can make a quoted, fenced `- Plan:` line double the item, or let an item swallow lines past the margin, and every test stays green. The cause the author gives for the deletions, item 2 of *To do*, does not reach these two rules (`guidelines/testing.md`, `### Changing an existing test`).
- **Evidence:** `reports/review-slice-4-probe.py` applies each mutation. `m2` makes `item_texts` read fenced items. `m3` replaces `break` with `continue` at the margin. On the head, each of the two passes `test_record_items.py`, `test_record_reading.py`, `test_audit_count.py` (183 tests) and `test_process_versions.py` (51 tests). On the base `42b6b2c1`, each of the two makes `test_record_items.py` exit 1.
- **Fix direction:** a short test for each rule, on `item_texts` itself or through `read_plan` or `read_too_large`.

Contradiction: no
