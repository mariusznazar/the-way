# Report of the fix after the review of the whole change

**Status:** done

Commit `3f191c55` "Fix the findings of the review of the whole change", range
`82df83c2..3f191c55`, not pushed.

| File | Added | Removed |
|---|---|---|
| `process-audit/SKILL.md` | 18 | 10 |
| `process-audit/record_reading.py` | 4 | 5 |
| `task-cycle/change/walkthrough.md` | 4 | 5 |

## Findings

### 1. The key of a comparison holds the number of the series - fixed

Of the two ways the advisor gave, the first: **the text of the command is changed**. It knows a series
by its kind (the heading without its number) and by the version it begins at, the first row under
*Version (commit)* in its table by version. That table stands under the comparisons, so the command
keeps the comparison rows until it reaches it. The output keeps its form: the heading with the number,
then the row. No new script file. The skill's sentence now says how a series is known.

Trials, with the command taken from the skill's text and run in Git Bash (saved counts read only,
changed copies under `.runs/author/`):

| EARLIER -> LATEST | Exit | Lines printed |
|---|---|---|
| 22.12 -> 26.12 | 0 | 214: cost 13, count of remarks 6, mechanism 195 |
| 19.12 -> 22.12 | 0 | 0 |
| 26.12 -> 26.12 | 0 | 0 |
| 26.12 -> copy with one `unknown` of an after row changed to `yes` | 0 | 1, a cost row |
| 26.12 -> copy with the number of every series raised by one (87 headings changed) | 0 | 0 |
| 22.12 -> the same shifted copy | 0 | 214: 13, 6, 195 |
| control: the command of `82df83c2`, 26.12 -> the shifted copy | 0 | 1691: 165, 56, 1470 |

What stays: a series whose first version changes, because a cycle counted later ran on an older
version that joins the series at its start, lists its old comparisons as new. The sentence the task
replaced ("begins at the same version") had the same property.

Lines of the command that differ from the task's (the `awk` line, `FNR == 1 { file++ }` and the rule
for the *Side* header are the task's):

- `/^##/ { series = $0 }` is now `/^##/ { series = kind = $0; sub(/[0-9]+[^0-9]*$/, "", kind); n = 0 }`
- `!/^\|/ { last = 0 }` is now `!/^\|/ { last = version = 0 }`
- added: `/^\|.* Version \(commit\) \|/ { for (i = 2; i < NF; i++) if ($i == "Version (commit)") version = i; next }`
- the body of the `last && $(NF - 1) !~ /^(—|-+)$/` rule (`key = series`, its `for`, the
  `if (file == 1) ... else if ... print series, $0`) is now:
  `row[++n] = $0; answer[n] = $(NF - 1); id[n] = ""` and
  `for (i = 2; i <= last; i++) id[n] = id[n] "|" $i`
- added rule:
  ```
  version && !/^\|-/ {
    for (j = 1; j <= n; j++) {
      key = kind $version id[j]
      if (file == 1) seen[key] = answer[j]
      else if (!(key in seen) || (seen[key] == "unknown" && answer[j] != "unknown")) print series, row[j]
    }
    n = version = 0
  }' EARLIER LATEST
  ```

What item 2 says the command does stays true, and so does its acceptance criterion (first row of the
table above).

### 2. Short lines in the middle of paragraphs - fixed

The paragraphs of `walkthrough.md`, of the head description of `record_reading.py` and of step 3,
point 4 of the skill are wrapped anew, with no word changed by the wrapping. The text item 6 gives
word for word keeps its words; only its line breaks moved. Check: the diff of `3f191c55`.

### 3. The command is a program in a shell, which WAY-38 turns down for scripts, with no test - contested

- WAY-38 binds "Every script of the-way", and the invariant `script-language` "Every script git tracks
  is a Python file". The command is a command in a skill's text and no script file.
- The task settles it: *Questions to settle*, "Jak sesja audytu znajduje nowe porównania?", takes a
  ready shell command and refuses a separate script; item 2 and row 2 of *Settlements to record* give
  it. A script would go against the task.
- What holds of the finding and goes to the request's list: no test covers the command, so a change of
  the form of the count's tables can break it with no sign. The fix of finding 1 makes it longer and
  adds one more thing it reads, the header *Version (commit)*. It was run in Git Bash on Windows only,
  not on Linux.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B -m unittest discover -s process-audit -p test_record_reading.py` | 0 | 6 tests |
| `python -B task-cycle/test_private_paths_check.py` | 0 | passed |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| dash search of the added lines of `82df83c2..3f191c55` | n/a | no line |

Not run: the `process-audit` directory as a whole, since the one Python change is the head description
of `record_reading.py` and no test of that directory reads `process-audit/SKILL.md`; the whole gate
(ruled out). `audit_count.py` was not run: the fix alters no behaviour of a script.

## Other places that state what changed

The identity of a comparison is stated in one place, the paragraph under the command in
`process-audit/SKILL.md`, which is changed. Step 2 of the skill refers to the command and states no
identity; WAY-436 states none. No code taken over.

## Defects left uncorrected

None beyond finding 3's lack of a test, named above.

## Reaches beyond the dispatch

The *Rationale* and *Rejected* of WAY-38, for finding 3.

## Working copies

`.runs/author/` held the edit and trial scripts, the changed copies of the count of 26.12 and the
logs of the checks. Removed whole.

## Unread material

None.

## Searches not found or unclear

None.
