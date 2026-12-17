# Fix report (fix of the findings of the review of f9f03314..0fb25a46)

**Status:** done. One commit on `task/review-reports-copies-and-comments` (see `git log -1`; message names the reason for the move).

## Findings

1. Fixed. `task-cycle/review/whole_change.md:65` now reads "a finding of structure is reported and is Minor (WAY-363)". Shown by: `rg` of "Minor" in `task-cycle/review` finds no remaining grade-only statement of WAY-363 (`SKILL.md:156`, the entry and this line agree).
2. Fixed by way (b), the orchestrator's binding answer. `elements/common/command_line.py` and its test moved with `git mv` to `project-level/command_line.py`, `project-level/test_command_line.py`. Repointed: the `sys.path` line and import of 19 scripts (task-cycle 10, process-audit 6, `plan_state.py` now imports it from its own directory, `elements/common/decision_index.py` and `compare_log_entries.py` through `project-level`), `task-cycle/test_gate_times.py` (path of the module read), `task-cycle/test_remove_merged_worktrees.py` (copy beside the script), `process-audit/test_audit_count.py` (checkout copy list), the description of `gate_times.py`, the docstring of the test. Part map: `process-audit` *Depends on* back to `task-cycle · project-level · gate`; the `elements-common` sentence lost the module, the `project-level` sentence names it. Shown by: `elements/part-map` tests (cross-part-imports) exit 0 with no new dependency.
3. Fixed. `task-cycle/record_form_check.py` description: "Standard library, with `process-audit/record_items.py` and `project-level/command_line.py`."
4. Fixed. WAY-363 binding paragraph and *Verification* reflowed to the log's width (about 100); no word changed. `foundation_check` 0 errors.

## Checks (command, exit code)

- `python -B gate/run_tests.py project-level` 0; `elements/common` 0; `elements/part-map` 0; `agent-instructions` 0; `task-cycle` 0; `process-audit` 0.
- `python -B elements/common/foundation_check.py` 0 (0 errors). Pinned ruff `check` clean, `format` unchanged (97 files).
- `python -B reports/author-probe.py`-equivalent (`.runs/author/probe.py`, base worktree of `f9f03314` vs head, 13 scripts, 3 argument cases each, `audit_count` and `remove_merged_worktrees` without argument skipped): `differences: 0`.
- The fix's first run: the tests passed at once; no test was written first (a move).

## Other places that state what changed (WAY-420)

Searched, across tracked files outside `docs/`, whitespace-agnostic: `elements/common/command_line`, `"elements" / "common" / "command_line`, `command_line.py` beside `gate_times`, descriptions naming importers, the sentences of `elements-common`, `project-level` and `process-audit` in the part map. Found and changed: the places in finding 2 above. Remaining mentions of `elements/common` are other scripts there. The earlier report `reports/author-report.md` still names the old place (a record, left).

## Defects left uncorrected

none

## Unread material

none beyond the earlier report's list.

## Searches not found or unclear

none

## Working copies

`.runs/author/base` (worktree of `f9f03314`) made for the probe and removed with `git worktree remove --force`, then pruned. `.runs/author/` keeps scripts and outputs (ignored).
