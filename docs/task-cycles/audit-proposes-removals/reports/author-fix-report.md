# Report - the fix of the review's findings

**Status:** done

Range `826cf35a..cdb2053b`, one commit `cdb2053b`. File: `process-audit/SKILL.md`, +18 -17, most of it one
paragraph wrapped anew.

## Findings

- **M1, fixed.** The conditions under "Propose the candidate only where each of these holds" now open with
  "The activity itself leaves its result in the cycle's record." The closing sentence of point 5 lists its
  own three reasons, and this is none of them, so such an activity is not named there. Check: the
  list read against the first paragraph of WAY-435; both conditions stand.
- **M2, fixed.** The two sentences now read "In points 1-4, before the question, name from the rows ..."
  and "Where the rows of points 1-4 show nothing to change, ...". The two em dashes of the first became
  hyphens, since the sentence is altered. Check: the diff of the paragraph; no other sentence of it changed.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, `0 errors` |
| `python -B agent-instructions/skill_entry_points.py --write` | 0, `entry points are current` |
| `python -B gate/run_tests.py agent-instructions` | 0, 53 tests |
| the added lines of the fix searched for a dash | none |

Not run: the tests of `process-audit`, since the fix changes no Python file, and the full gate, as the
handoff says. Own-work check: the requirement most at risk was a general sentence still reaching point 5;
the check was a reading of the whole paragraph, and what still speaks of every matter there (the order,
the critic, the three outcomes) fits point 5 too.

**Other places that state what changed:** searched `rows\s+show\s+nothing` and `itself\s+leaves` over the
files git lists; WAY-435 states the condition of M1 and stays as it is. No other place.

**Defects left uncorrected:** none

**Unread material:** none

**Searches not found or unclear:** none

**Reaches beyond the dispatch:** none

**Choices:** none beyond the wording above.

**Working copies:** `.runs/author/` held the script of the edit; removed.
