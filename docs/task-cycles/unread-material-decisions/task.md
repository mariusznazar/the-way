---
title: "the way: cztery poprawki cyklu — ślad po nieprzeczytanych zasadach, sprzeczne polecenia o testach, nazwy funkcji przy numerach linii, język zadania z cytatami"
status: draft
created: 2026-12-30T10:23
updated: 2026-12-30
tags: [zadanie]
related: "the project note of the process in the author's notes"
---

## Po co to

- **Jak jest dziś:** W dużych zadaniach the way sesja prowadząca rozdziela pracę między agentów, a zlecenia i kontrole mają cztery luki. Gdy agent przyznaje, że nie przeczytał wskazanych zasad, zwykle nie zostaje ślad, czy ktoś to nadrobił. Recenzent całej zmiany potrafi dostać dwa sprzeczne polecenia o testach. Numery linii w zleceniach często wskazują już inny kod. Skrypt sprawdzający opis prośby o scalenie bierze czasem polskie zadanie za angielskie.
- **Kto to odczuwa:** Mariusz, gdy scala zmianę i nie wie, czy braki nadrobiono, albo gdy prośba o scalenie czeka przez fałszywy alarm. Agenci, bo szukają kodu sami i powtarzają przeglądy.
- **Co jeśli nic:** Cykle działają dalej, ale o nadrobieniu braków rozstrzyga przypadek, a dodatkowe rundy i fałszywe alarmy będą wracać. Szkody w samej grze dotąd nie wykazano.

# the-way: cztery poprawki cyklu — ślad po nieprzeczytanym materiale, ograniczenie testów w zleceniu, nazwa przy zakresie linii, język zadania z cytatami

Status: ready for cycle
Project relation: independent
Defect introduced by: https://github.com/mariusznazar/the-way/pull/71

## Description

### Need

- Gdy agent cyklu pisze w raporcie, że czegoś nie przeczytał, prowadzący ma zdecydować, co z tym zrobić, ale zwykle nie zostaje po tym ślad. Mariusz scala zmianę i nie wie, czy brak nadrobiono.
- Recenzent całej zmiany potrafi dostać dwa sprzeczne polecenia: „wypisz sprawdzenia, które daje ci projekt” i „puszczaj tylko wymienione testy”. Sprawdzenie wypada wtedy bez właściciela.
- Zakres linii w planie często wskazuje już inny kod, bo wcześniejszy kawałek go przesunął, a obok nie stoi nazwa, po której można go znaleźć.
- Skrypt sprawdzający opis prośby o scalenie bierze polskie zadanie z wciętymi angielskimi blokami za angielskie i zatrzymuje prośbę jako szkic.

### To do

1. Nowy skrypt w `task-cycle/`, wzorowany na `task-cycle/remarks_check.py`, wypisuje raporty cyklu z niepustą częścią **Unread material**, dla których zapis cyklu nie ma decyzji prowadzącego.
   - Wpisu wymaga każdy raport z niepustą częścią. Część, której pierwszy wpis zaczyna się od `none`, liczy się jako pusta.
   - Raport recenzenta całej zmiany zaczyna tę część od liczby przeczytanych decyzji, więc wymaga wpisu zawsze. Skrypt nie ma dla niego wyjątku.
   - Wpis ma stały zapis: `unread material, reports/<file>.md: <what stayed unread>; <resumed | carried to <handoff> | bears on nothing, since <reason>>`. Skryptowi wystarcza jeden wpis na raport. Kilka plików nieprzeczytanych z tego samego powodu ma jeden wspólny wpis.
   - Wpis o raporcie wykonawcy kawałka i jego powtórki stoi w wierszu kawałka w tabeli *Slices*. Wpis o raporcie każdego innego agenta, także recenzenta kawałka i agenta poprawki, stoi w tabeli *Events*. Skrypt szuka wpisu w obu tabelach.
   - Skrypt rozpoznaje część po nagłówku, także takim, który łączy ją z innymi częściami, i po etykiecie, pogrubionej albo nie.
   - Raport, w którym skrypt tej części nie znajduje, wymienia w osobnej linii. Ta linia nie zmienia kodu wyjścia.
   - Brak tabeli, w której wpis ma stać, jest błędem (kod wyjścia 2) tylko wtedy, gdy któryś raport wymaga wpisu.
   - Skrypt niczego nie zapisuje. Ma testy, wiersz w tabeli plików w `guidelines/coding-check.md` i jeden przebieg na prawdziwym zapisie cyklu, podany w raporcie autora (WAY-437).
   - Zapis wpisu podaje też `task-cycle/record_template.md`, w opisie tabel *Slices* i *Events*.
2. `task-cycle/skill/SKILL.md`, akapit o raportach agentów, zaraz po zdaniu kończącym się „would reach the request.” (ok. linii 273, w środku wiersza) dochodzi tekst:

   ```
   Write that decision, with what stayed unread, in the slice's row of *Slices*, or for any other
   agent in *Events*, and run the check of unread material before the next dispatch.
   ```

   Do tego wywołanie skryptu i to, co znaczą jego kody wyjścia, tak jak „The process remarks check” podaje je dla `remarks_check.py`. Ten sam skrypt chodzi jeszcze raz przed każdym zatwierdzeniem zapisu cyklu, na oryginale, jako krok w „The record before it is committed”, przed zrobieniem kopii.
3. `task-cycle/skill/SKILL.md`, akapit kończący się „its run is yours or CI's (step 10, WAY-160).” (ok. linii 215): po tym zdaniu dochodzi tekst:

   ```
   Where the handoff of the review of the whole change limits the checks to run, it names each check
   the product gives that reviewer that the limit holds back, and says who runs it and when.
   ```
4. `task-cycle/plan/SKILL.md`, opis pola *Read*, punkt „a file of code or tests the slice needs, whole or as a range.” (ok. linii 189) otrzymuje brzmienie:

   ```
     - a file of code or tests the slice needs, whole or as a range; beside a range stands, written
       without backticks, the name of the function, type or test it covers, since an earlier slice
       may move its lines.
   ```
5. `task-cycle/request_check.py`, wzorzec `FENCED_TEXT`: pomija blok między znacznikami kodu przy dowolnym wcięciu, także w punkcie listy. Osobny wzorzec jest zbędny, bo `FENCED_TEXT` ma jedno użycie, w `english_share`. Dochodzą dwa testy: blok wcięty pod punktem listy oraz wcięty blok niedomknięty, który połyka resztę tekstu.

### Questions to settle

- 1. Które raporty wymagają wpisu z decyzją prowadzącego?
  - Answer: Każdy z niepustą częścią **Unread material**; część zaczynająca się od `none` liczy się jako pusta. O tym, czy brak jest błahy, decyduje prowadzący i podaje powód. Kilka plików nieprzeczytanych z tego samego powodu ma jeden wspólny wpis.
  - Not chosen:
    - Agent sam oznacza brak bez wpływu, a skrypt go pomija — ocenia ten, kto nie przeczytał, a dzisiejsza reguła daje tę ocenę prowadzącemu.
    - Każda niepusta część bez wyjątku dla `none` — ok. 5 pustych wpisów więcej na cykl.
  - Source: doradca dnia za Mariusza, 2026-12-30, niepotwierdzone przez Mariusza: „1 a”, „kilka nieprzeczytanych plików z tego samego powodu ma jeden wspólny wpis”.
- 2. Po czym skrypt poznaje, że decyzja jest zapisana?
  - Answer: Po stałym zapisie z nazwą raportu, w tabeli *Slices* dla wykonawcy kawałka i jego powtórki, w *Events* dla każdego innego agenta.
  - Not chosen:
    - Po samym słowie „unread” w wierszu — przy kilku raportach jednego kawałka nie wiadomo, którego dotyczy.
  - Source: doradca dnia za Mariusza, 2026-12-30, niepotwierdzone przez Mariusza: „2 a”.
- 3. Kiedy skrypt chodzi i co robi z raportem, w którym nie znajduje tej części?
  - Answer: Przed każdym następnym zleceniem i jeszcze raz przed zatwierdzeniem zapisu cyklu. Raport bez tej części wymienia w osobnej linii, bez zmiany kodu wyjścia; to zawęża WAY-344.
  - Not chosen:
    - Raport bez tej części pominięty po cichu — brak całej części dalej przechodzi niezauważony.
    - Tylko przed następnym zleceniem — ostatni raport zostaje bez kontroli.
  - Source: doradca dnia za Mariusza, 2026-12-30, niepotwierdzone przez Mariusza: „3 a”.
- 4. Jak zapisać nazwę obok zakresu linii w *Read*?
  - Answer: Bez grawisów; mówi to zdanie w `task-cycle/plan/SKILL.md`.
  - Not chosen:
    - Zdanie bez dopisku, a `task-cycle/slice_size.py` odróżnia nazwę od ścieżki — więcej kodu i testów, a literówka w ścieżce mogłaby przejść jako nazwa.
  - Source: doradca dnia za Mariusza, 2026-12-30, niepotwierdzone przez Mariusza: „4 a”.
- 5. Co trafia do dziennika decyzji the way?
  - Answer: Jedna nowa decyzja o śladzie po nieprzeczytanym materiale, z zawężeniem WAY-344. Reguły z punktów 3 i 4 zostają w skillach.
  - Not chosen:
    - Bez nowej decyzji, wszystko w skillu — skrypt łamałby WAY-344 bez zapisanego wyjątku.
  - Source: doradca dnia za Mariusza, 2026-12-30, niepotwierdzone przez Mariusza: „5 a”.

## Context

- Źródło: cztery sprawy nocnego przeglądu warstwy AI, AIR-958, AIR-959, AIR-960 i AIR-961, przyjęte przez Mariusza 2026-12-30. Miejsca i cytaty odczytane na `origin/foundations` @ d1746f45.

### Punkty 1 i 2 (AIR-958)

- Reguła, która każe prowadzącemu zdecydować, stoi w `task-cycle/skill/SKILL.md` od „Where a report says that something its handoff names stayed unread” (ok. 269). Daje trzy wyjścia: wznowić agenta, przekazać brak następnemu agentowi albo zapisać samodzielny wybór z powodem.
- Kontrola raportu w kroku 9, podpunkt 3 („check mechanically”, ok. 468–480), sprawdza tylko, czy raport ma tę część, nie czy coś z niej wynikło.
- Skala w loop2, jako kawałki z niepustą częścią i obok liczba wierszy *Slices* ze wzmianką: `potrawy-kucharza` do 23 z 26 i 1; `kucharz` do 20 z 27 i 2; `rzeczy-z-pieca` do 17 z 23 i 0; `wydobycie-rzemieslnika` do 33 z 36 i 0. To górna granica, bo liczy też braki błahe.
- W tych samych czterech cyklach i w `czekaj-na-komplet` niepustą część ma 187 z 235 raportów wszystkich agentów. W 27 z tych 187 pierwszy wpis zaczyna się od `none` i ciągu dalszego, na przykład „none. Every file the dispatch names was read”. Część innych wpisów wylicza rzeczy przeczytane w całości.
- W 16 z 235 raportów skrypt próbny nie znalazł tej części: kilka to pliki pomocnicze, w 4 stoi ona w innym zapisie („- Unread material: …” bez pogrubienia, pod nagłówkiem łączącym kilka części), a reszta jej nie ma.
- Skutek: w cyklu `kucharz` prowadzący zapisał „the haiku slices left guidelines unread and caused the finding” (`cycle.md:128`). Chodziło o blokującą uwagę I1: trzy pliki testów niezgodne z formatowaniem Prettier.
- Decyzje, które recenzent całości zna tylko z indeksu, nie są brakiem: „is no gap” w tym samym akapicie `SKILL.md`.

### Punkt 3 (AIR-959)

- W cyklu `czekaj-na-komplet` (loop2, PR #291) zlecenie przeglądu całości kazało wypisać sprawdzenia, które daje projekt (`reports/review-whole-handoff.md:10-11`), a w linii 167 mówiło „only the focused checks named for you”.
- Projekt daje temu recenzentowi przebieg StrykerJS, narzędzia, które celowo psuje kod i patrzy, czy testy to zauważą. Recenzent go nie uruchomił, a prowadzący nadrobił to przebiegiem trwającym 47 minut.

### Punkt 4 (AIR-960)

- W cyklu `czekaj-na-komplet` zlecenie kawałka 8 wskazywało `src/browser/sim/carried-save.ts:773-948` w pliku o 614 liniach; agenci znaleźli miejsce po nazwie (`cycle.md:192` i `:206`).
- Krytyk spraw zmierzył, że pod 157 z 407 zakresów (17 cykli loop2, 19–30.12) stała już inna treść. Tej liczby nie przeliczono drugi raz.
- Szukanie zakresu od nowa przy budowaniu zlecenia każe już `task-cycle/skill/planning.md`, sekcja „A slice's handoff”; nazwa daje temu szukaniu punkt zaczepienia.
- `task-cycle/slice_size.py` bierze każdy tekst w grawisach w *Read* za ścieżkę. Sprawdzone: nazwa funkcji w grawisach obok zakresu daje kawałkowi wynik `unchecked`, a bez grawisów `fits`.

### Punkt 5 (AIR-961)

- `FENCED_TEXT` pomija dziś bloki wcięte najwyżej o trzy spacje. Opis skryptu mówi, że bloki kodu się nie liczą, więc blok pod punktem listy jest błędem tej zmiany, która skrypt wprowadziła (PR #71, commit d1d57dbb).
- Polskie zadanie uznane za angielskie: the-way PR #192, `docs/task-cycles/unannounced-test-unread-material/cycle.md`, uwaga prowadzącego o `task-cycle/request_check.py`.
- Sprawdzone na `task.md` tego cyklu: w częściach *Need* i *To do*, które skrypt ocenia, udział angielskich słów spada z 0,236 do 0,003 przy progu 0,2, więc wynik zmienia się z „English” na „not English”. Na całym pliku spada z 0,115 do 0,015.
- Poprawka nie obejmie cytatu otwartego w tej samej linii co punkt listy ani bloku wciętego bez znaczników. Gdy cytat otwarty w linii punktu ma zamknięcie wcięte od czterech spacji, zamknięcie to zostanie wzięte za otwarcie i połknie resztę tekstu; dziś tak jest przy wcięciu do trzech spacji. Żadna z 290 notatek zadań w vaulcie nie ma takiego zapisu.

### Rozważone i odrzucone

- **Nakaz, by agent zawsze wracał do doczytania** (punkt 1): przy kilkudziesięciu kawałkach to kilkadziesiąt wznowień po napisaniu kodu, a prowadzący traci dwa tańsze wyjścia.
- **Czytanie braków dopiero przez recenzenta całości** (punkt 1): wykrywa je na końcu, po wszystkich kawałkach.
- **Skracanie list lektur** (punkt 1): osobny, większy temat; związek długości listy z brakami jest przypuszczeniem.
- **Zdanie, że ograniczenie testów nie wstrzymuje sprawdzeń produktu** (punkt 3): recenzent mógłby pominąć limit wpisany celowo, bo na komputerze pracuje naraz kilka sesji.
- **Skrypt zgłaszający zakresy w zmienionych plikach** (punkt 4): zgłaszałby około co drugi zakres. Zakres poza końcem pliku wykrywa już `task-cycle/slice_size.py`, komunikat „goes beyond the file's”.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-148, bez zmiany: „The orchestrator records the event and relevant choices before dependent dispatch”.
- WAY-160, bez zmiany: „a check that did not run is unchecked, never passed”.
- WAY-439, bez zmiany: „the reviewer of the whole change lists in its report each check that the product's guidelines give to it, as run with its result or as not run with the reason”.
- WAY-344: „where a field is missing or stands under another name the script ends with an error that names it, never guessing and never reading the absence as an empty value”. Nowa decyzja z wiersza 1 *Settlements to record* ją zawęża: raport bez części **Unread material** nie kończy skryptu błędem, tylko jest wymieniony w osobnej linii.
- WAY-294, bez zmiany, wzór dla nowego skryptu: „The stage reports are the `.md` files of the cycle's `reports/` directory whose name holds neither `handoff` nor `findings`”.
- WAY-288, bez zmiany: „the form check, wherever it reads the task document as English, holds the block to `none`”.
- WAY-437, bez zmiany: „The author of a change to a script that reads the records of cycles […] runs it once on a real record and gives the result in the report”.

## Settlements to record

Candidates: 3 shown, 1 accepted — 2026-12-30

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Każdy raport z nieprzeczytanym materiałem ma w zapisie cyklu decyzję prowadzącego; skrypt wypisuje raporty bez niej przed następnym zleceniem i przed zatwierdzeniem zapisu, a raport bez tej części tylko wymienia, bez błędu, co zawęża WAY-344. | decision | pytania 1, 2, 3 i 5 | Czy skrypt ma stanąć na raporcie bez tej części i kto ocenia, że brak jest błahy. |

## Out of scope

- Model, którym pracują agenci kawałków: tani model to celowy test Mariusza.
- Zatajone nazwy dla recenzenta (AIR-962): sprawa odrzucona przez Mariusza.
