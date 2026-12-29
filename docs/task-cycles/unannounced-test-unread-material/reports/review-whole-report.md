PASS ca3d5b375ea3cccfe37025d998903e5aa28198c7

Review of the whole change, one-author route, range `bc3ad67e..ca3d5b37` (one commit).

## Findings

### Critical

none

### Important

none

### Minor

1. **The measurement in *Rejected* does not say what was measured.** Within the task.
   - Place: `foundations/decisions.md:6924-6926` (*Rejected* of WAY-136) and `foundations/decisions.md:7159-7161` (*Rejected* of WAY-229): "such a probe was missing in two of four slices looked at (the measurement is this product's own, and its record is not open to a reader of this repository)".
   - What is wrong: `elements/decisions/template.md:62-67` and WAY-90 have such a measurement stand "with what was measured and under which conditions"; the example of WAY-90 that complies "states what was counted and over which cycles". The passage says neither whose slices these were nor how they were chosen. The task's *Context* gives both: they are slices of two planned changes of a game product (three slices of one, one of the other), each of which left a test failing that its plan did not announce.
   - Why it matters: a reader of the-way's log takes "four slices looked at" for four slices of the-way, or for any four slices, and cannot weigh the figure. Neighbouring entries name it, as "on the slices of one game product" and "on changes of one game product" in the same *Rejected* of WAY-136.
   - Repair: name the conditions in both places, for example "in two of four slices, of two changes of one game product, that left a test failing which the plan did not name". Name no task, request or path.
   - Grade: a departure from the form of the entry that agrees with the change's files and misleads about no rule (WAY-364).

## Coverage of the task

- *To do* 1: all eight blocks stand word for word in the file and at the place the task names; the blocks given "in place of" old words replaced exactly those words (word diff of the range). The *Verification* changes asked for are there: WAY-136 *complies*; both changes to WAY-136 *violates*, the test failing on the base and the case after the last slice included; WAY-229 *violates*.
- "Test, który pada z winy kawałka, dalej uruchamia powtórkę" is written as the breach "a test that fails by the slice's fault is taken for a gap of the plan". It carries the meaning, and the retry itself stands unchanged in WAY-229 and step 9.4.
- *To do* 2: both blocks open the paragraph on the fix, in the order the task gives. The rest of that paragraph is only broken into lines anew, with no word changed.
- *Settlements to record*: row 1 is a sentence part of WAY-136, row 2 a sentence of WAY-229, row 3 is in `task-cycle/skill/SKILL.md`. WAY-162 is unchanged, as *Out of scope* asks.
- *Rejected* of WAY-136 and WAY-229 took the ways the rows' source keeps, each with its reason (WAY-428, WAY-134). The way left out, "nic nie zmieniać w decyzjach", is a way of recording the answer, which the template keeps out. Nothing invented was found.
- Consistency: step 9.3, step 9.4, `planning.md`, `slice.md`, `plan/SKILL.md`, WAY-136 and WAY-229 agree with each other. The exception does not collide with WAY-410, which covers a test the requirement contradicts, nor with WAY-148.
- The author's own-work check fits the weakest point, the literal blocks. I ran its script again: 10 of 10 blocks, each once. It does not check the position, which I compared by the diff.
- No invariant test changed. No reserved choice, no trust boundary, no operation that cannot be undone. the-way has no walk, and the change alters no script.

## Structure

`change_file_sizes.py`: `foundations/decisions.md` 13328 to 13353, `task-cycle/change/slice.md` 44 to 46, `task-cycle/plan/SKILL.md` 286 to 287, `task-cycle/skill/SKILL.md` 932 to 945, `task-cycle/skill/planning.md` 101 to 101. The test of the rule of size was not run: the change touches only Markdown files, which the rule does not cover. No text left without use and no name that stopped being true was found.

## Declined to judge

- The sentences of the accepted blocks that carry more than one thought, against "One thought in a sentence" of `guidelines/prose.md` (listed in the author's report): the task fixes their wording word for word, and I found none that a reader would read wrongly.

**Parts neither checked nor named:** none. The altered parts of WAY-136 and WAY-229 each have a pair of examples in *Verification*, by which an agent compares the cycle with the decision; the change takes no invariant and no test from a part.

**Checks the product gives this review:** the change touches no code and no test. I read `guidelines/testing.md` whole; the checks it gives a review (the choice of level, the source of each expected value, the inputs, a change to an existing test, assertions on behaviour) are not run, because the range holds no test for them.

## Checks

- `git rev-parse HEAD` - exit 0, the head given; `git status --short` empty.
- `git diff bc3ad67e..ca3d5b37`, `git log` of the range and `git diff --word-diff=porcelain bc3ad67e ca3d5b37` - exit 0, read whole.
- `python -B elements/common/foundation_check.py` - exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py` - exit 0, 0 errors, 0 warnings.
- `python -B gate/run_tests.py task-cycle` - exit 0, OK with 2 skipped, 5 min 13 s.
- `python -B task-cycle/change_file_sizes.py bc3ad67e ca3d5b37` - exit 0.
- The author's `author-blocks.py`, run again from a copy - each of the 10 blocks found once.
- Added lines with an em or en dash - one, a line of WAY-229 *Rejected* only broken anew.
- Search for other places that state the changed rules, over tracked files outside `docs/`, by "fails on the/its base", "failing check", "failing test", "fails after", "no *Goal*", "one retry", "a class higher", "one fix", "stayed unread", "unread material" - no place left that contradicts the change.
- Not run: the tests of `elements/common` and `agent-instructions`, which the author's report gives as passed on the same tree and the final gate runs again; the whole gate, which is the cycle's own.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- WAY-90, whole: it lies outside my index; opened to judge the measurement in *Rejected* (finding 1).
- `elements/decisions/template.md`, whole: the form of the changed entries.
- `agent-instructions/README.md`, and passages of `task-cycle/skill/SKILL.md`, `planning.md`, `correction.md`, `request_template.md`, `task-cycle/record_template.md`, `task-cycle/change/SKILL.md`, `task-cycle/review/fix.md`: the callers of the changed rules.

## Working copies

`.runs/review-whole/` of the worktree held the indexes, small reading scripts, a copy of the author's block check and the outputs of checks. It is removed. No worktree or clone was made.

**Unread material:** 9 decisions of my index read whole (WAY-136, WAY-148, WAY-150, WAY-161, WAY-162, WAY-229, WAY-401, WAY-410, WAY-428), of 138 in it: 39 listed with their binding sentences, all read, and 99 outside the sections by heading alone, run through by their questions. WAY-420 I read in its binding sentences and not in its rationale. No decision that bears on the change stayed unread. Guidelines: `guidelines/prose.md` and `guidelines/testing.md` read whole; `guidelines/coding.md` not selected, since the change touches no code. Otherwise none.

**Searches not found or unclear:** none
