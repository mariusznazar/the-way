---
title: "the-way: plan ma tak mało kawałków, jak pozwala limit wielkości"
status: draft
created: 2026-12-29
updated: 2026-12-29
tags: [zadanie]
related: "the author's project note"
---

## Po co to

- **Jak jest dziś:** agent, który planuje duże zadanie, dzieli je na wiele drobnych kawałków. Każdy robi nowy agent, który najpierw czyta to samo co poprzedni, a na końcu sam się sprawdza.
- **Kto to odczuwa:** Mariusz: plan pierwszej mapy kucharza miał 42 kawałki i zszedł do 26 dopiero na prośbę doradcy dnia.
- **Co jeśli nic:** każdy zbędny kawałek kosztuje do kilku minut, a liczba kawałków zależy od tego, czy ktoś poprosi o ich łączenie.

# the-way: plan ma tak mało kawałków, jak pozwala limit wielkości

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Planista dzieli zmianę na więcej kawałków, niż wymaga limit wielkości kawałka, więc cykl traci czas na powtarzane czytanie, sprawdzanie i przekazywanie pracy.
- Planista wpisuje zależność także tam, gdzie kawałek nie korzysta z poprzedniego, więc z planu nie widać, które kawałki naprawdę muszą iść po sobie.

### To do

1. `task-cycle/plan/SKILL.md`, sekcja „3. Write the plan”, punkt, który zaczyna się od „A slice is narrow: one goal”: plan ma tak mało kawałków, jak pozwala limit wielkości. Kawałki, dwa albo więcej, które stoją w planie jeden po drugim i razem mieszczą się w limicie, są jednym kawałkiem, także gdy mają różne cele. Jego *Goal* podaje każdy z tych celów, a *Checks* zawiera sprawdzenia ich wszystkich. Test, który wcześniejszy kawałek zostawiał nieudany dla następnego, po połączeniu musi przejść. *Model* połączonego kawałka to najwyższa z klas jego części, z jej uzasadnieniem.
   - Planista ustawia obok siebie kawałki, które od siebie nie zależą, żeby dało się je połączyć; kolejność dalej szanuje zależności. Zostaje zdanie, że kawałka nie dodaje się dla samego dzielenia i nie dzieli się pracy nierozłącznej.
2. Tam samo stoi, czego się nie łączy:
   - kawałka, którego *Risk* jest inny niż `none`, z żadnym innym;
   - kawałków, między którymi musi się wydarzyć coś, czego nie robi żaden kawałek: dołączenie gałęzi głównej z innym zadaniem albo czynność człowieka;
   - kawałka, który wynosi część pliku albo funkcji z powodu reguły rozmiaru, z kawałkiem, który potem do nich dopisuje (WAY-365).
3. Tam samo, przy polu *Depends on*: zależność od kawałka stoi tylko tam, gdzie kawałek korzysta z tego, co tamten zostawia; sama kolejność w planie nią nie jest. Zmiana tego samego pliku jest takim korzystaniem, więc zdanie „Two slices change the same file only where one depends on the other” zostaje.
4. `task-cycle/plan/SKILL.md`, sekcja „4. Check the size of each slice”: planista sprawdza skryptem `task-cycle/slice_size.py` także to, czy sąsiednie kawałki zmieściłyby się razem, i łączy te, które się mieszczą. Skrypt się nie zmienia.
5. `task-cycle/plan/too_large.md`, sekcja „Writing the plan again”: części kawałka, który wrócił jako za duży, planista nie skleja z powrotem ani z sąsiadami.
6. `task-cycle/skill/planning.md`, akapit o przeglądzie planu, zdanie, które zaczyna się od „Review the plan for coverage of every item of the task”: prowadzący cykl sprawdza też, czy w planie nie ma sąsiednich kawałków do połączenia i zależności, które są tylko kolejnością. Plan z takimi wraca do planisty.
7. Nowa decyzja z wiersza 1 sekcji *Settlements to record*; `task-cycle/plan/SKILL.md` podaje przy regule numer, który decyzja dostanie przy zapisie.
8. WAY-136, *Rejected*, przy „slices made side by side”: dochodzi nowy powód, pomiar z *Context*: kolumny „Cały cykl” i „Jedno rozdzielenie” dla wszystkich trzech zadań, z tym, co i w jakich warunkach policzono, bez „ok. 1/5” jako ogólnej granicy (WAY-05). Zdania wiążące WAY-136 się nie zmieniają: kawałki dalej idą po kolei.

### Questions to settle

- 1. Co skraca duże zadania: mniej kawałków czy dwóch autorów naraz?
  - Answer: W tym zadaniu samo łączenie drobnych kawałków. Dwóch autorów naraz jest odłożone.
  - Not chosen:
    - Łączenie kawałków i dwa ciągi naraz — zysk najwyżej ok. 1/5 czasu cyklu, przed odjęciem łączenia zmian i walki o komputer; do tego nowy skrypt, druga kopia robocza i więcej zasad.
  - Source: Mariusz, przekazane przez doradcę dnia, 2026-12-29: „a”. Zastępuje jego wcześniejsze „a” z tego samego dnia na pytanie, czy pozwolić na dwa niezależne ciągi naraz.
- 2. Których kawałków planista nie łączy i co znaczy zależność?
  - Answer: Łączy tylko to, co i tak szłoby po sobie; kawałka z osobnym przeglądem ryzyka nie łączy z innym; zależność wpisuje tylko tam, gdzie kawałek naprawdę korzysta z poprzedniego.
  - Not chosen:
    - Kawałek dalej jest wąski i ma jeden cel, a łączenie zależy od prośby — liczba kawałków zostaje przypadkowa.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29.
- 3. Na jakiej klasie modelu idzie kawałek połączony z kawałków o różnych klasach?
  - Answer: Na najwyższej z nich.
  - Not chosen:
    - Łączy się tylko kawałki tej samej klasy — taniej, ale prawie nic się nie łączy: sklejanie sąsiadów w planie mapy kucharza daje 41 kawałków zamiast 38.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a”.
- 4. Czy planista może ustawić obok siebie kawałki, które od siebie nie zależą, żeby dało się je połączyć?
  - Answer: Tak, o ile kolejność dalej szanuje prawdziwe zależności. Przegląd planu sprawdza tylko sąsiadów w gotowej kolejności, bo nikt nie dowiedzie, że mniejszej liczby się nie da.
  - Not chosen:
    - Liczy się tylko kolejność, którą planista wpisał najpierw — prościej, ale większość zysku przepada.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a, 2 a”.

## Context

- Całość przyjął z góry doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „całość przyjmuję z góry w tych granicach”.
- Limit wielkości kawałka sprawdza dziś `task-cycle/slice_size.py`: najwyżej 150 tys. szacowanych tokenów do przeczytania i najwyżej 10 plików do zmiany. Kawałek „fits by ranges of <file>” też się w nim mieści.
- Dodatkowy kawałek kosztuje najwyżej ok. 2,5, 4,5 i 9 minut (mediany w trzech zadaniach z tabeli niżej: czytanie do pierwszej zmiany, czas od ostatniej zmiany do oddania i przerwa przed następnym). To górna granica, bo po połączeniu część czytania i sprawdzeń zostaje.
- W planie pierwszej mapy kucharza planista na prośbę zszedł z 42 do 26 kawałków, a skrypt przepuścił każdy. Samo sklejanie sąsiadów bez zmiany kolejności dałoby 38, więc większość zysku daje ułożenie obok siebie kawałków, które czytają te same pliki.
- Koszt przyjęty: większy kawałek drożej się powtarza, gdy się nie uda.
- Prowadzący widzi część przeoczonych połączeń bez uruchamiania skryptu: gdy dwaj sąsiedzi mają w `plan-size.md` werdykt `fits`, a sumy ich tokenów i plików mieszczą się w limicie, razem też się mieszczą. Przy werdykcie „fits by ranges of <file>” suma tego nie dowodzi i rozstrzyga skrypt.
- Ile mogły dać dwa ciągi, policzone 2026-12-29 z planów i zmierzonych czasów trzech skończonych zadań loop2. To górna granica: obliczenie zakłada, że ciągi nie spowalniają się nawzajem, i nie odejmuje czasu łączenia. Ciągi są niezależne, gdy żaden nie zmienia pliku, który drugi zmienia albo czyta. „Jedno rozdzielenie” to najwyższa oszczędność, gdy praca raz dzieli się na dwa ciągi i raz się łączy. Czasy są w godzinach i minutach.

| Zadanie | Cały cykl | Same kawałki | Jedno rozdzielenie | Wiele rozdzieleń | Jedno rozdzielenie przy zależnościach wpisanych przez planistę |
|---|---|---|---|---|---|
| rzeczy z pieca (PR 290, 23 kawałki) | 12:48 | 8:52 | 2:42 | 2:42 | 1:42 |
| potrawy kucharza (26 kawałków) | 13:25 | 8:04 | 2:41 | 3:57 | 1:21 |
| kucharz (27 kawałków) | 7:37 | 5:53 | 1:40 | 1:49 | 1:01 |

- Powtarzane testy i pomiary mają osobne zadanie: osobna notatka zadania w backlogu autora.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-136, zmienia się tylko *Rejected* (punkt 8): „Every other change gets a plan written with the-way's skill `plan-task`, which divides it into slices and holds no code; the slices are made one after another in the plan's order, each by an agent of its own, and a slice that proves too large for it is discarded with its code and goes back to the planner to be split.” Oraz: „of a plan's slices, only one that touches a trust boundary or holds an operation that cannot be undone, as the plan marks it, gets a review of its own by such an agent”.
- WAY-229, bez zmiany: „by default a class cheaper than the orchestrator's, for code that carries settled matters into the product, ordinary implementation that takes decisions of its own included; the orchestrator's class, for a change across many parts; or the strongest class available […] for one that needs design — each class other than the default with one sentence of its reason. The planner sets each slice's class in the plan”.
- WAY-365, bez zmiany: „the plan begins with a slice that makes the move, writes the choice in its table of choices, with that estimate where the threshold is not yet exceeded, and puts the slice that adds after it”.
- WAY-05, bez zmiany: „no paragraph of binding sentences running past 300 words and the binding sentences of one decision together not running past 600”. WAY-136 ma ich ok. 590, więc reguła idzie do nowej decyzji.

## Settlements to record

Candidates: 2 shown, 2 accepted — 2026-12-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Plan ma tak mało kawałków, jak pozwala limit wielkości: kawałki, które stoją po sobie i razem się w nim mieszczą, są jednym kawałkiem na najwyższej z ich klas modelu, a niezależne kawałki planista ustawia obok siebie, żeby je połączyć; nie łączy się kawałka z osobnym przeglądem ryzyka ani kawałków, między którymi musi się wydarzyć coś, czego żaden nie robi. | decision | pytania 1-4 i punkt 2 *To do* | czy kawałek ma jeden cel, czy wypełnia limit, i czego nie łączyć |
| 2 | Zależność od kawałka stoi w planie tylko tam, gdzie kawałek korzysta z tego, co tamten zostawia. | skill or instruction file: `task-cycle/plan/SKILL.md` | pytanie 2 | czy kolejność w planie jest zależnością |

## Out of scope

- Dwóch autorów naraz.
- Zmiana limitów i działania `task-cycle/slice_size.py`.
