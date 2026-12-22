# Return step report: decisions-name-unchecked-parts

## Status

done

## Commits and files

- `2511da81` Give each part of the rewritten sentences of WAY-12 its test or its mention

| File | Added | Removed |
|---|---|---|
| `elements/common/test_foundation_check.py` | 3 | 0 |
| `foundations/decisions.md` | 6 | 6 |

## What was compared and corrected

Compared with the files: WAY-12, WAY-419 and WAY-03 (written or changed); WAY-02, WAY-05, WAY-07, WAY-11, WAY-18, WAY-19, WAY-22, WAY-30, WAY-114, WAY-134, WAY-161, WAY-162, WAY-263, WAY-364, WAY-420 (named by the task or found earlier); WAY-36 and WAY-95; the part-map entries `decisions`, `task-cycle` and `elements-common`.

Corrected, in WAY-12 only:

1. Three parts of its rewritten sentences were held by tests that carried no line for them. Each of the three tests now carries a line `decision:` for that sentence. Only comment lines were added.
2. The unchecked part of *Verification* now also names that the boundary of a part asks for a pair.
3. Its pair of examples loses the two halves that a test now holds: that a decision nothing holds "carries a pair", and "a new decision ... states that and carries no pair".

The request names the three changed tests as tests that hold a sentence of a decision (WAY-03): `test_invariant_added_that_its_decision_does_not_name_is_an_error`, `test_new_decision_held_by_a_line_decision_passes`, `test_new_decision_that_nothing_holds_is_an_error`.

Observed and not changed: WAY-114 says a human accepts "every other entry" at the merge through the section for the human's decisions, while `foundation_step.md` now gives no mark to an entry that changes only in naming what is unchecked (WAY-03 here), with the reason that no meaning changes. Row 7 of the task sends that rule to the skill file, and the review of the fix passed it.

## Where the settlements went

| Row | Place |
|---|---|
| 1 | WAY-12 |
| 2 | WAY-12 |
| 3 | WAY-419 |
| 4 | `task-cycle/skill/return_step.md`, `task-cycle/review/SKILL.md` |
| 5 | `elements/decisions/template.md`, "Verification" |
| 6 | `elements/decisions/template.md`, "Verification" |
| 7 | `task-cycle/skill/foundation_step.md`, with the mark also named in `task-cycle/skill/request_template.md` |
| 8 | `task-cycle/review/SKILL.md`, `task-cycle/review/whole_change.md` |

The step writes no environment fact and no glossary entry: the change rests on no new source outside the product, and "unchecked" is used as a reader takes it (WAY-95). No invariant: no rule for one is set. No further choice binds after the merge that is not already written.

## Parts and their checks:

Tests stand in `elements/common/test_foundation_check.py`.

**WAY-12, first paragraph**

| Part | Invariant or test, or unchecked |
|---|---|
| *Verification* names the invariants derived from the decision, by their identifiers, where they exist | `test_invariant_added_that_its_decision_does_not_name_is_an_error` |
| an invariant named there derives from the decision | unchecked, named |
| it names in a few words the part that nothing checks | unchecked, named ("what *Verification* holds beside the invariants") |
| it does not describe what its tests check | unchecked, named (the same words) |
| each test that holds a sentence carries a line `decision:` | unchecked, named |
| the line gives the number of the decision | `test_decision_line_naming_no_decision_fails`, `test_decision_line_without_number_fails` |
| the line gives the start of the sentence | `test_decision_line_quoting_no_sentence_fails`, `..._quoting_only_rationale_fails`, `..._quoting_inside_a_sentence_fails`, `..._without_quotation_fails`, `test_a_full_stop_inside_a_quoted_string_ends_no_sentence` |
| by that line the test is found | `test_new_decision_held_by_a_line_decision_passes` |
| the decision keeps its rationale and rejected options whole | unchecked, named |

**WAY-12, second paragraph**

| Part | Invariant or test, or unchecked |
|---|---|
| a pair is a complying and a violating change, only for an unchecked part, and an agent compares with it | unchecked, named ("what a pair of examples is for ... and how it reads") |
| the decision carries one where the boundary of such a part is unclear | unchecked, named |
| it carries one where nothing holds the decision, also with a clear boundary | `test_new_decision_that_nothing_holds_is_an_error` (a change that adds or alters the sentences; an older decision is only listed, as the third paragraph gives) |
| the violating example keeps the entry and changes the code | unchecked, named ("how it reads") |

The third and fourth paragraphs of WAY-12 are not written or altered.

**WAY-419**, all three binding sentences: unchecked; its *Verification* says so for the whole decision.

**WAY-03**: no binding sentence written or altered.

No part had an invariant taken away.

## Checks

| Command | Exit code | Note |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | `0 errors`, on `2511da81` |
| `python -B gate/run_tests.py elements/common` | 0 | 329 tests, on the content of `2511da81` |

Not run: the whole gate (the handoff forbids it); the other test directories. This step changes only the decision log and comment lines of one test file.

## Other places that state what changed

Searched for what this step altered (the unchecked part and the examples of WAY-12, the lines of three tests): no other place states them.

## Reaches beyond the handoff

WAY-36 and WAY-95 of `foundations/decisions.md`, for the choices and words the step may write.

## Working copies

`.runs/author/` held an edit script, an extract of the foundation and a test output. Removed.

## Unread material

none

## Searches not found or unclear

none
