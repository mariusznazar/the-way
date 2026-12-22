FAIL 7416b83fdbb193f64a6a4a808d61c11fab0a57b8

Review of the whole change, range `6f52d5af..7416b83f`. No plan, so no finding comes from a slice.

## Critical

none

## Important

### 1. WAY-12 loses the description of the line `decision:`, though no test with such a line holds that part, and does not name it as unchecked

- **Place:** `foundations/decisions.md`, WAY-12, first paragraph ("A test that holds a sentence of a decision carries beside it a line `decision:` that gives the number of the decision and the start of that sentence, and by that line the test is found.") and its *Verification*; `elements/common/test_foundation_check.py:1622`.
- **What is wrong:** the change rewrites this sentence. The part "gives the number of the decision and the start of that sentence" has no invariant. The only test with a line `decision:` for this sentence is `test_decision_line_quoting_a_sentence_passes`, which asserts only that a correct line is accepted. The tests that refuse a wrong line carry no line `decision:`. By the template this change writes, "a part whose test has no such line reads as unchecked until the author of the line adds it". The new *Verification* names as unchecked only "that each test holding a sentence carries its line", not what the line gives. The old description named the part ("that a line `decision:` of a test names a decision of the log and quotes the start of one of its binding sentences"), so *To do* 3 required it to move to the unchecked part, or the tests to get their lines.
- **Why it matters:** a reader of WAY-12 takes the part for held, and the line `decision:` leads to a test that stays green when the part breaks. The author's report states the opposite: "each part the two descriptions name has a test ... with a line `decision:`". It is the kind of untrue account of a test that the task sets out to catch.
- **Evidence:** I made `check_decision_line` return right after it records the number, so that it refuses no number and no quotation (`reports/review-whole-probe-line-check.py`, run from the root of a worktree of the head). Then `python -B gate/run_tests.py elements/common` gave 329 tests and 10 failures. `test_decision_line_quoting_a_sentence_passes` did not fail. Every failure is in a test without a line `decision:`: `test_decision_line_quoting_no_sentence_fails`, `..._quoting_only_rationale_fails`, `..._quoting_inside_a_sentence_fails`, `..._quoting_fewer_than_three_words_fails`, `..._without_quotation_fails`, `..._with_text_after_quotation_fails`, `test_a_full_stop_inside_a_quoted_string_ends_no_sentence` (three subtests) and `test_new_decision_held_by_a_stale_line_decision_is_reported_once`.
- **Ways to fix:** add the line `decision: WAY-12 "A test that holds a sentence of a decision carries beside it a line"` to the tests that refuse a wrong line (the request then names them, WAY-03), or name the part as unchecked.
- Contradiction: yes — WAY-419 and WAY-12 as the change writes them

### 2. WAY-12 says that the naming of invariants is checked, but nothing checks that a named invariant derives from the decision

- **Place:** `foundations/decisions.md`, WAY-12, first paragraph ("A decision names in *Verification* the invariants derived from it") and its *Verification* ("No invariant and no test checks what *Verification* holds beside the invariants, ...").
- **What is wrong:** the change rewrites this sentence. The tests check one direction: a derived invariant that the decision does not name. The other direction, a decision that names an invariant derived from another decision, has no invariant and no test. The entry itself treats it as a breach, in its violating example "a decision names an invariant whose *Derives from* names another decision". The words "beside the invariants" put it outside the unchecked part. The example then stands under "An agent compares a change with that part", though it does not belong to that part.
- **Why it matters:** the field's new purpose is to tell an agent "which part no gate run checks" (`elements/decisions/template.md`, "Fields and their readers"). Here it tells the agent that the gate covers a part it does not cover. The base text did not say so: it listed the held parts precisely, and this was not among them.
- **Evidence:** `reports/review-whole-probe-invariant.py`, run from the worktree's root with `python -B`. A new decision ABC-03 names `clock-steady`, which does not derive from it. The foundation check prints `0 errors` and exits 0.
- **Way to fix:** name in the unchecked part that an invariant named there derives from the decision.
- Contradiction: yes — WAY-419 and WAY-12 as the change writes them

## Minor

1. `task-cycle/skill/foundation_step.md:38-39`, within the task: the new rule that an entry "takes no mark" gives no reason and does not say how it stands to WAY-114, which has the human accept "every other entry at the merge" through the section for the human's decisions. The rule can be read with WAY-114, since the human accepts the *meaning* of an entry and naming an unchecked part changes no meaning, and the entry still stands in the full list. A writer who compares the two texts has to work this out. One sentence with that reason and "(WAY-114)" is enough. Row 7 of the task settles the outcome, so I ask for no other behaviour.
2. `foundations/decisions.md`, WAY-12, *Rejected*, within the task: "so the log gives back much of what dropping the descriptions of tests gains" is stronger than the source. The task says "dziennik oddaje część zysku", which is "part of the gain". Write "part of".
3. `foundations/decisions.md`, WAY-12, *Verification*, within the task: the pair still holds a part that tests hold, "a decision with a derived invariant names it after `invariants:`" (the tests with the line `decision: WAY-12 "The check of the foundation reports as an error an invariant whose"`). The template says that a pair stands "only for a part that no invariant and no test checks". This is a departure of form (WAY-364), and no sentence is read wrongly because of it.

## Declined to judge

- The other decisions that still hold the clause `tests:` (WAY-05 among them): the task leaves them until a change touches them.
- That the foundation check could itself report an invariant named by a decision it does not derive from: new behaviour of a script, which the task does not ask for.
- WAY-419's price, that a sentence no change touches stays silent about an unchecked part: the task accepts it in *Context*.

## Parts neither checked nor named:

- WAY-12, first paragraph: that the line `decision:` gives the number of the decision and the start of the sentence (finding 1).
- WAY-12, first paragraph: that an invariant the decision names is derived from it (finding 2).

WAY-419: all its parts are named as unchecked by one statement, and no test cites it. WAY-03: its binding sentences are unchanged; the listing has tests with lines `decision:`, which I opened, and the rest is named as unchecked. The other parts of WAY-12 have a test I opened or are named as unchecked.

## The change against the task

- *To do* 1: met in the template (all named places), `record-decision`, WAY-03 and WAY-12, save findings 1 and 2.
- *To do* 2: met in `return_step.md`, `review/SKILL.md` sections 2, 3 and 4, `whole_change.md` and WAY-419. The rule on a lost test or pair stays, and an invariant that takes the part over is enough.
- *To do* 3: the instructions are met; the change's own use of them on WAY-12 is not (finding 1).
- *To do* 4: met.
- Acceptance criteria: only WAY-03, WAY-12 and WAY-419 change, and no other description of tests is removed. No instruction tells a writer to write `tests:`; its two mentions say when it goes. The three entries have the new form.
- *Settlements to record*: rows 1 to 8 each stand in the place their column names.
- No reserved choice, no user interface, no code, no changed invariant test and no changed test. The author's judgment that no behaviour of a product changes agrees with the diff.
- The author's own-work check fits the second acceptance criterion, and I repeated its search. It would not catch findings 1 and 2.
- The quoted starts of sentences in the tests still match, so the task's expected edit of the quotations was not needed.

## Structure

`python -B task-cycle/change_file_sizes.py 6f52d5af 7416b83f`: 8 files, 14620 lines before and 14698 after, the largest growth `foundations/decisions.md` +29 and `elements/decisions/template.md` +17. No code file changes, so no function or file of code can pass a threshold, and I did not run the test of the rule of size on base and head.

## Checks

| Check | Result |
|---|---|
| `git rev-parse HEAD` | the head given |
| `python -B elements/common/foundation_check.py` | exit 0; `0 errors` |
| `python -B instruction-files/check_instructions.py` | exit 0; 0 error, 0 warn |
| `python -B task-cycle/change_file_sizes.py 6f52d5af 7416b83f` | exit 0; figures above |
| `python -B gate/run_tests.py elements/common` in a worktree of the head with the check of the line weakened | 10 failures of 329, as finding 1 gives; about 4 minutes (237.7 s) |
| `reports/review-whole-probe-invariant.py` | finding 2. It also showed that the new form with a pair passes, that a statement with no pair and a bare `none` are errors where nothing holds the decision, and that `none` passes where a test holds it |
| command of `guidelines/prose.md` for dashes, on the range | 2 lines: the heading of WAY-419 (imposed form) and a rewrapped sentence |
| search of tracked `.md` and `.py` files, across line breaks, for the clause and the words of the old rule | no other place states the old rule as what holds today |

No check ran longer than 15 minutes. Not run: the full gate, which is the cycle's own run.

## Reaches beyond the dispatch

- `elements/common/foundation_check.py` and `test_foundation_check.py`, the parts that check decisions: to open the tests behind WAY-12 and WAY-03.
- WAY-07, WAY-30, WAY-33 and WAY-134, whole: how a changed entry, its *Rejected* and its acceptance are treated.
- `task-cycle/skill/request_template.md`, items 2 to 7 and *Foundation entries*; `task-cycle/skill/SKILL.md`, steps 10 to 12; `task-cycle/record_template.md`, *Return step*; `task-cycle/change/SKILL.md`, section 1; `task-cycle/review/fix.md`: who else uses the marks and the lists the change adds.

## Working copies

`.runs/review-whole/` of the task's worktree held the index of decisions, the search script, the probes and the worktree `head`. The worktree was removed with `git worktree remove --force` and `git worktree prune`, and the directory was removed. The two probes that show the findings are kept in `reports/`.

## Unread material

I read 16 decisions of my selection whole, among them all ten of the task's *Decisions in play*. The index listed 44 in full, which I read, and 130 by heading alone, whose questions I ran through. No decision that bears on the change stayed unread. Of the invariants, I read the sentences of those that name every part, `decisions` or `task-cycle` only in part: the entries of `foundations/invariants.md` after `generated-overview` were read by their fields, except those from `record-copy-image-check` to `review-tag-pattern`. Guideline files: `guidelines/prose.md` read whole; the coding and testing guidelines were not selected, since the change holds no code and no test.

## Searches not found or unclear

- WAY-419 speaks of "a part of a binding sentence that a change writes or alters", while section 2 of `task-cycle/review/SKILL.md` has the reviewer check "each part" of an altered sentence. Whether an unaltered part of an altered sentence counts is not said outright. I followed section 2.
