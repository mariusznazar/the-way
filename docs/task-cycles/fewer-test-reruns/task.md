---
title: "the-way: mniej powtarzanych testów i pomiarów w cyklu zadania"
status: draft
created: 2026-12-29
updated: 2026-12-29
tags: [zadanie]
related: "the project's note"
---

## Po co to

- **Jak jest dziś:** duże zadanie loop2 trwa od 7 i pół do 13 i pół godziny, a od 72 do 83% tego czasu to czekanie na narzędzia, głównie testy i pomiary balansu map.
- **Kto to odczuwa:** Mariusz: jedna duża zmiana gry zajmuje pół doby i komputer.
- **Co jeśli nic:** duże zadania dalej trwają kilkanaście godzin, bo ani łączenie kawałków, ani dwóch autorów naraz nie rusza największej części.

# the-way: mniej powtarzanych testów i pomiarów w cyklu zadania

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agenci cyklu puszczają na komputerze całe katalogi testów gry, choć GitHub i tak puszcza wszystkie testy przed scaleniem, a cykl w tym czasie stoi.
- Czekanie na narzędzia to od 72 do 83% czasu dużego zadania, a testy i pomiary są jego największą częścią.

### To do

1. `task-cycle/change/SKILL.md`, sekcja „3. Check your own work”, punkt, który zaczyna się od „Run the focused checks of your change”: autor puszcza na komputerze tylko testy wskazane z nazwy pliku. Nie puszcza katalogu testów ani wzorca, który bierze cały katalog, także na stanie sprzed zmiany.
   - Wskazane są: pliki testów, które zmienia; pliki z pola *Checks* jego kawałka; test, który padł w przebiegu w CI i który ma naprawić. Agent, który nie ma pola *Checks* — autor bez planu, agent poprawki, agent kroku końcowego — dolicza pliki testów kodu, który zmienia.
   - Katalog wolno puścić tylko tam, gdzie zasady projektu same podają go jako najmniejszy wybór testów, jak `gate/run_tests.py <directory>` w the-way.
   - To samo obowiązuje agenta, który dołącza gałąź główną: puszcza pliki testów, w których rozwiązywał konflikt, i pliki testów kodu, w którym go rozwiązywał.
2. `task-cycle/review/SKILL.md`, sekcja 2, punkt, który zaczyna się od „Run the checks that tell this change apart from a broken one”: recenzent, także recenzent dołączenia gałęzi głównej, puszcza tylko pliki testów wskazane z nazwy, bez całych katalogów, z tym samym wyjątkiem co w punkcie 1. Wskazane są u niego: pliki testów, które zmiana rusza, pliki z pól *Checks* i pliki, które wybiera, żeby sprawdzić konkretne podejrzenie; plików katalogu nie wylicza po kolei. Nie powtarza testu, którego wynik na tym samym commicie dał już przebieg w CI.
3. `task-cycle/skill/SKILL.md`, krok 9, droga *Plan*: wszystkie testy projektu zamawia w CI sesja prowadząca, gdy projekt pozwala uruchomić je ręcznie na gałęzi i mówi, jak to zrobić. Robi to dwa razy albo więcej:
   - po każdym dołączeniu gałęzi głównej między kawałkami: wypycha gałąź, zamawia przebieg i od razu wysyła następny kawałek;
   - po ostatnim kawałku, przy planie z więcej niż jednym kawałkiem: wypycha gałąź, zamawia przebieg i czeka na wynik przed przeglądem całości, najwyżej 30 minut od wypchnięcia. Bez wyniku w tym czasie przegląd rusza, a zapis cyklu podaje, że przebiegu nie było.
4. Tam samo, czerwony wynik takiego przebiegu; „test” znaczy tu każde sprawdzenie z tego przebiegu, także linter i sprawdzenie fundamentu:
   - test, który plan zapowiada w *Goal* jako padający do późniejszego kawałka, nie jest błędem;
   - każdy inny padający test prowadzący puszcza na ostatnim commicie gałęzi głównej, który gałąź zadania już zawiera, jak przy końcowej bramce; test, który pada i tam, nie jest naprawiany;
   - test spoza zakresu zadania, który puszczony jeszcze raz przechodzi, nie dostaje agenta do naprawy; czerwony wynik zostaje w zapisie cyklu (WAY-261);
   - pozostałe naprawia jeden agent według `make-change`, po oddaniu trwającego kawałka i przed następnym, a po ostatnim kawałku przed przeglądem całości. Ta naprawa nie ma osobnego przeglądu: ocenia ją przegląd całości. Po naprawie prowadzący nie zamawia przebiegu od nowa: naprawiający puszcza test, który padł, a resztę sprawdza końcowa bramka;
   - wynik, który przyszedł po starcie przeglądu całości, trafia tylko do zapisu cyklu.
5. Tam samo i w `task-cycle/change/SKILL.md`, sekcja 3, przy punkcie o poleceniu, które trwa długo: agent nie czeka na długi pomiar, od którego nie zależy jego następna zmiana. Długi znaczy tu to samo co w tym punkcie: dłuższy, niż narzędzie trzyma pamięć podręczną agenta. Agent wpisuje do raportu polecenie i to, co wynik ma pokazać (nowa pozycja listy raportu w tym pliku). Gdy stroi liczby według wyniku, czeka jak dziś.
   - Prowadzący, przy planie i bez planu, wypycha gałąź i zamawia pomiar tam, gdzie każe projekt, po ostatnim kawałku, który zmienia to, co pomiar liczy; zgłoszenia z kilku raportów łączy w jeden pomiar, gdy polecenie na to pozwala.
   - Na wynik czeka przed przeglądem całości najwyżej dwa razy tyle, ile trwał wcześniejszy taki pomiar, a gdy czasu nie zna, 30 minut, licząc od startu pomiaru. Bez wyniku przegląd rusza, a prowadzący zagląda do wyniku jeszcze raz przed otwarciem prośby o scalenie; pomiar bez wyniku stoi w jej opisie jako niewykonany.
   - Gdy projekt nie podaje miejsca, w którym prowadzący może zamówić pomiar, agent czeka jak dziś.
   - Wynik, który nie spełnia wymagania zadania, prowadzący oddaje jednemu agentowi do naprawy tak jak padający test; ten agent stroi liczby, więc sam powtarza pomiar i na niego czeka.
6. Zamówione przebiegi i pomiary, z linkiem i wynikiem, stoją w zapisie cyklu w *Verification*. Żaden z nich nie zastępuje końcowej bramki z WAY-160.
7. Gdy projekt nie ma ręcznego startu testów w CI, zakaz z punktów 1 i 2 obowiązuje, a wszystkie testy puszcza dopiero końcowa bramka.
8. Nowa decyzja z wiersza 1 sekcji *Settlements to record*; miejsca z punktów 1–5 podają jej numer.

### Questions to settle

- 1. Czy testy i pomiary mają osobne zadanie i czy wolno z jakiegoś testu zrezygnować?
  - Answer: Osobne zadanie, bez rezygnacji z żadnego testu; ma ustalić, które uruchomienia są zbędne, a które można przenieść na GitHub.
  - Source: Mariusz, 2026-12-29: „a” na wariant „łączenie drobnych kawałków i osobne zadanie o testach i pomiarach; to drugie ma ustalić, które uruchomienia są zbędne, a które można przenieść na GitHub”.
- 2. Czy dwóch autorów pracuje naraz?
  - Answer: Odłożone: zysk najwyżej ok. 1/5 czasu cyklu, przed odjęciem łączenia i walki o komputer.
  - Source: Mariusz, 2026-12-29, ta sama odpowiedź.
- 3. Kto i gdzie puszcza całe katalogi testów w trakcie cyklu?
  - Answer: Autor, łączący i recenzent puszczają tylko wskazane pliki testów. Wszystkie testy zamawia na GitHubie sesja prowadząca: po każdym dołączeniu gałęzi głównej w trakcie pracy, bez czekania, i po ostatnim kawałku, z czekaniem przed przeglądem całości. Testy, które kawałek zmienia albo które wymienia plan, autor dalej puszcza na komputerze.
  - Not chosen:
    - Sam zakaz, a wszystkie testy dopiero po otwarciu prośby o scalenie — błędy z wielu kawałków wychodzą razem na końcu, już po przeglądzie całości; zostaje tylko tam, gdzie projekt nie ma ręcznego startu testów.
    - Bez zmian — ok. 1–2 godziny czekania w każdym dużym zadaniu.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a, 3 a, 4 a, 5 a” i „testy, które kawałek zmienia albo które wymienia plan, autor dalej puszcza lokalnie, a wybór wskazanych plików ma być krótki do opisania”.
- 4. Czy cykl czeka na długi pomiar balansu, od którego nie zależy następny krok?
  - Answer: Nie. Prowadzący zamawia pomiar i odbiera wynik przed przeglądem całości; przy strojeniu liczb agent czeka.
  - Not chosen:
    - Czeka jak dziś — zysk 0, bez ryzyka cofania się do liczb, gdy późniejsze kawałki już stoją.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a, 3 a, 4 a, 5 a”.
- 5. Czy część dla loop2 jest osobnym zadaniem?
  - Answer: Tak: the task of the product's own part. To zadanie na nie nie czeka, bo bez ręcznego startu działa punkt 7.
  - Not chosen:
    - Tylko the-way — zamawianie testów nie zadziała tam, skąd pochodzą zmierzone minuty.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a, 3 a, 4 a, 5 a” i „Zadanie the-way zablokuj na nie tylko wtedy, gdy naprawdę musi czekać”.
- 6. Czy potrzebna jest reguła o powtórkach autora na niezmienionym kodzie?
  - Answer: Nie.
  - Not chosen:
    - Zakaz powtórek — zysk do 4, 15 i 7 minut, a dochodzi reguła dla każdego autora i ryzyko, że nie powtórzy testu, który raz pada, a raz nie.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a, 3 a, 4 a, 5 a”.
- 7. Jak sprawdzić, że czas spadł?
  - Answer: Raz, tym samym skryptem, po trzech następnych dużych zadaniach loop2 zrobionych po nowemu. Przypomina o tym zadanie `the-way-czas-testow-w-cyklu` na liście zadań tego projektu.
    - Skrypt: `audyt_usprawniania_procesu_dane/czekanie_na_testy.py` w katalogu tego projektu, z identyfikatorami sesji prowadzących.
    - Punkt odniesienia z tego skryptu (rzeczy z pieca, potrawy kucharza, kucharz): całe czekanie 634, 588 i 335 minut, z tego testy Node 313, 342 i 138, a całe katalogi testów 170, 105 i 60. Tabela w *Context* ma przy pierwszym zadaniu 138 zamiast 170, bo tam przypisanie poprawiono ręcznie.
    - Dobry wynik: prawie zero minut na całych katalogach i mniejszy udział testów w całym czekaniu; porównuje się udziały, nie godziny.
  - Not chosen:
    - Liczenie wbudowane w the-way, w każdym cyklu — nowy skrypt z testami, a rozpoznawanie poleceń po treści jest przybliżone i inne w każdym projekcie.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a, 3 a, 4 a, 5 a”.

## Context

### Ile dałaby każda zmiana

Minuty czekania z zapisów tych samych trzech zadań. Suma czekania wychodzi taka sama jak w tabeli niżej: 634, 588 i 335. To górne granice: nie odejmują czasu na naprawę testów, które padną na GitHubie.

| Uruchomienia | rzeczy z pieca (PR 290) | potrawy kucharza | kucharz |
|---|---|---|---|
| całe katalogi testów na komputerze, razem | 138 | 105 | 60 |
| z tego autorzy kawałków | 58 | 34 | 36 |
| z tego łączenie z `main` | 80 | 58 | 11 |
| z tego planista | 0 | 13 | 0 |
| z tego przegląd całości | 0 | 0 | 13 |
| przegląd po łączeniu, 2098 testów jeszcze raz | 21 | 0 | 0 |
| pomiary balansu, które nie były strojeniem | 73 | 0 | 30 |
| powtórki autora bez zmiany kodu | ok. 4 | ok. 15 | ok. 7 |

- Całych katalogów nie kazał puszczać żaden z trzech planów: wszystkie ich pola *Checks* podają pojedyncze pliki albo sprawdzenia.
- `task-cycle/change/SKILL.md` i `task-cycle/review/SKILL.md` zabraniają tylko „full suite”, więc `tests/sim/*` razem z `tests/view/*` przechodzi obok zakazu.
- Większość tych przebiegów w „rzeczach z pieca” kończyła się porażkami, od 2 do 109 testów, więc coś wykrywały; zbędne jest miejsce i czekanie, a nie samo sprawdzenie.
- Udane przebiegi wszystkich testów loop2 na GitHubie trwały 2026-12-28 i 29 od 8 do 16 minut. Same `tests/sim` i `tests/view` na komputerze trwały zwykle od 14 do 24 minut.
- Średnie 2,2–2,4 uruchomienia pliku przez autora to głównie praca „test pada, poprawka, test przechodzi”.
- Zasady loop2 zmieniły się już po tych trzech zadaniach: pomiar `progression` idzie domyślnie na GitHub, zmiana bez nowej mapy nie robi pomiaru przed scaleniem, a narzędzie psujące kod działa raz na prośbę o scalenie, do 15 minut. Tych minut to zadanie nie liczy jako swojego zysku.
- W „rzeczach z pieca” autor kawałka 5 czekał ok. 22 minuty w kolejce ciężkich poleceń, choć nic wtedy nie działało i było ok. 8 GB wolnej pamięci. Kolejkę sprawdza doradca dnia, poza tym zadaniem.
- Wypchnięcie w trakcie cyklu nie zderza się z cofaniem kawałka: gałąź cofa się najwyżej do początku kawałka, a ten leży na wypchniętym commicie albo za nim.
- Zadanie the task of two chains of authors zmienia `task-cycle/plan/`, `task-cycle/skill/planning.md` i *Rejected* WAY-136; to zadanie tych miejsc nie rusza.

### Pomiar z trzech zadań loop2

Minuty czekania, każda chwila liczona raz; podział robił skrypt po treści poleceń, więc jest przybliżony.

| Rodzaj | rzeczy z pieca (PR 290) | potrawy kucharza | kucharz |
|---|---|---|---|
| razem | 634 | 588 | 335 |
| testy Node | 169 | 226 | 98 |
| pomiary balansu | 219 | 18 | 86 |
| testy Pythona | 78 | 24 | 50 |
| przeglądarka | 26 | 47 | 41 |
| próbne psucie kodu | 26 | 32 | 11 |
| budowanie, `npm ci`, kopie robocze | 33 | 52 | 9 |
| czytanie, edycja, git i reszta | 84 | 189 | 39 |

- Autor kawałka uruchamia ten sam plik testów średnio 2,2–2,4 raza. Ile minut to kosztuje, nie wiadomo, bo większość testów idzie w tle.
- Poza autorami kawałków, czyli w przeglądach, poprawkach i łączeniu z `main`, poszło 64 z 169, 141 z 226 i 28 z 98 minut testów Node.
- W PR 290 strojenie balansu to dwa z sześciu najdłuższych kawałków, 71 i 52 minuty; drugi i trzeci co do długości, 68 i 54 minuty, strojeniem nie były.
- Czekanie w kolejce ciężkich poleceń: co najmniej 12, 34 i 42 minuty.
- Słaby punkt: trzy zadania z dwóch dni, wszystkie z loop2.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-160, bez zmiany: „The gate's run on the cycle's own system is the orchestrator's alone: no author, executor or reviewer runs it, and neither a plan's *Checks* nor a handoff names a run of it. Where CI runs on a request whose code is finished […] the CI run on the head pushed last is the final gate”. Ma 533 słowa z dozwolonych 600, więc reguła idzie do nowej decyzji.
- WAY-255, bez zmiany: „An agent the orchestrator dispatches waits for a command that may run longer than its harness keeps its prompt cache […] by running it in the background and reading its output between waits each shorter than that lifetime”. Nowa decyzja mówi, na które pomiary agent w ogóle nie czeka.
- WAY-136, bez zmiany: „running there only the tests that failed for it”.
- WAY-148, bez zmiany: „check and review duties stay with their assigned owners”.

## Settlements to record

Candidates: 1 shown, 1 accepted — 2026-12-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Autor, łączący i recenzent puszczają na komputerze tylko testy wskazane z nazwy pliku; wszystkie testy w trakcie cyklu zamawia w CI prowadzący, po dołączeniu gałęzi głównej bez czekania, a po ostatnim kawałku z czekaniem przed przeglądem całości; na długi pomiar, od którego nie zależy następna zmiana, nikt nie czeka w trakcie kawałka. | decision | pytania 3 i 4 | Czy prawie pełny przebieg katalogów jest dozwolonym sprawdzeniem i kto na niego czeka. |

## Out of scope

- Dwóch autorów naraz.
- Łączenie kawałków planu: the task of two chains of authors.
- Ręczny start testów w CI samego the-way.
