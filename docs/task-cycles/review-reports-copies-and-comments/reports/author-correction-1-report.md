# Correction 1 report

**Status:** done. One commit on `task/review-reports-copies-and-comments` (see `git log -1`); its message names the human's allowance (comment 7792830065 on request #174).

## Remarks and how

1. Module back in `elements-common`: `project-level/command_line.py` and `test_command_line.py` moved with `git mv` to `elements/common/`; every `sys.path` line and import repointed (task-cycle 10 scripts, process-audit 6, `plan_state.py` again inserts `elements/common`; `decision_index.py` and `compare_log_entries.py` import it from their own directory, as at the first author commit), the test setups that copy it (`test_remove_merged_worktrees.py`, `test_audit_count.py`, the module list read by `test_gate_times.py`), the descriptions of `gate_times.py` and `record_form_check.py`, the test's docstring.
2. Part map: `process-audit` *Depends on* `task-cycle · project-level · gate · elements-common`; `project-level` sentence reads as at the base; `elements-common` names the module. Minor findings 1 and 2 of the request: the clause is gone from the `project-level` sentence; `guidelines/coding-shared-module.md` already names `elements-common` in *Applies to* and *Where in code*, read and left as is.
3. Decisions and invariants: no sentence names the old place; unchanged.

## Checks (command, exit code)

- `python -B gate/run_tests.py` for `elements/common` 0, `elements/part-map` 0, `project-level` 0, `agent-instructions` 0, `task-cycle` 0, `process-audit` 0. Full gate not run.
- `python -B elements/common/foundation_check.py`: 0 (0 errors). Pinned ruff `check` clean; `format` left 97 files unchanged.
- `.runs/author/probe.py` (base worktree vs head, 13 scripts, 3 argument cases each): `differences: 0`.

## Other places that state what changed (WAY-420)

Searched tracked files outside `docs/` for `project-level/command_line`, `"project-level"` path pieces next to `command_line`, and "`project-level/`" in descriptions: none left. The earlier reports in `reports/` still name `project-level` (records, left).

## Defects left uncorrected

none

## Unread material

none.

## Searches not found or unclear

none.

## Working copies

`.runs/author/base` (worktree of `f9f03314`, for the probe) removed with `git worktree remove --force` and pruned. `.runs/author/` keeps scripts and outputs (ignored).
