# Fix report — findings of the review of the whole change

**Status:** done

## Commit (fix range `27cb527f..0267145c`)

- `0267145c` Restore the dropped contracts and bring a product's exemplars to the rule of comments

| File | + | - |
|---|---|---|
| `guidelines/testing.md` | 2 | 3 |
| `product-guidelines/coding/settle.md` | 5 | 3 |
| `product-guidelines/coding/task_document.md` | 2 | 1 |
| `task-cycle/cycle_measures.py` | 3 | 11 |
| `task-cycle/gate_times.py` | 4 | 4 |
| `task-cycle/remove_merged_worktrees.py` | 5 | 5 |

No foundation entry changed.

## Findings

| Finding | Verdict | How | Check that shows it |
|---|---|---|---|
| I-1 | fixed | The description of `gate_times.py` says again that a file whose time cannot be counts for nothing, also where it cannot be deleted | read against `count_others`, which skips a malformed file itself; `task-cycle` tests, the one of an undeletable malformed file among them |
| I-2 | fixed | The description of `remove_merged_worktrees.py` says a cycle's directory is one on a `task/` branch, or on another branch holding `.runs/task-cycles/`, or a copy of a base | read against `Cleanup.describe_owner`, which reads the record only where `entry.branch` is set, and `WAY-375` |
| I-3 | fixed | `settle.md` has the human told that the task adopting the rule brings the comments of each exemplar to it, and its weak point now says older comments outside the exemplars stay; `task_document.md` puts that work into *To do*, an exemplar the task designates included | read against `WAY-423` ("the exemplar of a kind meets it") |
| M-1 | fixed | `settle.md`: "gets no doc comment" | read against the bullet of the template |
| M-2 | fixed | The paragraph of `guidelines/testing.md` names the registry as such data and `WAY-350` as what settles it, with no restatement and no script | read |
| M-3 | fixed | The three label comments of `cycle_measures.py` removed | AST check |
| M-4 | fixed | "sessions of both tools may be named together" | read |

For I-3 I did not take the reviewer's second way, recording which exemplars do not yet meet the rule: `WAY-423` says the exemplar of a kind meets it, so a recorded exception would go against the entry. A product that wants one departs by a decision (`WAY-173`). Cost if wrong: a task adopting the rule in a product with many kinds is larger.

## Trimmed descriptions touched, compared with the code

- `gate_times.py`: the two points of I-1; the rest of the paragraph on the registry agrees with `prepare` and `count_others`.
- `remove_merged_worktrees.py`: the point of I-2.
- `cycle_measures.py`: compared sentence by sentence with the base text; the point of M-4 was the only change of meaning I found. The sentence "Each one is an agent of its own" was dropped in the trim and follows from the table of agents, so it stays out.

## Checks

| Command | Exit |
|---|---|
| `ruff check --ignore-noqa .` and `ruff format --check .` | 0 |
| `python -B gate/run_tests.py task-cycle` (642 tests, 2 skipped; run again after the last rewrap of `gate_times.py`) | 0 |
| `python -B gate/run_tests.py agent-instructions` (53 tests) | 0 |
| `python -B gate/run_tests.py product-guidelines` (14 tests) | 0 |
| `python -B elements/common/foundation_check.py` | 0 |
| `python -B instruction-files/check_instructions.py` | 0 |
| `reports/author-ast-equality.py`: the seven Python files equal the base once docstrings are removed | 0 |

`agent-instructions` and `product-guidelines` ran before the last rewrap of a paragraph of `gate_times.py`; the linter, the formatter and `task-cycle` ran after it. The whole gate was not run. No check ran longer than 15 minutes.

**Own-work check:** the requirement most at risk is that the trimmed descriptions keep the contracts of the code; checked as the section above gives.

## Other places that state what changed

Searched with `git ls-files -z | xargs -0 rg -U` for the condition of the cycle record, "of both tools", "counts for nothing", "comment above" and `WAY-423`. Found no further place that states the old text of a point I altered: `WAY-375`, `WAY-350`, the invariant and the comments of `test_gate_times.py` already agree with the restored wording. `product-guidelines/coding/hand_back.md` and `recognize.md` state only that the rule is adopted or departed from, which stays true.

**Defects left uncorrected:** none met.

## Reach beyond the dispatch

none

## Working copies

`.runs/author/` held a copy of the AST check, extracts of the descriptions and a test log; removed by its full path.

## Unread material

none

## Searches not found or unclear

none
