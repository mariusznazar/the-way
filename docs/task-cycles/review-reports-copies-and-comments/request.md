**State: ready** — corrected for your answers to the two items of *Fix or let through*; nothing waits for your answer.

## What you will see

The review of a whole change now has to report two kinds of weakness it used to let pass in short files: code the change copies from code that already exists, and a comment that breaks the product's rule of comments. The grade stays Minor, so the cycle fixes such a finding before the request opens, but the reviewer can no longer skip it with "below the limit, so I do not raise it". The instruction to the reviewer and the decision it rests on both say "report", not only "grade".

The scripts of the-way that repeated the same code now share it: ten copies of the class that turns an error of the command line into the script's own error, and five copies of the function that keeps text from outside on one line, are replaced by one small module that the scripts import. What the scripts print did not change; a before and after run of thirteen scripts with hostile arguments gave no difference.

Smaller things the task asked for: the description of the small table-cell module no longer lists the scripts that import it; the test that the gate script starts no other program now covers the modules it calls; the instruction for a correction after the stop "nothing can be split off" lists the missing steps, and the request template shows you the full list of steps that then run.

### Underneath

The shared module lives in `elements/common/`, the part for shared rules of form, and the part map now lets the audit part depend on it, as you allowed. Two scripts that measure cost and gate times were touched, which restarts the series of those measures (item 1).

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The audit of cycles starts a new series of gate times and of the cost of cycles, because the gate script and the cost script were changed, the second only by one comment the task asked for. The audit then gives this cycle's gate times and cost as unknown. The task required both changes, so the cycle did not avoid them.
2. When a correction answers "spec first" after the stop "nothing can be split off", the code the stop left is discarded, the way the cycle already does for any open design choice, and the spec and its review run before the rest. The task did not say what becomes of the code; keeping it and designing the division over it was the other way.
3. The decision on how a reviewer grades a structure finding below the threshold now says the reviewer reports it, and gains a pair of examples that the task's row did not give: a reviewer who lists a copied helper in a short file as Minor complies, and one who sees it and leaves it out as "Minor at most" violates. Its rejected ways gained the two the task's source rejects: a question about whether a stranger understands the code, and a separate exception for a stale name or comment.
4. This correction answered your two answers to items of the request (move the shared module to the part for shared rules of form and allow the new dependency of the audit part on it; fix the two small defects of the earlier fix), and the cycle judged that the task did not require the move, while it judged the two small defects to be defects of its own fix.

## Cost

About 54 million tokens in all, across the cycle and its one correction: 26.3 million on the strongest model (the review of the whole change twice, the review of the correction, the model probe) and 27.9 million on the standard one (the author, four turns, and the orchestrator). One round of review with a fix, then one correction with one review; the return step needed no change. The table of stages is in the committed record (Course of the cycle, Record).

## How to merge

Merge in a way that keeps the commits, since the link to the record survives only then.

<details>
<summary>W języku zadania (po polsku)</summary>

**Stan: gotowe** — poprawione według Twoich odpowiedzi na dwie pozycje „Do poprawy albo przepuszczenia”; nic nie czeka na Twoją odpowiedź.

## Co zobaczysz

Przegląd całej zmiany ma teraz zgłaszać dwie słabości, które dotąd przepuszczał w krótkich plikach: kod, który zmiana kopiuje z istniejącego, i komentarz łamiący regułę komentarzy produktu. Waga zostaje Minor, więc cykl naprawia takie ustalenie przed otwarciem prośby, ale recenzent nie może go już pominąć słowami „poniżej limitu, więc nie zgłaszam”. Instrukcja dla recenzenta i decyzja, na której stoi, mówią teraz „zgłasza”, nie tylko „ocenia”.

Skrypty the way, które powtarzały ten sam kod, dzielą go teraz: dziesięć kopii klasy zamieniającej błąd wiersza poleceń na błąd skryptu i pięć kopii funkcji trzymającej obcy tekst w jednej linii zastąpił jeden mały moduł. To, co skrypty wypisują, się nie zmieniło; porównanie przed i po dla trzynastu skryptów z wrogimi argumentami nie dało różnicy.

Drobniejsze rzeczy z zadania: opis małego modułu komórki tabeli nie wylicza już skryptów, które go importują; test, że skrypt bramki nie uruchamia innego programu, obejmuje teraz moduły, które woła; instrukcja korekty po zatrzymaniu „nic nie da się wydzielić” ma brakujące kroki, a szablon prośby pokazuje Ci pełną listę kroków, które potem biegną.

### Pod spodem

Wspólny moduł leży w `elements/common/`, w części na wspólne reguły formy, a mapa części pozwala teraz części audytu od niej zależeć, jak zezwoliłeś. Tknięto dwóch skryptów mierzących koszt i czasy bramki, co zaczyna nową serię tych pomiarów (pozycja 1).

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Do poprawy albo przepuszczenia

none

### Przyjmujesz przez scalenie

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie odpowiada, napisz która.

1. Audyt cykli zaczyna nową serię czasów bramki i kosztu cykli, bo zmieniono skrypt bramki i skrypt kosztu, ten drugi tylko jednym komentarzem, o który prosiło zadanie. Audyt poda wtedy czasy bramki i koszt tego cyklu jako nieznane. Zadanie wymagało obu zmian, więc cykl nie mógł tego uniknąć.
2. Gdy korekta odpowiada „najpierw spec” po zatrzymaniu „nic nie da się wydzielić”, kod, który zatrzymanie zostawiło, jest odrzucany, tak jak cykl już robi przy każdym otwartym wyborze projektowym, a spec i jego przegląd biegną przed resztą. Zadanie nie mówiło, co dzieje się z kodem; drugą drogą było zachowanie go i projektowanie podziału nad nim.
3. Decyzja o ocenie ustalenia o budowie kodu poniżej progu mówi teraz, że recenzent je zgłasza, i dostała parę przykładów, której wiersz zadania nie dawał: recenzent, który wpisuje skopiowaną funkcję w krótkim pliku jako Minor, postępuje zgodnie; ten, który ją widzi i pomija słowami „co najwyżej Minor”, łamie decyzję. W odrzuconych drogach doszły dwie, które odrzuca źródło zadania: pytanie, czy obca osoba zrozumie kod, i osobny wyjątek dla nazwy albo komentarza, który przestał być prawdziwy.
4. Ta korekta odpowiedziała na Twoje dwie odpowiedzi do pozycji prośby (przenieść wspólny moduł do części na wspólne reguły formy i zezwolić na nową zależność części audytu od niej; poprawić dwie drobne wady wcześniejszej poprawki), a cykl uznał, że zadanie nie wymagało przeniesienia, natomiast dwie drobne wady uznał za wady własnej poprawki.

## Koszt

Około 54 milionów tokenów łącznie, w cyklu i jego jednej korekcie: 26,3 mln na najsilniejszym modelu (dwa przeglądy całej zmiany, przegląd korekty, sonda modelu) i 27,9 mln na zwykłym (autor, cztery tury, oraz orkiestrator). Jedna runda przeglądu z poprawką, potem jedna korekta z jednym przeglądem; krok powrotny nie wymagał zmian. Tabela etapów jest w zatwierdzonym zapisie (Przebieg cyklu, Zapis).

## Jak scalić

Scal tak, żeby zachować commity, bo link do zapisu przeżywa tylko wtedy.

</details>

## Technical changes

- `e793c8ff` and `0fb25a46`: the new module with `Parser(failure, **options)` and `display`, its test, and the replacement of ten `class Parser` and five `def display` in the scripts of `task-cycle/`, `process-audit/`, `project-level/` and `elements/common/`; the module stands in `elements/common/`.
- `8af1fa28` and `d9e7c521`: the reviewer's instruction (`task-cycle/review/SKILL.md`), the list of what the whole-change review judges (`task-cycle/review/whole_change.md`), WAY-363, the steps of `task-cycle/skill/correction.md` and the variant row of `task-cycle/skill/request_template.md`; the comment at `cell` in `task-cycle/cycle_stages.py` (settlement 2); the description of `task-cycle/markdown_cell.py`; the test `TextTest` in `task-cycle/test_gate_times.py`.
- `46c165aa`, the fix of the review's blocking findings and its Minor ones: the module moved to `project-level/` (no dependency could be allowed then), `whole_change.md` says a structure finding "is reported and is Minor", the description of `task-cycle/record_form_check.py` names its imports, WAY-363 reflowed without a changed word.
- `fe1c167b`, correction 1 for your answers: the module and its test back in `elements/common/`, every import and path repointed, `process-audit` lists `elements-common` among the parts it may depend on (your allowance, comment 7792830065 on this request, named in the commit), and the sentence of `project-level` in the part map reads as before the change.

## Checks

- Final gate: the CI run on the last head after correction 1, to be written here once it ends; the cycle has no local time of it. The run on the head before the correction, `653be6bb`, was green: [the CI run](https://github.com/mariusznazar/the-way/actions/runs/49957380124), `tests` (Linux) 2 min 3 s, `tests-windows` 12 min 12 s.
- Base `f9f03314`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #173 (`docs/task-cycles/return-accepted-task-to-refinement/cycle.md`, added last in `21d4dce5`), whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs on `fe1c167b` (correction 1), exit 0 each, the author and the reviewer; on `46c165aa` before it: `python -B gate/run_tests.py` for `project-level`, `elements/common`, `elements/part-map`, `agent-instructions`, `task-cycle` and `process-audit`; no agent ran the whole gate. The reviewer ran the same six directories on the fix head.
- `python -B elements/common/foundation_check.py` on `fe1c167b`: exit 0, 0 errors, no listed line. `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, 47 merges of 60, `reminder: no`.
- Own-work check of the author: a before and after run of thirteen scripts with no argument, an unknown option with a newline and an escape character, and extra arguments, from another directory: 0 differences in 39 cases. The reviewer's own probe: 0 differences in 18 cases on the first head, in 17 on the fix head and in 17 on the corrected head.
- Seen failing: the rewritten test of the gate script fails when a call to start a program is added to `markdown_cell.py` or to the shared module, and passes without it.
- No walk through a running product and no screenshot: the change alters instructions to agents, scripts that print the same text, and recorded decisions only.
- On the copy of the record, exit 0 each, one run each after one cleaning: `python -B task-cycle/private_paths_check.py docs/task-cycles/review-reports-copies-and-comments` (15 files, 0 listed), `python -B task-cycle/image_files_check.py docs/task-cycles/review-reports-copies-and-comments` (0 listed), `python -B task-cycle/remarks_check.py` (5 reports, nothing missing; also exit 0 on the original) and `python -B task-cycle/record_form_check.py` (0 reasons; also exit 0 on the original). On this description: `python -B task-cycle/request_check.py` and `python -B task-cycle/private_paths_check.py`, exit 0, one run each before this edit.
- Working copies left: none. Directories of earlier tasks kept: none.
- No check ran longer than 15 minutes.

## Foundation entries

**WAY-363** — marked `row 1` and `the cycle's` for the pair of examples: a reviewer reports, and grades as Minor, each finding about the structure of code that lies below the threshold of the rule of size or in a product with no rule of size.

- complies, the part added: a reviewer who sees that a change copied a helper into a file under the threshold lists the copy as a Minor finding;
- violates, the part added: a reviewer sees a copied helper in a file under the threshold, notes that it would be Minor at most and leaves it out of the findings.

Row 2 of *Settlements to record* is written as the comment at `cell` in `task-cycle/cycle_stages.py`, an entry of no foundation file.

## Minor findings

none. The two Minor findings of the review of the fix (the sentence of `project-level` in the part map, the guideline for shared modules not naming `project-level`) fell away with the move back, and the review of correction 1 found nothing new.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** the task `przeglad zglasza slabosci budowy` (independent), approved 2026-12-16; sources: PR #171 and PR #172 as the task cites them.
- **Process pin:** not moved; the-way itself at `f9f03314`.
- **Spec:** none; the one open choice, where the merged code goes, is a choice of how and was left to the cycle.
- **Route:** one author without a plan, resumed for the fix, the return step and correction 1; the whole-change review failed once on two Important findings (a restated grade in `whole_change.md`; a part dependency no source allows), one fix, one review of it, passed.
- **Plan:** none.
- **Choices:** 1 other choice, the place of the shared module, which you answered at the request (correction 1: `elements-common`, with the dependency allowed); questions table in the committed record.
- **Blocking findings left:** none.
- **Corrections:** correction 1 — your remarks, comment 7792830065 on this request, `reports/correction-1-remarks.md` in the record; no reset of the branch, the correction is the commit `fe1c167b` on top of the head `653be6bb`; reviewed once, `PASS fe1c167b`.
- **Record:** [the committed copy of the record](https://github.com/mariusznazar/the-way/tree/7147f9c47afaad5c3f1fd129fdc3e253fae07750/docs/task-cycles/review-reports-copies-and-comments), by the SHA of the commit that adds it, with the table of stages in `stages.md`.
