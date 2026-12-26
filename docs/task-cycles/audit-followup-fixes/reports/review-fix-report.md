PASS 3f191c558eb0554c8ee90a4d656a72f6a1ce6b0e

Review of the fix `82df83c2..3f191c55`, one commit. The findings file holds Minor findings alone.

## Findings of the findings file

1. **fixed** - the series number in the key of a comparison. The command now knows a series by its
   heading without the number and by the first version of its table by version. On a copy of the count
   of 2026-12-26 with every series number raised by one it prints nothing, where before the fix a
   changed number printed 13 old rows. The conditions of the handoff are met (table below).
2. **fixed** - short lines in the middle of paragraphs. The three paragraphs are wrapped anew. The
   words of `walkthrough.md` and of the description at the head of `record_reading.py` are the same.
3. **remains**, contested - the untested shell program beside WAY-38. I keep it as Minor. The author
   is right that the task chose a shell command and refused a script, and that no invariant is broken;
   my finding said both. What stays is that no test covers the command. The author agrees with that
   part and passes it to the request's list. The fix makes the command longer (19 lines) and has it
   read one more header, *Version (commit)*. It blocks nothing.

## New findings in the fix diff

### Critical

none

### Important

none

### Minor

1. `process-audit/SKILL.md`, step 3, point 4, `key = kind $version id[j]` - within the task. Where a
   cycle counted later ran on an older version that joins a series at its start, the first version of
   that series changes, and its old comparisons are listed as new. Evidence: a copy of the count of
   2026-12-26 with an older version put first in the table by version of cost series 8 gives 13 rows
   where nothing is new. Why Minor: it only adds rows, the handoff's condition asks for this identity,
   the replaced sentence of the skill had the same property, and no series changed its start in the
   saved counts. The fix report names it.

## Declined to judge

none

## Checks run

The command was cut out of the skill's text and run in Git Bash; saved counts were read only.

| EARLIER, LATEST | Rows |
|---|---|
| 22.12, 26.12 | 214: 13 of cost series 8, 6 of count series 66, 195 of mechanism series 8 |
| 19.12, 22.12 | 0 |
| 12.12, 26.12 | 1501, the same rows as the command before the fix |
| 26.12, 26.12 | 0 |
| 26.12, a copy with one `unknown` turned to `yes` | 1 |
| 26.12, a copy with one turned in each of the three kinds | 3; the reverse direction 0 |
| 26.12, a copy with every series number raised by one | 0 |
| 22.12, the same shifted copy | 214 |
| 26.12, a copy with an older version first in cost series 8 | 13 (new Minor 1) |

- The order the command relies on, comparisons first and then the table by version, read in
  `series_lines` of `process-audit/audit_report.py`: it holds for all three kinds of series, and each
  table by version has the column *Version (commit)*.
- Syntax tree of `record_reading.py` without its docstring, before and after the fix: equal, so
  nothing changed at the trust boundary.
- `python -B elements/common/foundation_check.py`: 0 errors.
- `python -B instruction-files/check_instructions.py`: 0 errors, 0 warnings.
- Other places that state the identity of a comparison: none beside the changed paragraph. Step 2 of
  the skill and WAY-436 do not state it.

Not run: the test directories, since the fix changes no code; the author reports its focused runs as
passed. The command was not tried outside Git Bash on Windows. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

`series_lines`, `versions_lines` and `measure_versions_lines` of `process-audit/audit_report.py`, for
the order of the tables.

## Working copies

`.runs/review-whole/` held the command, the probe script and changed copies of the counts. Removed.

## Unread material:

none

## Searches not found or unclear:

none
