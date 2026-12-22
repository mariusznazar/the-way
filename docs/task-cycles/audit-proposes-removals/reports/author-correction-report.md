# Report - correction 1

**Status:** done

Range `0759e017..a2a6b133`, one commit `a2a6b133`.

| File | Added | Removed |
|---|---|---|
| `process-audit/SKILL.md` | 14 | 12 |
| `foundations/decisions.md` | 17 | 11 |
| `.claude/skills/the-way-audit-process/SKILL.md`, generated | 1 | 1 |
| `.agents/skills/the-way-audit-process/SKILL.md`, generated | 1 | 1 |

## Remarks

- **Item 2 of "Fix or let through", made.** Step 2 of the skill now gives one measure for both: "A cycle, or
  a comparison before and after a fix, is new where the earlier count lacks it." The term "newly fixed" is
  gone. Point 4 shows each series that holds a new cycle or a new comparison, and of its comparisons the
  new ones. It says how to find them in every series without reading each. The description in the header
  now says "what is new in the versions of the process".
- Items 1 and 3 (let through) and 4-14 (accepted): nothing changed.

## Foundation

- **WAY-436** (changed), marked `the cycle's`: question, binding sentences, pair, *Rationale* and
  *Rejected*.
  - EN: The session shows each series that holds a cycle or a comparison of a fix which the earlier audit's
    count lacks, and each such comparison, and names the other series in one sentence.
  - PL: Sesja pokazuje każdą serię, w której jest cykl albo porównanie poprawki, jakiego nie było w liczeniu
    poprzedniego audytu, i każde takie porównanie, a pozostałe serie nazywa jednym zdaniem.
  - Pair: "complies: the count gives every series, and the session shows the two that hold a cycle the
    earlier count lacks and names the rest in one sentence; an issue was fixed before the earlier audit, its
    comparison first stands in the new count, and the session shows it; violates: the session goes through
    every series of the count, those with nothing new included; the count leaves out a series because it
    holds nothing new; the session passes over a new comparison because its issue was fixed before the
    earlier audit or its series got no cycle."
- Compared, with no mismatch: WAY-339, WAY-417, WAY-120, WAY-435, the part map entry `process-audit`, the
  invariant `skill-entry-points`. Row 5 of *Settlements to record* stays in `process-audit/SKILL.md`, now
  with the departure from point 8 that the remarks accept.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, `0 errors` |
| `python -B agent-instructions/skill_entry_points.py --write` | 0; wrote the two entry points, then `entry points are current` |
| `python -B gate/run_tests.py agent-instructions` | 0, 53 tests |
| the added lines searched for a dash | one, the heading of WAY-436, a form |

Not run: the tests of `process-audit`, since no Python file changed, and the full gate, as the handoff says.

**Own-work check.** Requirement: a comparison that the earlier count lacks is shown, whenever its issue was
fixed. Check: `python -B author-correction-probe.py` (beside this report) applies the measure to the real
counts.

| Counts | New comparisons | Of them for issues already fixed in the earlier count |
|---|---|---|
| 2026-12-05 to 2026-12-12 | 24 | 6: 3 of the gate times, 3 of the cost |
| 2026-12-12 to 2026-12-19 | 16 | 0 |

The old wording passed over those 6. The three of the gate times are those of M3; the three of the cost are
beyond it.

My first wording always looked for a comparison by its *Repository* too. It gave 94 new comparisons
between 2026-12-12 and 2026-12-19, since the tables of the mechanism measures gained that column between
the two counts. The skill now uses the column only where both counts have it.

**Other places that state what changed:** searched `newly fixed`, `new cycle`, `since the earlier audit`,
`got a cycle`, `with a new cycle` over the files git lists. Changed: steps 2 and 3 and the header of the
skill, its two entry points, WAY-436. Left: *Rejected* of WAY-436, which names the old limit as rejected.

**Defects left uncorrected:** none

**Reaches beyond the dispatch:** `process-audit/series_summary.py`, for what a row of a comparison holds; the
counts under the key `audit_results`, for the probe; M3 in `reports/review-whole-report.md`, which the
handoff names.

**Unread material:** none

**Searches not found or unclear:** none

**Choices**

- A new comparison is shown also where its series got no new cycle, with the image of the series. Rejected:
  only in series with a new cycle, since the remark says "zawsze" and the omission would be silent there too.
  Cost if wrong: one clause.
- A series is told by its kind and the version it begins at. Rejected: by its number, which can shift and hide
  a comparison. Cost if wrong: one clause.
- A comparison that the earlier count already held is not shown again when later cycles change its figures.
  This follows from the measure in the remark; the *Rationale* of WAY-436 names it as the price.

**Working copies:** `.runs/author/` held the scripts of the edits, the probe and a test output; removed. The
probe is kept beside this report.
