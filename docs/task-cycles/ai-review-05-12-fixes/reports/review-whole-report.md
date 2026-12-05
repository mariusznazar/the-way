FAIL 41a80339baa2aaac31bcd7c09bc3bfc53f049e63

# Review of the whole change — ai-review-05-12-fixes

Range `196ddca2..41a80339` on `task/ai-review-05-12-fixes`, two commits (`338f6ba9`, `41a80339`),
one author, no plan. `git rev-parse HEAD` in the worktree gave `41a80339baa2aaac31bcd7c09bc3bfc53f049e63`,
the head of the dispatch.

## Findings

### Critical

none

### Important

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

### Minor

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

**M-2. Out of scope — `cells` in `task-cycle/handoff_rows_check.py:115-117` splits a line of the
task's table at an escaped pipe.** Outside the task: the defect is in the reading of the task's table,
which predates the change and which the change leaves as it was. The author found it and names it in
`reports/author-report.md`, *Concerns*; the code confirms it: `cells("| 1 | a \| b | x |")` gives
`["1", "a \\", "b", "x"]`, so a settlement whose words hold `\|` is cut there, and the block line
written by `--fix` carries the cut words and still passes the check. The plan's reading takes the
escaped pipes out first (`entry_sources`, line 162), so only the task's table is affected.

## Against the task

- **To do 1 / row 1** — `task-cycle/skill/planning.md:36-41`, placed right after "…in the plan's
  review (step 8)." The accepted wording is adapted, as *Context* asks, to cover a slice that leaves
  only part of its walk ("its executor walks through that change, or through the part of it that its
  *Goal* leaves to no later slice (WAY-406)"); the limit names the checks it holds back and does not
  hold back the walk. It stays within WAY-160 (a handoff naming the gate as held back names no run of
  it). Met, save M-1.
- **To do 2 / row 2** — `task-cycle/change/ui_check.md:14-16`, the accepted wording word for word,
  right after "(WAY-316)." Met.
- **To do 3** — `task-cycle/skill/return_step.md:10-15`. The accepted sentence stands with "as what
  holds today" and the list of what stays (records of earlier cycles, *Rationale* and *Rejected*,
  quotations, the pinned the-way), which agree with WAY-420 and with section 1 of
  `task-cycle/change/SKILL.md:40-48`, as *Context* asks that an agent reading only this file see it.
  It does not take the rejected "code, tests and guidelines included". Met.
- **To do 4 / rows 3 and 6** — the script takes PLAN as its third argument; numbers right after
  `Choices` and `Coverage` count as none; numbers right after `Foundation entries` count as the
  settlements the *From* of that row names, read by the same rule (`own_rows` on the cell), and as
  none where it names none; row N is the N-th line after the header's delimiter line; a row the
  table lacks gives no line, keeps the exit code and prints a `Warning:` line naming the plan and the
  number on stdout; the plan's heading, table and column `From` are checked on every run. The
  description paragraph stands after the one on row numbers and is adapted to question 4. Met; the
  foundation side of row 3 is I-1.
- **To do 5** — each case is in `task-cycle/test_handoff_rows_check.py`: `Choices, row 7`
  (line 393), `Foundation entries, row 9` with *From* `Settlements row 6` (414),
  `Foundation entries row 2` with a *From* naming no settlement (420), `(Choices, row 9; rows 1, 2)`
  (409), the three loop2 forms of *From* (425, 431, 439), row 40 of a shorter table (467, 485), and a
  plan without heading, table or column `From` with a handoff naming no entry, exit 2 naming file
  and field (506, 513, 522). Each expected value is written out and would fail if the reading broke
  (the long task holds rows 7, 9, 2, 5, so a number counted wrongly shows). Met.
- **To do 6** — `task-cycle/skill/planning.md:48-59`: the call `HANDOFF TASK PLAN` with the words the
  task gives, the reference through *Foundation entries*, and the warning the orchestrator sees at
  dispatch. Met.
- **To do 7 / row 5** — `guidelines/coding-check.md:16,19`, both rows `copy`, in alphabetical place.
  Against `product-guidelines/coding/kinds.md:21-22` (`do not copy` only for a file that breaks a rule
  the product holds): both scripts open with a description of their run and exit codes and end with
  `sys.exit(main())`; Ruff (`--ignore-noqa`) and the formatter pass on `handoff_rows_check.py`;
  the size test passes; both follow WAY-344 (`record_form_check.py` as a check of form, exit 1 for
  its missing item, 2 without `cycle.md`). The `# noqa: E402` lines of `record_form_check.py` turn off
  no rule the linter selects (`ruff.toml` selects no `E402`). Met.
- **Row 4** — WAY-148 gains the sentence; the principle of copying the plan word for word stays.
  The clause `tests:`, two sentences of *Rationale* and two ways of *Rejected* change with it; the
  *Rejected* ways are the *Not chosen* of question 3, which row 4 rests on. Met, save I-1.
- **Settlements of the questions** — question 4 answer a (one reading rule for section and *From*),
  question 6 (warning, no error), question 7 (plan fields on every run) are what the code does. No
  reserved choice: standard library only.
- **Fidelity to sources** — I ran the base and the head script on the real handoff of slice 2 of the
  samouczek cycle (loop2 @ `9b0a108`, `reports/executor-2-handoff.md`, with its `task.md` and
  `plan.md`). The base exits 0 with the block holding rows 1 and 9 (the defect *Context* describes);
  the head exits 1 and lists rows 2, 6, 7, 8 and 11, which with the block's 1 and 9 are exactly the
  settlements the plan's *From* of entries 1 ("Settlements rows 1, 2, 7, 8, 9, 11") and 9
  ("Settlements row 6") name. This agrees with the author's probe.

## Against the foundation

- WAY-148: I-1. The binding paragraph holds three sentences; `foundation_check.py` reports no error.
- WAY-344: the plan's three fields are checked every run with exit 2 and a message naming file and
  field, each with a test; the task's reading, reworked through `table_under`, keeps its fields and
  tests.
- WAY-406, WAY-160, WAY-229, WAY-316, WAY-420, WAY-11: the sentences of the skills agree with them.
- No invariant test changed. No part-map change needed (no new file).

## Against the guidelines

`guidelines/coding.md`, `guidelines/coding-check.md`, `guidelines/testing.md` read whole. The script
meets "How a script starts and ends" (description with `python -B …` and the exit codes,
`sys.exit(main())`), the linter, the formatter, the size rule and WAY-344. The tests take their
expected values from the description at the head of the script (WAY-394) and run the command as a
process in a temporary directory (files test, WAY-395).

## The author's own-work check and walk

The requirement named — point 4 on real handoffs — is where the change is weakest, and a probe over
all handoffs of the three cycles would catch it unmet; my run on one of them agrees. The walk is
reported as not performed because the-way's foundation settles no way to a running the-way, with the
cases drawn from the task's requirements and each marked unchecked with that reason, as
`task-cycle/change/walkthrough.md` section 1 gives. No screen changes; no screenshot in the range.

## The structure of the code

`python -B task-cycle/change_file_sizes.py 196ddca2 41a80339`: `task-cycle/handoff_rows_check.py`
258 → 342 lines, the test file 331 → 547; the others small. The size invariant test
(`agent-instructions/test_size_invariant.py`) passes on worktrees of both base and head, so nothing
crosses a threshold. The new functions are short (`row_references`, `own_rows`, `entry_rows`,
`entry_sources`, `warnings`, `table_under`); `settlements` now shares `table_under` with the plan's
reading. No code left without a user; no name stopped being true.

## Declined to judge

none

## Checks run

| Command or method | Exit | What it showed |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` (reviewed worktree) | 0 | 46 tests |
| `python -B instruction-files/check_instructions.py` (reviewed worktree, head) | 0 | 0 error, 0 warn, 5 info |
| `python -B task-cycle/change_file_sizes.py 196ddca2 41a80339` | 0 | sizes above |
| `python -B -m unittest discover -s agent-instructions -p "test_size_invariant.py"`, worktree of the base | 0 | 4 tests |
| the same, worktree of the head | 0 | 4 tests |
| `python -B elements/common/foundation_check.py`, worktree of the head | 0 | `0 errors` |
| `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"`, worktree of the head | 0 | 22 tests |
| `ruff check --ignore-noqa` and `ruff format --check` (Ruff from the main checkout's `.runs/quality-venv`) on the script and its test, worktree of the head | 0, 0 | passed, already formatted |
| `handoff_rows_check.py` of the base (`HANDOFF TASK`) and of the head (`HANDOFF TASK PLAN`) on loop2 samouczek `executor-2-handoff.md`, `task.md`, `plan.md` from `9b0a108` | 0 / 1 | base sees nothing missing; head lists rows 2, 6, 7, 8, 11 |
| probe `reports/review-whole-probe-edges.py` on the head's script | 0 | forms after a table name that the script counts (I-1) |
| manual: diff and `git log` of the range read whole; `cells` on an escaped pipe read from the code | — | M-2 |

Not run: the whole gate (the orchestrator's or CI's, WAY-160) and the other test files of
`task-cycle`, whose code the change does not touch. No command ran longer than 15 minutes; the
longest took under 10 seconds.

## Reach beyond the dispatch

- `task-cycle/plan/SKILL.md:72-120` — the form of the plan's table *Foundation entries* (whether a plan
  with no entries keeps its table), to judge the error on a plan with no table.
- `task-cycle/change/walkthrough.md`, `task-cycle/change/SKILL.md:17-62` — to judge the author's walk
  and the sentence of `return_step.md`.
- `product-guidelines/coding/kinds.md` — the status `copy` of row 5.
- `task-cycle/record_form_check.py:1-60` and `ruff.toml` — the status of that script and its
  `noqa` lines.
- `installation/README.md:76-89` — the command of the check of instruction files.
- `task-cycle/remarks_check.py:1-40` — the form this report's sections take.
- loop2 @ `9b0a108`, `docs/task-cycles/samouczek/` `plan.md`, `task.md`,
  `reports/executor-2-handoff.md`, by `git show` — the source case of the task.

## Working copies

All stood in `.runs/review-whole/` of the task's worktree: the decision indexes, two detached
worktrees (`.runs/review-whole/wt-base` at `196ddca2`, `.runs/review-whole/wt-head` at `41a80339`),
copies of the loop2 files and the run outputs, the probe and its output. The worktrees were removed
with `git worktree remove --force` and `git worktree prune`, and the directory with them; none
remains. Kept beside this report: `reports/review-whole-probe-edges.py` and
`reports/review-whole-probe-edges.txt`. Nothing was written in loop2 or the main checkout.

**Unread material:** 8 decisions of the index of my selection read whole — WAY-148, WAY-406, WAY-420,
WAY-11, WAY-316, WAY-160, WAY-229, WAY-344 (the index lists 61 in full and 79 by heading; of the
headings, none other bore on the change beyond the grading decisions the review SKILL already
carries: WAY-263, WAY-409, WAY-419). Guideline files: none unread.

**Searches not found or unclear:** none
