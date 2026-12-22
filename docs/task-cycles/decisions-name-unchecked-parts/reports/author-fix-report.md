# Fix report: decisions-name-unchecked-parts

## Status

done

## Commits and files

- `ad28275e` Hold what a line decision: gives by the tests that refuse a wrong one

| File | Added | Removed |
|---|---|---|
| `elements/common/test_foundation_check.py` | 7 | 0 |
| `foundations/decisions.md` | 9 | 10 |
| `task-cycle/skill/foundation_step.md` | 1 | 0 |

## Findings

### Important 1: fixed

Seven tests that refuse a wrong line now carry `decision: WAY-12 "A test that holds a sentence of a decision carries beside it a line"`:

- `test_decision_line_quoting_no_sentence_fails`
- `test_decision_line_quoting_only_rationale_fails`
- `test_decision_line_quoting_inside_a_sentence_fails`
- `test_a_full_stop_inside_a_quoted_string_ends_no_sentence`
- `test_decision_line_without_quotation_fails`
- `test_decision_line_naming_no_decision_fails`
- `test_decision_line_without_number_fails`

Only comment lines were added; no assertion changed. The request names these tests as tests that hold a sentence of a decision and whose line the change adds (WAY-03).

Check: the reviewer's probe in a worktree of the fixed files gives 10 failures of 329 (`reports/author-fix-probe-output.txt`). Among them are now the lined tests for no sentence, only the rationale, inside a sentence, the full stop in a quoted string and no quotation. The two lined tests on the number do not fail under this probe, since it returns after the point where they refuse.

Not lined: the tests of fewer than three words and of text after the quotation (the form of the line, which WAY-02 gives), of a suffixed or withdrawn number, and of a stale line.

My first report said that each part of the old descriptions had a test with a line `decision:`. That was wrong for this part.

### Important 2: fixed

The *Verification* of WAY-12 now names as unchecked "that an invariant named there derives from the decision". The violating example about such an invariant now belongs to the part the pair is for.

### Minor 1: fixed

`foundation_step.md` gives the reason after "takes no mark": such a change alters no meaning of the entry, which is what a human accepts (WAY-114).

### Minor 2: fixed

"much of what" is now "part of what" in the *Rejected* of WAY-12.

### Minor 3: fixed

The complying example no longer holds "a decision with a derived invariant names it after `invariants:`".

## Checks

| Command | Exit code | Note |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | `0 errors`, on `ad28275e` |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests, on the content of `ad28275e`; 462 s |
| `python -B gate/run_tests.py task-cycle` | 0 | 649 tests, 2 skipped, on `ad28275e` |
| the reviewer's line-check probe, then `python -B gate/run_tests.py elements/common` | 1 | expected: 10 failures |

Not run: the whole gate (the handoff forbids it), and the reviewer's invariant probe, since the fix only names that part as unchecked and changes no script.

## Other places that state what changed

Searched for what the fix altered: the unchecked part of WAY-12, its complying example, the sentence on an entry with no mark. `request_template.md` points to `foundation_step.md` for that mark and needs no change. No other place found.

## Defects left uncorrected

none

## Reaches beyond the handoff

`check_decision_line` in `elements/common/foundation_check.py` and its tests, to choose the tests that hold the part.

## Working copies

`.runs/author/probe` (a worktree) and the edit script and test outputs in `.runs/author/`. All removed; the probe's output is kept in `reports/`.

## Unread material

The review report `review-whole-report.md`: not read; the findings file holds the findings.

## Searches not found or unclear

none
