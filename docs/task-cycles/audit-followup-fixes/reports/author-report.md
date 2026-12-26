# Report of the one author: audit-followup-fixes

**Status:** done with concerns (one concern, the first item under "Problems observed")

## Commits and files

Commit `82df83c2` "Show comparisons whose answer became known, and settle the audit's small gaps", on
`task/audit-followup-fixes`.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 22 | 12 |
| `process-audit/SKILL.md` | 32 | 8 |
| `process-audit/audit_count.py` | 3 | 2 |
| `process-audit/record_reading.py` | 2 | 1 |
| `process-audit/test_audit_count.py` | 15 | 3 |
| `process-audit/test_process_versions.py` | 7 | 7 |
| `process-audit/test_record_items.py` | 15 | 0 |
| `process-audit/version_analysis.py` | 4 | 4 |
| `task-cycle/change/walkthrough.md` | 4 | 1 |

`task-cycle/cycle_stages.py` and `task-cycle/stage_transcripts.py` are unchanged
(`git diff --quiet 76a0803e HEAD -- <both>`, exit 0).

## Foundation entry

One entry changed, WAY-436. Mark: **the cycle's** (it carries row 1 of *Settlements to record*, and a
pair of examples that the row does not give).

- Meaning (English): the audit also shows as new a comparison whose answer the earlier count gave as
  `unknown` and the latest count gives as `yes` or `no`.
- Meaning (Polish): Audyt pokazuje jako nowe także porównanie, którego odpowiedź w poprzednim
  liczeniu była `unknown`, a w nowym brzmi `yes` albo `no`.

Added pair, word for word (each appended to the existing example of its kind in *Verification*):

- complies: "a comparison had the answer `unknown` in the earlier count and has `no` in the latest
  one, and the session shows it"
- violates: "the session passes over a comparison whose answer was `unknown` in the earlier count and
  is `yes` in the latest one."

Also in the entry:

- *Rationale*: the price sentence got the exception. The sentence before it, "so one measure of what
  is new holds for cycles and comparisons", had become false, so it now reads "so what the earlier
  count lacks is new for a comparison as for a cycle. An answer that was `unknown` and is now known is
  new too, since the earlier audit had no answer to weigh."
- *Rejected*: added "For a comparison whose answer was `unknown`: unknown.", since the source of row 1
  keeps no way not chosen. The paragraph is rewrapped (item 3 of the task), its words unchanged.

Rows 2-4 go to skill files and got no entry.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B gate/run_tests.py process-audit` | 0 | 344 tests, 415 s |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B task-cycle/test_private_paths_check.py` | 0 | 54 tests |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| dash search of the added lines, against `76a0803e` | n/a | one hit, the dash inside the `awk` command, which belongs to the command |

Not run: the whole gate (the handoff rules it out). The `task-cycle` directory was not run as a
whole: the change there is one paragraph of prose, and a search of the `test_*.py` files of
`agent-instructions`, `task-cycle`, `product-guidelines`, `instruction-files` and `elements` found
none that names `walkthrough`.

The two new tests pass on the code as it stands, so each was seen failing with the code broken for a
moment (`python -B -m unittest <test>` from `process-audit/`), then the code was restored:

- `test_record_items.PathOfARound.test_a_findings_sub_item_with_a_path_outside_reports_leaves_the_item_unread`:
  with `is_report_file` dropped from the `findings` form in `round_of`, exit 1 (3 subtests fail);
  restored, exit 0. Break caught: a bug that accepts a findings file outside `reports/`.
- `test_audit_count.Cost.test_every_turn_given_a_handoff_that_names_the_file_of_a_round_serves_it`:
  with `indexes[:2]` changed to `indexes[:1]` in `tie_by_handoff`, exit 1 (shares `unknown`);
  restored, exit 0. Break caught: a bug that ties only the first turn given a handoff.

## Own-work check

1. Acceptance criterion of item 2: the command taken from the skill's text, run in Git Bash on
   `count-2026-12-22.md` and `count-2026-12-26.md` (read only). Exit 0, **214 lines**: 13 under
   "Cost, series 8", 6 under "Count of remarks, series 66", 195 under "Mechanism measures, series 8".
2. The requirement least covered by that run (no answer turned from `unknown` to known in real data):
   the same command on two prepared counts. It printed the cost row and the count row that turned from
   `unknown` to `yes` and `no`, and nothing for a mechanism row that stayed `unknown`, for one that
   went from `no` to `yes`, or for rows whose figures alone changed. As required.

## The walk

The-way has no walk. The change alters comments of scripts that read records, so
`audit_count.py --locations <copy>` was run once on the real records, with `audit_results` of the
copy under `.runs/author/`: exit 0 in 4 min 26 s, no `Error:` line, `count-2026-12-26.md` and
`count-latest.md` written there with all twelve sections. The user's results directory got nothing.

## Choices

- WAY-436 binding text: the definition of "new" stands in a paragraph of its own. Rejected: one long
  first sentence. Cost if wrong: wording only.
- Skill, step 3 point 4: added one sentence that for the cost and the mechanism measures the command
  prints the side after alone, to be shown with the side before. Rejected: the command's two
  sentences alone, after which a session could quote half of a pair. Cost if wrong: one sentence.
- Skill, step 3 point 4: "where there is an earlier note" stands at the command too, though step 2
  says it. Cost if wrong: a repeated condition.
- `audit_count.py` and `record_reading.py`: the second reason to read handoffs names WAY-337.
- `walkthrough.md`: the given text is inserted with its own line breaks and the paragraph is not
  rewrapped, so the line "report." stands short.
- No threshold of size is near: the three scripts touched stand at 885, 1099 and 1044 lines of 1200.

## Reaches beyond the dispatch

- `elements/decisions/skill/SKILL.md`, `read.md`, `decide_entry.md`, `elements/decisions/template.md`,
  `elements/common/way_of_working.md` and `rules.md`: the foundation step requires them. The last
  four (`read.md`, `decide_entry.md`, `way_of_working.md`, `rules.md`) were read after the entry was
  written and before this report; they called for no change.
- `process-audit/series_summary.py` whole and a passage of `audit_report.py`: the form of the tables
  the command reads.
- Passages of `record_reading.py`, `record_items.py` and a search of `record_template.md`: what the
  two new tests and the two comments state.

## Working copies

`.runs/author/` held the edit script, the acceptance script, the prepared counts, the copy of the
locations file, the result of the real run and the logs of the checks. Removed whole.

## Other places that state what changed

Searched with line breaks allowed, over the tracked files outside `docs/`: "answer was/is unknown",
"earlier count lacks/already held", "earlier audit lacks", "new comparison", "comparison is new",
"last 30", "30 runs", "the window", "on a real record", "passed over with", `audit_count.py`, "three
questions", "four kinds", "other two groups", "two other files", "Q1"; and `WAY-436`.

- Changed: `foundations/decisions.md` WAY-436; `process-audit/SKILL.md` steps 2 and 3 (points 4 and
  5); the places item 4 of the task lists.
- Named and left: WAY-437 and `task-cycle/change/SKILL.md` / `task-cycle/review/SKILL.md` speak of a
  run "on a real record", which the new sentence of `walkthrough.md` narrows for `audit_count.py`
  without making them false.
- Other stale place met: `task-cycle/cycle_stages.py`, about line 68, which the task puts out of
  scope (not opened by me; taken from the task).
- Repeats of code: none, the change takes over no code.

## Defects and problems observed

1. **The command of item 2 puts the number of the series into the identity of a comparison** (the
   heading "### Cost, series N" as written). The skill's earlier sentence used the version the
   series begins at. Numbers are given by position (`enumerate` in `audit_report.py`), so a series
   inserted before others, for example by a date of the class list that falls in the middle of the
   history, renumbers the later ones. Then old comparisons would print as new, and, where the same
   issue, fix, repository and side had a known answer under that number before, a new one could be
   passed over. The task gives the command word for word and states that numbers and starts were the
   same in the four latest counts, so I kept it. I did not produce such a renumbering; this is read
   from the code.

## Unread material

None. The ends of WAY-339, WAY-437, WAY-438 and WAY-424 were cut off by my first read ranges and
were read after the commit, before this report was final; they called for no change. The files of the
foundation were read by entry.

## Searches not found or unclear

None.
