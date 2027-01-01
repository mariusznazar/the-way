PASS 78ffe05ad1725d9d5cea67332ec8b78bcc4e400f

Review of the whole change, range 05c7b2724b8d246d007518ad38d3e955c977fef8..78ffe05ad1725d9d5cea67332ec8b78bcc4e400f, a one-author change without a spec or a plan. `git rev-parse HEAD` in the worktree gave the head named above.

## Findings

### Critical

none

### Important

none

### Minor

All four lie within the task.

**M1. The fix of the return step's findings meets two rules on naming a part as unchecked.**
- Place: `task-cycle/change/fix.md`, sections "The parts of a decision's sentences" (line 23 and on) and "A finding that the return step took over" (line 39 and on).
- What is wrong: the first section "holds for every fix after a review" and lets the agent name a part as unchecked where a test does not fit the fix or would be larger than it. WAY-162 and item 4 of *To do* allow that, for a finding taken over, only where the reviewer's line says `yes`. `return_step.md` states the restriction for the return step itself. `fix.md` states it only through "Give it the outcome that the line requires". `task-cycle/review/fix.md` does not tell the reviewer of that fix that a part named unchecked against a `no` leaves the finding as remaining. `task-cycle/review/SKILL.md` says so for the review of the return step alone.
- Why it matters: an agent following the first section could close a taken-over finding by an entry that the reviewer refused. Why Minor: the line itself stands in the findings file with "Unchecked in place of a test: no", and both the agent of the fix and its reviewer read it.
- Evidence: reading of the three files side by side. One sentence in each of `change/fix.md` and `review/fix.md` closes it.

**M2. A taken-over finding that the one fix of the return step closes has no matching word in the request and the record.**
- Place: `task-cycle/skill/request_template.md`, **Blocking findings left** (lines 614-618) and the row for wrong code in the variants; `task-cycle/record_template.md`, "Findings taken over from the review of the fix" (line 250).
- What is wrong: the template lists as left "each finding taken over that no review gave as gone", and the record takes the outcome "as the review of the return step gives it". The review of the return step's fix gives `fixed` or `remains` (`review/fix.md`), never `gone`. Read literally, a finding that remained after the return step and was fixed by its one fix stays among **Blocking findings left** and reads `remains` in the record. The sentence before it in the template says the opposite for a finding "took over and fixed".
- Why Minor: a reader can settle it from that sentence. Naming "gone or fixed", and the review of the return step's fix beside the review of the return step, closes it.
- Evidence: the words of the files named.

**M3. A stale statement that no review runs where the return step wrote nothing.**
- Place: `task-cycle/review/whole_change.md`, lines 36-37: "also where the return step wrote nothing and so no review of its commits runs".
- What is wrong: step 11 of `task-cycle/skill/SKILL.md` now dispatches that review also where the return step committed nothing but took over a finding. The author's list of other places does not name this one.
- Why Minor: the sentence only gives the reason of a duty that stays right, so no agent acts otherwise because of it.
- Evidence: `git grep -i "return step"` over the repository without `docs/task-cycles`.

**M4. After a stop for wrong code, the other taken-over findings are not put before the human and have no stated route.**
- Place: `task-cycle/skill/request_template.md`, the variant row "The code is wrong at a finding the return step took over" (line 630); `task-cycle/skill/blocked_stop.md`, lines 47-50; `task-cycle/skill/correction.md`, lines 62-65.
- What is wrong: *Needed from you* asks only about the error in the code. Each other taken-over finding not yet closed stands in the lower part alone, and no text says whether the rest of the return step, when the correction runs it, still takes these findings over with their lines. The variant for a remaining finding puts each remaining finding under *Needed from you*.
- Why it matters: a blocking finding could be left behind after the human answers about the code. Why Minor: the correction "runs what has not run", the return step among it, and the lower part still lists the findings.
- Evidence: reading of the three places. One sentence saying that the resumed return step gets those findings again closes it.

## Against the task

- *To do* 1: met by `change/fix.md`, the section on the parts and the report item **Parts and their checks:**. It covers the fix of a slice, cites WAY-419, asks for a reason with each unchecked part and forbids it for a part that had a test or a pair.
- *To do* 2: met by `review/fix.md`, "A finding the return step takes over", with the fixed line, the required outcome, the field on `unchecked`, and the border between a description and a change of what an agent is to do.
- *To do* 3: met by the introduction and "The end of a code review" of `skill/SKILL.md` and by `blocked_stop.md`. The orchestrator looks only for the line. A fix for Minor findings alone is excluded in `review/fix.md` and in `skill/SKILL.md`, and its revert is unchanged.
- *To do* 4: met by step 11, `return_step.md` and `review/SKILL.md` sections 1, 2 and 4, save M1 for the fix of the return step.
- *To do* 5: met by "The end of a code review".
- *To do* 6: met by `return_step.md`, `change/fix.md`, `review/SKILL.md`, `blocked_stop.md` and the new variant, save M4.
- *To do* 7: met by *Technical changes*, *Foundation entries* and **Blocking findings left** of the template, save M2.
- *To do* 8: met by WAY-162: binding sentences, *Verification*, *Rationale*, *Rejected*.
- *Settlements to record*: row 1 stands in WAY-162, row 2 in `change/fix.md`, row 3 in `request_template.md`.
- Additions the task does not name: the line **The code is wrong here:**, the review of a return step that committed nothing, and the changes in `correction.md`, `record_template.md` and `change/SKILL.md`. Each serves an item of the task, and none widens it.
- The ways in *Rejected* of WAY-162 agree with *Not chosen* of questions 1, 2, 4, 5 and 6. Nothing there is invented.

## Against the foundation and the guidelines

- WAY-162 (changed): the files of the change do what it says. Its limits hold by the foundation check (WAY-05). Its *Verification* names the whole decision as unchecked. A search of `*.py` finds no line `decision:` for it, so that statement is true. The pair of examples it had is kept, two of its examples gaining the needed qualification.
- WAY-161, WAY-419, WAY-420, WAY-263 and WAY-11 are not contradicted. `no` is required for a part that had a test or a pair, as WAY-419 needs. The orchestrator still grades nothing and moves nothing.
- WAY-438: the findings go into the handoff of the return step and not into a findings file, so the count of fix rounds is not disturbed.
- No invariant test is changed. No reserved choice is taken. No trust boundary and no operation that cannot be undone is touched.
- `guidelines/prose.md`: new and altered sentences were compared with its rules. The dashes on added lines are an old sentence that gained a semicolon and the state line whose form `request_check.py` imposes. No finding.
- The author's own-work check names the weakest place rightly, the recognition of one line by each agent. I repeated the search for the line: its opening words are the same in every file that uses it.
- The author's search for other places was repeated by "WAY-162", "third round", "blocking finding", "no third", "return step", "stops the cycle" and "blocked request". Besides M3 it found no place left stale.
- Structure of code: the change touches Markdown files alone, which the rule of size does not cover, so its test was not run (WAY-361). Lines: `foundations/decisions.md` 13526 to 13576, `change/SKILL.md` 328 to 329, `change/fix.md` 30 to 58, `record_template.md` 286 to 289, `review/SKILL.md` 249 to 259, `review/fix.md` 31 to 58, `skill/SKILL.md` 987 to 1004, `blocked_stop.md` 47 to 52, `correction.md` 134 to 135, `request_template.md` 631 to 642, `return_step.md` 43 to 57.

**Declined to judge**

- `agent-instructions/README.md`, "Check the change", still sends each blocking remark left after the fix to the human: outside the task, since it governs changes made without a task cycle.

**Parts neither checked nor named:** none

**Checks the product gives this review:** none listed, since the change touches no code and no test; `guidelines/testing.md` was therefore not read.

## Checks

Free memory before the tests: 16.8 GB.

- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py`: exit 0, 0 errors, 0 warnings.
- `python -B -m unittest discover -s project-level -p test_blocked_request_line.py`: 3 tests, OK. Its output was piped, so the result is read from the report of the tests and not from the exit code.
- `python -B -m unittest discover -s task-cycle -p test_request_check.py`: 76 tests, OK, read the same way.
- `python -B gate/run_tests.py product-guidelines`: 14 tests, OK, read the same way; it holds the test of pointers to files and headings.
- `python -B task-cycle/change_file_sizes.py 05c7b2724b8d246d007518ad38d3e955c977fef8 HEAD`: exit 0.
- `git diff --check` on the range: exit 0.
- Manual: each path of the new flow traced through the files - every finding marked, one unmarked, a fix for Minor findings alone, a finding that remains after the return step, wrong code found by the return step, by its reviewer and by the agent of its fix. Each ends as the task asks, save the gaps in M1, M2 and M4.
- Not run: the whole gate, held back by the handoff, since CI runs it on the request. The tests of the directory `task-cycle` were not run whole; the author reports them as passed.
- Unverified: the behaviour of real agents on the new flow. No cycle has run on it.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

none beyond my own selection

**Working copies:** `.runs/review-whole/` held the indexes of decisions, extracts of entries and the output of the foundation check. Removed.

**Unread material:** 10 decisions of the index of the selection were read whole: WAY-11, WAY-136, WAY-161, WAY-162, WAY-227, WAY-263, WAY-289, WAY-419, WAY-420, WAY-438. The index of the whole selection was read: 56 decisions in full and 90 by heading. No decision that bears on the change stayed unread. No guideline file selected stayed unread; `guidelines/coding.md` and `guidelines/testing.md` were not selected, since the change writes no code and no test.

**Searches not found or unclear:** none
