# Fix report: the findings of the review of the whole change

**Status:** done

## Commit (range starts at b2ca6b4e, not pushed)

- fd2bc352 Count no checks on the record, and test two rules of the unread material sections

Files (added, removed): `task-cycle/skill/SKILL.md` 1, 1; `task-cycle/skill/request_template.md` 1, 1; `task-cycle/test_unread_material_check.py` 15, 1.

## Findings

**M1, fixed.** `SKILL.md` step 12 and `request_template.md` "Write, check, publish" now say "the runs of the checks on the record", with no count. Step 7 of "The record before it is committed" stays, since it speaks of the copy alone. Check: the search for `three\s+(checks|runs)|runs\s+of\s+the\s+three` across line breaks finds that step and an unrelated sentence of `foundations/decisions.md` (three runs of a model).

**M2, fixed.** The comment that named the task document is replaced by the line `decision: WAY-442` that quotes the sentence the expected value follows from. Check: the foundation check, 0 errors.

**M3, fixed.** Two tests added, each with its source in the description of the script: lines above the first label under a heading that names unread material alone, and a bare bold label inside a paragraph. The script is unchanged. Probe: each replacement made in `task-cycle/unread_material_check.py`, the test file run, the script put back:

| Replacement | Result |
|---|---|
| `end = first` by `continue` | exit 1, 1 failure |
| the condition `if bare and not remarks_check.opens_paragraph(lines, fenced, index):` by `if False:` | exit 1, 1 failure |

The code already had both behaviours, so each test was seen failing against its replacement, not before the code.

## Checks

| Command | Exit |
|---|---|
| `python -B -m unittest task-cycle/test_unread_material_check.py` | 0, 19 tests |
| `python -B -m unittest task-cycle/test_request_check.py` | 0, 76 tests |
| `python -B gate/run_tests.py product-guidelines` | 0, 14 tests |
| `python -B gate/run_tests.py agent-instructions` | 0, 53 tests |
| `python -B elements/common/foundation_check.py` | 0 errors |
| `ruff format --check --config ruff.toml task-cycle` | 0 |

The full gate was not run; CI runs it.

## Own-work check

Requirement most likely missed: every place that states the count the change alters (M1). Check: the search above, across line breaks, over the tracked files outside `docs/`. No other place counts the checks on the record.

The-way has no walk. The fix changes no script that reads records, and a fix repeats no real run.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The two sentences of M1 give no count | "four checks" | the reader takes the list of checks from `request_template.md`, *Checks* |

## Working copies

`.runs/author/` of the worktree held the edit script and the probe script. It was removed. No git worktree was made.

## Other places that state what changed

The count of checks on the record, searched as above: changed in the two places of M1; step 7 left, as it holds.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none
