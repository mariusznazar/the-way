**State: ready** — two items under *Fix or let through* wait for your answer; nothing else does.

## What you will see

The review of a whole change now has to report two kinds of weakness it used to let pass in short files: code the change copies from code that already exists, and a comment that breaks the product's rule of comments. The grade stays Minor, so the cycle fixes such a finding before the request opens, but the reviewer can no longer skip it with "below the limit, so I do not raise it". The instruction to the reviewer and the decision it rests on both say "report", not only "grade".

The scripts of the-way that repeated the same code now share it: ten copies of the class that turns an error of the command line into the script's own error, and five copies of the function that keeps text from outside on one line, are replaced by one small module that the scripts import. What the scripts print did not change; a before and after run of thirteen scripts with hostile arguments gave no difference.

Smaller things the task asked for: the description of the small table-cell module no longer lists the scripts that import it; the test that the gate script starts no other program now covers the modules it calls; the instruction for a correction after the stop "nothing can be split off" lists the missing steps, and the request template shows you the full list of steps that then run.

### Underneath

The shared module lives in `project-level/`, because every part that needs it already depends on that part and so no dependency between parts was added. Two scripts that measure cost and gate times were touched, which restarts the series of those measures (item 3).

## For you to decide

### Needed from you

none

### Fix or let through

1. The shared command-line module could not be put where it fits best, in the part for shared rules of form (`elements-common`), because `process-audit` does not depend on that part, and adding the dependency is yours to allow. I put the module in `project-level/`, which every importing part already reaches. Whoever works on that part later finds a module of the command line in a part that answers for project definitions and plans, and the part's description grew by one clause to say so. Moving the module to `elements-common` and allowing the new dependency costs a correction round with its review and a line in the part map; undoing it costs the same. Making a task of the move leaves things as they are; undoing it, nothing. Letting it through accepts the place; undoing it later costs a move of one file and the imports of seventeen scripts. I recommend letting it through, since nothing breaks and every part already reaches the module. Its weak point: the next reader looks for shared command-line code in `elements-common` and finds it elsewhere. Move it with your allowance in this request, make a task of it, or let it through? (Course of the cycle, Choices)
2. Two small defects of the fix remain. The sentence of `project-level` in the part map now reads as if "not for the rest of how a line is made" were about lines of output instead of the line of a task in the backlog. The guideline for modules shared between scripts does not name `project-level`, so an agent that changes the new module later is not sent to read the rule that importing runs nothing; the module meets that rule today. Whoever reads the part map can misread the sentence once; whoever edits the module later may skip one rule. Fixing both in this request costs a correction round with its review; undoing it, nothing. A task costs a later session; undoing it, nothing. Letting it through leaves both until someone meets them. I recommend fixing them in this request, since each is a one-line edit. Its weak point: a correction round for two sentences. Fix them in this request, make a task of them, or let them through? (Minor findings, 1 and 2)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. The audit of cycles starts a new series of gate times and of the cost of cycles, because the gate script and the cost script were changed, the second only by one comment the task asked for. The audit then gives this cycle's gate times and cost as unknown. The task required both changes, so the cycle did not avoid them.
4. When a correction answers "spec first" after the stop "nothing can be split off", the code the stop left is discarded, the way the cycle already does for any open design choice, and the spec and its review run before the rest. The task did not say what becomes of the code; keeping it and designing the division over it was the other way.
5. The decision on how a reviewer grades a structure finding below the threshold now says the reviewer reports it, and gains a pair of examples that the task's row did not give: a reviewer who lists a copied helper in a short file as Minor complies, and one who sees it and leaves it out as "Minor at most" violates. Its rejected ways gained the two the task's source rejects: a question about whether a stranger understands the code, and a separate exception for a stale name or comment.

## Cost

About 39 million tokens in all: 21.1 million on the strongest model (the review of the whole change twice, the model probe) and 18.0 million on the standard one (the author, three turns, and the orchestrator). One round of review with a fix; the return step needed no change. The table of stages is in the committed record (Course of the cycle, Record).

## How to merge

Merge in a way that keeps the commits, since the link to the record survives only then.

<details>
<summary>W języku zadania (po polsku)</summary>

**Stan: gotowe** — dwie pozycje w „Do poprawy albo przepuszczenia” czekają na Twoją odpowiedź; nic innego nie czeka.

## Co zobaczysz

Przegląd całej zmiany ma teraz zgłaszać dwie słabości, które dotąd przepuszczał w krótkich plikach: kod, który zmiana kopiuje z istniejącego, i komentarz łamiący regułę komentarzy produktu. Waga zostaje Minor, więc cykl naprawia takie ustalenie przed otwarciem prośby, ale recenzent nie może go już pominąć słowami „poniżej limitu, więc nie zgłaszam”. Instrukcja dla recenzenta i decyzja, na której stoi, mówią teraz „zgłasza”, nie tylko „ocenia”.

Skrypty the way, które powtarzały ten sam kod, dzielą go teraz: dziesięć kopii klasy zamieniającej błąd wiersza poleceń na błąd skryptu i pięć kopii funkcji trzymającej obcy tekst w jednej linii zastąpił jeden mały moduł. To, co skrypty wypisują, się nie zmieniło; porównanie przed i po dla trzynastu skryptów z wrogimi argumentami nie dało różnicy.

Drobniejsze rzeczy z zadania: opis małego modułu komórki tabeli nie wylicza już skryptów, które go importują; test, że skrypt bramki nie uruchamia innego programu, obejmuje teraz moduły, które woła; instrukcja korekty po zatrzymaniu „nic nie da się wydzielić” ma brakujące kroki, a szablon prośby pokazuje Ci pełną listę kroków, które potem biegną.

### Pod spodem

Wspólny moduł leży w `project-level/`, bo każda część, która go potrzebuje, już od niej zależy, więc nie doszła żadna zależność między częściami. Tknięto dwóch skryptów mierzących koszt i czasy bramki, co zaczyna nową serię tych pomiarów (pozycja 3).

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Do poprawy albo przepuszczenia

1. Wspólnego modułu wiersza poleceń nie dało się położyć tam, gdzie pasuje najlepiej, w części na wspólne reguły formy (`elements-common`), bo `process-audit` od niej nie zależy, a dodanie zależności to Twoja zgoda. Położyłem moduł w `project-level/`, do którego sięgają wszystkie importujące części. Kto później pracuje przy tej części, znajdzie moduł wiersza poleceń w części od definicji i planów projektów, a opis części urósł o jedno zdanie. Przeniesienie do `elements-common` z Twoją zgodą na zależność kosztuje rundę korekty z przeglądem i linię w mapie części; cofnięcie kosztuje tyle samo. Zadanie zostawia stan taki, jaki jest; cofnięcie nic nie kosztuje. Przepuszczenie przyjmuje to miejsce; cofnięcie później to przeniesienie jednego pliku i importów siedemnastu skryptów. Polecam przepuścić, bo nic się nie psuje, a każda część już sięga do modułu. Słabość: kolejny czytelnik szuka wspólnego kodu wiersza poleceń w `elements-common` i znajduje go gdzie indziej. Przenieść z Twoją zgodą w tej prośbie, zrobić zadanie czy przepuścić? (Przebieg cyklu, Wybory)
2. Zostały dwie drobne wady poprawki. Zdanie o `project-level` w mapie części czyta się teraz tak, jakby „nie za resztę tego, jak powstaje linia” dotyczyło linii wyjścia, a nie linii zadania w backlogu. Wytyczne dla modułów dzielonych między skryptami nie wymieniają `project-level`, więc agent zmieniający nowy moduł nie zostanie odesłany do reguły, że import niczego nie uruchamia; moduł dziś ją spełnia. Czytelnik mapy może raz źle odczytać zdanie, a kto później edytuje moduł, może pominąć jedną regułę. Poprawka w tej prośbie kosztuje rundę korekty z przeglądem; cofnięcie nic nie kosztuje. Zadanie kosztuje późniejszą sesję; cofnięcie nic. Przepuszczenie zostawia obie wady, aż ktoś na nie trafi. Polecam poprawić w tej prośbie, bo każda to edycja jednej linii. Słabość: runda korekty dla dwóch zdań. Poprawić w tej prośbie, zrobić zadanie czy przepuścić? (Minor findings, 1 i 2)

### Przyjmujesz przez scalenie

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie odpowiada, napisz która.

3. Audyt cykli zaczyna nową serię czasów bramki i kosztu cykli, bo zmieniono skrypt bramki i skrypt kosztu, ten drugi tylko jednym komentarzem, o który prosiło zadanie. Audyt poda wtedy czasy bramki i koszt tego cyklu jako nieznane. Zadanie wymagało obu zmian, więc cykl nie mógł tego uniknąć.
4. Gdy korekta odpowiada „najpierw spec” po zatrzymaniu „nic nie da się wydzielić”, kod, który zatrzymanie zostawiło, jest odrzucany, tak jak cykl już robi przy każdym otwartym wyborze projektowym, a spec i jego przegląd biegną przed resztą. Zadanie nie mówiło, co dzieje się z kodem; drugą drogą było zachowanie go i projektowanie podziału nad nim.
5. Decyzja o ocenie ustalenia o budowie kodu poniżej progu mówi teraz, że recenzent je zgłasza, i dostała parę przykładów, której wiersz zadania nie dawał: recenzent, który wpisuje skopiowaną funkcję w krótkim pliku jako Minor, postępuje zgodnie; ten, który ją widzi i pomija słowami „co najwyżej Minor”, łamie decyzję. W odrzuconych drogach doszły dwie, które odrzuca źródło zadania: pytanie, czy obca osoba zrozumie kod, i osobny wyjątek dla nazwy albo komentarza, który przestał być prawdziwy.

## Koszt

Około 39 milionów tokenów łącznie: 21,1 mln na najsilniejszym modelu (dwa przeglądy całej zmiany, sonda modelu) i 18,0 mln na zwykłym (autor, trzy tury, oraz orkiestrator). Jedna runda przeglądu z poprawką; krok powrotny nie wymagał zmian. Tabela etapów jest w zatwierdzonym zapisie (Przebieg cyklu, Zapis).

## Jak scalić

Scal tak, żeby zachować commity, bo link do zapisu przeżywa tylko wtedy.

</details>

## Technical changes

- `e793c8ff` and `0fb25a46`: the new module with `Parser(failure, **options)` and `display`, its test, and the replacement of ten `class Parser` and five `def display` in the scripts of `task-cycle/`, `process-audit/`, `project-level/` and `elements/common/`; the module sat in `elements/common/` at this point.
- `8af1fa28` and `d9e7c521`: the reviewer's instruction (`task-cycle/review/SKILL.md`), the list of what the whole-change review judges (`task-cycle/review/whole_change.md`), WAY-363, the steps of `task-cycle/skill/correction.md` and the variant row of `task-cycle/skill/request_template.md`; the comment at `cell` in `task-cycle/cycle_stages.py` (settlement 2); the description of `task-cycle/markdown_cell.py`; the test `TextTest` in `task-cycle/test_gate_times.py`.
- `46c165aa`, the fix of the review's blocking findings and its Minor ones: the module and its test moved to `project-level/`, `process-audit` no longer lists `elements-common`, `whole_change.md` says a structure finding "is reported and is Minor", the description of `task-cycle/record_form_check.py` names its imports, WAY-363 reflowed without a changed word.

## Checks

- Final gate: the CI run on the last head, to be written here once it ends; the cycle has no local time of it.
- Base `f9f03314`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #173 (`docs/task-cycles/return-accepted-task-to-refinement/cycle.md`, added last in `21d4dce5`), whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs on `46c165aa`, exit 0 each: `python -B gate/run_tests.py` for `project-level`, `elements/common`, `elements/part-map`, `agent-instructions`, `task-cycle` and `process-audit`; no agent ran the whole gate. The reviewer ran the same six directories on the fix head.
- `python -B elements/common/foundation_check.py` on `46c165aa`: exit 0, 0 errors, no listed line. `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, 47 merges of 60, `reminder: no`.
- Own-work check of the author: a before and after run of thirteen scripts with no argument, an unknown option with a newline and an escape character, and extra arguments, from another directory: 0 differences in 39 cases. The reviewer's own probe: 0 differences in 18 cases on the first head and in 17 on the fix head.
- Seen failing: the rewritten test of the gate script fails when a call to start a program is added to `markdown_cell.py` or to the shared module, and passes without it.
- No walk through a running product and no screenshot: the change alters instructions to agents, scripts that print the same text, and recorded decisions only.
- Form check, check of private paths, image check, remarks check and check of the form of the rounds on the copy of the record: to be written here after the copy is committed.
- Working copies left: none. Directories of earlier tasks kept: none.
- No check ran longer than 15 minutes.

## Foundation entries

**WAY-363** — marked `row 1` and `the cycle's` for the pair of examples: a reviewer reports, and grades as Minor, each finding about the structure of code that lies below the threshold of the rule of size or in a product with no rule of size.

- complies, the part added: a reviewer who sees that a change copied a helper into a file under the threshold lists the copy as a Minor finding;
- violates, the part added: a reviewer sees a copied helper in a file under the threshold, notes that it would be Minor at most and leaves it out of the findings.

Row 2 of *Settlements to record* is written as the comment at `cell` in `task-cycle/cycle_stages.py`, an entry of no foundation file.

## Minor findings

1. `foundations/part_map.md:95-98`, the sentence of `project-level`: "The fix put the new clause between 'the derivation of the identifier of a task of a plan' and the qualification that belongs to it, so the sentence now reads '… and for the module that scripts of several parts import for the parser of their command line and for holding text they do not control inside one line of their output, but not for the rest of how a line is made, which the rules of the task place say (WAY-107).' 'A line' was the line of a task in the backlog; it now follows 'one line of their output', and a reader can take the exclusion to be about lines of output. The reference to WAY-107 lets a careful reader recover it, so it is Minor." Found by the review of the fix. Fix: put the module clause after "(WAY-107)", as its own sentence.
2. `guidelines/coding-shared-module.md:4` and `:38-43`: "The kind `shared-module` gives its *Applies to* as `relation-model · process-audit · task-cycle · elements-common` and the same directories under *Where in code*. The fix moved a file of that kind into `project-level`, which neither line names, so an agent that later changes `project-level/command_line.py` selects its guidelines by `product-guidelines/reading.md` without this file, and does not read the rule 'Importing runs nothing', which no invariant checks for this module. The module meets the rule today." Found by the review of the fix. Fix: add `project-level` to *Applies to* and `project-level/` to *Where in code*.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** the task `przeglad zglasza slabosci budowy` (independent), approved 2026-12-16; sources: PR #171 and PR #172 as the task cites them.
- **Process pin:** not moved; the-way itself at `f9f03314`.
- **Spec:** none; the one open choice, where the merged code goes, is a choice of how and was left to the cycle.
- **Route:** one author without a plan, resumed for the fix and the return step; the whole-change review failed once on two Important findings (a restated grade in `whole_change.md`; a part dependency no source allows), one fix, one review of it, passed.
- **Plan:** none.
- **Choices:** 1 other choice, the place of the shared module (blocked draft was not needed because the way that adds no dependency exists); questions table in the committed record.
- **Blocking findings left:** none.
- **Record:** the committed copy of the record, linked by the SHA of the commit that adds it, to be written here after that commit.
