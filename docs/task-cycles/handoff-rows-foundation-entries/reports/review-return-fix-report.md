PASS 7bf76b70325eea3071ffd17c756f694d470e4cc7

# Review of the fix, `814998b2..7bf76b70`

## Findings of the findings file

**1. `planning.md` still states the warning more broadly than the corrected WAY-429 — fixed.**
`task-cycle/skill/planning.md:64-65` now says the script warns of each line of either block "that counts for
a row the section names and has nothing after its words but dashes". That carries both qualifications of
WAY-429 (`foundations/decisions.md:7134-7136`) and agrees with the head of the script
(`task-cycle/handoff_rows_check.py:54`). The probe of the first review (`reports/review-return-probe/`)
showed this behaviour, and the script is unchanged since.

## New findings in the fix

### Critical

none

### Important

none

### Minor

none

The fix also qualified the *Verification* of WAY-429 ("a line of a named row"), which answers the Minor
finding of my first review as to the row. The clause still does not mention dashes; it summarises what the
tests hold and misleads no one. The rest of the change to that field only moves line breaks.

## Notes outside the fix diff

- Minor, does not reopen the review: `task-cycle/skill/planning.md:63-64` says the script "ends a line of the
  second block with the identifier that begins the row's cell *Entry*". The script does so only for a line it
  writes. The author reports this too. The effect is slight: a line already in the handoff without its
  identifier is warned of by the same run.

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `git rev-parse HEAD` | `7bf76b70`, the head of the range |
| `git diff --check 814998b2..7bf76b70` | nothing reported |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | exit 0, 61 tests |
| repeated search: `git grep -i` for "after its words", "after whose words", "after their words", "warns of a line", "warning for each line" | no other place states which lines are warned of without the qualification of the row, save the docstring of `unidentified`, whose next clause names the rows of each section |

Not run: the whole gate, left to CI; the probe again, since the script did not change. No check ran longer
than 15 minutes.

## Reaches beyond the dispatch

none

## Working copies

none made.

**Unread material:** none

**Searches not found or unclear:** none
