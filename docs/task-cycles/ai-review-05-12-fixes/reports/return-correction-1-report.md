# Report — the return step of correction 1 (task ai-review-05-12-fixes)

## Status

done

The step changed nothing and made no commit; the head stays `a90723d4`.

## Return step

- **Foundation compared with code,** for what the correction `5ed1cbc6..a90723d4` touches: nothing no
  longer matches.
  - WAY-148 against the reading of cells in `task-cycle/handoff_rows_check.py` and its three new
    tests: the block gives the whole words of a row whose cell holds `\|`, the script ends with an
    error on a line cut at the pipe, prints the whole line and writes it with `--fix`. The departure
    my first return step reported for such a cell is gone: its probe, run again on this head
    (`reports/return-correction-1-probe-pipe.txt`), shows the cut line refused with exit code 1 and
    the whole words printed, where the base still passes the cut line.
  - The entries the task names that the correction reaches: WAY-344 (the way the task's and the
    plan's tables are read changed; the headings, the tables and the columns `#`, *Settlement* and
    *From* are checked as before, each by its test) and WAY-420 (the descriptions in the script that
    stated the earlier reading were changed with it). WAY-406, WAY-229, WAY-160, WAY-316 and WAY-11
    speak of nothing the correction touches.
  - The entries the search of the foundation found for the change, those naming WAY-148: the
    correction alters no entry, so each stands as the first return step found it.
  - Own search by the names and words the correction's code adds (`OUTER_PIPES`, `CELL_DIVIDER`,
    `pipe`, `bar`, an escaped pipe written `\|`) over the five files of the foundation and the
    Markdown files of the repository: no entry, skill, template or guideline states how a table cell
    holding a pipe is read; the hits speak of other matters (a backslash before a drive letter and in
    a regular expression).
  - Part map: the correction adds and moves no file and no import; the entries of `task-cycle`,
    `decisions` and `agent-instructions` stand.
- **Decisions written or changed:** none
- **Invariants written or changed:** none. The human's remark sets that the script keeps the whole
  words of a settled point; WAY-148, on the words of a row, is held for it by the tests' lines
  `decision:`, so no invariant is derived beside it.
- **Environment facts:** none. How a pipe is written in a table cell is the form of the-way's own
  tables, and the human's remark sets what the script does with it; the-way's check of a project plan
  already reads it so, and no entry rests on an outside account of Markdown.
- **Glossary terms:** none
- **Part-map changes:** none
- **Projected entries written whole or in part:** none
- **Rows of *Settlements to record* written:** none by this step; all six stand where the first return
  step named them, and the correction moved none.
- **Choices that bind after the merge (WAY-36):** none to write. That `\|` is read as a pipe of the
  cell's text, in both tables, stands in the script with its description and tests.

## Checks run

| Command | Exit | Note |
|---|---|---|
| `python -B elements/common/foundation_check.py`, at `a90723d4` | 0 | 0 errors, no `listed:` line |
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` | 0 | 49 tests |
| `python -B <report dir>/reports/return-probe-pipe.py <empty directory>`, run twice | 0 | the two outputs byte for byte alike |

Not run: the whole gate (the orchestrator's or CI's, WAY-160) and the other test files, since the
step changed no file. No check ran longer than 15 minutes.

## Own-work check (WAY-164)

- **Requirement most likely unmet:** the return step's own, that an entry or another place still
  states or assumes the cut at an escaped pipe.
- **Check:** the search above and the probe of the first return step on the new head.
- **Showed:** no place left; the head refuses the cut line.

## Other places that state what changed

none: this step altered nothing a file states.

## Walk through the running product

The step alters no behaviour a user sees: it changed no file.

## Reach beyond the dispatch

- `task-cycle/record_template.md`, the item *Return step*, which the handoff names for this report,
  read earlier in this session.

## Working copies

All stood in `.runs/author/` of the task's worktree: the inputs of the probe with the base's copy of
the script, its output and logs of the checks. The directory was removed; none remains. Kept beside
this report: `reports/return-correction-1-probe-pipe.txt`, the output of
`reports/return-probe-pipe.py` on this head. No worktree or clone was made.

**Unread material:** none

**Searches not found or unclear:** none
