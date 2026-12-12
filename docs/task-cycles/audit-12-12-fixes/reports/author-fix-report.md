# Report of the one author, the fix of the review's findings — audit-12-12-fixes

**Status:** done

All three Minor findings of `reports/review-whole-findings.md` are fixed; none is contested.

## Files and commits

Fix range `5306a5fd..a1f46f4c`, one commit.

- `a1f46f4c` — Point the recording of a slice returned too large to the record's form, keep a fall
  within one repository in WAY-339 and correct a stale comment.

| File | Added | Removed | Finding |
|---|---|---|---|
| `task-cycle/skill/SKILL.md` | 3 | 1 | 1 |
| `foundations/decisions.md` (WAY-339) | 2 | 2 | 2 |
| `process-audit/version_analysis.py` (comment only) | 3 | 1 | 3 |

## The findings

1. **Fixed.** `task-cycle/skill/SKILL.md`, the paragraph on a slice that proves too large: "Record it
   under *Slices returned too large*, as `task-cycle/record_template.md` gives it, a sub-item of its
   own where a slice of the cycle was returned too large before, that slice rewritten as a sub-item
   too, as the template gives it." Check: the form the sentence asks for, two sub-items with nothing
   beside the colon, reads as 2 by `read_too_large`; the form the finding warns of, the second slice
   appended under the first, reads as 1.
2. **Fixed.** The binding sentence of WAY-339 now reads "Only the cost, the total time of a gate run
   and the context and cache measures stand apart for each repository wherever shown, so no median or
   fall of them joins two products' cycles." A fall of one repository set against another joins two
   products' cycles, so the sentence now forbids it. The entry stays at 600 words: "or fall" is paid
   for by "the context and cache measures" for "the measures of context and cache use". Its start is
   unchanged, so the lines `decision:` that quote it hold. Check: `foundation_check.py`, 0 errors;
   the tests named by the finding already hold the clause.
3. **Fixed.** The comment of `NO_MEASURE` now says that the cell stands for a repository on a version
   in a series of the mechanism measures and for a version in a series of the gate times.

## Entry written

- **WAY-339** — stays `row 4`; the row's clause on the fall is now in the binding part.
  - EN: The audit shows the measures of context and cache use apart for each repository, as it does
    the cost and the total gate time, so that no median and no fall joins two products.
  - PL: Audyt pokazuje miary kontekstu i cache osobno dla każdego repozytorium, tak jak koszt i
    łączny czas bramki, więc żadna mediana ani żaden spadek nie łączy dwóch produktów.

No pair of examples was added. No test was changed.

## Checks

| Command | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B -m unittest discover -s agent-instructions -p "test_*.py"` (lint, format, size, instruction files among them) | exit 0, 53 tests, OK |
| `python -B -m unittest discover -s process-audit -p "test_series_summary.py"` | exit 0, 66 tests, OK |
| `python -B gate/run_tests.py task-cycle` | exit 0, 642 tests, OK, 2 skipped (POSIX only) |

Not run: the whole gate (left to the orchestrator or CI), and the whole `process-audit` directory
again, since the one change of its code is a comment. The word count of WAY-339's binding sentences,
taken as runs of characters between spaces: 600. No command ran longer than 15 minutes. The exit
codes of the last three rows are those of a second run on `a1f46f4c`, each command run unpiped.

## Own-work check (WAY-164)

- Requirement most likely unmet: finding 1, that an orchestrator following the instruction records a
  second slice in a form that the count reads as two.
- Check: the two records written out and given to `read_too_large`.
- Result: rewritten as sub-items, 2; the second appended under the first, 1. The instruction now asks
  for the former; nothing checks mechanically that the orchestrator follows it, as answer A2 leaves
  the form of the field unchecked.

## Choices

| Choice | Rejected | Cost if wrong |
|---|---|---|
| Finding 2: "no median or fall of them joins two products' cycles", paid for by the shorter name of the measures | a clause naming "the same repository" outright, which does not fit the 600 words without dropping "wherever shown" or "of them", each of which narrows or widens the rule | wording |
| Finding 1: the sentence follows its twin for a discarded attempt, with no decision number beside it | citing WAY-405, which rules the discarded attempt alone | wording |

## Walk

None: a fix repeats no walk (WAY-406).

## Working copies

none

## Other places that state what changed

Searched: "too large" in `task-cycle`, `elements` and `project-level`; "proves too large", "returned
too large", "returns the same way", "Record it under"; "measures of context and cache use stand",
"context and cache measures", "no median ... of them", "the one row of a version" over the tracked
files.

- Changed: none beyond the three places of the findings.
- Found and left, since they still hold: the *Verification* and *Rationale* of WAY-339; the reading
  of `task-cycle/plan/too_large.md`, which records nothing.
- Named only: none.

## Defects left uncorrected

none

## Unread material

none

## Searches not found or unclear

none
