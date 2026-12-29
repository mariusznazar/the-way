# Fix report - full-run-in-ci, fix 1

**Status:** done

## Findings

**1. Two sentences of the block lost their subject or their condition - fixed.**
`installation/install.py` (`product_guidance`) now reads "Then no full run is required on the machine where the change is made. Where that CI run gives no result within 30 minutes of the push, ...". The same words are in `BLOCK` and in two fragments of `test_guidance_names_no_commit_and_covers_the_product_rules`. The row `AGENTS.md` of `installation/README.md` repeated both, so it now says "no full run is then required" and "Where that CI run gives no result". The words differ from the task's on the orchestrator's decision in the handoff.

**2. WAY-16 did not say how "whoever makes the change runs the command" stands to WAY-160 - fixed.**
WAY-16 has a new paragraph of one sentence: "In a task cycle the orchestrator runs the command where CI does not run or gives no result (WAY-160)." No row of the task gives this sentence, so:

- WAY-16 is now marked `the cycle's` (before the fix: `row 1`, `row 2`). en: In a task cycle the orchestrator makes the run where CI does not run or gives no result. pl: W cyklu zadania przebieg puszcza orkiestrator, gdy CI się nie uruchamia albo nie daje wyniku.
- *Verification* gains "No invariant and no test checks which agent of a task cycle runs the command."
- *Rejected* gains "What was weighed for which agent of a task cycle runs the command is `unknown`."

## Files and commit

Commit `14f71f9a` "Name the CI run in a product's guidance and the cycle's runner in WAY-16".

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 7 | 2 |
| `installation/README.md` | 1 | 1 |
| `installation/install.py` | 2 | 2 |
| `installation/test_install.py` | 5 | 4 |

## Checks

- Test first: `python -B -m unittest test_install.InstallTest.test_guidance_names_no_commit_and_covers_the_product_rules`, from `installation/`, new expected texts and old code: exit 1, the first new fragment not found. The expected values changed because of finding 1.
- `python -B gate/run_tests.py installation`: exit 0, 74 tests, 342 s.
- `python -B gate/run_tests.py agent-instructions` (linter, formatter and size on the changed Python files): exit 0, 53 tests.
- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- Dash search on the commit's added lines: none.
- Not run: the full run, and the other test directories (`elements/common` reads nothing the fix changes beyond what the foundation check covers).

## Other places that state what changed

Searched by the two old sentences' words ("No full run is required", "no full run is required", "Where it gives no result", "Where that run gives no result") through the block, its expected texts and the README row; all changed. For the cycle's runner, WAY-160 and `task-cycle/skill/SKILL.md` step 10 already give the run to the orchestrator and are unchanged.

## Defects left uncorrected

none

## Own-work check

Requirement: finding 1 asks for the smallest change of wording with the meaning unchanged. Check: the diff of `install.py` in the commit. It adds "Then" and replaces "it" with "that CI run", and nothing else.

## Walk

The fix of a review's findings reports no walk.

## Reaches beyond the dispatch

`task-cycle/change/fix.md`, which the method names for this variant.

## Working copies

`.runs/author/` held an edit script and two logs, no copy of the repository. All removed, the directory too.

## Unread material

none. In this turn `installation/install.py`, `installation/test_install.py` and `installation/README.md` were read whole, which the first report named as not done then. Of `foundations/decisions.md`, the entry WAY-16 and the passages of its diff.

## Searches not found or unclear

none
