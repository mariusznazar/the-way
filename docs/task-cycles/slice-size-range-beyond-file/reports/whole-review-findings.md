# Findings of the review of the whole change (range fad4c659..6aae64d2), in the reviewer's words

## Blocking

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

## Minor findings within the task (fix them too)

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
