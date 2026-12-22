# Report - the return step

**Status:** done

Range `cdb2053b..b45ad53f`, one commit `b45ad53f`. File: `foundations/decisions.md`, +2 -2.

## Return step

- **Foundation compared with the change:** WAY-435, WAY-436 and WAY-339 (written or changed); WAY-330,
  WAY-120 and WAY-113 (named by the task); WAY-417, WAY-404, WAY-405, WAY-416, WAY-130 and WAY-131 (found by
  the search); the invariant `skill-entry-points`; the entries `process-audit` and `agent-instructions`
  of the part map. One mismatch, in WAY-120: its complying example had the audit send the critic "the rows
  they rest on", while a proposal to remove an activity rests on lines of the records. The example now
  says "the rows or the lines of the records they rest on". Its binding sentences are unchanged. The rest
  holds.
- **Decisions written or changed:** WAY-435, WAY-436, WAY-339 (foundation step), WAY-120 (this step, an
  example alone)
- **Invariants written or changed:** none
- **Environment facts:** none; the change rests on no source outside the product
- **Glossary terms:** none. "Activity" is defined in WAY-435 and in the skill, and I found no sentence
  that a reader who takes the ordinary meaning would read wrongly (WAY-95).
- **Part-map changes:** none
- **Projected entries written whole or in part:** none
- **Rows of *Settlements to record* written:** 1 WAY-435; 2 WAY-435; 3, 4, 5 and 6
  `process-audit/SKILL.md`
- **Choices that bind after the merge:** they stand in `process-audit/SKILL.md`, as my first report lists
  them; none is left without a place.
- **Pairs of examples and tests:** no test holds a sentence of WAY-435 or WAY-436, so both pairs stay.

WAY-120, mark `the cycle's`:
- EN: The audit gives its critic each recommendation with what it rests on, rows of the count or lines of
  the records.
- PL: Audyt daje krytykowi każdą rekomendację z tym, na czym się opiera: wierszami liczenia albo wierszami
  zapisów cykli.

## Checks

| Command | Exit code and result |
|---|---|
| `python -B elements/common/foundation_check.py` | 0, `0 errors` |
| `python -B agent-instructions/skill_entry_points.py --write` | 0, `entry points are current` |

Not run: the full gate, as the handoff says, and the tests of the directories, since this step changes one
example in a decision. Own-work check: the requirement most at risk was a place left saying the old thing;
the search below found one, now corrected.

**Other places that state what changed:** searched with any whitespace between the words, over the files
git lists: `rows they rest`, `new cycle`, `newly fixed`, `earlier count`, `earlier audit`,
`activities of the`, `records of the cycles`, `session of the audit`, `audit reads`, `audit proposes`,
`audit opens`. Changed: the example of WAY-120. The other hits hold.

**Reaches beyond the dispatch:** none

**Unread material:** none

**Searches not found or unclear:** none

**Choices:** the example of WAY-120 corrected rather than left as nearly true. Rejected: leaving it, since
an example counts as a place that states what holds today (WAY-420). Cost if wrong: one phrase.

**Working copies:** `.runs/author/` held the script of the edit; removed.
