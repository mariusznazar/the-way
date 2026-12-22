# Author report — whole change

**Status:** done with concerns

Concerns, each under *Choices* or *Checks*: rows 1 and 2 of the settlements are written as a new decision, WAY-429, and not as sentences of WAY-148; the tests were written after the code; the whole `task-cycle` directory ran before the last rewording of one sentence of WAY-429.

## Commits and files

- `25eca06e` — Name the plan's foundation entries in a slice's handoff and say what a large file's agent reads (base `52807c1d`)

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 91 | 55 |
| `task-cycle/change/SKILL.md` | 4 | 1 |
| `task-cycle/handoff_rows_check.py` | 204 | 111 |
| `task-cycle/skill/foundation_step.md` | 3 | 2 |
| `task-cycle/skill/planning.md` | 18 | 11 |
| `task-cycle/test_handoff_rows_check.py` | 265 | 68 |

## Foundation entries

### WAY-429 (new) — `the cycle's`

What does a slice's handoff carry for the rows that its section of the plan names? Holds rows 1 and 2 of *Settlements to record*, plus the paragraph moved out of WAY-148 with its reasons, rejected ways and tests.

- EN: A slice's handoff carries, under its section of the plan, a block for the rows of the task's settlements and a second block for the rows of the plan's foundation entries that the section names, each line naming its table, and the handoff script warns, without changing its exit code, of each line that has nothing after its words.
- PL: Zlecenie agenta kawałka niesie pod sekcją planu blok dla wierszy ustaleń zadania i drugi blok dla wierszy wpisów fundamentu z planu, które sekcja nazywa, każda linia nazywa swoją tabelę, a skrypt ostrzega o linii, po której słowach nic nie stoi, bez zmiany kodu wyjścia.

### WAY-148 (changed) — `the cycle's`

- EN: WAY-148 no longer says what the block under a slice's section holds; that question is now WAY-429, and the rest of WAY-148 is unchanged in meaning.
- PL: WAY-148 nie mówi już, co niesie blok pod sekcją kawałka; to pytanie ma teraz własną decyzję WAY-429, a reszta WAY-148 nie zmienia znaczenia.

WAY-429 carries a pair of examples that no row gives, for the part no test holds (the orchestrator's writing of the identifier or `no entry`). Word for word:

- complies: before it sends a handoff whose section names row 11 of *Foundation entries*, the orchestrator writes after that line the identifier that the report of the foundation step gives for the row, or `no entry` where the row gives none, and leaves the section as the plan wrote it;
- violates: the orchestrator sends a handoff with a line that ends after its words although the entry of its row stands, or replaces a row number of the copied section by the identifier.

The cycle has no plan, so no entry has a plan row.

Rows 3 and 4 are no entries: row 3 is in `task-cycle/skill/foundation_step.md`, row 4 in `task-cycle/change/SKILL.md` and `task-cycle/skill/planning.md`.

WAY-429 takes the next free number of this branch's log (highest before it: WAY-428).

## Checks

| Command | Exit | Note |
|---|---|---|
| `python -B -m unittest discover -s task-cycle -p test_handoff_rows_check.py` | 0 | 57 tests, run on the final state |
| the same test file run against the script of the base (`git show HEAD:task-cycle/handoff_rows_check.py` in a copy) | 1 | 47 failures of 57; I did not read each failure's reason |
| `python -B gate/run_tests.py task-cycle` | 0 | 655 tests, 2 skipped, 2 min 44 s; run before the last rewording of WAY-429's third sentence and of the two `decision:` lines that quote it |
| `ruff.exe format --check task-cycle`, `ruff.exe check task-cycle` | 0, 0 | final state |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors, final state |
| `python -B -m unittest discover -s task-cycle -p test_tracked_files_private_paths.py` | 0 | final state |
| `python -B -m unittest discover -s agent-instructions -p test_size_invariant.py` | 0 | before the last rewording (no script changed after) |
| `python -B -m unittest discover -s agent-instructions -p test_linter_invariant.py` | 0 | the same |

Not run: the whole gate (the handoff and WAY-160 keep it from the author). No invariant test was written or changed. `test-method-citation` was not run on its own; no invariant entry changed.

The tests were written after the code, not before it; the run against the base script above stands for the failing run.

**Changed expected values of existing tests** (cause on the side of the requirement, *To do* of the task):
- lines of the first block open with `- Settlements to record, row <n> — ` (item 3);
- a section naming a row of *Foundation entries* now also needs that row's line in the second block; the test of a row whose *From* names none now expects that line and is renamed (item 1);
- a second run after `--fix` is asserted by exit code and unchanged bytes instead of empty output, and the block lines that stand beside a whole-output assertion carry an identifier, because a bare line is now warned of (item 4);
- `decision:` lines moved from WAY-148 to WAY-429.

## Own-work check

- Requirement most likely unmet: the second acceptance criterion, that a second run on a handoff that `--fix` just filled exits 0 and writes nothing — the new block, the appended identifier and long cells with pipes and dashes could each make a written line not count.
- Check: `--fix` twice on fresh copies of the handoffs of three past cycles of a product, comparing bytes (`reports/author-walk.py`).
- Showed: 74 handoffs (24, 19, 31), no second run that wrote or changed anything, no error.

## Walk through the running product

The change alters a command's output in a terminal. Run on Windows 11, Git Bash, from the worktree root, with the records of the cycles `wiedza`, `odrzucony-zapis-bez-utraty` and `ekran-wyprawy` of the product `loop2`, read by `git show`; the old-form block was removed from each handoff first. Command: `python -B .runs/task-cycles/handoff-rows-foundation-entries/reports/author-walk.py the checkout of the product loop2` (the script stood in `.runs/author/` when it ran), which writes under `.runs/author/walk/`.

| Case | By what | Verdict |
|---|---|---|
| executor handoffs get both blocks, each line naming its table (wiedza slices 3, 11, 17) | `--fix` on the real records | pass |
| `Entry` cells of the forms `D-416 — …`, `(1) D-130, whole`, `7. D-206 changed: …` end with the identifier; `(new) …`, `A new decision …`, invariant and guideline rows get none | reading of the written lines | pass |
| a line with nothing after its words is warned of with table and row, exit 0 | stdout of `--fix` | pass |
| second `--fix` exits 0, writes nothing | bytes compared | pass |
| a row the plan lacks (row 99) gives the warning only; with a missing line the run without `--fix` exits 1 | a written handoff | pass |
| side observation | — | the hand-written lines `- Foundation entries, row <n> = D-…` that the orchestrator of `ekran-wyprawy` put in its handoffs are not lines of the new block and are left alone |

What I did not check: a dispatch of a real agent with the new handoff and the new instruction on a large file (row 4) — it needs a running cycle; handoffs of a slice's reviewer of a group on real records (covered by tests of several sections only); Codex. The `loop2` plans' tables all hold the column `Entry` where they hold `From`, save one older plan (`poprawki-brzmienia-fundamentu`, commit `0ee8fc4a`) that holds neither, so the script errored on it before this change too. No error outside the task's scope seen.

## Choices

- **WAY-429 as a new decision.** WAY-148's block paragraph already had three sentences and its binding sentences 516 words of 600; rows 1 and 2 do not fit. The whole paragraph moved, as WAY-05 and the task's *Questions carried to cycle* give. Rejected: a third paragraph in WAY-148 (over 600 words or joined sentences). Cost if wrong: one number to merge back.
- The identifier appended from the cell `Entry` is stated in the script's head and in `planning.md`, not in a binding sentence of WAY-429. Rejected: a clause in the decision. Cost if wrong: one clause.
- A line that holds only dashes and spaces after its words counts as having nothing after them. Cost if wrong: a warning for a line someone meant to leave so.
- The warning names the handoff's line number besides the table and row, so it stays unambiguous with several sections. Rejected: the whole line, which runs to hundreds of characters.
- The second block is written under the first; either order is read.
- The first block also goes by the new line form with no reading of the old form `- row <n> — `; a handoff filled before the pin moves gets its lines written again, as the task's *Context* accepts.
- The literal byte-order mark in `main` is now written `\ufeff`; same value.

## Reaches beyond the dispatch

- `elements/decisions/skill/SKILL.md`, `read.md`, `decide_entry.md`, `elements/decisions/template.md`, `elements/common/way_of_working.md`, `rules.md`: the foundation step sends the writer there.
- WAY-385 by search: the thresholds of size.
- `task-cycle/plan/SKILL.md`, two passages by search: what the plan says of `Foundation entries, row <n>` and of `fits by ranges`.
- `task-cycle/change/walkthrough.md`: the change alters a command's output.
- Records of past cycles in `the checkout of the product loop2` through `git show`: inputs of the walk.

## Working copies

`.runs/author/` of the worktree (edit scripts, a copy of the base script with the test file, the walk's inputs and outputs): removed. The walk script is kept as `reports/author-walk.py`.

## Other places that state what changed

- Searched: `WAY-148` by `git grep`; across tracked files with whitespace allowed between words: "row's words", "words of the/that row", "identifier to each", "add only the", "check the identifier", "row <n>", "block with", "Foundation entries, row"; "handoff_rows_check", "fits by ranges", "Every file you change", "whole, before".
- Changed: the script's head, `planning.md`, `foundation_step.md`, `change/SKILL.md`, WAY-148 and WAY-429, the `decision:` lines of the test file.
- Left as they are: the other citations of WAY-148 (`task-cycle/skill/SKILL.md`, `plan/SKILL.md`, `review/SKILL.md`, `spec/`, the `derives from` relations of other decisions), which rest on the paragraphs that stayed; `task-cycle/test_request_check.py`, which quotes WAY-148's first sentence; `task-cycle/slice_size.py` and `plan/SKILL.md` section 4, which already say the agent changes such a file by search.
- No code was taken over.

**Unread material:** `elements/decisions/examples.md` and the entries it names, which step 1 of the way of working asks of an entry's writer; the reading of the-way's foundation by the decision index, the part map and glossary entries (I read the entries the handoff names). The search of the whole foundation for WAY-429 (WAY-33) was done by word searches, not by reading each found entry's neighbours.

**Searches not found or unclear:** none
