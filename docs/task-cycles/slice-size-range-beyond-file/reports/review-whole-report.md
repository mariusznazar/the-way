FAIL 6aae64d28c417569c1b5bf4f2b4d61708642c45f

# Review of the whole change — slice-size-range-beyond-file

Range: `fad4c659650a3cfa7fe161de0a5dcd2e400fcc6f..6aae64d2` (one commit, `6aae64d2`, one author, no
plan, no spec). `git rev-parse HEAD` in the reviewed worktree is
`6aae64d28c417569c1b5bf4f2b4d61708642c45f`, the head I was given. Blocking findings carry no slice:
the change has no plan.

## Findings

### Critical

none

### Important

**I1. `task-cycle/test_slice_size.py:259-262` breaks the invariant `formatter-layout`, so the gate
is red on this head.**

- Place: `test_range_beyond_a_changed_file_too_large_by_reading_is_unchecked`, the argument of
  `self.run_plan(...)`, written as two string literals on lines 260-261.
- What is wrong: the pinned Ruff formatter puts the two literals on one line
  (`"### Slice 1\n- **Change:** `task-cycle/big.py`\n- **Read:** `task-cycle/big.py:3-3`\n"`, 99
  columns at its indentation). The file is not as the formatter leaves it.
- Why it matters: the invariant `formatter-layout` (WAY-382) holds every `.py` file of the parts of
  WAY-379 to the formatter's layout. Its test
  `agent-instructions/test_linter_invariant.py::Formatter.test_every_python_file_of_the_parts_stands_as_the_formatter_leaves_it`
  fails on this head, so `python -B gate/run_tests.py` and CI fail. The author wrote that Ruff is
  not installed. It is installed: the gate's test takes it from `.runs/quality-venv` of the main
  checkout (`the Ruff of the quality environment of the main checkout`, Ruff 0.17.1), found
  through git's common directory, and that works from this worktree. The author checked only
  `import ruff` in the system Python and ran only the `task-cycle` directory of the gate, so it did
  not see the failure.
- Evidence: `python -B -m unittest agent-instructions/test_linter_invariant.py` in the reviewed
  worktree: exit 1, `FAILED (failures=1)`, message
  `unformatted: File would be reformatted --> task-cycle\test_slice_size.py:260:62`, with
  `1 file would be reformatted, 97 files already formatted`. And
  `ruff format --check --diff --config ruff.toml task-cycle/slice_size.py task-cycle/test_slice_size.py`:
  exit 1, the same single hunk; `task-cycle/slice_size.py` is already formatted.
- Fix: join lines 260-261 into the one line the formatter gives. Nothing else in the two files is
  flagged.

Contradiction: yes — the invariant `formatter-layout` (WAY-382)

### Minor

**M1 (within the task). `task-cycle/slice_size.py:251` — the new comment gives a reason that is
false in the one case where the guard acts.** The comment reads "# A trial with problems has no
size to compare; the first measure names them." `fitted_by_ranges` gets past its first line
(`task-cycle/slice_size.py:244`) only when `size.problems` is empty. So when `trial.problems` is not
empty, the first measure has named none of those problems. The trial is skipped, and its problems
appear in no report. Under today's code the branch cannot run: the author's report and To do 3 of
the task both say a trial cannot have problems the first measure lacks. But the guard exists for a
later change that breaks that assumption. A maintainer who makes that change would trust the comment
and think the new problem is reported, while the verdict actually loses it. The rule `### Comments`
(`guidelines/coding.md`, which WAY-424 extends to the comments a change writes) wants a comment to
say why. Here the "why" is wrong. Suggested wording, for example: "# The first measure's checks
leave a trial no problems of its own; one that has them has no size to compare and is skipped."

**M2 (within the task). `task-cycle/slice_size.py:25-27` and `:33-35` — uneven line breaks in the
description at the head of the script.** Narrowing the two sentences ("within its lines") left a
line of two words, `exception: a`, at line 26, and the short line `within its lines.` at line 34
before the already short `Its size to read is the number` at line 35. The text is correct. The
formatter does not reflow docstrings, so no invariant catches this. WAY-424 brings the description
into the change because the change alters what it says. Re-wrap the paragraph to the width of the
lines around it.

## Coverage of the task

- **Need**: met. A range beyond its file is now checked for every file
  (`task-cycle/slice_size.py:227-236`), so the `TypeError` path is gone, and the slice that fits is
  reported `unchecked`.
- **To do 1**: met. `measure` checks every range against the file's lines before it decides whether
  to count the lines (`:230-236`). A file counted whole is no longer skipped by `continue`.
  Characters are added only for files not counted whole (`:235-236`). A slice over the limit of
  files stays `too large` with the range among its reasons (`Size.verdict`, unchanged, appends
  `self.problems`). Tests: (a) `test_range_beyond_a_changed_file_too_large_by_reading_is_unchecked`,
  (b) `test_range_beyond_a_changed_file_that_fits_is_unchecked`, the whole-and-beyond case
  `test_changed_file_read_whole_and_beyond_is_unchecked`, and
  `test_range_beyond_a_file_over_the_limit_of_files_is_too_large`.
- **To do 2**: met. Lines 41-44 add "A range in *Read* beyond its file does so too, also where the
  file counts whole", and lines 25 and 33-34 narrow the two "whatever ranges" sentences with "within
  its lines". The description no longer reads two ways. Layout: M2.
- **To do 3**: met. `fitted_by_ranges` skips a trial with problems before the comparison
  (`:251-253`). Test `test_a_trial_by_ranges_with_problems_is_skipped_not_compared` passes a
  hand-built `Size` and fails with the `TypeError` without the guard (checked on the base). Comment:
  M1.
- **To do 4**: met. (a) asserts exit 1 and the row `unchecked` with "`task-cycle/big.py:3-3` goes
  beyond the file's 2 lines". `self.row` parses the printed report, so an exception would fail the
  test. (b) asserts `unchecked` where the base gave `fits`.
- **Acceptance criterion** (same verdicts and numbers for slices whose ranges fit; limits and
  counting unchanged): met. `READ_LIMIT_TOKENS`, `CHANGE_LIMIT` and `CHARACTERS_PER_TOKEN` are
  untouched, and for in-bounds ranges the characters counted are unchanged. Protected by tests: when
  I mutated `if path not in whole:` to `if True:` on a head copy, 4 existing tests failed
  (`..._counts_whole`, `..._counts_once`, `..._fits_by_its_ranges`,
  `..._read_names_whole_and_by_ranges_counts_whole`).
- **Questions to settle**: both answers followed. The first measure names the range, with the guard
  added as well. The slice is `unchecked` whatever its size, including the whole-and-beyond case,
  and `too large` only over the limit of files. No new verdict was added.
- **Settlements to record, row 1** ("the script names the bad range at the first measure, not only
  stops crashing"): met. It is stated in the description at lines 42-43 ("It is named in the verdict
  at the first measure of the slice…"), held by test (a) and by the over-the-limit test.
- **Settlements to record, row 2** ("a range beyond its file leaves the slice unchecked whatever the
  slice reads, also where the file counts whole"): met. It is stated at lines 41-42, held by test (b)
  (a file of *Change* outside the foundation) and by the whole-and-beyond test (a file *Read* names
  whole). Both ways a file counts whole have a test (WAY-419).
- **Out of scope**: kept. Only `task-cycle/slice_size.py` and `task-cycle/test_slice_size.py`
  changed. Limits and counting untouched.
- **Decisions in play**: WAY-136 (the script measures plan slices; its route rules are untouched),
  WAY-394 (expected values: verdict names, exit code 1 and the form "goes beyond the file's N lines"
  come from the description at the head of the script and To do 1. Line and character counts are
  written out with their arithmetic in comments), WAY-424 (the docstrings of `measure` and
  `fitted_by_ranges` still say what the functions do; the new comment is M1; the head description is
  reached, M2).

## Other checks of section 2

- Repeat of the author's search for other places that state the rule: `git ls-files` over the whole
  repository (without `.the-way` and `.runs`) for `beyond (its|the) file`, `past the end`,
  `whatever ranges`, `range…unchecked`, `unchecked…range` and `slice_size`. Outside the two changed
  files it finds `task-cycle/plan/SKILL.md:256-265` ("fix every path that leaves one `unchecked`"),
  which does not state the rule and stays true; the retired entry for WAY-371 in the withdrawn table;
  and the row in `guidelines/coding-measuring-report.md:20`. No other place states the rule. No
  repeat of existing code was added (WAY-420).
- Code that passes a test without meeting its requirement (WAY-409): none. The fix is general, with
  no branch or value written for a test's input.
- Reserved choice: none (standard library only, no new dependency).
- Trust boundary: none. `task-cycle/slice_size.py` is not on the part map's trust boundary list for
  `task-cycle`, and the dispatch answers no.
- Author's own-work check (WAY-164): the requirement it names (a range beyond its file leaves the
  slice unchecked at the first measure, including where the file counts whole, with numbers of
  fitting slices unchanged) is where the change is weakest, and its tests catch it (confirmed on the
  base: 3 failures and 2 `TypeError` errors). The check did not cover the formatter, which is where
  the change actually broke (I1).
- Walk through the running product: the report holds no walk. The tests run the script's `main` on
  files they write, which is the whole behaviour a user sees, so nothing is left for a walk.
- Structure of the code: `task-cycle/slice_size.py` grew from 297 to 304 lines, and
  `task-cycle/test_slice_size.py` from 299 to 368 lines (a test file, outside the rule of size).
  `agent-instructions/test_size_invariant.py` passes on both the base and the head, so nothing went
  over a threshold of WAY-385. `measure` gained two lines net. No code was left without a user, and
  no name stopped being true.
- Instruction files check (`installation/README.md`; in the-way itself run as
  `python -B instruction-files/check_instructions.py` from the root): exit 0,
  `0 error, 0 warn, 5 info`. No warning.

## Declined to judge

- The commit's author address `mariusznn@gmail.com`, which the author's report flags. This concerns
  the repository's git settings, not the task.
- `task-cycle/plan/SKILL.md:257-258` tells the planner to split a slice reported `too large`. For a
  slice over the limit of files that also has a bad range, the planner may split it before fixing
  the range. The task keeps that verdict, and its *Out of scope* excludes files other than the two
  changed ones.
- The exact wording "goes beyond the file's N lines" as an expected value. The existing test
  `test_range_beyond_the_file_leaves_the_slice_unchecked` asserts the same form, and To do 1 of the
  task gives it word for word. WAY-394 lists the task document among no sources, but the wording
  predates this change and the change does not alter it.

## Checks run

- `git rev-parse HEAD`, `git log` and `git diff fad4c659…..6aae64d2`: exit 0. One commit, two files.
- `python -B task-cycle/test_slice_size.py` in the reviewed worktree: exit 0, `Ran 30 tests`, `OK`.
- The head's `task-cycle/test_slice_size.py` run against the base's `task-cycle/slice_size.py` (in a
  worktree of the base): `FAILED (failures=3, errors=2)`. The failures are whole-and-beyond,
  fits-beyond and over-the-limit; the errors are the `TypeError` in (a) and in the guard test. This
  matches the author's report.
- Mutation `if path not in whole:` → `if True:` (in a worktree of the head): 4 failures, listed
  above.
- `the Ruff of the quality environment of the main checkout format --check --diff --config ruff.toml`
  on the two files: exit 1 (I1).
- The same Ruff, `check --ignore-noqa --config ruff.toml --no-cache` on the two files: exit 0,
  `All checks passed!` (the invariant `ruff-blocking-rules` holds).
- `python -B -m unittest agent-instructions/test_linter_invariant.py` in the reviewed worktree:
  exit 1, the formatter test fails (I1); the other 4 tests pass.
- `python -B task-cycle/change_file_sizes.py fad4c659650a3cfa7fe161de0a5dcd2e400fcc6f 6aae64d2`:
  exit 0.
- `python -B -m unittest agent-instructions/test_size_invariant.py` in worktrees of the base and
  the head: exit 0 both.
- `python -B instruction-files/check_instructions.py`: exit 0, no warning.
- `python -B elements/common/decision_index.py` (with `--sections`, then two `--section`,
  `--part task-cycle` and `--decision 136/394/424`): exit 0 both runs.
- Not run: the full gate, which is the cycle's own run before the request. No check took more than
  a minute.

## Reaches beyond the dispatch

- `agent-instructions/test_linter_invariant.py:1-120`, to learn where the gate's formatter test
  finds Ruff. The author's report said Ruff was missing, and I needed to know whether the gate would
  see the layout.
- `task-cycle/plan/SKILL.md:250-269`, the only other caller of the script, to check whether its text
  about `unchecked` and `too large` still holds.

## Selection of the foundation and guidelines

- Part touched: `task-cycle` (part map entry read whole, `foundations/part_map.md:106-119`).
- Decision index: written by `decision_index.py` with the sections "The course of a task cycle" and
  "The-way's own coding and testing guidelines", `--part task-cycle` and `--decision 136`, `394`,
  `424`. 33 decisions listed in full, 104 by heading; I read the whole index and ran through the 104
  headings.
- Decisions opened whole: WAY-136, WAY-394, WAY-424 (named by the task), WAY-164 (own-work check)
  and WAY-420 (other places and repeated code), whose questions bear on this review.
- Invariants read whole (*Part* `every` or `task-cycle`, those the change can reach):
  `script-language`, `script-imports`, `script-subprocesses`, `test-method-citation`,
  `cross-part-imports`, `ruff-blocking-rules`, `formatter-layout`, `function-and-file-size`. The
  others with *Part* `every` concern foundation files, records, requests and skills, which the
  change does not touch, and were judged by their headings. No invariant test was changed.
- Glossary: `slice`, `files test`.
- Guidelines read whole: `guidelines/coding.md`, `guidelines/coding-measuring-report.md` (the kind
  of `slice_size.py`), `guidelines/testing.md`.

## Working copies

All stood in `.runs\review-whole\`: the
worktrees `base` (at `fad4c659`) and `head` (at `6aae64d2`), removed with `git worktree remove`, and
the files `sections.md`, `index.md` (indexes of the decision log) and `instr.txt` (output of the
instruction files check), deleted, followed by the directory itself. Nothing remains. The mutation
and the copied test file in those worktrees were reverted before removal. The reviewed worktree, its
index and its branch were not changed: `git status --short` is empty.

## Unread material

Decisions of the index read whole: 5 (WAY-136, WAY-164, WAY-394, WAY-420, WAY-424). No decision that
bears on the change stayed unread. Guideline files not read whole: none.

## Searches not found or unclear

- The author's statement that Ruff is not installed. Ruff 0.17.1 stands in
  `the quality environment of the main checkout`, which the gate's tests use from every worktree. The
  author's check looked in the wrong place.
