# Author report - the whole change

- **Status:** done
- **Commit:** `ca3d5b37` "Take a test the plan did not announce as a gap of the plan, and settle unread material before a fix" (base `bc3ad67e`), not pushed

## Files changed (added / removed)

- `foundations/decisions.md` 44 / 19
- `task-cycle/skill/SKILL.md` 27 / 14
- `task-cycle/skill/planning.md` 3 / 3
- `task-cycle/change/slice.md` 3 / 1
- `task-cycle/plan/SKILL.md` 3 / 2

## Foundation entries

- **WAY-136** - `row 1`.
  - EN: A test that passes on the slice's base and fails because the slice did what its *Goal* asks, with the cause shown in the code or by a probe, is no failing check of the slice but a gap of the plan, which the orchestrator closes by editing the plan before the next slice.
  - PL: Test, który przechodzi na bazie kawałka i pada, bo kawałek zrobił to, co każe jego *Goal*, z przyczyną pokazaną w kodzie albo próbą, nie jest nieudanym sprawdzeniem kawałka, tylko luką planu, którą prowadzący zamyka poprawką planu przed następnym kawałkiem.
- **WAY-229** - `row 2`.
  - EN: Such a test does not give the slice a retry on a higher class.
  - PL: Taki test nie uruchamia powtórki kawałka mocniejszym modelem.
- Row 3 is written as skill text in `task-cycle/skill/SKILL.md`, section "The end of a code review"; no entry.
- No added pair of examples and no entry marked `the cycle's`.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, "0 errors" (run again after the commit).
- `python -B gate/run_tests.py task-cycle` - exit 0, 661 tests, 2 skipped (Windows), 196 s.
- `python -B gate/run_tests.py elements/common` - exit 0, 329 tests, 304 s.
- `python -B gate/run_tests.py agent-instructions` - exit 0, 53 tests, 28 s.
- The three test runs ran on the tree before the commit; the commit holds that tree unchanged.
- The dash command of `guidelines/prose.md`: one added line holds an em dash, a sentence of WAY-229 *Rejected* that was only broken into lines anew.
- Not run: the whole gate (the handoff forbids it); no new tests (WAY-401).

## Own-work check

- Requirement most likely unmet: every block of *To do* stands in its place word for word.
- Check: `python -B .runs/author/blocks.py` (kept as `reports/author-blocks.py`) takes each code block of the frozen task and counts it, with whitespace collapsed, in the five files.
- Result: exit 0; each of the 10 blocks stands exactly once, in the file the task names. The check covers the words and the file, not the position inside the file, which I set by the quoted words.

## Walk

the-way has no walk, and the change alters no script that reads records.

## Prose rules that the accepted blocks break (not reworded)

"One thought in a sentence":

- Step 9.4 block: "Before the next slice is dispatched, edit the plan: add ... or add ... and send the same executor back; record the choice." and "A cause the report only presumes you check yourself first; where it does not hold, the retry above applies." The first sentence of the block also carries its condition ("where the executor's report gives ...").
- Block of point 2: "Where the reviewer's report names material that stayed unread, settle that gap first, ..., and put the findings of a completed reading into the same findings file, for the same one fix."
- `slice.md` block: "say so in the report and show the cause; the orchestrator decides which slice repairs it."
- WAY-136 block: the exception joins an existing binding sentence; the limit of three sentences in that paragraph forces it, and the limit of an entry prevails.

## Choices

- *Rejected* of WAY-136 and WAY-229 gained the ways not chosen that the source of rows 1 and 2 keeps. The handoff names only the two *Verification* passages as my own text; `elements/decisions/template.md` requires these ways for a sentence written from a row. Rejected way: leave *Rejected* as it was. Cost if wrong: two short passages to remove.
- Left out of those ways: "nic nie zmieniać w decyzjach", which I take as a way of recording the answer and not a way of the product (template, the point on *Rejected* of a row). Cost if wrong: one clause to add.
- *Rejected* carries the source's count "two of four slices", with the sentence that the measurement is the product's own.
- WAY-136 *violates*: the task's "a test that fails through the slice's fault still triggers the retry" is written as a breach, "a test that fails by the slice's fault is taken for a gap of the plan". Rejected way: "gets no retry", which would collide with the cases that rightly get none (a question about a test, the strongest class). Cost if wrong: one clause.
- WAY-229 *violates* names the cause "shown in the code or by a probe", so that a retry after a presumed cause that does not hold stays allowed, as the step 9.4 block gives.
- The first block of point 2 and the advisor's sentence open the existing paragraph "A `FAIL` gets one fix", which I broke into lines anew.

## Reaches beyond the dispatch

- `elements/decisions/skill/read.md`, `decide_entry.md`, `template.md`, `examples.md`, `elements/common/rules.md`, `way_of_working.md`, and WAY-03 (the example): the reading of the decision skill.
- WAY-410, whole: the search of the foundation (WAY-33), since it narrows the retry of WAY-229. No collision: it covers a question about a test.
- I did not build the decision index of `way_of_working.md`; I took the dispatch's selection and searched `foundations/decisions.md` by words.

## Working copies

`.runs/author/` of the worktree held two one-off line-wrapping scripts, the block check and the output files of the checks; the block check is kept as `reports/author-blocks.py`, and the directory is removed.

## Other places that state what changed

- Searched over tracked files (`.the-way` and, in the second search, `docs/` left out): "fails on the/its base", "failing check", "no *Goal*", "failing test", "*Goal*", "retry", "retried", "fails after", "stayed unread", "unread material", and in Polish "retry", "porażk", "powtórk" outside `foundations/` and `task-cycle/`; the decision log by heading for the same words.
- Changed: the places the task gives, and *Rejected* of WAY-136 and WAY-229.
- Read and left as true: `task-cycle/skill/SKILL.md` step 9.4, its opening sentence with the measure (the new passage follows it); `task-cycle/plan/SKILL.md`, "A test of the *Checks* of that slice that still fails after its change is that slice's failed check"; `task-cycle/change/slice.md`, the introduction and the point on a test that fails on the base; WAY-410 (a narrower case). No other place found.

**Unread material:** none

**Searches not found or unclear:** none
