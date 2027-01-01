# Report of the one author

**Status:** done

Base 05c7b2724b8d246d007518ad38d3e955c977fef8, commit 78ffe05ad1725d9d5cea67332ec8b78bcc4e400f.

## Files changed (added / removed lines)

- `foundations/decisions.md`: +59 / -9
- `task-cycle/change/SKILL.md`: +4 / -3
- `task-cycle/change/fix.md`: +29 / -1
- `task-cycle/record_template.md`: +4 / -1
- `task-cycle/review/SKILL.md`: +11 / -1
- `task-cycle/review/fix.md`: +28 / -1
- `task-cycle/skill/SKILL.md`: +28 / -11
- `task-cycle/skill/blocked_stop.md`: +8 / -3
- `task-cycle/skill/correction.md`: +3 / -2
- `task-cycle/skill/request_template.md`: +15 / -4
- `task-cycle/skill/return_step.md`: +14 / -0

## What the change does, by item of the task

1. `task-cycle/change/fix.md`, section "The parts of a decision's sentences" and the report item **Parts and their checks:**. It also counts a part whose invariant the fix takes away, as WAY-419 does.
2. `task-cycle/review/fix.md`, section "A finding the return step takes over".
3. `task-cycle/skill/SKILL.md`, the introduction and "The end of a code review"; `task-cycle/skill/blocked_stop.md`. The case of a fix made for Minor findings alone is unchanged.
4. `task-cycle/skill/SKILL.md` step 11, `task-cycle/skill/return_step.md`, `task-cycle/review/SKILL.md` sections 1, 2 and 4.
5. The same paragraph of "The end of a code review" as item 3.
6. `return_step.md`, `change/fix.md`, `review/SKILL.md`, `change/SKILL.md` section 6 (the meaning of `blocked`), `blocked_stop.md`, `correction.md`, and a variant row in `request_template.md`.
7. `task-cycle/skill/request_template.md`, *Technical changes*, *Foundation entries* and **Blocking findings left**.
8. WAY-162: two paragraphs, *Verification*, *Rationale*, *Rejected*.

`task-cycle/record_template.md` gains the outcome of the findings taken over, in *Review rounds* and *Return step*.

## Foundation entries

- WAY-162, row 1, `the cycle's` (examples were added that the row does not give).
  - Meaning: a blocking finding left after the fix of the whole change goes to the return step instead of stopping the cycle when the reviewer marked every such finding as needing no change of the code and gave the required outcome; where the code proves wrong, or a finding stays after the return step's one fix, the request opens blocked.
  - Znaczenie: uwaga blokująca, która zostaje po poprawce całej zmiany, idzie do kroku porządków zamiast zatrzymać cykl, gdy recenzent oznaczył każdą taką uwagę jako niewymagającą zmiany kodu i podał wymagany wynik; gdy kod okaże się błędny albo uwaga zostanie po jednej poprawce tego kroku, prośba otwiera się jako zablokowana.
  - Added *complies*, word for word: "the fix of an Important finding adds a sentence to a decision, the reviewer of the fix grades as Important that one part of it has no test, marks the finding with the fixed line and asks for a test of a named case, the return step writes that test, its reviewer says that the finding is gone, and the request opens not blocked; the return step finds that the code breaks the sentence it was to test, leaves the code as it is, and the cycle opens the request marked `blocked` with that error and no round of fixes;"
  - Added *violates*, word for word: "the orchestrator sends to the return step a finding that the reviewer left without the fixed line; two blocking findings remain, one without the line, and the cycle goes on with the other; a reviewer marks with the line a finding that changes what a skill has an agent do; the return step names a part as unchecked where the line asks for a test and does not allow that; the return step changes code that proves wrong at a finding it took over; a new Important finding in a fix made for Minor findings alone goes to the return step; a finding for which the return step changed nothing is reported as gone."
  - Two earlier *complies* examples gained a qualification: "without the fixed line" and "that it does not mark with the fixed line".
  - *Verification* now opens with "No invariant and no test checks any part of this decision." No line `decision:` cites WAY-162. The old text did not say so, and WAY-419 asks for it for the sentences altered here.
  - Binding sentences: paragraphs of 169, 154, 104 and 147 words, 574 together (limits 300 and 600).
- Row 2 stands in `task-cycle/change/fix.md`, row 3 in `task-cycle/skill/request_template.md`. No entry was written for them.

**Parts and their checks:** every part of the two new paragraphs of WAY-162 and of its altered second sentence is unchecked, and *Verification* says so for the whole decision. The pair of examples the decision had is kept.

## Checks

- `python -B elements/common/foundation_check.py`: exit 0, 0 errors, run again on the final text.
- `python -B gate/run_tests.py task-cycle`: exit 0, 682 tests.
- `python -B gate/run_tests.py product-guidelines` (holds the test of pointers to files and headings): exit 0, 14 tests.
- `python -B -m unittest discover -s project-level -p "test_blocked_request_line.py"` (blocked-request-label, blocked-request-wording): exit 0, 3 tests.
- `python -B -m unittest discover -s task-cycle -p test_tracked_files_private_paths.py`: exit 0, 1 test.
- After these test runs only the line breaks of one *complies* example of WAY-162 changed; the foundation check ran after that.
- `git diff --check`: nothing. The search for dashes of `guidelines/prose.md`, run on the working diff: two lines, one an old sentence that only gained a semicolon, one the state line whose form `request_check.py` imposes.
- Free memory before the tests: 15.4 GB. It was read once, before the four test commands that ran one after another.
- Not run: the whole gate, which CI runs on the request. No new test was written: the change alters instructions alone, and the testing rule of `make-change` gives no test to the text of an instruction. No agent was run through the new flow.

**Own-work check.** Requirement most likely unmet: each agent on the new path recognises the same line, and no step still stops the cycle. I searched `task-cycle/` for "For the return step:" and read each hit, and read the diff of `task-cycle/skill/`. All seven places use the same opening words, and both places that stop the cycle for a remaining finding carry the exception. This is a reading, not a run.

The-way has no walk through a running product. The change alters no script.

## Reaches beyond the handoff

- WAY-05, WAY-10, WAY-30, WAY-114, WAY-136, WAY-287, WAY-437, WAY-438 in `foundations/decisions.md`, without *Rationale*: the limits and marks of an entry, and the collisions to rule out. WAY-438 decided that the findings go into the handoff itself and not into a findings file.
- `elements/decisions/template.md`, `elements/decisions/skill/SKILL.md` with `read.md` and `decide_entry.md`, `elements/common/way_of_working.md`, `elements/common/rules.md`: the writing of the entry.
- `task-cycle/skill/ordered_runs.md`, by a search for "fix": its fixes stay outside the new rule.

**Working copies:** `.runs/author/` held two edit scripts and the outputs of the checks. Removed.

**Other places that state what changed:** searched the whole repository without `docs/task-cycles`, whitespace free between words, for "third round", "blocking finding", "survives the", "remains after", "one that remains", "its one fix", "one fix and one", "finding(s) left", "return step", "unchecked", "blocked request", "stops the cycle", "commits anything".
- Changed: the files listed above. `correction.md`, `record_template.md` and `change/SKILL.md` are not named by the task and came from this search.
- Left: `agent-instructions/README.md`, "Check the change": a blocking remark still open after the fix goes to Mariusz. It governs changes made without a task cycle, where the return step comes before the review.
- Left: `task-cycle/test_request_check.py:64`, sample text of a task document in a fixture, already not word for word the decision.
- Left: `foundation-review/remarks.md:19`, which reads the findings a request says remained; still true.
- No code was taken over.

**Unread material:**
- WAY-160, WAY-229, WAY-263, WAY-289, WAY-11, WAY-419 and WAY-420 were read without all of their *Rationale* and *Rejected*. The change edits none of them.
- `foundations/part_map.md` was read whole. Of `foundations/invariants.md` I read the named entries and a search of the entries of part `every`.
- `guidelines/coding.md` and `guidelines/testing.md` were not read, since no code and no test changed.

**Searches not found or unclear:** none

## Choices

- The reviewer's line: "**For the return step:** the code is right and stays as it is. Required outcome: <outcome>. Unchecked in place of a test: <yes | no>." Rejected: a line with no claim about the code, since the claim is what lets the cycle go on. Cost if wrong: a change of wording in five files.
- A second line, "**The code is wrong here:** <the error>", for the reviewer of the return step. The task has the cycle stop at once and the orchestrator judge nothing, so it needs a mark to look for. Rejected: leaving the orchestrator to read it out of the finding.
- The stop for wrong code holds whoever finds it: the return step, its reviewer or the agent of its fix. Rejected: the return step alone, which would let a fix change the code that the reviewer found wrong. Cost if wrong: one more blocked request.
- The return step is reviewed also where it committed nothing but took over a finding. Otherwise a finding left untouched would pass unseen.
- A finding fixed by the return step has its line in *Technical changes*. Rejected: a new label in *Course of the cycle*, which would change the fixed skeleton of the description.
- The two rules stand in two paragraphs of WAY-162. Rejected: a new decision, since the rule cannot change without WAY-162 and fits within the limits.
- *Rejected* of WAY-162 takes the ways not chosen of questions 1, 2, 4, 5 and 6. That of question 8 is about where the rule is written, a way of the process, so it stays out.

## Problems

- The answers to questions 2 to 8 are marked in the task as not confirmed by Mariusz himself. The change follows them as given.
