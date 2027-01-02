# Author report — build-collision-empty-slices

**Status:** done

## Change and commit

- Branch `task/build-collision-empty-slices`, base `bbcd3b94`, commit `7d695928`, made by path (`git add` of the two files only).
- `task-cycle/skill/SKILL.md`: +5 lines, 0 removed. A new paragraph after the first paragraph of "Working copies", word for word from the handoff's task text, before "The handoff gives the directory as `.runs/<name>/`". The first paragraph is unchanged.
- `task-cycle/record_template.md`, `## Slices`: +3 / -2. The sentence "On the route without a plan, leave the table with its header and no row: the check of unread material reads it." stands after "Only on the planned route, one row per slice, made in the plan's order.", in the same paragraph. The paragraph's line breaks around it were moved; no other words changed.
- Both texts were taken word for word from `task.md`, *To do* items 1 and 2. Lines are broken at about 100 columns like the neighbouring text. Neither added line holds a dash.
- No foundation entry was written; the task writes none.

## Checks run

1. `python -B gate/run_tests.py --jobs 2 task-cycle` — exit 0, `Ran 682 tests`, `OK (skipped=2)`. Two skips are Windows-only tests of the test suite (file name with a bar, killed-process signal). Time: about 2 min 12 s (11:23:22 to 11:25:34). Log: `.runs/author/task_cycle_tests.log`.
   - No failing run was needed: the change is prose, with no invariant test and no test of its own.

## Checks not run

- Full gate: not run, by the handoff (CI runs it on the request).
- `elements/common/foundation_check.py`: not run; no foundation entry changed and no sentence of a decision that a test quotes was changed.
- The process-record scripts (`remarks_check.py`, `unread_material_check.py`, `private_paths_check.py`): not applicable to a change of the-way; they read a cycle record, which does not exist yet.

## Own-work check (section 3)

- Requirement: the build rule is stated once in the cycle's skill, as a paragraph of its own, and the first paragraph of "Working copies" stays as it was, since the orchestrator copies it into each handoff; the no-row sentence sits in the `## Slices` paragraph of the template.
- Check: `git diff HEAD~1 HEAD -- task-cycle/skill/SKILL.md` shows only added lines, and the placement was read in the file; `rg` over the tracked files found the build sentence only in `task-cycle/skill/SKILL.md:352`; the text of the template was read after the edit.
- Result: both texts are in place with the wording of the task; the paragraph order is as the task states; the test run of check 1 passes.

## Other places that state what changed

- Search 1: the phrase "shell stands in" (the end of the first "Working copies" paragraph) across the tracked files: one place, `task-cycle/skill/SKILL.md:350`, which is not changed. The copy of the paragraph that the handoffs carry is made by the orchestrator from the same file, so it stays consistent.
- Search 2: statements of the build rule (`build ... in a worktree`, `builds or tests`, `two agents ... build`) over the tracked files, outside `.the-way`: none other than the new paragraph.
- Search 3: statements that remove or drop the `Slices` section on the route without a plan (`remove`/`delete`/`drop`/`omit` with `Slices` or `section`): no place. The hits were only of generic template wording (`a dropped section or rule`) in `product-guidelines/*/template.md`, which is not about the cycle's record.
- Nothing is changed outside the two files. Places stating what changed: none.

## Unread material

- `guidelines/coding.md`: not read. No code changed, so the the-way rule "read before you change the code" does not apply.
- `guidelines/testing.md`: not read. No test was written or changed.
- Read whole: the task document, the handoff, `task-cycle/change/SKILL.md`, `task-cycle/skill/SKILL.md`, `task-cycle/record_template.md`, `guidelines/prose.md`, and the foundation entries the handoff names — WAY-344, WAY-373, WAY-442 and WAY-401 in `foundations/decisions.md`, and the invariant `blocked-request-label` in `foundations/invariants.md` (the block of line 414).
- Not read: foundation entries other than the ones named (WAY-375 and the rest were not opened).

## Searches not found or unclear

- none

## Reaches beyond the dispatch

- the author's private git rules file (the author's private git rules, outside the repository): read because a hook (`rules-on-demand`) refused the first commit call and asked for it to be read before the commit. Its rules were followed: commit message in English, `git add` by path, no branch change.
- The commit's author address is the one the author's private rules give to repositories on the `mariusznazar` account; no change of configuration was made.

## Working copies

- None made. The directory `.runs/author/` holds only the log of check 1, which is test output, not a copy of the worktree, a clone or a script. No worktree, clone or checkout was made, so none was removed. Working copies left: none.

## Choices made

- Placement of the new sentence in the `## Slices` paragraph: after the first sentence and before "Where the plan lists", so that the sentence about the planned route stays first. Rejected: a new paragraph under the table; it would separate the rule from the table it concerns.
- Line breaks of the two texts: about 100 columns, as the neighbouring text. Rejected: one long line; the task says the text is broken into lines like its neighbours. No cost beyond layout.

## Observed

- The first `git commit` attempt was refused by the `rules-on-demand` hook before it ran, as described under "Reaches beyond the dispatch". The second attempt, identical and after the rule was read, committed. No cause in the product is involved.
