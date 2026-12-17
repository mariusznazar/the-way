# Fix report: Minor findings of the review of the whole change

- **Status:** done
- **Commit:** `8c797a67` (on reviewed head `8315a4a5`)

## Findings

- **M1 — fixed.** `project-level/lead/skill/SKILL.md`, opening paragraph: after "do not recheck ready dependent documents; the task cycle checks and adapts sources at its own start" now stands "Where you nevertheless see that a merge changed what a ready document stands on, step 1 gives what to do." The rule of not rechecking stays; the paragraph is rewrapped. Shown by `git diff 8315a4a5 8c797a67 -- project-level/lead/skill/SKILL.md`.
- **M3 — fixed.** Rewrapped the named lines in `foundations/decisions.md` (*Rejected* of WAY-153), `project-level/task_line.md`, `project-level/task/skill/draft.md` and `foundations/part_map.md`; words unchanged. Check: `git diff cfe0e8e6 -U0 | grep -E '^\+' | awk 'length>104'` shows only the heading of WAY-425 and a line inside the fenced forms of the plan template, neither of which wraps.
- **M4 — fixed.** `project-level/plan/template.md`, "Change log": the sentence on `return on condition` now gives its reason, "so that one search of the plan finds the words not yet carried out with no reading of the growing log". `lead/skill/SKILL.md` refers to the item the template gives and was left as it was.

## Files changed (added / removed)

| File | + | - |
|---|---|---|
| foundations/decisions.md | 3 | 2 |
| foundations/part_map.md | 2 | 3 |
| project-level/lead/skill/SKILL.md | 5 | 4 |
| project-level/plan/template.md | 2 | 1 |
| project-level/task/skill/draft.md | 4 | 4 |
| project-level/task_line.md | 6 | 5 |

## Checks (on `8c797a67`)

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors"
- `python -B gate/run_tests.py project-level` — exit 0, 302 tests
- `python -B gate/run_tests.py elements/common` — exit 0, 317 tests
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests
- `task-cycle` and `gate` test directories and the whole gate: not run; the fix touches no file under them.

No command ran longer than 15 minutes.

## Own-work check

Requirement most likely unmet: M1's clause could read as a new duty to recheck after a merge, against the sentence before it. Check: read the paragraph after the edit; the clause speaks only of a change the orchestrator happens to see and sends him to step 1, which gives asking the human.

## Other places that state what changed

M1: searched for "recheck" near "ready", "dependent" and "merge", and for "after a merge", over `git ls-files` without `docs/`; the rule of not rechecking stands only at `project-level/lead/skill/SKILL.md:12`, changed here. M3 and M4 alter nothing another file states.

## Defects left uncorrected

none

## Reach beyond the dispatch

`task-cycle/change/fix.md`, as `SKILL.md` of the method gives for a fix.

## Working copies

`.runs/author/` held two edit scripts and a test log; removed whole.

## Unread material

none

## Searches not found or unclear

none
