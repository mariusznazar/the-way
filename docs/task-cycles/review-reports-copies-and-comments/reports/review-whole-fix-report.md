PASS 46c165aa39dd7dbe0ad50c6de45278bac3a40bf9

# Review of the fix — review-reports-copies-and-comments

Fix range `0fb25a46..46c165aa`, one commit `46c165aa`, against the findings file
`reports/review-whole-findings.md` (findings 1 and 2 blocking, 3 and 4 Minor within the task).
`git rev-parse HEAD` in the reviewed worktree gave `46c165aa39dd7dbe0ad50c6de45278bac3a40bf9`, the
head of the dispatch. The orchestrator's choice for finding 2 is way (b), recorded as its own
choice and not the human's allowance; I judge the fix against that way.

## The findings

1. **Fixed.** `task-cycle/review/whole_change.md:65` now reads "and a finding of structure is
   reported and is Minor (WAY-363)". With `SKILL.md:156` and WAY-363 it states the duty to report
   in all three places; `git grep -n "Minor" -- task-cycle/review` finds no other statement of the
   grade of a finding of structure.
2. **Fixed by way (b).** `elements/common/command_line.py` and its test moved by rename, unchanged
   in content (`similarity index 100%` for the module, the test's run line alone changed), to
   `project-level/command_line.py` and `project-level/test_command_line.py`.
   `foundations/part_map.md:142` gives `process-audit` back its base *Depends on* (`task-cycle ·
   project-level · gate`); the module now lies in a part that `elements-common`, `task-cycle` and
   `process-audit` each already name, so no part gains a dependency. The sentence of
   `elements-common` loses the module and that of `project-level` gains it. Every importer points
   to the new place: the `sys.path` line of 17 scripts (`task-cycle` 9, `process-audit` 6,
   `elements/common/compare_log_entries.py` and `decision_index.py`; `git grep` of the line), and
   `plan_state.py` imports it from its own directory. Tests repointed:
   `task-cycle/test_gate_times.py:1048`, `task-cycle/test_remove_merged_worktrees.py:533-535`,
   `process-audit/test_audit_count.py:4237`. Description of `gate_times.py:55` repointed. Places
   that still state the old path: `git grep -n -I "elements/common/command_line\|\"elements\" /
   \"common\"\|command_line.py\` of \`elements"` over the tracked files finds none but two lines of
   `installation/test_install.py` that name other scripts of `elements/common/`; no Markdown file
   names `command_line` at all. The test of `cross-part-imports` passes on the head (checks below),
   with the map as at the base for `process-audit`. Module names: no file of `project-level/` has
   the name of a file of `task-cycle/`, `process-audit/` or `elements/common/`, or of a module of
   the standard library, so putting `project-level/` first on `sys.path` hides no module the
   importing scripts load.
3. **Fixed.** `task-cycle/record_form_check.py:31`: "Standard library, with
   `process-audit/record_items.py` and `project-level/command_line.py`." It still leaves out
   `remarks_check`, which the script imports from beside itself; the finding asked only that the
   list stop being wrong by the module this change added, and a module beside the script is how
   `gate_times.py:55` names `markdown_cell.py`, so I take it as fixed.
4. **Fixed.** WAY-363 (`foundations/decisions.md:8170-8199`) is reflowed: `git diff --word-diff`
   of the fix shows no word changed, and no line of the entry runs past 100 characters.

## New findings in the fix

### Minor

5. **`foundations/part_map.md:95-98`, the sentence of `project-level`.** The fix put the new clause
   between "the derivation of the identifier of a task of a plan" and the qualification that
   belongs to it, so the sentence now reads "… and for the module that scripts of several parts
   import for the parser of their command line and for holding text they do not control inside one
   line of their output, but not for the rest of how a line is made, which the rules of the task
   place say (WAY-107)." "A line" was the line of a task in the backlog; it now follows "one line of
   their output", and a reader can take the exclusion to be about lines of output. The reference
   to WAY-107 lets a careful reader recover it, so it is Minor. Within the task (the fix's own
   sentence). Fix: put the module clause after "(WAY-107)", as its own sentence or before
   "for when the line of a task …".
6. **`guidelines/coding-shared-module.md:4` and `:38-43`.** The kind `shared-module` gives its
   *Applies to* as `relation-model · process-audit · task-cycle · elements-common` and the same
   directories under *Where in code*. The fix moved a file of that kind into `project-level`,
   which neither line names, so an agent that later changes `project-level/command_line.py`
   selects its guidelines by `product-guidelines/reading.md` ("Read whole every file whose
   *Applies to* names an affected part") without this file, and does not read the rule "Importing
   runs nothing", which no invariant checks for this module (`shared-module-import-runs-nothing`
   names `relation-model/fingerprint.py` alone). The module meets the rule today. A place that
   states where the files of the kind lie, left unchanged by the fix that moved one (WAY-420), so a
   finding in the fix; Minor, since no behaviour breaks. Fix: add `project-level` to *Applies to*
   and `project-level/` to *Where in code*.

No Critical or Important finding in the fix diff; no code passes a test without meeting the
requirement (the fix changes no expected value: the three test edits repoint paths only).

## Declined to judge

- `remarks_check` missing from the description of `task-cycle/record_form_check.py:31` — present
  at the base, outside what finding 3 asked; outside the fix.

## Checks

- `git rev-parse HEAD` (reviewed worktree) — `46c165aa…`.
- `git diff 0fb25a46..46c165aa` read whole; `git diff --word-diff=plain … -- foundations/decisions.md`
  — no word changed.
- `python -B elements/common/foundation_check.py` (reviewed worktree) — exit 0, "0 errors".
- `python -B instruction-files/check_instructions.py` (reviewed worktree) — exit 0, "0 error, 0
  warn, 5 info".
- `python -B task-cycle/change_file_sizes.py 0fb25a46 46c165aa` — exit 0; the largest growth +2
  lines (`compare_log_entries.py`).
- `git grep` for the old path (above) — no place left.
- Module-name collision check of `project-level/*.py` against `task-cycle/`, `process-audit/`,
  `elements/common/` and `sys.stdlib_module_names` — none.
- Probe (`.runs/review-whole/probe.py`, removed): 17 cases of 13 scripts with arguments holding a
  newline, an escape sequence and U+2028, run from an unrelated directory on a worktree of the base
  `f9f03314` and one of the fix head — exit 0, "differences: 0 of 17".
- In a worktree of the fix head, `python -B gate/run_tests.py <dir>`, one after another from
  02:53 to 03:09: `project-level` exit 0 (305 tests, the three moved tests of `command_line`
  among them); `elements/common` exit 0 (317); `elements/part-map` exit 0 (40, the test of
  `cross-part-imports` among them); `agent-instructions` exit 0 (53, the size, linter and
  formatter invariants among them); `task-cycle` exit 0 (642, 2 skipped on Windows as before);
  `process-audit` exit 0 (386, 500 s). No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `guidelines/coding-shared-module.md` and `product-guidelines/reading.md` (read whole in the
  review of the whole change) — for finding 6.

## Working copies

Under `.runs/review-whole/`: the
worktrees `base` (`f9f03314`) and `head` (`46c165aa`), the probe `probe.py` with its empty working
directory `cwd`, and the outputs of the runs. Both worktrees were removed with `git worktree remove
--force` by their full paths, `git worktree prune` ran, and the directory was deleted; `git
worktree list` names none of them and `git status` of the reviewed worktree is clean. Nothing
remains.

## Unread material

none — the findings file, the fix report and the fix diff read whole; the guideline files and
decisions were read whole in the review of the whole change, and the fix touches no part beyond
those it read.

## Searches not found or unclear

none
