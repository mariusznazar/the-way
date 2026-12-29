PASS 14f71f9ac11385acf129035f32415baa7e484e13

# Review of fix 1 - full-run-in-ci

Range `b04e0087..14f71f9a`, one commit. The findings file holds two Minor findings and no blocking one.

## Findings of the findings file

1. Two sentences of the block lost their subject or their condition: **fixed**. `installation/install.py:222-223` now reads "Then no full run is required on the machine where the change is made. Where that CI run gives no result within 30 minutes of the push". "Then" ties the first sentence to the CI run before it, and the second names the run. `BLOCK` and the two fragments in `installation/test_install.py` and the row `AGENTS.md` of `installation/README.md` carry the same change. A search for the old wording over the tracked files finds no place left. The two sentences no longer match the task word for word. The dispatch says that the day advisor agreed to the rewording for the human, and that the human has not confirmed it.
2. WAY-16 did not say how it stands to WAY-160: **fixed**. The new paragraph says that in a task cycle the orchestrator runs the command where CI does not run or gives no result (WAY-160). It agrees with the binding sentences of WAY-160, which give the gate's run on the cycle's own system to the orchestrator alone.

## Critical

none

## Important

none

## Minor

none

## What the fix changed besides

- The new binding sentence of WAY-16 has no test. *Verification* names it as unchecked ("No invariant and no test checks which agent of a task cycle runs the command"), so WAY-419 gives no finding. Its boundary is clear, so WAY-12 asks for no pair of examples.
- *Rejected* takes `unknown` for the cycle's own sentence, as WAY-428 gives, and keeps the ways of the other sentences.
- The changed expected texts of the test have their cause in finding 1, and no assertion is weakened. No code is made for a test. No invariant test changed.
- `installation/install.py` is a trust boundary; the fix changes only literal text there, and nothing new reads input.

## Declined to judge

none

## Checks

- `git rev-parse HEAD`: `14f71f9ac11385acf129035f32415baa7e484e13`, the head given.
- `python -B -m unittest -k guidance -k earlier_pin -k warning test_install test_styleguide_installation`, from `installation/`: OK, 5 tests, 19 s.
- `python -B -m unittest discover -s agent-instructions -p "test_[lfs]*_invariant.py"` (linter, formatter, size): OK, 9 tests.
- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py`: 0 errors, 0 warnings.
- Dash search over the added lines of the range: no hit.
- Not run: the full run of the tests, as the dispatch gives, and the whole `installation` directory on this head, which the fix report gives as exit 0 with 74 tests.
- No command ran longer than 15 minutes.

## Reaches beyond the dispatch

`task-cycle/review/fix.md`, which the method names. WAY-12, WAY-160, WAY-419 and WAY-428, read whole in the review of the whole change, were used again to judge the new sentence of WAY-16.

## Working copies

none made; `.runs/review-whole/` does not exist.

## Unread material:

none

## Searches not found or unclear:

none
