PASS 2511da815f1879a1ec7c526e8f00a51a6607aa5b

# Review of the return step's commits: `ad28275e..2511da81`

## Findings

### Critical

none

### Important

none

### Minor

1. `foundations/decisions.md:841`, *Verification* of WAY-12: the words "No invariant and no test checks
   what *Verification* holds beside the invariants" are wider than what is unchecked. A pair of
   examples also stands in *Verification* beside the invariants. This commit gives
   `test_new_decision_that_nothing_holds_is_an_error` the line for "The decision carries one where the
   boundary ...", so a test now checks that a decision that nothing holds carries a pair.
   `task-cycle/skill/return_step.md` has the step remove a part that a test holds from the pair and
   from the words for the unchecked part. The step removed it from the pair only.
   Why Minor: the same sentence then lists separately what is unchecked about a pair (what it is for,
   where a boundary asks for one, how it reads), so a reader can tell that the first words mean the
   words for the unchecked part and the absence of a description of tests. No part is left without a
   check or a mention.
   A narrower wording: "that *Verification* names the unchecked part in a few words and describes no
   test". In scope.
   Evidence: mutation M1 below; the text of the entry.

## The parts of WAY-12 against their checks (WAY-419)

I opened each test that the author's report gives.

- "A decision names in *Verification* the invariants derived from it ...":
  `test_invariant_added_that_its_decision_does_not_name_is_an_error` holds it (M3).
- "by that line the test is found": `test_new_decision_held_by_a_line_decision_passes` holds it (M2).
- "The decision carries one ..., where no invariant and no test holds the decision, also where the
  boundary is clear": `test_new_decision_that_nothing_holds_is_an_error` holds it (M1). The
  sentence of its input has a clear boundary. The two halves removed from the pair of WAY-12 said
  just this, so no part lost its only check.
- The number and the start of the sentence on the line `decision:`: the tests named in the author's
  report check a missing number, a missing decision, a missing quotation, and a quotation from no
  sentence, from the *Rationale* or from inside a sentence. They hold these parts.
- An invariant named there derives from the decision: *Verification* names it as unchecked, and the
  probe below confirms that the check passes a breach of it.
- Every other part of the first two paragraphs is named as unchecked. The third and fourth
  paragraphs are not altered by the change.
- WAY-419: its *Verification* says once that nothing checks any part. WAY-03: its binding sentences
  are not altered.

Three tests that hold a sentence of a decision gained a line `decision:`, which the request has to name
(WAY-03): `test_invariant_added_that_its_decision_does_not_name_is_an_error`,
`test_new_decision_held_by_a_line_decision_passes`,
`test_new_decision_that_nothing_holds_is_an_error`. No assertion changed. No invariant test changed.

The rows of *Settlements to record* stand in the places the author's report gives.

## Declined to judge

- WAY-114 has the meaning of "every other entry" accepted through the section for the human's
  decisions, while `task-cycle/skill/foundation_step.md` gives no mark to an entry that changes only
  in what it names as unchecked. Out of scope: row 7 of the task commands that rule and its place,
  the text gives its reason, and the range does not touch it.

## Checks

| Check | Result |
|---|---|
| `python -B elements/common/foundation_check.py` at `2511da81` | exit 0, `0 errors` |
| `python -B gate/run_tests.py elements/common` at `2511da81` | exit 0, 329 tests, 2 min 56 s |
| The three tests with a new line, run alone with `python -B -m unittest` | OK |
| M1: in `check_held` of `elements/common/foundation_check.py`, `key in named` replaced with `True` | `test_new_decision_that_nothing_holds_is_an_error` fails, the other two pass |
| M2: the same place replaced with `False` | `test_new_decision_held_by_a_line_decision_passes` fails, the other two pass |
| M3: in `check_linked`, `if name in named:` replaced with `if True:` | `test_invariant_added_that_its_decision_does_not_name_is_an_error` fails, the other two pass |
| Probe: `self.on_topic(DECISIONS + "\n" + self.decision("- **Verification:** invariants: save-round-trip."))`, an invariant that does not derive from `ABC-03` | `(0, '0 errors\n')`: unchecked, as WAY-12 says |
| Search of the tracked files for `tests:`, "names the tests" and "pair of examples" | no place outside WAY-12 states what this range altered; no instruction asks for the clause `tests:` |

Not run: the whole gate, which is the cycle's own run.

No check command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `elements/common/foundation_check.py`, `check_held` and `check_linked`: to see what the three tests hold.
- `elements/decisions/template.md`, "Verification"; `task-cycle/skill/return_step.md`;
  `task-cycle/skill/foundation_step.md`, the passage on marks: the rules the step follows and the
  places of the settlements.
- The diff of the whole change from `6f52d5af`, for WAY-12, WAY-03, the tests and `task-cycle/`: to see
  which binding sentences the change alters.

## Working copies

`.runs/review-return/` held a worktree of `2511da81` (`wt`), a script for the mutations, a copy of
`foundation_check.py` and two outputs. Removed, the worktree with `git worktree remove --force` and
`git worktree prune`.

## Unread material

none

## Searches not found or unclear

none
