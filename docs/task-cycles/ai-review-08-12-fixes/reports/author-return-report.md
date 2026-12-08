# Return step report: ai-review-08-12-fixes

**Status:** done
**Head:** `2e254178`. No commit made by the return step: nothing needed correcting or writing.

## Foundation comparison

- The change writes no foundation entry and changes no decision, invariant, glossary term or part-map entry. Both rows of *Settlements to record* went to skill or instruction files (`task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md`, `elements/glossary/skill/decide_entry.md`), so no row needed a foundation entry.
- The change adds no code, so the return step's search by the names and words the code adds has nothing to search.
- The entries the task names (WAY-420, WAY-148, WAY-12, WAY-99) and the part-map entries `task-cycle` and `glossary` were compared with the change. None states the search command, the `git grep` rule or the row form that the change altered, and none needs a correction: WAY-420 says the search and the pinned the-way exclusion in words, which still hold; WAY-148 quotes the row rule for numbers that name a plan's table row, which the plan's row form does not change; WAY-99 concerns the search for word uses, whose command the change only rewrites.

## Own-work check (section 3)

- **Requirement most likely unmet:** the foundation (decisions, invariants, part map, glossary) or another instruction file still states the old search rule (`git grep -i -w`, a bare `rg -U` without the exclusion) or the bare row form as what holds today.
- **Check:** whole-repository search over tracked files for each changed phrase, with the command below.
- **Run:** `git ls-files -z -- ':!.the-way' | xargs -0 rg -U -i -l '<pattern>' -- foundations`. Note: the `-- foundations` argument is passed to `rg` before the file list, so each run searched the whole tracked repository, not only `foundations/`; the hits were read for any `foundations/` path.
  - `rg\s+-U`: hits in `elements/glossary/skill/decide_entry.md`, `task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md`; no `foundations/` path. Exit 0.
  - `git\s+grep`: hit in `task-cycle/change/SKILL.md` only, in the sentence that says the search is not `git grep`. No `foundations/` path. Exit 0.
  - `named\s+by\s+its\s+row`: hit in `task-cycle/plan/SKILL.md` only. Exit 0.
  - `Foundation\s+entries,\s+rows?`: hits in `task-cycle/plan/SKILL.md` and the test input `task-cycle/test_handoff_rows_check.py`, whose lines are the script's test handoffs, not a rule. No `foundations/` path. Exit 0.
  - `line\s+breaks\s+read\s+as\s+spaces`: hit in `elements/glossary/skill/decide_entry.md` only. Exit 0.
  - `xargs`: hits in the three changed files only. Exit 0.
  - `python -B elements/common/test_elements_pending_marker.py`: exit 0 (OK), the invariant `elements-pending-marker`.
- **What it showed:** no foundation file (`foundations/`) states the old rule or the bare row form. The search surfaces no place the return step must correct.

## Other places that state what changed

- None beyond the three changed files, as the whole-repository search above and the earlier rounds show. Nothing was changed in this step.

## Working copies

- none made in this step.

## Unread material

- none

## Searches not found or unclear

- none
