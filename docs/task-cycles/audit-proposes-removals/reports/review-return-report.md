PASS b45ad53f499f26ba88612eb67fa59327c85f3221

# Report - review of the return step

Range `cdb2053b..b45ad53f`, one commit, `foundations/decisions.md` +2 -2.

## Findings

### Critical

none

### Important

none

### Minor

none

## What the review compared

- The step changes one phrase in the *complies* example of WAY-120: "the rows they rest on" is now "the
  rows or the lines of the records they rest on". The binding sentences are unchanged. The phrase agrees
  with `process-audit/SKILL.md:183` ("with the rows or the lines of the records it rests on") and with
  point 5 of its step 3, which quotes lines of the records. It also meets point 5 of *To do*: the
  proposals go to the critic that reads the other recommendations.
- An example of a rule of today is a place to correct (WAY-420), so the correction belongs to this step.
- WAY-435 says what the skill does: at most three activities, an own result in the record, the error
  visible elsewhere, and no new field or count. WAY-436 agrees with point 4 of step 3 of the skill.
- Rows 1 and 2 of *Settlements to record* stand in WAY-435. Rows 3 to 6 stand in
  `process-audit/SKILL.md`: the window of 30 and the closing sentence, the return of a kept activity and
  the check of a removed one, the reading by sections, and the choice of the largest description.
- The author's claim that no other place states the old thing: I repeated the search with other words
  (below) and found no such place.
- The altered phrase follows `guidelines/prose.md` and adds no dash.
- No invariant and no test changes in the range. It touches no trust boundary and takes no reserved
  choice. The step changes no behaviour a user sees, so it needs no walk.

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `git rev-parse HEAD` | `b45ad53f...`, the head given |
| `python -B elements/common/foundation_check.py` | exit 0, `0 errors` |
| `python -B agent-instructions/skill_entry_points.py` (no `--write`) | exit 0, `entry points are current` |
| `git diff --check cdb2053b..b45ad53f` | exit 0 |
| Added lines of the range searched for an em or en dash | no line |
| Search of the files git lists, any whitespace between words: `rows they/it/each/that rest`, `rest on (the) rows/lines`, `lines of the records`, `rows of the count`, `WAY-120` | read by hand; no place states the old thing |
| Second search: `the audit (of the process) shows/proposes/reads/puts/names/sends/quotes/gives`, `session of the audit`, leaving out `audit_count.py` and the test files | read by hand; no place contradicts the change |

Not run: the full gate, as the handoff says. No test was run, since the range changes one example that
no test reads.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `process-audit/SKILL.md`, to compare WAY-120, WAY-435 and WAY-436 with what the skill tells.
- WAY-339, WAY-330 and WAY-420 in `foundations/decisions.md`: the first is an entry the change wrote
  earlier, the second is named by the task, the third says which places a change corrects.
- The diff of `README.md` and `process-audit/audit_count.py` from `a093617b`, to see whether they state
  the same thing as the entries.

## Working copies

none made; `.runs/review-return/` was not created.

## Unread material

none

## Searches not found or unclear

none
