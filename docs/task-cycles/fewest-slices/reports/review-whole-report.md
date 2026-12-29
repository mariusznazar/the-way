PASS 6e7e165add754cd5a54f7cfc8d74d1a1d2b9932e

# Review of the whole change - fewest-slices

Range: ccb57793d32db7f505843ea9d707b1420f4a6d3c..6e7e165a, one commit, four files of text.
Blocking: 0. Minor: 3. Out of scope: 1.

## Critical

none

## Important

none within the task.

## Minor

1. `foundations/decisions.md:7421` (WAY-440, second paragraph) and `task-cycle/plan/SKILL.md`,
   section 3, "Do not join", second item: "such as joining the main branch with another task". The
   task says "dołączenie gałęzi głównej z innym zadaniem": the main branch, which holds another
   task's change by then, is merged into the task's branch. The English says that the main branch is
   joined with a task. In the same passages "join" is the word for making two slices one, so the
   example is hard to read. The rule itself, "something has to happen that no slice does", stays
   clear, hence Minor. Proposed words: "such as merging the main branch with another task's change
   into the task's branch, or an action of a human".
2. `foundations/decisions.md`, WAY-136, *Rejected*, "the time they would save is small beside the
   whole cycle": the task gives no such judgment, and the figures in the same sentence give about a
   fifth of the cycle (2:42 of 12:48, 2:41 of 13:25, 1:40 of 7:37). A reader can doubt that this is
   small. The conditions of the measurement stand beside it and no general bound is given, so WAY-05
   is met. Proposed: say that the time saved is at most what the measurement gives, before the cost
   of merging, and leave out "small".
3. `task-cycle/plan/SKILL.md`, section 3, first new item: "(WAY-440)" stands after the first sentence,
   while the decision carries the rest of the item and the list "Do not join" too. The rule "The
   identifier of a decision" of `guidelines/prose.md` puts it at the end of the passage. No reader is
   led to a wrong act by it.

## Out of scope

4. Beyond the task; it does not block. Important by its possible consequence.
   `task-cycle/plan/too_large.md:14-16` with the new item of section 3 and the new step of section 4
   of `task-cycle/plan/SKILL.md`: the ban on joining again covers only the parts of a returned
   slice, as item 5 of the task asks. After a one-author attempt proved too large, the planner is
   told to divide the change, and the new rule tells it to join every two neighbours that the script
   lets fit. Where the whole change fits the script's limits (150 000 tokens, 10 files), the plan
   ends as one slice, which is the attempt that has just failed. Section 4 says itself that "a slice
   the script lets through can still be too large for its agent". Evidence: reading of the three
   passages; no planner was run on them. A possible repair: one sentence in `too_large.md` that a
   plan after such an attempt does not join all of the change into one slice again. The task and
   WAY-440 do not settle it, so it needs a choice.

## Against the task

- *To do* 1: met, section 3 of the planner's skill: two or more slices, *Goal*, *Checks*, a test left
  failing, *Model* with its reason, slices set side by side, the sentence on a slice for its own sake.
- *To do* 2: met, the three cases stand in the list "Do not join" and in WAY-440.
- *To do* 3: met, the ordering item; "Two slices change the same file only where one depends on the
  other" stays.
- *To do* 4: met, section 4. `slice_size.py` is unchanged. Going pair by pair is enough for three or
  more slices, since a join that fits leaves a new neighbour to try.
- *To do* 5: met, `too_large.md`.
- *To do* 6: met, `task-cycle/skill/planning.md`. The sentence on sums agrees with the task's
  *Context* and claims nothing for the verdict by ranges.
- *To do* 7 and row 1 of *Settlements to record*: met, WAY-440, the next free number, at the end of the
  section of its topic. *Rejected* takes the ways not chosen of questions 1 to 4 and writes `unknown`
  for the two exceptions no row words (WAY-428). The figures 42, 26, 38, 41, 2.5, 4.5 and 9 agree
  with the task.
- *To do* 8: met, WAY-136 *Rejected*, all three tasks, both columns, with the conditions. The binding
  sentences of WAY-136 are unchanged in the diff.
- Row 2: met in `task-cycle/plan/SKILL.md`; no entry, as its column asks.
- Nothing was added that nobody asked for. No reserved choice, no trust boundary, no operation that
  cannot be undone. No invariant test changed.
- The author's own-work check fits the weakest place of the change (an old rule left standing). I
  repeated the search by the words of the rule and found no other place that states the old rule.
- No walk is due in the-way (WAY-437), and no script that reads records changed.
- Structure: the change touches no file that the rule of size covers, only Markdown, so its test was
  not run. Lines: `foundations/decisions.md` 13377 to 13435, `task-cycle/plan/SKILL.md` 288 to 312,
  `task-cycle/plan/too_large.md` 19 to 20, `task-cycle/skill/planning.md` 102 to 106. No finding.

**Declined to judge**

- Whether the planner, replanning after a slice proved too large, could try to join a slice already
  made with one not yet made: `too_large.md` already says to keep the slices made.
- Two authors at once and the limits of `slice_size.py`: the task puts them out of scope.

**Parts neither checked nor named:** none. *Verification* of WAY-440 says that no invariant and no
test checks any part of it, and a pair of examples stands there.

**Checks the product gives this review:** the change touches no code and no test, so
`guidelines/testing.md` was not read for this list. `guidelines/prose.md` gives one: compare the new
and altered sentences with its rules - run, findings 1 and 3.

## Checks run

- `python -B elements/common/foundation_check.py` - exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py` - exit 0, 0 errors, 0 warnings.
- `python -B gate/run_tests.py --jobs 2 task-cycle` - exit 0, 661 tests, 2 skipped (Windows), 170 s.
- `python -B task-cycle/change_file_sizes.py ccb57793 6e7e165a` - exit 0, the numbers above.
- `git diff --check ccb57793 6e7e165a` - no output.
- Added lines with a dash: two, the heading of WAY-440 (a form) and a sentence of WAY-136 only broken
  anew.
- Search over the files git lists for `one goal`, a narrow slice, joining or merging slices, the
  number of slices, `proved too large`, neighbouring slices, `side by side`: no other place states
  the old rule.
- Not run: the whole gate (CI's), and a planner on the new text, so how a planner applies it is
  unverified.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/SKILL.md:385-425`: what happens after an attempt or a slice proves too large.
- `task-cycle/slice_size.py`, docstring: the limits and verdicts.
- `elements/decisions/template.md`, the entry's form and binding sentences: to judge WAY-440.
- `task-cycle/remarks_check.py`, docstring: the form of this report.

## Working copies

`.runs/review-whole/` held the decision index and the output of the tests; removed. No worktree was
made.

**Unread material:** 6 decisions of the index read whole (WAY-05, WAY-136, WAY-229, WAY-365, WAY-419,
WAY-440), of 30 listed in full and 114 by heading. No decision that bears on the change stayed
unread beyond its binding sentences in the index. Of `elements/decisions/template.md` only the part
named above was read.

**Searches not found or unclear:** none
