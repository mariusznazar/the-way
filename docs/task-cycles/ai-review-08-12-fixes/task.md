---
title: "the way: poprawki z przeglądu warstwy AI 8.12 — szukanie starych wartości bez gubienia zdań złamanych na dwie linie, jedna forma odesłania do wiersza tabeli wpisów fundamentu w planie"
status: accepted
created: 2026-12-08T22:03
updated: 2026-12-08
tags: [zadanie]
related: "the project's note in the author's notes"
---

# the way: poprawki z przeglądu warstwy AI 8.12 — szukanie starych wartości bez gubienia zdań złamanych na dwie linie, jedna forma odesłania do wiersza tabeli wpisów fundamentu w planie

Status: ready for cycle
Project relation: independent
Defect introduced by: https://github.com/mariusznazar/the-way/pull/33

## Description

### Need

- Agent, który w produkcie zmienia liczbę albo nazwę, ma odszukać wszystkie inne miejsca podające starą wartość (WAY-420), a szuka narzędziem, które patrzy na jedną linię naraz, choć tekst decyzji jest łamany na linie.
- Fraza przełamana między dwie linie przepada przy takim szukaniu, a agent raportuje, że innych miejsc nie ma.
- Plan dużej zmiany odsyła w kawałkach do wierszy swojej tabeli *Foundation entries* w różnych postaciach („row 8 of Foundation entries”, „the words of row 29”, samo „row 21”).
- Skrypt, który dopisuje do zlecenia kawałka brzmienie ustaleń zadania, rozpoznaje tę tabelę tylko po nazwie stojącej przed numerem, więc inną postać bierze za ustalenie zadania o tym numerze i daje agentowi niezwiązane ustalenie albo nic.
- Odczuwają to agenci kawałków, którzy sami szukają, o który wpis chodzi, albo piszą „innych miejsc nie ma”, gdy są; i Mariusz, gdy agent na tańszym modelu weźmie niezwiązane ustalenie za swoje albo w scalonym PR-ze zostanie zasada ze starą liczbą.
- W jednym cyklu loop2 był jeden fałszywy raport o braku innych miejsc, wyłapany dopiero w drugiej turze agenta, i pięć zleceń z mylącą albo brakującą treścią; szkody nie było, bo agenci trafili sami, ale to samo ryzyko wraca przy każdej dużej zmianie.

### To do

1. Szukanie innych miejsc z dowolnym odstępem między słowami (AIR-818): w `task-cycle/change/SKILL.md`, sekcja „1. Read”, po zdaniu „Where your change alters what a file states — a count, a name, a list, a path — search the whole repository for the other places that state it, so that none is left saying the old thing (WAY-420).” (ok. linii 40–41), staje zdanie, że frazę prozy szuka się z dowolnym odstępem między słowami, łamaniem linii włącznie — `rg -U` z `\s+` między słowami, po plikach, które wypisuje `git ls-files` — a nie `git grep`, który czyta linię po linii. Szkic przyjęty co do sensu:
   ```
   Search a phrase of prose with any whitespace between its words, line breaks included — `rg -U` with `\s+` between the words, over the files `git ls-files` lists; not `git grep`, which reads one line at a time — since the text wraps where its line ends and a phrase broken across two lines is otherwise passed over.
   ```
   Lista plików w tym zdaniu pomija w produkcie przypięty the-way, `.the-way` (pytanie 4).
2. Reguła słownika bez drogi, która nie czyta łamania linii (AIR-818): w `elements/glossary/skill/decide_entry.md`, punkt „List the word's uses before judging it” (ok. linii 10–13), z nawiasu „(`git grep -i -w`, or `rg -U -i -w` over the files `git ls-files` lists, with `\s+` between its words)” znika „`git grep -i -w`, or ”, tak że zostaje sama droga `rg -U -i -w` po plikach, które wypisuje `git ls-files`, z `\s+` między słowami; lista plików pomija w produkcie `.the-way`, tym samym poleceniem co w punkcie 1 (pytanie 4).
3. To samo polecenie przy sprawdzeniach planu: w `task-cycle/plan/SKILL.md`, opis *Checks*, w zdaniu „A check that proves a sentence of prose gone or present searches its words with any whitespace between them, line breaks included — `rg -U` with `\s+` between the words, over the files `git ls-files` lists — …” (ok. linii 179–183), lista plików pomija w produkcie `.the-way`, tym samym poleceniem co w punkcie 1 (pytanie 4).
4. Jedna forma odesłania do wiersza *Foundation entries* (AIR-817): w `task-cycle/plan/SKILL.md`, w opisie *Read*, w zdaniu „an entry the plan's *Foundation entries* writes is named by its row there, without backticks, since it does not exist yet and a new entry gets its identifier only when written.” (ok. linii 158), po „is named by its row there” staje wtrącenie: forma `Foundation entries, row <n>`, z nazwą tabeli przed numerem, wszędzie, gdzie sekcja kawałka odsyła do wiersza tej tabeli — w *Goal*, *Read*, *Depends on* i każdym innym polu (pytanie 3); kilka wierszy naraz jako `Foundation entries, rows <n> and <m>` albo zakres po nazwie tabeli, a słowo `row` albo `rows` nigdy bez nazwy tabeli tuż przed nim, jak w „row 8 and row 9” (pytanie 5); cytat, który *Goal* każe dostosować do nowych słów wpisu, bierze zdanie samego wpisu, bo słowa wiersza tylko je streszczają. Szkic przyjęty co do sensu:
   ```
   , as `Foundation entries, row <n>`, its table named before the number, in the *Goal* as in *Read*; a quotation the *Goal* brings to an entry's new words takes the entry's sentence, since the row's words only summarise it,
   ```
   Szkic wymienia tylko *Goal* i *Read* i tylko liczbę pojedynczą; cykl rozszerza go według odpowiedzi na pytania 3 i 5.

### Acceptance criteria

- Polecenie, które podają punkty 1, 2 i 3, uruchomione w produkcie, nie przeszukuje przypiętego the-way w `.the-way`, bo `git ls-files` wypisuje podmoduł jako jedną ścieżkę, a `rg` przeszukuje ją wtedy w całości, a WAY-420 każe szukaniu w produkcie pominąć przypięty the-way.

### Questions to settle

- Gdzie staje reguła szukania z dowolnym odstępem między słowami?
  - Answer: w `task-cycle/change/SKILL.md`, sekcja „1. Read”, przy szukaniu z WAY-420 — jedynym miejscu, w którym the-way każe szukać innych miejsc; plus usunięcie `git grep -i -w` z reguły słownika (punkty 1 i 2 *To do*).
  - Not chosen:
    - to samo zdanie w `elements/common/way_of_working.md`, czytanym przez każdy skill elementów — ładuje zdanie skillom, które prozy nie przeszukują; szukanie z WAY-420 ma jedno miejsce, w którym the-way każe szukać.
  - Source: Mariusz, przegląd warstwy AI 2026-12-08, sprawa AIR-818, zapisana w tej notatce 2026-12-08 (sekcja „Rozważone i odrzucone”): „Odrzucone: ładuje zdanie skillom, które prozy nie przeszukują; szukanie z WAY-420 ma jedno miejsce, w którym the-way każe szukać.”
- Jak sprawić, żeby odesłanie do wiersza *Foundation entries* w kawałku nie dawało agentowi niezwiązanego ustalenia albo nic?
  - Answer: jedna forma odesłania w planie, `Foundation entries, row <n>`, którą skrypt `task-cycle/handoff_rows_check.py` rozpoznaje już dziś (punkt 4 *To do*); skrypt i jego testy zostają bez zmian.
  - Not chosen:
    - zmiana skryptu `task-cycle/handoff_rows_check.py`, żeby rozpoznawał też „row 8 of Foundation entries” — w kopii zleceń zmieniłaby wynik w 1 z 5 przypadków (kawałek 5 pisze samo „row 8”, kawałek 6 samo „row 21”, kawałki 8 i 28 i tak nie dostałyby nic), a żadna postać skryptu nie podaje agentowi zdania decyzji, którego potrzebował.
  - Source: Mariusz, przegląd warstwy AI 2026-12-08, sprawa AIR-817, zapisana w tej notatce 2026-12-08 (sekcja „Rozważone i odrzucone”): „Odrzucone w przeglądzie 2026-12-08 […] Forma z nazwą tabeli przed numerem jest rozpoznawana już dziś.”
- Czy forma `Foundation entries, row <n>` obowiązuje w całej sekcji kawałka, czy tylko w *Goal* i *Read*?
  - Answer: a — wszędzie, gdzie sekcja kawałka odsyła do wiersza tej tabeli: w *Goal*, *Read*, *Depends on* i każdym innym polu, bo skrypt czyta całą skopiowaną sekcję (punkt 4 *To do*).
  - Not chosen:
    - b) dosłownie „in the *Goal* as in *Read*” — odesłanie w *Depends on* zostaje bez reguły i dalej może dać agentowi niezwiązane ustalenie.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-08: „pytanie 3 — a. Forma „Foundation entries, row <n>” obowiązuje wszędzie, gdzie sekcja kawałka odsyła do wiersza tej tabeli (Goal, Read, Depends on i każde inne pole), bo skrypt czyta całą sekcję.”
- Gdzie polecenie szukania pomija w produkcie przypięty the-way?
  - Answer: a — we wszystkich trzech miejscach, które podają polecenie `rg -U` po plikach z `git ls-files`: w nowym zdaniu `task-cycle/change/SKILL.md`, w regule słownika `elements/glossary/skill/decide_entry.md` i przy *Checks* w `task-cycle/plan/SKILL.md`, tak że wszędzie stoi jedno polecenie (punkty 1–3 *To do*).
  - Not chosen:
    - b) tylko w nowym zdaniu, jak dosłownie mówiło kryterium — w produkcie szukanie użyć słowa i sprawdzenia planu przeszukują cały przypięty the-way, więcej fałszywych trafień, a polecenie podane w trzech miejscach się rozjeżdża.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-08: „1 a […] Wyłączenie .the-way we wszystkich trzech miejscach, żeby wszędzie stało jedno polecenie.”
- Jak plan odsyła do kilku wierszy *Foundation entries* naraz?
  - Answer: a — liczbą mnogą albo zakresem po nazwie tabeli, `Foundation entries, rows <n> and <m>`, a słowo `row` albo `rows` nigdy nie stoi bez nazwy tabeli tuż przed nim (punkt 4 *To do*).
  - Not chosen:
    - b) reguła tylko w liczbie pojedynczej — planista sam wybierze formę dla dwóch wierszy, a naturalne „row 8 and row 9” daje drugie „row 9” jako ustalenie zadania nr 9.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-08: „2 a. […] Reguła planu podaje też liczbę mnogą lub zakres po nazwie tabeli i zakazuje gołego „row” bez nazwy tabeli tuż przed nim.”

## Context

- Obie poprawki przyjął Mariusz w przeglądzie warstwy AI 2026-12-08 (sprawy AIR-817 i AIR-818 w zeszycie przeglądów w jego notatkach; po 14 dniach spływają do archiwum tego zeszytu); przyjęty jest sens szkiców z *To do*, a ostateczne brzmienie ustala cykl według zasad pisania the-way.
- Miejsca w plikach cytowane są z the-way na `origin/foundations` @ `06d828db`.
- Przypadki źródłowe pochodzą z cyklu loop2 `sciany-drabiny` (PR #199), czytanego przez `git -C <loop2> show 9177bb6:docs/task-cycles/sciany-drabiny/<plik>`.
- AIR-818: agent wpisów fundamentu nie zobaczył słów „above the carrying / capacity” złamanych na dwie linie w *Verification* decyzji D-369 i w pierwszym raporcie napisał, że zostały tylko inne miejsca; brak wyszedł w drugiej turze (`reports/foundation-report-2.md:9`; `cycle.md:285`: „The searches of the first report matched line by line and missed wrapped words; the one miss found is D-369.”).
- AIR-818: reguła szukania z `\s+` między słowami stoi dziś tylko przy *Checks* planu (`task-cycle/plan/SKILL.md`, opis *Checks*, ok. linii 179–183); AIR-712 proponowało ją też w `task-cycle/change/SKILL.md`, do the-way weszła tylko w planie (PR #157), a szukanie z WAY-420 doszło później (PR #163).
- AIR-818: jedno zdanie w sekcji „1. Read” `task-cycle/change/SKILL.md` dociera do wszystkich, którzy robią szukanie z WAY-420 — poprawka (`task-cycle/change/fix.md`, ok. linii 15–16) i krok powrotu (`task-cycle/skill/return_step.md`, ok. linii 10–15) odsyłają do tej sekcji.
- AIR-818: `rg` jest na komputerze Mariusza programem w `PATH` (ripgrep 16.0.0), więc `git ls-files -z | xargs -0 rg …` działa także poza Bashem Claude Code.
- AIR-818: w produkcie z przypiętym the-way `git ls-files` wypisuje `.the-way` jako jedną ścieżkę (podmoduł, tryb `160000`; sprawdzone w loop2), a `rg` z tą ścieżką przeszukuje cały katalog; stąd kryterium akceptacji.
- AIR-818, punkt 2: `git grep -i -w` wszedł do reguły słownika razem z wymaganiem „with line breaks read as spaces so that a multi-word term split across lines is found” (commit `4b417464`, PR #33), którego `git grep` nie spełnia, bo czyta linię po linii; stąd linia `Defect introduced by:`.
- AIR-817: w cyklu `sciany-drabiny` kawałki 5 i 7 miały w celu „to the words of row 8” (`reports/executor-5-handoff.md:51`, `reports/executor-7-handoff.md:49`) i dostały od skryptu ustalenie zadania nr 8, o pojemności nosidła (`executor-5-handoff.md:71`), choć wiersz 8 tabeli wpisów to D-456; kawałek 6 miał „the icon and title of row 21” (`reports/executor-6-handoff.md:51`) i nie dostał nic, bo zadanie ma 11 ustaleń; kawałki 8 i 28 miały „the words of row 29 of Foundation entries” (`reports/executor-8-handoff.md:50`, `reports/executor-28-handoff.md:49`) i też nie dostały nic.
- AIR-817: skrypt `task-cycle/handoff_rows_check.py` (opis na początku pliku, akapit „A number after `row` or `rows` that follows the name of another table of the plan…”) rozpoznaje wiersz innej tabeli planu tylko po nazwie tabeli stojącej przed słowem `row`; tak samo mówi WAY-148.
- AIR-817: „słowa wiersza N” to w tabeli planu angielskie streszczenie wpisu, a linia `decision:` testu podaje początek zdania samej decyzji (WAY-12); wykonawcy 7, 8 i 28 sami wzięli zdanie decyzji (`cycle.md:313`, `:316`, `:367`).
- AIR-817: sekcja kawałka ma oprócz *Goal* i *Read* także *Depends on* („Slice <id> · <entry>”, `task-cycle/plan/SKILL.md`, szablon planu, ok. linii 101), które odsyła do wpisu tabeli *Foundation entries*; skrypt czyta całą skopiowaną sekcję, nie tylko *Goal* i *Read*.
- AIR-817: forma z punktu 4 *To do* nie dotyczy komórki *From* tabeli *Foundation entries* — tam samo „row N” nazywa wiersz *Settlements to record* (`task-cycle/plan/SKILL.md`, opis *Foundation entries*: „each row of *Settlements to record*, as its row number”, ok. linii 115–116) i tak czyta je skrypt.
- Szukanie z punktów 1–3 *To do* biegnie od korzenia repozytorium: uruchomione w podkatalogu `git ls-files` wypisuje tylko ten podkatalog.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- **WAY-420** — bez zmiany; punkty 1–3 *To do* mówią, jak prowadzić szukanie, które ta decyzja nakłada: „An agent that alters what a file states — a count, a name, a list, a path — as the one author of a change, the executor of a slice, the agent of a plan's *Foundation entries* or of a planned change's return step, or the agent of a fix of a review's findings or of a correction, searches the whole repository for the other places that state it as what holds today, an example of a rule of today among them, and leaves as they are the records of earlier cycles, the *Rationale* and *Rejected* of decisions and quotations of the old text. In a product the search leaves out the pinned the-way, which the product does not change.”
- **WAY-148** — bez zmiany; punkt 4 *To do* każe planowi pisać odesłanie w formie, którą ta decyzja i skrypt czytają jako wiersz tabeli planu: „Such a number is also each one that the cell *From* of a row of the plan's *Foundation entries* gives where the section names that row, while a number that names a row of a table of the plan is itself no number of a row of *Settlements to record*; a number names a row of a table of the plan only where its word `row` or `rows` stands right after the table's name, written with its capitals, plain or marked with `*`, with or without a comma between.”
- **WAY-12** — bez zmiany; na niej stoi druga część punktu 4 *To do* (cytat bierze zdanie wpisu, nie streszczenie wiersza): „A test that holds a sentence of a decision carries beside it a line `decision:` that gives the number of the decision and the start of that sentence”.
- **WAY-99** — bez zmiany; punkt 2 *To do* dotyczy szukania użyć słowa, a jego lista plików pomija w produkcie przypięty the-way, którego plików produkt nie śledzi, na którym ta decyzja opiera rozpoznanie dwóch znaczeń: „Two uses of a word in the English text of the files git tracks carry two meanings when a sentence those files hold is true in the meaning of one use and false in the meaning of the other”.

## Settlements to record

Candidates: 3 shown, 2 accepted — 2026-12-08

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Agent, który szuka innych miejsc podających zmienioną wartość, szuka frazy prozy z dowolnym odstępem między słowami, łamaniem linii włącznie (`rg -U` z `\s+`), a nie `git grep`; reguła stoi przy szukaniu z WAY-420, nie we wspólnym pliku skilli elementów; to samo polecenie, z listą plików pomijającą w produkcie `.the-way`, stoi w regule słownika i przy *Checks* planu. | skill or instruction file: `task-cycle/change/SKILL.md`, `elements/glossary/skill/decide_entry.md`, `task-cycle/plan/SKILL.md` | *Questions to settle*, pytania 1 i 4 (z *Not chosen*) | czy postawić to zdanie także w `elements/common/way_of_working.md`, i czy wyłączyć `.the-way` tylko w nowym zdaniu |
| 2 | Plan odsyła do wiersza swojej tabeli *Foundation entries* zawsze jako `Foundation entries, row <n>`, a do kilku jako `Foundation entries, rows <n> and <m>` albo zakresem, w każdym polu sekcji kawałka, nigdy słowem `row` bez nazwy tabeli tuż przed nim; cytat dostosowywany do nowych słów wpisu bierze zdanie wpisu, nie streszczenie wiersza; skrypt `handoff_rows_check.py` zostaje bez zmian. | skill or instruction file: `task-cycle/plan/SKILL.md` | *Questions to settle*, pytania 2, 3 i 5 (z *Not chosen*) | czy zamiast formy w planie zmienić skrypt, żeby czytał „row 8 of Foundation entries”, czy forma obowiązuje tylko w *Goal* i *Read*, i jak pisać kilka wierszy |

## Out of scope

- Zmiana skryptu `task-cycle/handoff_rows_check.py` i jego testów (pytanie 2).
- Poprawka jednego zdania *Verification* zapisanej decyzji „w miejscu, bez przeszukania fundamentu” (AIR-819, ten sam przegląd) — odrzucona osobno: wykonawcy robili to samo bez reguły, a zwrot „without the search of the whole foundation” agent łatwo pomyliłby z szukaniem z punktu 1 *To do*.
