# Findings of the review of slice 2 (reviewer's words; fix range starts at cb5d64f6)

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
