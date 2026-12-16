# Correction 1 report

**Status:** done with concerns

## Commits (`a29d8507..3c6da583`)

- `b54aa5eb` Move the table cell that two exemplars held into one module
- `3c6da583` Bring an exemplar a task designates to the rule of comments on the route of one kind too

| File | + | - |
|---|---|---|
| `task-cycle/markdown_cell.py` (new) | 14 | 0 |
| `task-cycle/cycle_measures.py` | 3 | 8 |
| `task-cycle/gate_times.py` | 3 | 8 |
| `task-cycle/test_cycle_measures.py` | 4 | 5 |
| `task-cycle/test_gate_times.py` | 3 | 2 |
| `foundations/part_map.md` | 1 | 0 |
| `product-guidelines/coding/kinds.md` | 3 | 0 |

## The remarks

| Remark | How it was made |
|---|---|
| Fix or let through, 1 (an exemplar designated later may not be cleaned) | One sentence in `product-guidelines/coding/kinds.md`: where the product's coding guidelines hold `### Comments` or the task settles it, *To do* gains bringing each exemplar the task designates to it, on the route of one kind too (`WAY-423`) |
| Fix or let through, 2 (`cell` held by two exemplars) | `cell` moved word for word into the new `task-cycle/markdown_cell.py`; `gate_times.py` and `cycle_measures.py` import it. Both descriptions now say "Standard library only, with `markdown_cell.py` beside it" |
| Minor findings, 2 | let through, no change |

## Behaviour of the two trust boundaries

The body of `cell` is unchanged, so both scripts give the same text for every input. Each is run as a file of `task-cycle/`, so the interpreter finds the module beside it, as `cycle_stages.py` finds `stage_transcripts.py`. One difference of a way of running them: under `python -I` or `-P`, which leaves the script's directory out of the search path, the import now fails; no instruction or caller of the-way runs them so.

## Changed tests

Each of the two scripts had a test that it imports nothing outside the standard library (`test_gate_times.py` also that it starts no other program). No code can have both call one function without one of them importing a module of the repository, so the remark changes the behaviour these tests check; the cause is in the requirement (the remark on `cell`).

- `test_gate_times.py`: renamed to `test_script_imports_one_module_of_the_repository_and_starts_no_other_program`; allows the standard library and `markdown_cell`; the check of started programs is unchanged.
- `test_cycle_measures.py`: renamed to `test_the_script_imports_one_module_of_the_repository`; allows the standard library and `markdown_cell`.

The invariant `script-imports` allows a tracked file of the repository, so no invariant changed.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| a new module `markdown_cell.py` | one exemplar holding `cell` and the other importing it | a sixth file to read for twelve lines |
| `markdown_cell.py` added to the *Trust boundary* of `task-cycle` in the part map | leaving it out | the line brings a review aimed at crafted input to a change of the function, as it had while the function stood in the two boundary files |
| no row for the module in the table of `guidelines/coding-shared-module.md` | adding one | a file added after the audit takes a row when the guidelines are refreshed or extended, by the coding template |
| `task_document.md` left as it is | rewording its sentence on a designated exemplar | it states the narrower case, and the new sentence of `kinds.md` covers the route of one kind |

## Checks

| Command | Exit | Note |
|---|---|---|
| `python -B -m unittest test_gate_times` and `test_cycle_measures`, with `cell` made to return its input | 1 and 1 | one test of each fails: the directory cell, and the agent name with a bar and a control character; the module restored before the commit |
| `ruff check --ignore-noqa .` and `ruff format --check .` | 0 | |
| `python -B gate/run_tests.py task-cycle` | 0 | 642 tests, 2 skipped |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests, the size, linter, formatter and import invariants among them |
| `python -B gate/run_tests.py elements/part-map` | 0 | 40 tests |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests |
| `python -B gate/run_tests.py instruction-files` | 0 | 122 tests, 5 skipped |
| `python -B elements/common/foundation_check.py` | 0 | |
| `python -B instruction-files/check_instructions.py` | 0 | |

Not run: `process-audit`, `project-level`, `elements/common`, `installation`, `relation-model` (the correction changes no file they test), and the whole gate. No check ran longer than 15 minutes.

**Own-work check:** the requirement most at risk is that the scripts behave as before when run as the cycle runs them; ran `gate_times.py` on a command that prints a block line holding a bar, from the repository's root: the row read `a/b`, and `cycle_measures.py --help` started.

## Walk through the running product

The correction alters nothing a user sees: the same text reaches both reports. The run above is its check, on Windows 11 in Git Bash.

## Other places that state what changed

Searched with `git ls-files -z | xargs -0 rg -U` for a list of the boundary files of `task-cycle` and for the old names of the two tests. Changed: the two descriptions' "Standard library only" and the part map. No other place found.

**Defects left uncorrected:** repeats of code beside the one the remark names, met in the search and not merged, since this correction did not add them:

- `task-cycle/cycle_stages.py`, `cell`: the same purpose and a different behaviour (it keeps control characters that are no white space and replaces a lone surrogate, where `markdown_cell.cell` replaces every character of Unicode's class C), so merging it would change what the script writes.
- `display`, the same function in `task-cycle/image_files_check.py`, `private_paths_check.py`, `remarks_check.py`, `request_check.py` and in `project-level/plan_state.py`.
- The exemplars `task-cycle/gate_times.py` and `remove_merged_worktrees.py` each hold a `class Parser(argparse.ArgumentParser)` that raises the script's own error.

## Concerns

- The audit starts a new series of the gate times where `gate_times.py` or `gate/run_tests.py` differs from the previous version (`process-audit/audit_count.py`), and of the mechanism measures where `cycle_measures.py` differs. A later change of `markdown_cell.py` alone starts none; it changes the text of a cell and no figure.

## Reach beyond the dispatch

- `elements/part-map/skill/SKILL.md` and the template's "Trust boundary", for the line in the part map. The files its steps name were not read: the change adds one path to one field.

## Working copies

`.runs/author/` held a saved copy of the module for the mutation run, the test logs and the output of the probe run of `gate_times.py`; removed by its full path.

## Unread material

none

## Searches not found or unclear

none
