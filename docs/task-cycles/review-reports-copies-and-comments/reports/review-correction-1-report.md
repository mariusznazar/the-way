PASS fe1c167b51a6896bc390279b89450606cd0b46e8

# Review of correction 1 — review-reports-copies-and-comments

Range `653be6bb..fe1c167b`, one commit `fe1c167b`, against the human's remarks in
`reports/correction-1-remarks.md`, which take the place of a findings file and bind.
`git rev-parse HEAD` in the reviewed worktree gave `fe1c167b51a6896bc390279b89450606cd0b46e8`, the
head of the branch the handoff names. `git diff 46c165aa..653be6bb` is empty: the two commits
between the fix and the correction add and remove the cycle's record and change no other file.

## The remarks

1. **Made.** "Move it in this request to `elements-common`; the dependency of `process-audit` on
   `elements-common` is allowed (one line in the part map)." `project-level/command_line.py` and
   `project-level/test_command_line.py` are back at `elements/common/command_line.py` and
   `elements/common/test_command_line.py`; `foundations/part_map.md:141` reads `task-cycle ·
   project-level · gate · elements-common`, and the sentence of `elements-common` names the module.
   The commit message of `fe1c167b` names the source of the new line: "The human allowed the
   dependency of process-audit on elements-common in a comment on request #174 (comment
   7792830065)", which is what `elements/part-map/template.md:113-115` asks of a dependency the
   human allows. So finding 2 of my review of the whole change is now settled by its way (a).
   Evidence that nothing else changed: `git diff 0fb25a46..fe1c167b` touches only
   `foundations/decisions.md` (the reflow of WAY-363), `task-cycle/record_form_check.py:31` (the
   description, now naming `elements/common/command_line.py`) and
   `task-cycle/review/whole_change.md:65` — the fixes of findings 4, 3 and 1 — so every importer,
   every test and the part map are byte for byte as at `0fb25a46`, which the review of the whole
   change judged in full.
2. **Made.** "Fix in this request … Check after the move that both lines read right and that
   nothing else still points to `project-level/command_line.py`."
   - Minor finding 5 of the fix review (the sentence of `project-level`): `git diff
     f9f03314..fe1c167b -- foundations/part_map.md` shows no line of the `project-level` entry, so
     its sentence reads as at the base, "… and for the derivation of the identifier of a task of a
     plan, but not for the rest of how a line is made, which the rules of the task place say
     (WAY-107)"; the finding is gone.
   - Minor finding 6 (`guidelines/coding-shared-module.md`): its *Applies to* reads
     `relation-model · process-audit · task-cycle · elements-common` and its *Where in code* holds
     `elements/common/`, so the guidelines reach the module where it now lies; the finding is moot.
   - Places that still state `project-level/command_line` (WAY-420): `git grep -n -I
     "project-level/command_line\|\"project-level\"))\|command_line.py\` of \`project"` over the
     tracked files outside `docs/` finds none (exit 1); `git grep -n command_line -- '*.md'` finds
     nothing; `git ls-files` lists `command_line` only as `elements/common/command_line.py` and
     `elements/common/test_command_line.py`. The earlier reports under `reports/` that name
     `project-level` are records, ignored by git.

## The moved module and its tests

`git diff 46c165aa:project-level/command_line.py fe1c167b:elements/common/command_line.py` is
empty; the test differs from its form at `46c165aa` only in its run line (`gate/run_tests.py
elements/common` again), and both files are identical to their form at `0fb25a46`. The three
`command_line` tests run in `elements/common` again (317 → 320 there, 305 → 302 in
`project-level`).

## Trust boundary

The correction touches the boundary files `task-cycle/gate_times.py`, `project-level/plan_state.py`
and the five `process-audit` boundaries only in the `sys.path` line that finds the module. My probe
(`.runs/review-whole/probe.py`, removed) ran 17 cases of 13 scripts with arguments holding a newline,
an escape sequence and U+2028, from an unrelated working directory, on a worktree of the base
`f9f03314` and one of `fe1c167b`: "differences: 0 of 17".

## Findings

none — no Critical, Important or Minor finding in the correction's diff.

## Declined to judge

- `remarks_check` still missing from the description of `task-cycle/record_form_check.py:31` — as
  at the base; outside the remarks.

## Checks

- `git rev-parse HEAD` — `fe1c167b…`; `git diff 46c165aa..653be6bb` — empty.
- `git diff 0fb25a46..fe1c167b --stat` — 3 files, the fixes of findings 1, 3 and 4.
- `python -B elements/common/foundation_check.py` (reviewed worktree) — exit 0, "0 errors".
- `python -B instruction-files/check_instructions.py` (reviewed worktree) — exit 0, "0 error, 0
  warn, 5 info".
- `git grep` for the old path (above) — no place left.
- Probe — exit 0, "differences: 0 of 17".
- In a worktree of `fe1c167b`, `python -B gate/run_tests.py <dir>`, one after another from 03:50
  to 04:05: `elements/common` exit 0 (320 tests); `elements/part-map` exit 0 (40, the test of
  `cross-part-imports` among them, with the allowed dependency); `project-level` exit 0 (302);
  `agent-instructions` exit 0 (53, the size, linter and formatter invariants among them);
  `task-cycle` exit 0 (642, 2 skipped on Windows as before); `process-audit` exit 0 (386, 485 s).
  No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `guidelines/coding-shared-module.md` lines 3-5 — to check remark 2.
- `elements/part-map/template.md:113-115` (read in the review of the whole change) — what the
  commit message of an allowed dependency names.

## Working copies

Under `.runs/review-whole/`: the
worktrees `base` (`f9f03314`) and `head` (`fe1c167b`), the probe `probe.py` with its empty working
directory `cwd`, and the outputs of the runs. Both worktrees were removed with `git worktree remove
--force` by their full paths, `git worktree prune` ran, and the directory was deleted; `git
worktree list` names none of them and `git status` of the reviewed worktree is clean. Nothing
remains.

## Unread material

none — the handoff, the remarks, the author's correction report, the task (read whole in the review
of the whole change, unchanged since) and the correction's diff read whole.

## Searches not found or unclear

none
