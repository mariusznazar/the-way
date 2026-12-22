FAIL 814998b2134c4365c96dea2f774226738c933551

# Review of the return step, `631ad9e6..814998b2`

The corrected sentence of WAY-429 agrees with the script. The correction left the orchestrator's
instructions saying the older, broader thing.

## Findings

### Critical

none

### Important

**1. `planning.md` still states the warning more broadly than the corrected WAY-429.**

- Place: `task-cycle/skill/planning.md:64-65`; the entry is `foundations/decisions.md:7134-7137`.
- What is wrong: this commit narrows WAY-429 to "each line of either block that counts for a row the
  section names and after whose words nothing but dashes stands". `planning.md`, written by the same
  change, still says that the script "prints a warning for each line of either block that has nothing
  after its words". It drops the qualification "that counts for a row the section names", and does not
  say that dashes count as nothing. The author's report says `planning.md` "already agree[s] with the
  code"; it does not.
- Why it matters: `planning.md` is the text the orchestrator follows. By it, a run with no warning means
  that every line of both blocks carries an identifier or `no entry`. A line of a row the section does
  not name, or no longer names after the plan changed, gets no warning. The practical harm is small,
  since `--fix` writes only lines of named rows. The grade rests on the rule for a file of the change that
  restates an entry the change writes "more broadly or without a qualification" (WAY-263).
- Evidence: the probe in `reports/review-return-probe/`. Its section names row 1 and
  *Foundation entries*, row 1 (whose *From* gives row 2). Lines 8 (ends in dashes) and 9 (through
  *From*) are warned of; lines 10 and 14, which have nothing after their words but belong to rows the
  section does not name, are not. Exit code 0.
- Repair: give the sentence of `planning.md` the entry's two qualifications.
- Contradiction: yes — WAY-429

### Minor

**2. The *Verification* of WAY-429 describes the tested warning without the same qualification.**
`foundations/decisions.md:7146-7147`: "it warns of a line with nothing after its words". Tests hold both
narrower parts: a line of an unnamed row is not warned of
(`test_a_line_that_has_an_identifier_or_no_entry_after_its_words_is_not_warned_of`), and a line ending in
any dash is (`test_a_line_that_ends_in_a_dash_of_any_kind_after_its_words_is_warned_of`). The clause names
neither, so a reader does not learn that they are held. The binding sentence above it is right, so nothing
is misdirected.

## Checked and found in agreement

- The new sentence against `counted` and `unidentified` in `task-cycle/handoff_rows_check.py`, its head,
  and *To do* 4 of the task: named rows only, those reached through *From* included; spaces and dashes
  count as nothing; exit code unchanged; what follows is not checked (`D-9999` passes in the probe).
- The three `decision:` lines quoting "The script warns of each line of either block" still quote the start
  of the sentence.
- Rows 1 and 2 of *Settlements to record* stand in WAY-429 with their ways not chosen under *Rejected*.
  Placing them there and not in WAY-148 is the split WAY-05 gives, and the task allows it. Marking the
  entry `the cycle's` follows. Rows 3 and 4 stand in the files their column names.
- WAY-148 no longer states the block, and WAY-429 names it under *Relations*; the parts moved out of
  WAY-148 were compared in the diff `52807c1d..814998b2` and none is lost.
- No invariant test changed. No reserved choice, trust boundary, irreversible operation or user interface
  is touched. The step changes no behaviour, so the author's report rightly has no walk.
- The author's own-work check (limits of WAY-05, the `decision:` quotations) fits the edit, but does not
  reach finding 1, which was the weaker place.

## Declined to judge

none

## Checks

| Check | Result |
|---|---|
| `git rev-parse HEAD` | the head given |
| `python -B elements/common/foundation_check.py` | exit 0, 0 errors |
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | exit 0, 61 tests |
| pinned `ruff check` and `ruff format --check` on the script and its test | passed |
| `python -B <worktree>/task-cycle/handoff_rows_check.py handoff.md task.md plan.md`, from `reports/review-return-probe/` | exit 0, warnings for lines 8 and 9 only |
| repeated search: `git grep` for "each line of either", "nothing stands", "nothing but dash", `handoff_rows_check`, "settlements to record, row" | finding 1; no other file restates the warning |

Not run: the whole gate, which the handoff leaves to CI. No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/handoff_rows_check.py` whole and parts of its tests: what the corrected sentence describes.
- WAY-05 and WAY-12 in part: the split into a new decision and the `decision:` lines.
- `task-cycle/skill/foundation_step.md`, lines 1-75: how the return step writes and marks entries.
- The diff `52807c1d..814998b2` of `foundations/`, `task-cycle/skill/` and `task-cycle/change/`: where the
  settlements went and which files restate WAY-429.

## Working copies

`.runs/review-return/`, three probe files:
removed. The inputs are kept in `reports/review-return-probe/`.

**Unread material:** none of what the dispatch names.

**Searches not found or unclear:** `foundation_step.md` asks the writer's report to keep an added pair of
examples word for word. The return report describes the pair of WAY-429 but does not quote it; I did not
open the earlier reports to see whether one of them does.
