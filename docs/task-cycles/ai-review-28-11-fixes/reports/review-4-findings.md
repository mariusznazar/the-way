# Findings of the review of slice 4 (blocking findings, the reviewer's words)

Review: `reports/reviewer-4-report.md`, first line `FAIL f87397d412d8cd13619947e7c53a71e668507388`, range `8173cdea..f87397d4`.

1. **`foundations/decisions.md:9158-9171` (WAY-404 *Verification*) states a rule for the round of a
   spec that the code and the tests of this slice break.** The slice changes this clause (the one
   phrase "no sub-item in neither form" → "in none of its forms") and leaves around it two parts that
   now restate WAY-404 differently from its own second paragraph (`decisions.md:9148-9153`) and from
   the code:
   - `decisions.md:9167-9169`: "no where every sub-item carries the mark of none and the item reads
     `none` …" — a spec sub-item carries no mark, yet the code answers `no`
     (`process-audit/record_items.py:359`; test
     `SpecRound.test_a_record_whose_only_unmarked_round_is_a_spec_round_answers_no`);
   - `decisions.md:9169`: "unknown where a sub-item carries no mark" — a spec sub-item is a sub-item
     with no mark, and the code gives no unknown for it.
   The clause also names no test of what the slice's tests now hold: that a sub-item opening with
   `spec` names a findings file counted among the fix rounds and stays out of the answer. WAY-12
   (`decisions.md:768-770`) makes *Verification* the place that gives "the parts of the sentences
   [the tests] hold in words". Why it matters: the *Verification* clause is what a later author or
   reviewer reads to know what the tests hold; read as written it says that a cycle whose only
   unmarked round is a spec round answers `unknown`, which is what the task's *Not chosen* rejected
   and the record template of slice 5 and the record check of slice 6 must not be built against. By
   section 3 of `review-change` (WAY-263), a change whose files restate an entry it changes
   differently, or without a qualification, is Important. Evidence: the lines quoted above against
   `record_items.py:359` and the test named; the probe
   `.runs/task-cycles/ai-review-28-11-fixes/reports/reviewer-4-probe.py` (case "end of text": Q1
   `no` for a record whose only round is a spec round). Fix: narrow both parts to the rounds of the
   code reviews ("every sub-item of a code review's round carries the mark of none", "unknown where
   a sub-item of a code review's round carries no mark") and add the clause "that a sub-item that
   opens with the word `spec` and names a findings file, with no mark, is a fix round whose file is
   counted and stays out of the answer, and that one which carries a mark is in no form".
   Contradiction: yes — WAY-404 (its second paragraph, "the round of a spec stays out of that
   answer") and *Settlements to record* row 3, against the entry's *Verification* that the change
   writes.
