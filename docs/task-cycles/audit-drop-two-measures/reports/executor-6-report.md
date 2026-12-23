# Executor report: slice 6

**Status:** done with concerns. The concern: the sentence about the share that the audit prints in
its result (`process-audit/audit_report.py:404`) still states the old tie, and the file is outside
the slice's *Change*. See "Other places that state what changed".

## Commits and files

Base `e9bf0dcc`.

- `e8d8ffe4` Tie a turn to its fix round by the round's text, a handoff and a report
- `a7bf1e8c` Quote the decisions from the start of a sentence in the tests of the ties

| File | Added | Removed |
|---|---|---|
| `process-audit/audit_count.py` | 28 | 15 |
| `process-audit/record_items.py` | 99 | 30 |
| `process-audit/record_reading.py` | 191 | 55 |
| `process-audit/test_audit_count.py` | 194 | 5 |
| `process-audit/test_record_items.py` | 69 | 22 |

`process-audit/test_record_reading.py` of the *Change* needed no edit.

## What was made

- `record_items.review_rounds` now returns `FixRound(path, findings, reports)` for each fix round,
  read from the whole text of its sub-item.
- `record_reading.fix_rounds_share` is divided into `subagent_turns`, `tied_turns`,
  `tie_by_handoff` and `tie_by_report`; `handoff_reader` reads a handoff through `read_file` and
  names no file where it cannot be read, a git failure included.
- The reason for too few turns now reads "the round of the findings file `...` that the item
  `Review rounds` names is tied to N subagent turn(s), ...", since a turn may no longer "name" it.

## Walk

The-way has no walk through a running product (WAY-437). The changed scripts read records of
cycles, so the command was run once on real records, on the base (a worktree of `e9bf0dcc`) and on
the slice, each with a copy of the locations file whose `audit_results` was in `.runs/executor-6/`.

- Both runs: exit 0, "315 cycles in 2 of 2 repositories". Base 05:25:15-05:29:42, slice
  05:25:16-05:29:51.
- No known share differs: 0 of 112. No cost and no number of fix rounds differs in any cycle.
- 9 cycles gained a share (112 to 121): loop2 `7df17a4df0` 23.8%, `987daf29d8` 8.0%, `45ab6259bd`
  14.2%, `fbb5c85cb0` 22.1%, `27b32318cc` 23.2%, `75ec677702` 29.8%, `0dcd4d769f` 19.7%,
  `0c5f1c7d41` 7.0%; the-way `a6658edff3` 30.8%. The task's measurement gave 8 on 309 cycles; I did
  not establish which of the 9 is the difference.
- The run does not tell which of the three rules gave each of the 9.

## Checks

| Command | Result |
|---|---|
| `python -B process-audit/test_audit_count.py -k Cost.` before the code | exit 1, 14 failures (below) |
| `python -B process-audit/test_audit_count.py -k Cost.` after the code | exit 0, 62 tests OK |
| `python -B process-audit/test_audit_count.py` (background, on `e8d8ffe4`; only test comments changed after) | exit 0, 192 tests OK, 274 s |
| `python -B process-audit/test_record_items.py` | exit 0, 18 tests OK |
| `python -B process-audit/test_record_reading.py` | exit 0, 6 tests OK |
| `python -B agent-instructions/test_size_invariant.py` | exit 0, 4 tests OK |
| `python -B elements/common/foundation_check.py` on `e8d8ffe4` | exit 1, 5 errors: quotations of my new tests did not begin a sentence of WAY-438 |
| the same after the fix (`a7bf1e8c`) | exit 0, 0 errors |
| `ruff check` and `ruff format --check` from a venv of `requirements-quality.txt`, on the changed files | exit 0 |
| dash check of `guidelines/prose.md` on the added lines | no line |
| `python -B process-audit/audit_count.py --locations <copy>` on base and slice | exit 0 both |

Failing before the code: the tests of the three rules (findings file in a continuation line and a
nested line; handoff by two forms of path; handoff where the message names another round's file;
later turn by the report; report after the handoff). The other failures of that run were assertions
of the new reason "tied to", the two existing tests of that reason among them. The tests of the
round's text in `test_record_items.py` were written with the code, not seen failing before it.

The test of `audit-count-refuses-record-links` for a handoff was seen failing once, on a copy of the
scripts in which the mode check of `read_file` was replaced by `if False:`:
`test_audit_count.py -k Cost.test_a_handoff_that_cannot_be_read` exit 1, FAIL "[a symbolic link]".
It passes in the runs above.

## Own-work check

Requirement judged most likely unmet: "Each is read at most once for a cycle and only where a rule
needs it", with the ties staying linear on a crafted size. Probe: `tied_turns` called directly with
a counting reader.

- No round lacks a turn: 0 handoffs read.
- Two lacking rounds, one handoff in 3 turns: read once.
- 50,000 rounds that share one findings file and 50,000 turns that share one handoff naming every
  round: read once, 0.26 s. The same size through the report rule: 0.22 s.

Mutations on the copy of the scripts, each caught (exit 1): the handoff rule applied to every round;
the report rule applied to rounds of two turns; the "later turn" condition removed; the human's
remarks not excluded from the third rule.

## Choices made

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Lines in a code fence inside a round's sub-item are not read, as the rest of the item's reading. | Reading them as "the text of the sub-item" | A file named only in a fence does not tie, and the share stays unknown |
| "A file of that round" in the second rule is a findings file of the round (its opening file or one only its text names), not one of its reports. | Any file the round's text names | A handoff naming only the round's report ties no turn |
| A file that opens any fix round is neither a text findings file nor a report of another round, whatever its name. | Taking a mention in another round's text as that round's own | A round that mentions another round's file gains no turn from it |
| "Later turn" is later in the order of the rows of the stages section. | The stage number read as a number | Differs only for a `stages.md` whose rows are out of order |
| The names in a text are matched by `stage_transcripts.FILE_NAMED`, filtered by `is_report_file`. | `files_named`, which keeps at most 20 names and compares each with a list; a second pattern | `record_items.py` now imports a module of `task-cycle` |
| A handoff with `findings` in its name stays a findings file, as before. | Excluding handoffs from findings files | Such a cycle keeps an unknown share |
| The ties keep at most two turns of a round and of a file. | A loop of every round over every turn | A little more code to read |

## Changed tests

- `test_a_findings_file_no_turn_names_leaves_the_share_unknown` and
  `test_a_findings_file_only_one_turn_names_leaves_the_share_unknown`: "named by N" became "tied to
  N" (cause: the rules of WAY-438 count turns that do not name the file); each gained a line
  `decision:` of WAY-337. They still hold the unknown share of a round with too few turns.
- `test_record_items.py`: the calls of `review_rounds` go through a helper `round_paths` that gives
  the opening files, since the function now returns rounds. Expected values are unchanged.
- `test_the_way_without_a_repository_key_is_this_checkout`: the list of copied files gained
  `task-cycle/stage_transcripts.py`, which `record_items.py` now imports.
- A new test of the invariant `audit-count-refuses-record-links` carries its marker, for handoffs.

## Reach beyond the dispatch

- `task-cycle/stage_transcripts.py:100-143` (`FILE_NAMED`, `files_named`) and
  `task-cycle/cycle_stages.py:55-70`: how a message names a file, to read handoffs the same way.
- `process-audit/audit_shared.py`, class `Git`: which errors a git failure raises.
- `process-audit/test_audit_count.py:2662-2692` and `:3984-4013`: the pattern of a git-failure test
  and the list of files of the copied checkout.
- `process-audit/SKILL.md:205-227`, `process-audit/audit_report.py:395-420`: places that state the
  share.
- `~/.the-way/locations.json`: read to make the two copies for the real runs; only its key names
  were printed, and the copies are removed.

## Working copies

All under `.runs/executor-6/` of the worktree: `base/` (worktree of `e9bf0dcc`), `venv/`, `mut/`
(copy of the scripts for the mutations), the edit and probe scripts, the copies of the locations
file, the results and logs. The worktree was removed with `git worktree remove --force` and
`git worktree prune`, then the directory by its full path. No remainder.

## Other places that state what changed

Searched with `rg -U` over the files git lists (records of cycles left out): "given one of", "ties a
turn", "turns that name/serve", "turns given", "fix rounds ... turns", "named by fewer", "fewer than
two", "findings file ... turn", "other file of a copy".

- Changed, in the *Change*: the descriptions at the head of `audit_count.py` (the share; which files
  of a copy are read), `record_reading.py` and `record_items.py`.
- Named only, outside the *Change*:
  - `process-audit/audit_report.py:404`: the result says the share is "the cost of the subagent turns
    given one of those findings files". This is no longer the whole rule.
  - `task-cycle/cycle_stages.py:68`: "ties a turn to the fix round whose findings file it names".
    It is now one of the ways. A change of that file starts a new series of the cost (WAY-339), so
    weigh it before sending anyone there.
  - `task-cycle/skill/SKILL.md:212` and `task-cycle/skill/correction.md:48`: they ask for the path in
    the message so that the audit ties the turn. This still holds; no change needed in my view.

Repeats: no code was taken over; the pattern of a file name is imported, not copied.

**Unread material:** none of the named entries and passages. The helpers of
`test_audit_count.py` around lines 1095-1238 (the constants of the fix rounds) I read in part, by a
search for their definitions.

**Searches not found or unclear:** "a file of that round" in the second rule does not say whether
the round's reports count; I read it as its findings files, from WAY-438's *Verification* ("gains
the turn whose handoff file names its findings file").
