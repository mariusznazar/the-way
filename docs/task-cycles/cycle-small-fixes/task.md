---
title: "the way: pięć drobnych poprawek cyklu — limit czasu poleceń, zakresy w zleceniach, lektura wytycznych, sprawdzenia recenzenta i to, co zostaje na później"
status: draft
created: 2026-12-26T19:00
updated: 2026-12-26
tags: [zadanie]
related: "the author's project note on the process"
---

## Po co to

- **Jak jest dziś:** agenci w cyklu przerywają zdrowe, ale długie sprawdzenia i po cichu dostają niepełne listy ustaleń. Bywa, że pomijają sprawdzenie, którego wymaga produkt, albo zgłaszają błąd w czymś, co robi późniejszy kawałek. Jedna reguła każe też prowadzącemu czytać pliki, z których nie korzysta.
- **Kto to odczuwa:** agenci, którzy robią zbędne poprawki i powtórne przeglądy; Mariusz, gdy prośba o scalenie przychodzi później albo wygląda na lepiej sprawdzoną, niż jest.
- **Co jeśli nic:** nic się nie zatrzyma. Zbędne rundy będą wracać, a część dużych zmian wejdzie bez sprawdzenia, czy testy łapią zepsuty kod.

# the way: pięć drobnych poprawek cyklu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agent cyklu przerywa po 30 minutach zdrowe, ale długie polecenie, także wtedy, gdy ten czas spędziło w kolejce produktu. Sprawdzenie zostaje bez wyniku.
- Agent kawałka dostaje zlecenie, które wymienia wiersze tabeli z planu samym numerem, bez ich treści. Raz skrypt odczytuje tylko część zakresu zapisanego słowami i nic o tym nie mówi, a raz prowadzący cykl nie uruchamia skryptu wcale.
- Prowadzący cykl ma czytać w całości wytyczne wszystkich części zadania, choć potrzebuje ich tylko do wskazania plików innym agentom.
- Recenzent całej zmiany pomija sprawdzenie, które nakładają na niego wytyczne produktu, i nikt tego nie zauważa przed prośbą o scalenie.
- Recenzent kawałka zgłasza jako błąd wstrzymujący brak części, którą według planu robi późniejszy kawałek.

### To do

1. Limit 30 minut liczy się od startu samego polecenia, a zlecenie może go wydłużyć.
   - `task-cycle/change/SKILL.md` i `task-cycle/review/SKILL.md` dostają ten sam tekst po zdaniu, które zaczyna się od „A run that has not ended 30 minutes after it started you stop and report as unfinished” (ok. linii 200 i 131):
     ```
     The 30 minutes start when the command itself starts, so the time it waits in a queue of the product does not count. Where your handoff names a longer limit for a command, that limit holds for that command; it gives the time the command took in an earlier run and where that time stands, and is at most twice that time. Where that run was stopped, the handoff says so and gives the time it ran.
     ```
   - `task-cycle/skill/SKILL.md`, po zdaniu, które zaczyna się od „A run that a report says its agent stopped as unfinished” (ok. linii 254), mówi prowadzącemu, kiedy wpisuje dłuższy limit:
     ```
     Where a command that a handoff names lasted more than 15 minutes in an earlier run, name in that handoff a longer limit for it: at most twice the time of that run, with that time and the place where it stands (WAY-255). A run that an agent stopped counts with the time it ran, and only where its output shows that it moved forward until it was stopped, such as a growing number of checked mutants or of finished tests. The handoff then says that the run was stopped. A stopped run that shows no such progress gives no longer limit, and its check stays one that did not run.
     ```
   - WAY-255 dostaje treść z wiersza 1 w *Settlements to record*, a z jej *Rejected* znika wariant „a limit of 30 minutes that a dispatch may lengthen for a named command”. Zdanie jej uzasadnienia „a run that outlasts 30 minutes is taken for one that hangs and not for a long test, and one limit serves every product” zgadza się z nową treścią.
   - Miejsca, które mówią o 30 minutach przy przerwanym poleceniu, mówią o limicie, który dla niego obowiązywał: `task-cycle/skill/SKILL.md` („stopped as unfinished 30 minutes after it started”, ok. 255, i „where an agent stopped it unfinished 30 minutes after it started”, ok. 650), `task-cycle/skill/long_checks.md` („stopped after 30 minutes”, ok. 22, oraz punkt „A check that did not run”, ok. 60-70), `task-cycle/skill/request_template.md` („check command that an agent stopped unfinished after 30 minutes”, ok. 260), listy tego, co podaje raport, w `task-cycle/change/SKILL.md` (ok. 249) i `task-cycle/review/SKILL.md` (ok. 210; w obu „or that you stopped unfinished after 30”) oraz WAY-421: treść („or is stopped unfinished after 30 minutes”), *Verification* („a measurement an agent stopped after 30 minutes”) i uzasadnienie („The alarm comes at half the time after which a command of an agent is stopped”). Zdanie „15 minutes is half of that limit” w `task-cycle/skill/SKILL.md` (ok. 650) mówi o zwykłym limicie. Zdanie w `long_checks.md` „an agent that runs it again stops it after 30 minutes again unless it ends sooner” mówi też o dłuższym limicie, gdy przerwany przebieg go daje. Limit 30 minut na odpowiedź CI zostaje bez zmian.
2. `task-cycle/handoff_rows_check.py` czyta zakres i listę wierszy zapisane słowami.
   - Czyta `3 to 8`, `3 through 8`, `3 – 8` i `3 - 8` ze spacjami oraz `1, 2, and 3`.
   - Ostrzega, z podaniem pominiętego fragmentu, gdy po odczytanych numerach stoi jeszcze jedno słowo albo znak i kolejna liczba. Kod wyjścia się od tego nie zmienia. Ostrzeżenie mówi, żeby sprawdzić ten fragment i dopisać ręcznie wiersz, którego skrypt nie odczytał, bo `--fix` go nie wpisze.
   - `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, mówi o tym ostrzeżeniu obok zdania „you add only the identifier to each line where the row's entry stands” (ok. linii 63).
   - Opis na początku skryptu mówi o obu rzeczach, a `task-cycle/test_handoff_rows_check.py` sprawdza każdy z tych zapisów i ostrzeżenie.
   - `task-cycle/plan/SKILL.md`, po słowach „or as a range after the table's name” (ok. linii 162), dostaje:
     ```
     , as Foundation entries, rows <n>-<m>
     ```
3. Agent, który widzi w zleceniu numer wiersza bez jego treści, sam ją odczytuje skryptem.
   - Ten sam tekst dostają `task-cycle/change/slice.md`, sekcja „Read”, po punkcie, który zaczyna się od „For a slice, your section of the plan”, i `task-cycle/review/SKILL.md`, sekcja „1. Read”, w punkcie „For any other review”, dla recenzenta kawałka:
     ```
     Where your section of the plan names a row of the task's *Settlements to record* or of the plan's *Foundation entries* by its number, and your handoff gives no words for that row, run `python -B task-cycle/handoff_rows_check.py HANDOFF TASK PLAN` (in a product, the path starts with `.the-way/`) without `--fix`. It prints the words of each missing row, and its exit code 1 is no failed check of yours. Name in your report each row whose words were missing.
     ```
   - Przy zleceniu, które podaje treść każdego wiersza, agent nie uruchamia niczego. Obowiązek prowadzącego z WAY-429 zostaje.
   - WAY-429 dostaje treść z wiersza 3 w *Settlements to record*.
4. Prowadzący cykl czyta nagłówki wytycznych i indeks rodzajów kodu, a nie całe pliki.
   - `product-guidelines/reading.md`, akapit „Who selects”: w miejsce słów „the orchestrator of `implement-task` reads by this procedure the guidelines of the task's parts once” wchodzi tekst niżej, a dalszy ciąg zdania jest do niego dopasowany:
     ```
     the orchestrator of `implement-task` reads the header of every guideline file and the kind index, selects from them the files of the task's parts, and opens a file whole only where a judgment or a question of the cycle turns on its content
     ```
   - Zdanie „Read whole every file whose *Applies to* names an affected part” w sekcji „Select and read” tego samego pliku (ok. linii 40) nie dotyczy prowadzącego cykl.
   - WAY-213 mówi to samo w treści, zdanie uzasadnienia „The orchestrator reads the guidelines of the task's parts to select them” zgadza się z nią, a z uzasadnienia znika cena „the orchestrator holds the guidelines of every part of the task through the cycle”.
   - `task-cycle/skill/SKILL.md`, krok 2, zdanie „Read the foundation by "Reading the foundation"” (ok. linii 67), zgadza się z oboma.
   - `task-cycle/skill/planning.md` (ok. linii 22): „against your own reading of step 2” zmienia się w „against your own selection of step 2”.
   - Pozostali agenci dalej czytają w całości pliki, które wskazuje im zlecenie.
5. Recenzent całej zmiany wypisuje sprawdzenia, które daje mu produkt.
   - `task-cycle/review/whole_change.md`, koniec części „Review of the whole change”:
     ```
     Where the change touches code or tests, read the product's `guidelines/testing.md` whole, and list under **Checks the product gives this review:** of your report each check that the guidelines you read give to the reviewer of the whole change: as run, with its result, or as not run, with the reason. Write `none` only where you read that file whole and found none. Where the product has no such file, write that it has none.
     ```
   - `task-cycle/skill/SKILL.md`, po zdaniu, które kończy się słowami „as WAY-150 gives, is no gap” (ok. linii 268):
     ```
     Where the change touches code or tests, a report of the review of the whole change that lacks the list of the checks the product gives it, or that names `guidelines/testing.md` as unread or read in part, always goes back to its reviewer.
     ```
   - Raport, który mówi, że produkt nie ma pliku `guidelines/testing.md`, nie wraca z tego powodu do recenzenta.
   - `task-cycle/review/SKILL.md`, lista tego, co zawiera raport, wymienia tę część obok „**Parts neither checked nor named:**” (ok. linii 205).
   - Sprawdzenie, które recenzent podał jako niewykonane, trafia do opisu prośby o scalenie jako takie, które się nie odbyło: `task-cycle/skill/request_template.md`, punkt 4, obok „a check the change needed that an author reports as not done” (ok. linii 248).
6. Recenzent kawałka dowiaduje się, którą brakującą część robi późniejszy kawałek. `task-cycle/skill/planning.md`, po zdaniu, które zaczyna się od „No such place goes to the fix after a review” (ok. linii 93), dostaje osobny akapit:
   ```
   Settle in the same way a part of the task that a report says its slice left undone, or asks whether a later slice makes: find it in the plan before you dispatch the review of that slice. Where a later slice makes it, write into the reviewer's handoff the part, the number of that slice and the words of its *Goal* that give it the part. Where no slice makes it, send the agent back or add the part to a slice of the plan.
   ```

Teksty w blokach są przyjęte. Cykl łamie je na linie jak sąsiedni tekst.

### Questions to settle

- Jak długo agent czeka na polecenie?
  - Answer: 30 minut od startu samego polecenia; zlecenie może ten limit wydłużyć dla nazwanego polecenia, najwyżej do dwukrotności czasu wcześniejszego przebiegu.
  - Not chosen:
    - 60 minut dla wszystkich — zawieszony test trzymałby cykl dwa razy dłużej
  - Source: Mariusz, 2026-12-26, przegląd warstwy AI, sprawa AIR-934 (przyjęte brzmienie)
- Co zrobić z zakresem wierszy zapisanym słowami?
  - Answer: skrypt go czyta i ostrzega o tym, czego nie odczytał.
  - Not chosen:
    - samo zdanie w skillu planowania — plan napisany inaczej dalej dałby niepełne zlecenie bez sygnału
  - Source: Mariusz, 2026-12-26, przegląd warstwy AI, sprawa AIR-935
- Co z wytycznych czyta prowadzący cykl?
  - Answer: nagłówki i indeks rodzajów; cały plik tylko wtedy, gdy zależy od niego osąd albo pytanie cyklu.
  - Source: Mariusz, 2026-12-26, przegląd warstwy AI, sprawa AIR-936 (przyjęte brzmienie)
- Gdzie stoi obowiązek wypisania sprawdzeń, które produkt daje recenzentowi całej zmiany?
  - Answer: w the-way, w metodzie recenzenta i u prowadzącego.
  - Not chosen:
    - zdanie tylko w loop2 — nie chroni innych produktów ani następnego takiego sprawdzenia
  - Source: Mariusz, 2026-12-26, przegląd warstwy AI, sprawa AIR-939 (przyjęte brzmienie)
- Skąd recenzent kawałka wie, co robi późniejszy kawałek?
  - Answer: prowadzący znajduje to w planie i wpisuje do zlecenia recenzenta.
  - Not chosen:
    - spis całego planu w każdym zleceniu — przeczy WAY-148, według której agent kawałka nie otwiera planu
  - Source: Mariusz, 2026-12-26, przegląd warstwy AI, sprawa AIR-940 (przyjęte brzmienie)
- Co zrobić ze zleceniami, w których brakuje treści wierszy planu, bo prowadzący nie uruchomił skryptu?
  - Answer: wykonawca i recenzent kawałka sami uruchamiają skrypt bez zapisu, tylko gdy widzą numer wiersza bez treści, i podają brak w raporcie. Obowiązek prowadzącego z WAY-429 zostaje.
  - Not chosen:
    - nie w tym zadaniu — agenci dalej dostawaliby numery bez treści, gdy prowadzący zapomni
    - zdanie dla prowadzącego, że zlecenie złożone własnym skryptem też przechodzi przez sprawdzenie — „obie sesje pominęły właśnie taką regułę”
  - Source: doradca dnia, 2026-12-26, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 b. W tym zadaniu, po stronie agenta.”
- Czy limit wolno wydłużyć na podstawie przebiegu, który został przerwany?
  - Answer: tak, liczy się czas do przerwania, ale tylko gdy wyjście pokazuje, że przebieg do końca posuwał się naprzód. Zlecenie mówi, że czas pochodzi z przebiegu przerwanego. Prowadzący wpisuje dłuższy limit, gdy wcześniejszy przebieg trwał ponad 15 minut.
  - Not chosen:
    - liczy się tylko przebieg zakończony — zdrowe polecenie dłuższe niż 30 minut i nigdy niezmierzone nie skończyłoby się w żadnym cyklu
    - liczy się każdy przerwany przebieg — polecenie, które wisi, przy ponowieniu trzymałoby cykl dłużej
  - Source: doradca dnia, 2026-12-26, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „Przebieg przerwany liczy się czasem do przerwania, ale tylko gdy jego wyjście pokazuje, że do końca posuwał się naprzód”
- Co pisze recenzent całej zmiany, gdy produkt nie ma pliku `guidelines/testing.md`?
  - Answer: pisze to pod nagłówkiem listy sprawdzeń, a raport nie wraca do niego z tego powodu.
  - Not chosen:
    - tekst bez tego przypadku — raport w takim produkcie nie miałby poprawnej postaci
  - Source: doradca dnia, 2026-12-26, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „3 a. Bez zmian do Twojej propozycji.”
- Czy raport z przeglądu całej zmiany bez listy sprawdzeń wraca do recenzenta także wtedy, gdy zmiana nie dotyka kodu ani testów?
  - Answer: nie; warunek „gdy zmiana dotyka kodu albo testów” obejmuje i brak listy, i nieprzeczytany plik `guidelines/testing.md`.
  - Not chosen:
    - przyjęte zdanie bez zmiany — raport o zmianie samych tekstów wracałby po listę, o którą nikt recenzenta nie prosił
  - Source: doradca dnia, 2026-12-26, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a, przyjmuję dokument w całości, z sześcioma wierszami Settlements to record.”

## Context

- Miejsca sprawdzone na the-way @ 41f4444b (`origin/foundations`).
- AIR-934, zapisy loop2: pełny pomiar balansu trwał 1880 s (`krajobrazy-map`, 5190791, `reports/executor-2-report.md:44`) oraz 2795 s i 3876 s (`wytwarzanie-rzemieslnika`, c669693, `cycle.md:269`). W `walka-cios-po-ciosie` (b288e0e, `cycle.md:216`) build czekał 30 minut w kolejce i został zatrzymany. W `krajobrazy-map` przebieg Strykera, narzędzia sprawdzającego, czy testy łapią zepsuty kod, przerwano po 30 minutach bez wyniku (`reports/review-whole-report.md:91`).
- AIR-935: z „rows 1 and 3 to 8” skrypt bierze wiersze 1 i 3, z „1 to 7” tylko 1, z „1, 2, and 3” wiersze 1 i 2. Zapis słowny był w 7 zleceniach z 4 cykli loop2.
- Brak treści wierszy: w `podpowiedzi-bledow-programu` (5b8e7b54) i `walka-cios-po-ciosie` (b288e0ea) plany wymieniały wiersze *Foundation entries*, a skrypt uruchomiony ponownie na zapisanych zleceniach zgłasza brak w 30 z nich (27 wykonawców, 3 recenzentów kawałków).
- Przyczyna braku: prowadzący uruchomił skrypt przy kawałku 1 (w drugim cyklu też przy 2), a kolejne zlecenia składał własnym generatorem bez skryptu. W drugim cyklu streszczenie rozmowy zawęziło regułę do zleceń z wierszami *Settlements to record*. W raportach tych agentów nie znaleziono szkody.
- AIR-936: wytyczne loop2 mają 343 kB (`origin/main` 51590dde), a w 38 z 64 sesji wdrożeniowych od 2026-12-05 prowadzący nie otworzył w całości żadnego ich pliku.
- AIR-939: loop2 każe recenzentowi całej zmiany uruchomić Strykera (`guidelines/testing.md:309`, D-94). Raport o nim nie wspomina, a `testing.md` nie był przeczytany w całości, w trzech cyklach od 2026-12-05: `sciany-drabiny` (9177bb6c), `spotkanie-rzemieslnika` (ec024335) i `podpowiedzi-bledow-programu` (5b8e7b54). W ostatnim kosztowało to dodatkową poprawkę i przegląd.
- AIR-940: w loop2 `galezie-nie-liczbowe` (9a9d93c5) prowadzący zapisał, że brakującą część robi kawałek 15 (`cycle.md:46`), ale zlecenie przeglądu kawałka 8 tego nie podało. Recenzent uznał brak za błąd wstrzymujący; wyszła z tego poprawka i drugi przegląd.
- Zapisy cykli loop2 czyta się z historii: `git show <commit>:docs/task-cycles/<zadanie>/cycle.md` w repozytorium loop2.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie zmienia WAY-213, WAY-255, WAY-421 i WAY-429. Pozostałe zostają bez zmian.

- **WAY-255** — „An agent that waits for such a command stops it where it has not ended 30 minutes after it started, the same for every product, and reports it as unfinished with the command and the last lines of its output in place of waiting on; the orchestrator enters the check that command stood for as one that did not run.” Zmiana: wiersz 1 w *Settlements to record*. Jej *Rejected* zawiera dziś „a limit of 30 minutes that a dispatch may lengthen for a named command — a sentence to add when the first such case comes”; ten przypadek nastąpił.
- **WAY-421** — „Where a run of the gate, a check of CI that has started or a check command of the cycle lasts longer than 15 minutes, one slowed by other runs beside it included, or is stopped unfinished after 30 minutes, the description of the request shows it to the human with a proposal of a task that speeds it up”. Zmiana: przerwany przebieg to przebieg przerwany na limicie, który dla niego obowiązywał.
- **WAY-429** — „Before the orchestrator sends such a handoff it runs on it a script of the-way that ends with an error where a number has no line with the words of its row, or a named row of *Foundation entries* no line with the words of its cell *Entry*, prints the lines missing and, with its switch `--fix`, writes them into the blocks itself.” Zmiana: wiersze 2 i 3 w *Settlements to record*; cytowane zdanie zostaje.
- **WAY-213** — „The orchestrator reads the guidelines of the task's parts once, and those of a part the spec or plan adds when it adds it, and names in each handoff the files of the parts that agent's work touches”. Zmiana: wiersz 4 w *Settlements to record*. Zostaje: „the agent reads each file named whole, never excerpts of it or a review checklist in its place, while the reviewer of the whole change selects the guidelines of its own review”.
- **WAY-148** — „so that a slice's executor gets its section of the plan and works without opening the plan”. Punkt 3 tego nie zmienia: plan czyta skrypt, a agent widzi tylko brakujące wiersze.
- **WAY-420** — „The orchestrator settles each place so named by the plan as it takes that agent's work in, before it dispatches the next slice.” Punkt 6 stosuje ten sam sposób do brakującej części zadania.
- **WAY-160** — „a check that did not run is unchecked, never passed” oraz „Where the run gives no result within 30 minutes of the push”; to drugie to limit odpowiedzi CI, który zostaje.
- **WAY-401** — „The-way does not test automatically what an agent does when it follows a skill”. Testy dostaje tylko punkt 2.

## Settlements to record

Candidates: 6 shown, 6 accepted — 2026-12-26

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Limit 30 minut liczy się od startu samego polecenia, bez czasu w kolejce produktu; zlecenie może go wydłużyć dla nazwanego polecenia najwyżej do dwukrotności czasu wcześniejszego przebiegu, a przebieg przerwany liczy się czasem do przerwania tylko wtedy, gdy jego wyjście pokazuje postęp do końca. | sentence of WAY-255 | *Questions to settle*, pytania „Jak długo agent czeka na polecenie?” i „Czy limit wolno wydłużyć na podstawie przebiegu, który został przerwany?” (tam *Not chosen*) | czy przerwany przebieg daje dłuższy limit i jak długi |
| 2 | Skrypt sprawdzający zlecenie czyta zakres wierszy zapisany słowami i ostrzega, z podaniem fragmentu, gdy pomija dalszą liczbę; ostrzeżenie nie zmienia kodu wyjścia. | sentence of WAY-429 | *Questions to settle*, pytanie „Co zrobić z zakresem wierszy zapisanym słowami?” (tam *Not chosen*) | czy pominięta liczba jest błędem, ostrzeżeniem czy niczym |
| 3 | Wykonawca i recenzent kawałka, którzy widzą w zleceniu numer wiersza bez jego treści, sami uruchamiają skrypt bez zapisu i podają brak w raporcie; obowiązek prowadzącego zostaje. | sentence of WAY-429 | *Questions to settle*, pytanie „Co zrobić ze zleceniami, w których brakuje treści wierszy planu” (tam *Not chosen*) | czy agent zgaduje wiersz, otwiera plan, czy odsyła zlecenie |
| 4 | Prowadzący cykl czyta nagłówek każdego pliku wytycznych i indeks rodzajów kodu, a cały plik tylko wtedy, gdy zależy od niego osąd albo pytanie cyklu. | sentence of WAY-213 | *Questions to settle*, pytanie „Co z wytycznych czyta prowadzący cykl?” | czy prowadzący dalej czyta całe pliki |
| 5 | Recenzent całej zmiany wypisuje w raporcie każde sprawdzenie, które dają mu wytyczne produktu, z wynikiem albo powodem niewykonania, a gdy zmiana dotyka kodu albo testów, raport bez tej listy wraca do niego; w produkcie bez wytycznych testów recenzent to pisze i raport nie wraca. | decision | *Questions to settle*, pytania „Gdzie stoi obowiązek wypisania sprawdzeń, które produkt daje recenzentowi całej zmiany?” i „Co pisze recenzent całej zmiany, gdy produkt nie ma pliku” (tam *Not chosen*) | czy lista stoi w the-way, czy w wytycznych każdego produktu |
| 6 | Prowadzący przed zleceniem przeglądu kawałka znajduje w planie brakującą część zadania i wpisuje do zlecenia recenzenta, który późniejszy kawałek ją robi. | skill or instruction file: `task-cycle/skill/planning.md` | *Questions to settle*, pytanie „Skąd recenzent kawałka wie, co robi późniejszy kawałek?” (tam *Not chosen*) | czy recenzent dostaje cały plan |

## Out of scope

- Koszt dwóch cykli w jednej sesji, zadanie każące wpisać testy do decyzji i waga brakującej linii `decision:` — odrzucone w tym samym przeglądzie (AIR-941, AIR-942, AIR-943).
- Limit 30 minut na odpowiedź CI.
