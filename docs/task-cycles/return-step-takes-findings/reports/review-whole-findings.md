# Findings of the review of the whole change, range 05c7b272..78ffe05a

No blocking finding.

## Minor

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
