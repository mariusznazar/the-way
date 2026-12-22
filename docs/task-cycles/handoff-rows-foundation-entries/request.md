**State: ready** — one question below waits for your answer, on the one case the cycle did not try; everything else you accept by merging.

## What you will see

When a large change is cut into slices and each slice goes to its own agent, the agent's instructions now say more:

- Under the copied part of the plan there is a second list. It gives, for each entry of the plan's table of rule entries that the part names, the words of that entry and, where the entry already has a number, that number. Every line of both lists says which table it comes from, so "row 11" of one can no longer be read as "row 11" of the other.
- The script that fills these lists now warns about a line that ends without a number or the words "no entry", and says what to write there. It does not stop the work.
- Where a file is too large to read whole, the slice agent is now told so, and is told to read only the named parts and to change the file by searching.

### Underneath

The rule about what a slice's instructions carry moved out of an older rule into a new one, because the new sentences did not fit within the older rule's word limit.

## For you to decide

### Needed from you

none

### Fix or let through

1. No real slice agent has yet been started with the new instructions, neither with the second list nor with a file too large to read whole. If an agent reads the new sentence about the large file wrongly, you find out in the next large cycle: the agent reads the whole file anyway, or changes too little of it. Running a trial in this request costs a session with a made-up slice on a large file and a round of review; the risk that stays is that a made-up slice behaves unlike a real one. Making a task of a trial costs a later session and leaves the risk until then; undoing it, nothing. Letting it through costs nothing today, and the next large cycle is the first real test; undoing it later is one correction of two sentences. I recommend letting it through, since the large tasks ahead will exercise it at once. Its weak point: a wrong reading then costs one slice of a real task. Try it in this request, make a task of it, or let it through?

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A line that ends in nothing but a dash counts as having nothing after its words, so it is warned about. The other way, treating a dash as an answer, would let an unfinished line pass silently.
3. The warning names the line number in the agent's instructions besides the table and row. Printing the whole line was the other way; such lines run to hundreds of characters.
4. The script also finds a second list that stands below other text, so that it does not write the list twice. The other way was to require the two lists to stand together.
5. The rule that the script itself adds the number when the plan's entry begins with it is described in the script and in the instructions of whoever leads the cycle, not in the rule itself. Putting it in the rule would make it binding.
6. A new rule says what the two lists under a slice's part of the plan carry and when the warning appears. It comes with one example of right and wrong conduct for the person leading the cycle, shown under "Foundation entries" below.
7. The older rule on how the stages of a cycle pass their work no longer says what the list under a slice's part holds; that moved to the new rule. Its other sentences keep their meaning.
8. The tests that hold sentences of the older rule now point at the new one, one test was renamed to match the new behaviour, and new tests were added for the new behaviour.

## Cost

About 42 minutes of working time, 26.9 million tokens (26.0 million of them read from cache): Claude Sonnet 5.6 for the author and the leading agent, Claude Opus 5.6 for the reviewers. Two rounds of fix and review, one of them after a finding that blocked. The table of stages: https://github.com/mariusznazar/the-way/blob/88b37d39a154006d283ec0d964f6ef9e4b129623/docs/task-cycles/handoff-rows-foundation-entries/stages.md

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — poniżej jedno pytanie czeka na Twoją odpowiedź, o jedyny przypadek, którego cykl nie wypróbował; resztę akceptujesz, scalając.

## Co zobaczysz

Gdy dużą zmianę dzieli się na kawałki i każdy dostaje osobnego agenta, zlecenie agenta mówi teraz więcej:

- Pod skopiowaną częścią planu stoi druga lista. Dla każdego wpisu z planowej tabeli wpisów o regułach, który ta część nazywa, podaje słowa wpisu i jego numer tam, gdzie wpis już ma numer. Każda linia obu list mówi, z której tabeli pochodzi, więc „wiersz 11” jednej nie da się już przeczytać jako „wiersz 11” drugiej.
- Skrypt, który wypełnia te listy, ostrzega o linii zakończonej bez numeru i bez słów „no entry” i mówi, co tam wpisać. Nie zatrzymuje pracy.
- Gdy plik jest zbyt duży, żeby przeczytać go w całości, agent kawałka dostaje o tym informację: czyta tylko wskazane zakresy i zmienia plik przez wyszukiwanie.

### Pod spodem

Zasada o tym, co niesie zlecenie kawałka, przeszła ze starszej reguły do nowej, bo nowe zdania nie mieściły się w limicie słów starszej.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

1. Żaden prawdziwy agent kawałka nie dostał jeszcze nowego zlecenia — ani z drugą listą, ani z plikiem zbyt dużym do czytania w całości. Jeśli agent źle zrozumie nowe zdanie o dużym pliku, dowiesz się o tym w następnym dużym cyklu: agent mimo to przeczyta cały plik albo zmieni w nim za mało. Próba w tym PR-ze to sesja z wymyślonym kawałkiem na dużym pliku i runda przeglądu; zostaje ryzyko, że wymyślony kawałek zachowa się inaczej niż prawdziwy. Zadanie na taką próbę to późniejsza sesja, a ryzyko trwa do tego czasu; cofnięcie nic nie kosztuje. Przepuszczenie dziś nic nie kosztuje, a pierwszym prawdziwym testem będzie następny duży cykl; późniejsza naprawa to jedna korekta dwóch zdań. Polecam przepuścić, bo nadchodzące duże zadania od razu tego użyją. Słaba strona: błędne zrozumienie kosztuje wtedy jeden kawałek prawdziwego zadania. Wypróbować w tym PR-ze, zrobić z tego zadanie, czy przepuścić?

### Akceptujesz, scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie odpowiada, powiedz który.

2. Linia, która po słowach ma tylko myślnik, liczy się jako pusta, więc dostaje ostrzeżenie. Inaczej niedokończona linia przeszłaby po cichu.
3. Ostrzeżenie podaje numer linii w zleceniu obok tabeli i wiersza. Drukowanie całej linii odpadło, bo takie linie mają setki znaków.
4. Skrypt znajduje drugą listę także pod innym tekstem, żeby nie dopisać jej po raz drugi. Inną drogą było wymaganie, żeby obie listy stały razem.
5. To, że skrypt sam dopisuje numer, gdy wpis w planie się od niego zaczyna, opisują skrypt i instrukcja prowadzącego cykl, a nie sama reguła. Wpisanie tego do reguły uczyniłoby to wiążącym.
6. Nowa reguła mówi, co niosą obie listy pod częścią planu i kiedy pojawia się ostrzeżenie. Ma jeden przykład dobrego i złego postępowania prowadzącego cykl, podany niżej w „Foundation entries”.
7. Starsza reguła o przekazywaniu pracy między etapami cyklu nie mówi już, co niesie lista pod częścią planu; to przeszło do nowej reguły. Pozostałe jej zdania nie zmieniają znaczenia.
8. Testy trzymające zdania starszej reguły wskazują teraz nową, jeden test zmienił nazwę zgodnie z nowym zachowaniem, a nowe testy sprawdzają nowe zachowanie.

## Koszt

Około 42 minut pracy, 26,9 mln tokenów (w tym 26,0 mln czytanych z pamięci podręcznej): Claude Sonnet 5.6 dla autora i prowadzącego, Claude Opus 5.6 dla recenzentów. Dwie rundy poprawki i przeglądu, jedna po uwadze blokującej. Tabela etapów: https://github.com/mariusznazar/the-way/blob/88b37d39a154006d283ec0d964f6ef9e4b129623/docs/task-cycles/handoff-rows-foundation-entries/stages.md

## Jak scalić

Scal z commitem scalającym, który zachowuje commity, bo tylko wtedy link do zapisu cyklu przetrwa.

</details>

## Technical changes

The handoff script now names both tables and fills both blocks; three instructions and the decision log say the same.

- `25eca06e` — `task-cycle/handoff_rows_check.py` (the second block for rows of *Foundation entries*, the identifier from the cell *Entry*, lines naming their table, the warning), its tests, `task-cycle/skill/planning.md`, `task-cycle/skill/foundation_step.md` (a plan row beside each entry in the report), `task-cycle/change/SKILL.md` (the exception for a file that fits only by ranges), `foundations/decisions.md` (WAY-429 new, WAY-148 narrowed).
- `631ad9e6` — the fix of the four Minor findings of the review of the whole change: a block standing below text is read, any dash after the words counts as nothing, three more behaviours tested, a command kept on one line.
- `814998b2` — the return step: the sentence of WAY-429 on the warning states the lines it covers.
- `7bf76b70` — the fix of the return step's blocking finding: `planning.md` states the warning with the same qualifications.

## Checks

The final gate is the CI run on the request's last head; the checks below are those of the cycle.

- Final gate: the CI run on the last head, not yet run
- Failing before the change, taken from the final gate of the merged request #178 (CI on its last head `45419339`, green): none; base `52807c1d` is a merge commit whose files equal those of its second parent, so the gate was not run on it.
- Own-work checks: the author ran `--fix` twice on fresh copies of the handoffs of three past cycles of a product, 74 handoffs, and no second run wrote or changed anything; after the fixes, the tests of the second run and of both block orders pass. `python -B gate/run_tests.py task-cycle` exit 0, 659 tests, 2 skipped (author, `7bf76b70`). The tests of the first commit were written after its code; the author ran them against the base script, where 47 of 57 failed, and did not read each reason.
- `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line.
- Not checked: a real slice agent dispatched with the new handoff and the new instruction on a large file, which needs a running cycle; the slice's reviewer of a group on real records; Codex.
- Request description: form check and private-paths check, last run exit 0.
- Checks on the committed copy of the record, 1 run each: `python -B task-cycle/private_paths_check.py docs/task-cycles/handoff-rows-foundation-entries` exit 0; `python -B task-cycle/image_files_check.py docs/task-cycles/handoff-rows-foundation-entries` exit 0; `python -B task-cycle/remarks_check.py docs/task-cycles/handoff-rows-foundation-entries` exit 0 (the original and the copy); `python -B task-cycle/record_form_check.py docs/task-cycles/handoff-rows-foundation-entries` exit 0 (the original and the copy).
- No check failed. No working copy was left.

## Foundation entries

- **WAY-429** (new, `the cycle's`; holds rows 1 and 2 of *Settlements to record*, which did not fit WAY-148, WAY-05): a slice's handoff carries under its section of the plan a block for the settlement rows and a second block for the foundation-entry rows of the plan that the section names, each line naming its table, and the script warns, without changing its exit code, of each such line that has nothing after its words. The added pair of examples:
  - complies: before it sends a handoff whose section names row 11 of *Foundation entries*, the orchestrator writes after that line the identifier that the report of the foundation step gives for the row, or `no entry` where the row gives none, and leaves the section as the plan wrote it;
  - violates: the orchestrator sends a handoff with a line that ends after its words although the entry of its row stands, or replaces a row number of the copied section by the identifier.
- **WAY-148** (changed, `the cycle's`): it no longer says what the block under a slice's section holds; that is WAY-429's question now, and the rest keeps its meaning.
- Rows 3 and 4 are no entries: row 3 is in `task-cycle/skill/foundation_step.md`, row 4 in `task-cycle/change/SKILL.md` and `task-cycle/skill/planning.md`.
- Tests with a `decision:` line: in `task-cycle/test_handoff_rows_check.py` the lines move from WAY-148 to WAY-429, one test is renamed (`test_an_entry_whose_cell_from_names_no_row_gets_its_own_line_and_no_settlement`), and new tests cite WAY-429. No invariant test changed.

## Minor findings

One wording gap in the new rule's account of its tests, which misleads nobody.

- Review of the return step, `foundations/decisions.md`, the *Verification* of WAY-429: "it warns of a line with nothing after its words", without the qualifications that tests hold. The fix `7bf76b70` added the qualification of the named row; the reviewer of the fix wrote that the clause "still does not mention dashes; it summarises what the tests hold and misleads no one".
- The review of that fix also named as Minor the defect listed under *Findings outside the task's scope*.

## Findings outside the task's scope

One sentence of the instructions of whoever leads a cycle says a little more than the script does; the same run still warns of the line it concerns.

- Named by the author of the last fix as left uncorrected: `task-cycle/skill/planning.md`, "The script itself ends a line of the second block with the identifier that begins the row's cell *Entry*" — the script does so only for a line it writes (its head says so), not for a line already in the handoff. It restates the script and no entry.

## Course of the cycle

- **Task and sources:** an independent task from the author's backlog, accepted 2026-12-22: a slice's handoff names the decisions it concerns and says which large file is read only by ranges.
- **Process pin:** the-way itself at `52807c1d`.
- **Spec:** none; the task's settled rows and questions left no open design choice.
- **Route:** one author without a plan, on the orchestrator's class, since the change joins a script, its tests, three instructions and a decision near its word limit.
- **Plan:** none.
- **Choices:** two rows in the questions table of the record: who answers in place of the human, and the reading the author left to the reviewer.
- **Blocking findings left:** none.
- **Record:** https://github.com/mariusznazar/the-way/blob/88b37d39a154006d283ec0d964f6ef9e4b129623/docs/task-cycles/handoff-rows-foundation-entries/cycle.md
