# Findings of the review of the whole change

Reviewed range `196ddca2..41a80339`; report's first line `FAIL 41a80339baa2aaac31bcd7c09bc3bfc53f049e63`.
The text below is the reviewer's, word for word.

## Blocking

**I-1. The new sentence of WAY-148 says more than the script does: it drops the qualification
"right after the name, with or without a comma", which the task's point 4 sets and the script keeps.**

- Place: `foundations/decisions.md:6568-6571` (binding sentence of WAY-148) and
  `foundations/decisions.md:6594-6596` (its clause `tests:`), against
  `task-cycle/handoff_rows_check.py:24-28` (the description) and `:80-83` (`ROW_NAMES`).
- What is wrong: the decision now binds, word for word, "a number that follows the name of a table
  of the plan is itself no number of a row of *Settlements to record*". The script does not do that
  for every number that follows such a name. It drops only a number that stands right after the
  name, written with the capitals `Foundation entries`, `Coverage` or `Choices`, with an optional `*`
  and an optional comma between, as point 4 of *To do* sets ("Liczba po `row` albo `rows`, która
  idzie **zaraz po** nazwie innej tabeli planu, z przecinkiem między nimi albo bez") and as the
  script's description says ("written with these capitals, … with or without a comma between").
  For each of these, the number follows the name of a table of the plan, so by the decision it is no
  settlement row, and the script counts it as one:
  - `Choices (row 7)` → row 7 of the settlements;
  - `*Choices* table, row 7` → row 7;
  - `Choices C3, row 7` → row 7;
  - `Coverage: row 7` → row 7;
  - `foundation entries, row 3` and `the plan's choices, row 7` (small letters) → rows 3 and 7, and,
    for the first, none of the settlements the entry's *From* names;
  - `_Choices_, row 7` (italics with `_`) → row 7.
- Why it matters: WAY-148 is the entry this change writes, and the review SKILL grades a departure
  of the change's files from such an entry as Important where they fail to do what it requires or
  restate it differently, more broadly or without a qualification (WAY-263). Here the code holds the
  narrow rule and the decision states the broad one. A reader of the decision — the orchestrator
  sending a handoff, the reviewer of a slice, the next author of the script — is told that a number
  after a table's name never reaches the block; when `--fix` writes an unrelated settlement for
  `Choices (row 7)`, the decision says the script is wrong, while the task's *Out of scope* accepts
  such rarer forms giving a wrong row. The *Rationale* the change adds ("A number of a row of a table
  of the plan taken for a row of the task puts before the executor a settlement unrelated to its
  slice") makes the broad reading the natural one. The clause `tests:` repeats the same breadth ("that
  a number following the name of a table of the plan is by itself no such number"), while the tests
  hold only the forms right after the name.
- What would settle it: carry the qualification into the decision's sentence and its clause
  `tests:`, for example "while a number that stands right after the name of a table of the plan,
  with or without a comma between, is itself no number of a row of *Settlements to record*", and,
  if the capitals are meant to bind, say so there too; or widen the script — which the task's point
  4 and *Out of scope* do not ask for.
- Evidence: the probe `reports/review-whole-probe-edges.py` with its output
  `reports/review-whole-probe-edges.txt`, run as
  `python -B review-whole-probe-edges.py <head worktree>/task-cycle <output file>` on a detached
  worktree of `41a80339`; it imports the script and calls `own_rows` and `entry_rows` on each form.
  The lines `"Choices (row 7)": own=[7]`, `"Coverage: row 7": own=[7]`,
  `"foundation entries, row 3": own=[3] through=[]` show it.
- Slice: none — the change had no plan; the finding comes from the foundation entry written in
  `338f6ba9` and the script in `41a80339`.

Contradiction: yes — WAY-148, the entry the change itself writes (its new second sentence of the
second paragraph and its clause `tests:`).

## Minor, within the task

**M-1. The author's report gives no assessment of the risk that the task's *Context* leaves to the
cycle for AIR-802.** Within the task. The task's *Context* says: "AIR-802, ryzyko do oceny w cyklu:
najtańszy model zacznie uruchamiać przeglądarkę na komputerze, na którym brak pamięci raz przerwał
pełną bramkę (katalog `cycle.md:101`); przejście, które się nie uda, raport podaje jako nieudane
sprawdzenie, nie jako pominięte". The new sentence of `task-cycle/skill/planning.md:36-41` tells the
handoff that the walk runs the product even where the gate is held back for memory, which is that
risk; `reports/author-report.md` (sections *Choices* and *Concerns*) holds no word on it — a search
of the report for "memory" and "risk" finds nothing. The sentence itself is what the task asks, so
nothing in the files is wrong; what is missing is the judgment the *Context* asked for, which the
request would otherwise not show the human. One or two sentences in the report or the request
(for example: a failed walk is reported as a failed check by `ui_check.md`, first point, so the
risk shows and does not pass silently) would close it.
