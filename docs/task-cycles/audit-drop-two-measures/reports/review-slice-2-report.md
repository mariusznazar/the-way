FAIL cb5d64f6d3703c298375671535cf68c82e9479da

Review of slice 2, range `3f276225..cb5d64f6` (commits `002a8cc3`, `cb5d64f6`).

The behaviour the slice asks for is in place. The count reads no `gate_times.md`, the section *Gate runs* and the gate series are gone, and a change of the two gate tools withdraws no value. Two things block: a file the formatter rejects, and three deleted tests that protected behaviour which stays.

## Important (blocking)

### I1. `process-audit/test_audit_count.py` does not stand as the formatter leaves it

- **Place:** `process-audit/test_audit_count.py:2429`, before `class MechanismMeasures`.
- **What is wrong:** removing `assert_runs_stand` also removed one of the two blank lines before the class.
- **Why it matters:** the invariant `formatter-layout` is broken and its test fails, so the gate fails on this head.
- **Evidence:** `ruff format --diff` of the pinned 0.17.1 adds one blank line at 2426-2432. `agent-instructions/test_linter_invariant.py` exits 1 on `test_every_python_file_of_the_parts_stands_as_the_formatter_leaves_it`, naming only this file. The file of `3f276225` passes. The author did not run the formatter ("not installed").

Contradiction: yes — invariant formatter-layout (WAY-381)

### I2. Three tests of behaviour that stays were deleted with the class of the gate tests

- **Place:** `process-audit/test_audit_count.py`, former class `GateRunsMeasures`; the code is `process-audit/version_analysis.py` `note_changed_tools` and `process-audit/record_reading.py` `guarded_optional`.
- **What is wrong:** these tests used the gate file or the gate reading as their vehicle, but the rule each one held still applies to `mechanism_measures.md`, and two of them to `stages.md` too. No remaining test holds it.
  - `test_a_cycle_corrected_after_the_tool_changed_is_judged_by_its_last_copy`: the change of a tool is judged up to the last copy of the record (the head of `audit_count.py` says so). It also asserted that the measures stand.
  - `test_a_cycle_of_the_way_whose_pin_does_not_resolve_is_not_put_in_doubt`: the same head says such a cycle "has none to compare, so [it is not] put in doubt". It also asserted the measures.
  - `test_a_git_failure_on_the_gate_file_leaves_the_files_that_were_read`: `guarded_optional` still exists for the measures file, and its `except` has no test.
- **Why it matters:** each of the three can now break with a green suite, and a count would then give wrong or missing figures. The testing guidelines, `### Changing an existing test`, allow a deletion only with a cause on the side of the data or the requirement; none exists here. The author's report says the class's "tests served only the gate reading", which is not so.
- **Evidence:** probe `reports/review-slice-2-mutate.py` (run as `python -B <probe> <worktree>`) applies three breaks: the first copy judges instead of the last one; an unresolved version withdraws every value; the git failure on the measures file is not caught. On a worktree of `cb5d64f6` with all three, `python -B test_audit_count.py` ran 179 tests, OK, exit 0. On a worktree of `3f276225` with the same three, `python -B -m unittest test_audit_count.GateRunsMeasures` gave 2 failures and 1 error, exactly these three tests.
- **Fix:** keep the three tests, aimed at `mechanism_measures.md`.

Contradiction: yes — WAY-392 (testing guidelines, "Changing an existing test")

## Minor

- **M1.** The head of `process-audit/audit_count.py` (lines 278-281) now says "The file of a copy that the count reads, `mechanism_measures.md`" and "The audit reads no other file of a copy". The count also reads `cycle.md` and `stages.md`, as the same head describes. The old text said "The two other files", and the word "other" was lost. The comment at `MEASURES_FILE` in `process-audit/record_reading.py` ("The file of a cycle's record that the count reads") is wrong in the same way.
- **M2.** The same sentence of `audit_count.py` cites WAY-339 for "no `gate_times.md`, whatever it holds". WAY-339 says nothing of that file; WAY-350 does ("neither reads nor compares them").
- **M3.** `task-cycle/gate_times.py:80`, `# a run lists no more directories; a last row counts the rest`, says what the constant does and not why the limit is there (`guidelines/coding.md`, Comments). The comment at `DIRECTORY_CAP` does give a reason.
- **M4.** The altered docstring of `process-audit/test_audit_series_scripts.py` (lines 1-6) keeps an em dash, "is a file git tracks — the script", although the invariant it restates writes a hyphen (`guidelines/prose.md`, "A hyphen in place of a dash").
- **M5.** `process-audit/audit_count.py:270` was edited and not wrapped again; it runs well past 100 columns.
- **M6.** The head of `process-audit/version_analysis.py` (lines 3-4) still cites WAY-350 for the series the versions are cut into. Since this slice removed the gate group, the module holds nothing of WAY-350.

## Out of scope

None.

## Declined to judge

- `process-audit/SKILL.md` still describes the gate series, the section *Gate runs* and the reading of `gate_times.md`: `plan.md` gives that file to Slice 5.
- Gate fixtures in `process-audit/test_process_versions.py`, and the helpers `GATE`, `gate_row`, `gate_file` kept for them: `plan.md` gives them to Slices 3 and 4.
- The 47 lines of output of `foundation_check.py`: none names WAY-339, WAY-350, WAY-416 or `gate_times`; the withdrawn WAY-404 and WAY-405 are later slices'.
- *Verification* of WAY-350 says no test checks any part of it, while `GateTimesNotRead` (and a line `decision:` in `test_process_versions.py`) now does: the foundation and Slice 1, not this range.

## Other points for the orchestrator

- The deleted class and the removed gate sentences carried lines `decision:` (WAY-339, WAY-416). The request has to name the tests removed with them (WAY-03).
- The judgment on the walk is right: the-way has none (WAY-437), and the author gave a run on real records.

## Checks

| Command or method | Exit | Result |
|---|---|---|
| `python -B process-audit/test_audit_count.py` | 0 | 179 tests OK, 279 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` | 0 | 60 tests OK, 205 s |
| `python -B process-audit/test_audit_series_scripts.py` | 0 | 3 tests OK |
| `python -B process-audit/test_record_reading.py` | 0 | 6 tests OK |
| `python -B task-cycle/test_gate_times.py` | 0 | 54 tests OK, 1 skipped |
| `python -B agent-instructions/test_size_invariant.py` | 0 | 4 tests OK |
| `agent-instructions/test_linter_invariant.py`, with ruff 0.17.1 installed from `requirements-quality.txt` in a venv of my directory | 1 | formatter test fails (I1); 4 others pass |
| `ruff check process-audit task-cycle` | 0 | all checks passed |
| `python -B elements/common/foundation_check.py` | 1 | expected until later slices; no line on this slice's entries |
| `GateTimesNotRead` of the head's test file, on a worktree of `3f276225` | 1 | 3 subtests fail (lacking a column, empty, missing), so the test catches a returning reading |
| Three breaks of I2, on `cb5d64f6` / on `3f276225` | 0 / 1 | uncaught at head, caught at base |
| `python -B process-audit/audit_count.py --locations <copy>` on real records, at head and at `3f276225`, each copy of the locations file naming a result directory of mine | 0 / 0 | 314 cycles in 2 of 2 repositories each. Base: 7 lines naming `gate_times`, section *Gate runs*. Head: none of either |
| `reports/review-slice-2-compare.py` on the two results | 0 | head equals base less the section *Gate runs* and the rows of *Unknown values* for gate runs: 0 differing lines |
| Added lines with a dash (`git diff -U0`) | - | three; two quote the output cell, one is M4 |

No check ran longer than 15 minutes. `gate/run_tests.py` whole was not run (the handoff asks for none).

## Reaches beyond the dispatch

- `plan.md`, a search for the slice headings and for the files the other slices change: to see who owns the remaining places.
- WAY-392 in `foundations/decisions.md`, its binding paragraph: for the mark of I2.
- Invariant `formatter-layout`: for I1.
- `requirements-quality.txt` and `agent-instructions/test_linter_invariant.py`: to run the formatter.

## Working copies

All stood under `.runs/review-slice-2/`: the worktrees `mut`, `base` and `basemut`, a venv, logs, two copies of the locations file and their result directories. The worktrees were removed with `git worktree remove --force` and pruned, then the whole directory was removed. Kept in `reports/`: `review-slice-2-mutate.py`, `review-slice-2-compare.py`. The reviewed worktree was not changed.

## Unread material

- The helper ranges of `process-audit/test_audit_count.py` that the plan's *Read* names (1-346, 556-898, 2317-2973): read through the diff and the passages around the changed tests, not whole.
- WAY-392: its binding paragraph only.
- The guideline files and the entries of the handoff were read whole; of `task.md`, lines 29-45 and the rows of *Settlements to record* that a search returned.

## Searches not found or unclear

None.
