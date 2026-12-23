# Fix report: findings of the review of slice 2

**Status:** `done`

**Commit:** `a4f41f44` (branch `task/audit-drop-two-measures`, on top of `cb5d64f6`), "Keep the tests of the mechanism measures that the gate tests carried". One file, `process-audit/test_audit_count.py`: 73 lines added, 0 removed.

Findings file: `.runs/task-cycles/audit-drop-two-measures/reports/review-slice-2-findings.md`. The findings I hold are both blocking, and I hold both right. Minor findings: none in the file.

## Findings as fixed

### I1 — the formatter-layout invariant fails on `process-audit/test_audit_count.py`

- **How fixed:** the blank line before `class MechanismMeasures` is restored, so two blank lines stand there as the formatter leaves them.
- **Evidence before the fix:** `ruff format --check` on the Python files of `3f276225..HEAD` gave "1 file would be reformatted", at `test_audit_count.py:2429`, with one added blank line.
- **Checks after the fix:**
  - `ruff check` on the same files and on `test_audit_count.py`: exit 0, "All checks passed!".
  - `ruff format --check` on the same files and on `test_audit_count.py`: exit 0, "8 files already formatted".
  - `python -B agent-instructions/test_linter_invariant.py` (with the venv's `ruff` first on `PATH`): exit 0, 5 tests OK.
- **Tooling:** the venv was made in `.runs/executor-2/venv` and `requirements-quality.txt` was installed into it; it reports `ruff 0.17.1`. The venv and the directory were removed before this report.

### I2 — three tests of behaviour that stays were deleted with the gate tests

Restored in `MechanismMeasures`, aimed at `mechanism_measures.md`, not the gate file:

1. `test_a_cycle_of_the_way_whose_pin_does_not_resolve_is_not_put_in_doubt`: the values stand as the copy gives them when the version is not in the-way's history. It asserts the measures standing and no `CHANGED_WHY` reason. The assertion on the runs is dropped.
2. `test_a_cycle_corrected_after_the_tool_changed_is_judged_by_its_last_copy`: the change is to `task-cycle/cycle_measures.py`, made between the version and the last copy, while the first copy is added before it. It asserts the measures are unknown with the reason that the cycle changed the tool, and that the row names the first copy as its record. The old check on the measures standing was wrong for a changed measures tool, so it is replaced.
3. `test_a_git_failure_on_the_measures_file_leaves_the_files_that_were_read`: a git failure on the measures blob gives the reason "git could not read the copy" for `Mechanism measures`, and the record is still read (remarks counted, no reason for `Remarks`).

- **Probe, as the finding asks:** a scratch worktree of `cb5d64f6` with the new test file, with `task-cycle/change`'s reviewer probe `reports/review-slice-2-mutate.py` applied. Command: `python -B -m unittest test_audit_count.MechanismMeasures` in its `process-audit/`. Result: `FAILED (failures=2, errors=1)`: the three restored tests fail, the other ten pass. The scratch worktree was removed.
- **Unmutated tree:** the same command on the fixed branch gave 15 tests OK, with the new `GateTimesNotRead` class included.

## Checks run

| Check | Result |
|---|---|
| `python -B process-audit/test_audit_count.py` (background) | exit 0, 182 tests OK, 191 s |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py` (background) | exit 0, 60 tests OK, 153 s |
| `python -B agent-instructions/test_linter_invariant.py` | exit 0, 5 tests OK |
| `ruff check` and `ruff format --check` on the Python files of `3f276225..HEAD` plus `test_audit_count.py` | exit 0, both |

The earlier focused checks (`test_audit_series_scripts.py`, `test_record_reading.py`, `test_gate_times.py`, `test_size_invariant.py`, `foundation_check.py`) cover code this fix does not touch, so I did not rerun them.

## Defects left uncorrected

Not in this fix's findings; for the request's list. Each is outside the slice's Change list or outside the two findings:

- `process-audit/SKILL.md`: lines 68-76, 141-143, 165-168, 232-236 and 318-349 still describe the gate series, the gate reading and the *Gate runs* section, which the audit no longer has.
- `process-audit/test_process_versions.py`: gate fixtures and tests that build `gate_times.md` copies and gate runs (import at lines 12-25; tool lists at 432-433; 562-575; helper `gate_run` at 1130; tests around 1187, 1231-1262, 1293, 1524-1548, 1619-1675, 1858-1900). They pass, but they describe a reading the audit no longer does.
- `task-cycle/skill/SKILL.md` line 683: names `task-cycle/gate_times.py` among the tools whose change makes values unknown. That is now wrong for the audit; not verified line by line.
- `task-cycle/record_template.md` lines 147 and 206: describe `gate_times.md`; not checked whether they say the audit reads it.
- `foundations/decisions.md` (WAY-339, WAY-350, WAY-416, WAY-437) and `foundations/part_map.md`: mention the gate reading. The foundation steps and Slice 5 own them.
- `elements/common/foundation_check.py`: 46 errors remain, all withdrawn-reference errors (WAY-404 and WAY-405) outside this slice. Named by the handoff as Slice 5's to clear, so I did not touch them.

## Unread material

- `reports/review-slice-2-findings.md`: read whole.
- `task-cycle/change/SKILL.md`: read whole; `task-cycle/change/fix.md`: read whole.
- `process-audit/test_audit_count.py`: read the helpers and the `MechanismMeasures` class, and the three deleted tests in the old file (`git show 3f276225:process-audit/test_audit_count.py`, lines 2697-2750 and 2931-2962). I did not re-read the rest of the file for this fix.
- `reports/review-slice-2-mutate.py`: read whole; applied as the finding gives, not re-verified line by line.
- `process-audit/test_process_versions.py`: not read in this fix; only run.
- `agent-instructions/test_linter_invariant.py`: not read; run only.
- `requirements-quality.txt`: read whole.

## Searches not found or unclear

- The formatter's pinned version: `ruff --version` in the venv gave `ruff 0.17.1`, the pin, so no unclear result there.
- Whether `agent-instructions/test_linter_invariant.py` calls the venv's `ruff`: I put the venv on `PATH` for the run, and the run passed; I did not check which `ruff` the test uses.
- Whether `read_file` passes the blob sha to `cat-file` as bytes or as text: the git-failure test's mock matches on the text sha, and the test passes on the fixed tree; I did not read `read_file` to confirm the match is by design rather than by chance.
- Whether the old tests' removal left other tests of the removed gate reading in `process-audit/test_audit_count.py` (the search for `gate` and `Gate runs` in that file found only the helpers kept for `test_process_versions.py` and the new `GateTimesNotRead` class).
