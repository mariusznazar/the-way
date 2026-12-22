PASS a2a6b1337c8f68e721925858191b66a0b5f0c595

# Review of correction 1, range `0759e017..a2a6b133`

No blocking finding. Three Minor findings within the correction.

## The remarks

- **Item 2, the comparison the audit can miss: made.** `process-audit/SKILL.md:157-161` gives one measure for
  cycles and comparisons: new "where the earlier count lacks it". Point 4 (`:248-255`) shows every series
  that holds a new cycle or a new comparison, also a series with no new cycle, and each new comparison.
  "Newly fixed" is gone. On the real counts the measure finds the comparisons that the old wording passed
  over (24 new from 2026-12-05 to 2026-12-12, 16 from 2026-12-12 to 2026-12-19, as the author reports).
- **Items 1 and 3, let through; 4-14, accepted: nothing changed for them.** Right.

The departure from point 8 of *To do* is accepted by the remarks and is no finding.

## Critical

none

## Important

none

## Minor

**C1. A repository's gate total that gets its first two-sided figure inside a comparison the earlier count already held is not shown.**
Within the correction.
- Place: `process-audit/SKILL.md:159-160`; the price in the *Rationale* of WAY-436.
- What: the gate times have no column *Repository*. Their repository stands in the measure `Total time of the run (<repository>)`. The count writes that pair as soon as another repository has runs on both sides, with `unknown` for the one that has none after the fix. When its first run after the fix comes, the answer turns from `unknown` to `yes` or `no`. The comparison is then not new by the skill's measure, so the session is silent about it. The rationale names the price as "when later cycles change its figures", which does not say that a first answer is among them.
- Why it matters: this is close to the omission the remark objects to, a silent one. By the letter of the remark it is no breach, since the pair did stand in the earlier count, as `unknown`. That is why it is Minor.
- Evidence: `reports/review-correction-probe.py`. From 2026-12-05 to 2026-12-12 the total of the-way went from no run after the fix to `yes` for six issues (air-739, air-740, air-747, air-748, air-754, air-755). From 2026-12-12 to 2026-12-19 there was none. No audit rested on the count of 2026-12-05, so no session has missed one yet.
- Ways: count a comparison as new also where the earlier count gives its answer as `unknown` and the new one does not; or name this case in the price of WAY-436.

**C2. The search the skill prescribes returns much text, and its rows do not say which series they stand in.**
Within the correction.
- Place: `process-audit/SKILL.md:250-251`, "by a search of both counts for the rows whose *Side* is `before`".
- What: the count of 2026-12-19 has 1793 such rows, about 219 thousand characters, for 281 comparisons, because the mechanism measures and the gate times have a row for each measure. The earlier count adds about 139 thousand. The measure also needs the kind of the series and the version it begins at. A found row holds neither, and the line that says why a series begins names no version; the first row of its table by version does.
- Why it matters: point 8 was to limit reading. A session that prints the rows reads several times more than the parts it shows, or gets a cut result. A session that compares the keys with a short command has no such trouble, and the skill does not say to do so.
- Evidence: the same probe for the numbers of rows and comparisons; the characters are the summed lengths of those rows.

**C3. One line of WAY-436 is left unwrapped.**
Within the correction.
- Place: `foundations/decisions.md:10128`, 158 characters, where the text around it is wrapped at about 100.
- Why it matters: form alone; the rendered text is the same.

## The rest of the correction

- WAY-436: its question, sentences, pair, *Rationale* and *Rejected* agree with the skill. The old limit stands in *Rejected* with the reason of the remark. WAY-339 and WAY-417 stay true.
- "In the series of the same kind that begins at the same version" tells the series apart: each of the 94 series of the newest count has a start of its own within its kind. Where a start changes, its comparisons read as new, which shows too much and hides nothing.
- The limit on *Repository* to counts that both have the column is needed: the mechanism measures gained it between the two newest counts.
- The header's description and the two generated entry points agree.
- Prose guidelines: no departure found; the one added dash stands in a decision heading.
- Places that still state the old rule: none, by a search for `newly fixed`, `new cycle`, `since the earlier audit` and `got a cycle`.
- The author's own-work check fits the remark and its numbers repeat.

## Declined to judge

- Comparisons whose medians change with later cycles after an answer was given: WAY-436 names this as the price, and the remark's measure gives it.

## Checks

| Command or method | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn |
| `python -B agent-instructions/skill_entry_points.py` | exit 0, entry points are current |
| `python -B gate/run_tests.py agent-instructions` | 53 tests, OK, 71 s |
| `python -B review-correction-probe.py`, beside this report | the numbers above |
| search of the added lines for a dash | the heading of WAY-436 alone |

Not run: the tests of `process-audit`, since no Python file changed, and the full gate, as the handoff
says. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `process-audit/series_summary.py`, `gate_comparison`, and a search of `process-audit/audit_report.py`: which rows a comparison of the gate times holds.
- The counts under the key `audit_results`: for the probe.

## Working copies

`.runs/review-whole/` held two probes; removed. One is kept as `reports/review-correction-probe.py`.

## Unread material

none

## Searches not found or unclear

none
