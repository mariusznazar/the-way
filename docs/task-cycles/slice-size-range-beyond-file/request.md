**State: draft** — the code is finished and reviewed; the final gate (CI) on the last head has not reported yet, and nothing below waits for your answer.

## What you will see

The script that measures the slices of a plan before the agents start work now says which range of reading is wrong. A range in a slice's *Read* that ends past the last line of its file leaves the slice `unchecked`, with the reason "`<range>` goes beyond the file's N lines". This holds for a slice that fits and for a slice that is too large, and also when the script counts the file whole. Before, a slice that was too large only by its reading made the script stop with a Python error, and a slice that fit passed as `fits` although its agent would read lines that do not exist. A slice over the limit of files to change stays `too large`, with the bad range among its reasons. Slices whose ranges lie inside their files get the same verdict and the same numbers as before.

### Underneath

The check of each range against the length of its file now runs for every file, not only for the files counted by ranges, and the second measurement that looks for `fits by ranges` skips a trial that has problems instead of comparing a missing size.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

none

## Cost

About 21 minutes of working time in one session, 14.6 million tokens in all, of which the one author (a cheaper model, Haiku) took about 6.7 million over three turns, and the reviewer (Opus) about 4.5 million over two turns. One review of the whole change failed on one blocking finding (the layout of one call in a new test, which breaks the formatter's rule), and one fix and one review of that fix followed; the review of the fix passed. The table of stages is in the committed record, `stages.md`.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>W języku zadania (po polsku)</summary>

**Stan: szkic** — kod jest gotowy i sprawdzony; końcowa bramka (CI) na ostatnim commicie jeszcze nie odpowiedziała, a nic poniżej nie czeka na Twoją odpowiedź.

## Co zobaczysz

Skrypt mierzący kawałki planu przed startem agentów wskazuje teraz, który zakres czytania jest zły. Zakres w polu *Read* kawałka, który kończy się za ostatnią linią pliku, zostawia kawałek jako `unchecked` z powodem „`<zakres>` goes beyond the file's N lines”. Dotyczy to kawałka, który się mieści, i kawałka za dużego, także gdy skrypt liczy plik w całości. Wcześniej kawałek za duży przez samą lekturę kończył skrypt błędem Pythona, a kawałek, który się mieścił, przechodził jako `fits`, choć jego agent czytałby nieistniejące linie. Kawałek ponad limitem plików do zmiany zostaje `too large`, a zły zakres stoi wśród jego powodów. Kawałki, których zakresy mieszczą się w plikach, dostają ten sam werdykt i te same liczby co przed zmianą.

### Pod spodem

Sprawdzenie każdego zakresu względem długości pliku działa teraz dla każdego pliku, nie tylko dla plików liczonych po zakresach, a drugi pomiar, który szuka werdyktu `fits by ranges`, pomija próbę z problemami zamiast porównywać brakujący rozmiar.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Napraw albo przepuść

none

### Akceptujesz przez scalenie

none

## Koszt

Około 21 minut pracy w jednej sesji, 14,6 mln tokenów, z czego autor (tańszy model, Haiku) wziął około 6,7 mln w trzech turach, a recenzent (Opus) około 4,5 mln w dwóch. Przegląd całej zmiany odrzucił kod z jednym błędem blokującym (układ jednego wywołania w nowym teście łamie regułę formatera); poprawka i przegląd poprawki przeszły.

## Jak scalić

Scal commitem scalającym, który zachowuje commity, bo link do zapisu cyklu przeżywa tylko tak.

</details>

## Technical changes

- `6aae64d2` — `task-cycle/slice_size.py`: `measure` checks every range of *Read* against the file's lines before it decides whether the lines are counted, so a file counted whole no longer skips the check (the `continue` before the bounds check is gone); `fitted_by_ranges` skips a trial that has problems before comparing sizes; the description at the head now says that a range beyond its file leaves the slice `unchecked` also where the file counts whole, that it is named at the first measure, and that a slice over the limit of files stays `too large` with the range among its reasons. `task-cycle/test_slice_size.py`: five tests — case (a) too large by reading, case (b) fits, a file read whole and beyond, a slice over the limit of files, and the guard of `fitted_by_ranges`.
- `7bc3a59d` — the fix for the review of the whole change: the call in a new test laid out as the formatter leaves it (blocking), the comment of the guard reworded to say why the skipped trial has no size (Minor), and the opening description re-wrapped without a change of words (Minor).

## Checks

- Final gate: the CI run on the request's last head; the cycle has no local time of it. Its result is written here once the run ends.
- Own-work checks: the author's `python -B gate/run_tests.py task-cycle` exit 0 on `6aae64d2` (before the fix, the new tests failed with 3 failures and 2 errors, the defect itself); after the fix, `ruff format --check`, `ruff check`, `python -B -m unittest agent-instructions/test_linter_invariant.py`, `python -B task-cycle/test_slice_size.py` and `python -B gate/run_tests.py task-cycle`, exit 0 each, on `7bc3a59d`. The reviewer ran the formatter test and Ruff itself, and a mutation of the new condition, which 4 existing tests caught. `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line.
- The author could not run the formatter and the linter in its first round, since it looked for Ruff in the system's Python; this is what the blocking finding came from.
- Failing before the change, taken from the final gate of the merged request #177 (CI on its last head `6b3c0890`, green): none; base `fad4c659` is a merge commit whose files equal those of its second parent, so the gate was not run on it.
- No check failed or did not run, except the CI run still to report.

## Foundation entries

none — rows 1 and 2 of *Settlements to record* went to the code (the description at the head of `task-cycle/slice_size.py` and its tests), as the task says.

## Minor findings

none — both Minor findings of the review of the whole change (the false reason in a comment, the uneven line breaks of the description) were fixed in `7bc3a59d`, and the review of the fix found none.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task: the script measuring the slices of a plan names a range beyond its file instead of stopping with an error; task document frozen from the author's notes, ready for cycle, 2026-12-20.
- **Process pin:** none; the-way itself.
- **Spec:** none; both questions to settle carried an answer and a source.
- **Route:** one author without a plan; the change is two files that one agent holds.
- **Plan:** none.
- **Choices:** 0 other choices of the cycle; the questions table is in the record.
- **Blocking findings left:** none.
- **Record:** pending the SHA of the commit that adds it.
