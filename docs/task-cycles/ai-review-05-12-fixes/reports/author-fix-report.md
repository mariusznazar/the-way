# Report — fix of the findings of the review of the whole change (task ai-review-05-12-fixes)

## Status

done

## Commits and files

Range from the reviewed head `41a80339`.

- `72341ef9` — the fix of I-1.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 10 | 8 |
| `task-cycle/handoff_rows_check.py` (the description at its head alone) | 3 | 3 |

## Findings

### I-1 (blocking) — fixed

- The second sentence of the second paragraph of WAY-148 now carries the limit: a number names a row
  of a table of the plan only where its word `row` or `rows` stands right after the table's name,
  written with its capitals, plain or marked with `*`, with or without a comma between; only such a
  number is by itself no number of a row of *Settlements to record*, and only a row of *Foundation
  entries* so named gives the numbers of its cell *From*.
- The clause `tests:` carries the same limit, "stands right after the name of a table of the plan,
  with or without a comma between", and gives the cell *From* for a row the section so names.
- The description at the head of the script read "in italics or not", broader than the code, which
  reads a name marked with `*` and not one marked with `_`; it now reads "plain or marked with `*`".
- No code and no test changed. The script is not widened: the task asks for the number right after
  the name and puts the rarer forms out of scope. The *Rationale* and *Rejected* of WAY-148 stand as
  they were. The ten lines `decision:` of the tests quote the start of the sentence, which is
  unchanged.
- Check: the probe `reports/author-fix-probe-forms.py`, output `reports/author-fix-probe-forms.txt`,
  exit 0. Each of the seven forms of the finding is counted as a row of the task, with nothing
  through an entry, which the new sentence now says; each of six forms right after a name so written
  is counted as no row of the task, and the two of *Foundation entries* give the row of the cell
  *From*.

Entry WAY-148, still marked `row 4`, its meaning as it now reads:

- English: the block under a slice's section also holds the rows of the task's settlements that the
  cell *From* of a row of the plan's *Foundation entries* gives where the section names that row,
  while a number that names a row of a table of the plan is by itself no row of those settlements;
  a number names such a row only where the word `row` or `rows` stands right after the table's name,
  written with its capitals, plain or marked with an asterisk, with or without a comma.
- Polish: blok pod skopiowaną sekcją kawałka niesie też wiersze ustaleń, które podaje komórka
  *From* wiersza tabeli *Foundation entries* planu, gdy sekcja do tego wiersza odsyła, a liczba
  nazywająca wiersz którejś tabeli planu sama nie jest numerem wiersza ustaleń; liczba nazywa taki
  wiersz tylko wtedy, gdy słowo `row` albo `rows` stoi zaraz po nazwie tabeli, pisanej wielką
  literą, gołej albo oznaczonej gwiazdką, z przecinkiem między nimi albo bez.

### M-1 (Minor, within the task) — fixed in this report

The assessment of the risk the task's *Context* leaves to the cycle for AIR-802:

- The risk is real and I judge it acceptable. The new sentence of `task-cycle/skill/planning.md`
  has a slice's executor, by default on the cheapest class, start the product and, for a screen, a
  browser also where the handoff holds the full gate back for memory, on a computer where lack of
  memory once interrupted a full gate.
- It does not pass silently: a walk that cannot run is reported as a failed or unperformed check
  (`task-cycle/change/ui_check.md`, first point; `task-cycle/change/walkthrough.md`, section 5, the
  record of a limitation), so it shows in the report and the request. Against it stands what the
  task sets out to end: a walk left out because of a limit on other checks leaves an error that only
  the screen shows to be found later (the task's *Need*).
- What stays open: a browser could take memory from a run that goes on beside it and interrupt that
  run, above all a run of another cycle on the same computer, since the slices of one cycle are made
  one after another and its gate comes after them. I did not measure what a walk of that product
  takes in memory beside its full gate, so that a walk takes less is no claim of mine. Should walks
  be seen to fail for memory, the remedy is a matter of the product or of a task of its own.

No file changed for M-1: the finding names nothing wrong in the files.

## Checks run

| Command | Exit | Note |
|---|---|---|
| `python -B .runs/author/author-fix-probe-forms.py`, and its copy in `reports/` | 0 | the output reproduced byte for byte |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors, nothing listed for WAY-148; the second paragraph has 212 words and three sentences, the binding sentences 516 words, by a count of words parted by spaces |
| `ruff check --ignore-noqa` and `ruff format --check` on `task-cycle/handoff_rows_check.py` (Ruff of the main checkout's `.runs/quality-venv`) | 0 | |
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` | 0 | 46 tests |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` | 0 | 22 tests |
| `python -B gate/run_tests.py agent-instructions` | 0 | linter, formatter and size among them |

Not run: the whole gate (the orchestrator's or CI's, WAY-160) and the test directories whose code
and read texts the fix does not touch. No check ran longer than 15 minutes. All ran on the tree of
`72341ef9` before its commit.

No test was added: the limit says which numbers stay rows of the task, forms the task accepts as
giving a wrong row, and I wrote no test that would pin them.

## Own-work check (WAY-164)

- **Requirement most likely unmet:** that the new sentence of WAY-148 says no more than the script
  does, the defect of the finding.
- **Check:** the probe above, each form read by the script and set against the words of the
  sentence.
- **Showed:** they agree on all thirteen forms. One form I did not put in the probe's list, a comma
  inside the asterisks (`*Choices,* row 7`), is counted by the script as a row of the task, and the
  sentence can be read either way for it; no handoff of the cycles measured earlier showed it among
  the references still counted wrong. I left it.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| The limit stands as a clause of the second sentence, after a semicolon, and the sentence keeps its start | a sentence of its own, a fourth one in a paragraph limited to three; a new start of the sentence, which every line `decision:` quoting it would follow | a long sentence |
| The capitals and the mark `*` bind in the decision | the finding's wording alone, "right after the name", which would still say more than the script for small letters and `_` | the decision says more detail than the task's point 4, which names no marking |
| The description of the script corrected for the marking | left, as a place the finding calls narrow already | three lines |

## Other places that state what changed

Searched the whole tree, records of earlier cycles aside, for the words of the altered sentence and
clause (`Such a number is also`, `a number following`, `the name of a table of the plan`, `after the
name of a table`), for `in italics or not`, and for the lines `decision:` of WAY-148.

- Changed: WAY-148, its sentence and its clause `tests:`; the description at the head of
  `task-cycle/handoff_rows_check.py`.
- Found and left: the *Rejected* of WAY-148 ("a number after the name of a table of the plan counted
  as no row of the task at all"), a way not chosen; the lines `decision:` in
  `task-cycle/test_handoff_rows_check.py`, whose quotation stands.

**Defects left uncorrected:**

- `task-cycle/handoff_rows_check.py`, `cells`: a table line is split at an escaped pipe too, so a
  cell *Settlement* holding one is cut there, and the block line then carries cut words and still
  passes the check. The same defect as in `reports/author-report.md`, *Concerns*.

## Walk through the running product

None: the fix of a review's findings does not repeat it (WAY-406).

## Reach beyond the dispatch

- `task-cycle/change/fix.md`: the file the method's row names for a fix.
- `task-cycle/handoff_rows_check.py` and the passage of WAY-148 in `foundations/decisions.md`: the
  code and the entry the finding names.

The reviewer's probe, which the findings file cites, I did not read: the handoff does not name it.

## Working copies

All stood in `.runs/author/` of the task's worktree: the probe, its output and the logs of the runs.
The directory was removed; none remains. Kept beside this report:
`reports/author-fix-probe-forms.py` and `reports/author-fix-probe-forms.txt`. No worktree or clone
was made.

**Unread material:** none

**Searches not found or unclear:** none
