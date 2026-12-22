PASS 826cf35a8b963c90973b19868dda8aaf10e4bc3d

# Review of the whole change, range `a093617b..826cf35a`

No blocking finding. Two Minor findings within the task, one Minor finding outside it.

## Critical

none

## Important

none

## Minor

**M1. The skill does not state the condition of WAY-435 that the activity itself leaves a result.**
Within the task (*To do* 4).
- Place: `process-audit/SKILL.md:369-379`, the conditions under "Propose the candidate only where each of these holds".
- What: *To do* 4 and WAY-435 give two conditions: the activity itself leaves a result in the cycle's record, and its error would show elsewhere. The list holds the second and not the first. The first follows only indirectly: a run whose result the record does not give is not counted (lines 363-364), so the window of such an activity never fills.
- Why it matters: the outcome is the right one, so nothing wrong is proposed. A session has to derive the condition, though, and may name such an activity in the closing sentence as one that "gave nothing" with a window not full, where its result is in truth not recorded.
- Evidence: the lines named, read against WAY-435 (`foundations/decisions.md`, its first paragraph).

**M2. Two general sentences of step 3 still speak of every matter, though they fit points 1-4 alone.**
Within the task (*To do* 9).
- Place: `process-audit/SKILL.md:176-180` ("Before the question, name from the rows what they show as broken or out of date") and `:190-191` ("Where the rows show nothing to change, say so in one sentence; the question that the rows answer is then a question of assessment, open and with no recommendation").
- What: the sentences around them are now limited to points 1-4 or given for point 5. These two are not. Point 5 says that "None" "asks the human nothing", while the second sentence asks an open question where nothing is to change. The author's report says the general rule holds for points 1-4; the skill does not say it.
- Why it matters: point 5 is the more specific text and has no rows of the count, so a careful session follows it. A session that applies the general sentence asks the human one needless open question.
- Evidence: the lines named.

**M3. A comparison that first appears after the audit at which its issue was newly fixed is never shown. This goes beyond the task: *To do* 8 mandates the limit.**
- Place: `process-audit/SKILL.md:158-159` and `:250-252`; the price in the *Rationale* of WAY-436.
- What: the session shows the comparison before and after a fix only for an issue newly fixed since the earlier audit. The count gives a comparison only once cycles stand on both sides of the fix in the series. Where the fix is recorded before such cycles run, the issue is no longer "newly fixed" when its comparison appears, and no session shows it. The rationale of WAY-436 names only the neighbouring price, a new fix in a series with no new cycle.
- Why it matters: the human misses a before-and-after figure of a fix in point 4. Point 2 still shows whether the problem came back, and the count still holds the comparison.
- Evidence: `reports/review-whole-probe.py` on the real weekly counts. Between the counts of 2026-12-05 and 2026-12-12 three comparisons (gate times, series 10) first appeared for issues already fixed in the earlier count. Between the counts of the last two audit dates, 2026-12-12 and 2026-12-19, there was none, so the case is real and rare.
- A way out, for a later decision: show a comparison that the earlier count lacks, in place of one whose issue is newly fixed.

## Against the task

| Item | Result |
|---|---|
| *To do* 1 | met: point 5, at most three, largest description first, "n more fit", "None" as a full result, the definition of an activity |
| *To do* 2 | met: the fields named, the last copy, false alarm, cycles beside each number |
| *To do* 3 | met: candidates from the new cycles, window of 30 stated once as a number and as assumed, older finds shown and not ruling out |
| *To do* 4 | met; the first condition only indirectly (M1) |
| *To do* 5 | met: contents of the item, yes or no, the same critic |
| *To do* 6 | met: one closing sentence, no proposal and no question |
| *To do* 7 | met: step 4 records the error and the reason; every earlier note is read |
| *To do* 8 | met: headings first, sections by point, series with a new cycle, the three parts, the rest in one sentence |
| *To do* 9 | met, with M2; the entry points are generated |
| Acceptance criteria | met: sentences are replaced (99 lines added, 39 removed); the text for the human says "activity" |
| Settlements 1, 2 | WAY-435, whole; its *Rejected* holds the ways of the two source questions and no other |
| Settlements 3-6 | in `process-audit/SKILL.md` |
| Question carried on WAY-339 | WAY-339 now speaks of the count, and WAY-436 gives the session what point 8 gives and no more |
| *Out of scope* | kept: the code of `audit_count.py` is unchanged outside its docstring, and the form of the record is unchanged |

- Source fidelity: nothing altered or invented. The split into WAY-436 follows WAY-05. The author's further choices (how a cycle is new, a run with no recorded result left uncounted, an accepted removal not proposed again) fill gaps of the task and go against none of its answers.
- Search repeated for other places that state the old rule (`audit shows`, `session of the audit`, `weekly session`, `image of all`, `count-latest`, `does not open`, `audit of the process`): no stale place found.
- Changed tests: ten lines `decision:` that quote WAY-339, no assertion. No invariant test changed.
- Reserved choice: none. Code made to pass a test: none. Trust boundary and irreversible operation: none touched.
- Author's own-work check: it fits point 8 and its probe is sound. Point 5, the newest part, stayed without a trial, and the report says so.
- Walk through the running product: the judgment that no behaviour a user sees changes agrees with the change.
- Prose guidelines: the new and altered sentences were compared with each rule; the added dashes stand in decision headings and in one sentence only wrapped anew.
- Structure: `audit_count.py` 910 to 911 lines, `process-audit/SKILL.md` 379 to 439; no function changed, and nothing passed a threshold.

## Declined to judge

- Whether 30 runs is the right threshold: the task settles it as assumed.
- Whether an agent counts reliably from the free text of the records: the task accepts this price.

## Checks

| Command or method | Result |
|---|---|
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B instruction-files/check_instructions.py` | exit 0, 0 error, 0 warn |
| `python -B agent-instructions/skill_entry_points.py` | exit 0, entry points are current |
| `python -B gate/run_tests.py agent-instructions` | 53 tests, OK, 23 s |
| `python -B -m unittest test_series_summary`, in `process-audit/` | OK |
| `python -B -m unittest discover -s process-audit -p test_process_versions.py -k SeriesImages`, worktree of the head | 6 tests, OK, 36 s |
| `python -B -m unittest test_size_invariant`, worktrees of the base and of the head | 4 tests, OK in both |
| `python -B task-cycle/change_file_sizes.py <base> <head>` | exit 0, sizes above |
| comparison of the syntax trees of `audit_count.py` at base and head without the docstring | equal |
| `git diff` of the two test files without the lines `decision: WAY-339` | nothing left |
| the search for added dashes of `guidelines/prose.md`, on the range | as said above |
| probes on the real counts | 13 new cycles and 6 newly fixed issues, as the author reports; late comparisons as in M3 |
| two records opened at the last of *Later copies* | both open at `docs/task-cycles/<Folder>/cycle.md` and hold the fields the skill names |

Not run: the full gate, as the handoff says; the whole of `process-audit`, which the author ran (386 tests) and whose code is unchanged. Unverified: a session that chooses activities by point 5, since that needs a human and an audit.

No check of mine ran longer than 15 minutes.

## Reaches beyond the dispatch

- `instruction-files/judging.md`, the sections on removing a rule: the task quotes them.
- `task-cycle/record_template.md`, part: the fields point 5 names.
- The counts under the key `audit_results`, and the lines of the notes that name a count: for the probes.
- `elements/decisions/template.md`, up to its section *Verification*: the form of the new entries.

## Working copies

`.runs/review-whole/` held the index of decisions, three probes and worktrees of the base and the head. The worktrees and the directory were removed. One probe is kept as `reports/review-whole-probe.py`.

## Unread material

12 decisions of the index of my selection (40 decisions, 19 in full and 21 by heading) read whole:
WAY-113, WAY-120, WAY-330, WAY-339, WAY-350, WAY-401, WAY-417, WAY-432, WAY-433, WAY-434, WAY-435 and
WAY-436. WAY-05 was read whole outside the index.

- Decisions that bear on the change and stayed unread: none. WAY-428 and WAY-134 were read only as
  `elements/decisions/template.md` restates them.
- Guideline files not read whole: none. Read: `guidelines/prose.md`, `guidelines/coding.md`,
  `guidelines/coding-measuring-report.md` and `guidelines/testing.md`.

## Searches not found or unclear

none
