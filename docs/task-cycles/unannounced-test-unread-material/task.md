---
title: "the way: dwie luki w regułach cyklu — test, którego plan nie zapowiedział, i materiał, którego recenzent nie doczytał przed poprawką"
status: draft
created: 2026-12-29T14:30
updated: 2026-12-29
tags: [zadanie]
related: "the project note of the author"
---

## Po co to

- **Jak jest dziś:** Duża zmiana powstaje kawałkami, a plan zapowiada, które testy będą po drodze chwilowo padać. Gdy plan pominie taki test, reguła każe powtórzyć dobrą robotę mocniejszym modelem albo zatrzymać całość. Agent prowadzący omija ją na własną rękę i nie zawsze to zapisuje. Druga luka: recenzent mówi, że czegoś nie doczytał, a prowadzący mimo to od razu zleca poprawkę. Błąd znaleziony przy późniejszym doczytaniu wymaga wtedy drugiej poprawki, której reguły nie przewidują.
- **Kto to odczuwa:** agent prowadzący, który sam wymyśla wyjście; Mariusz, gdy zmiana przychodzi później albo gdy nie dowiaduje się o odstępstwie od reguł.
- **Co jeśli nic:** nic się nie zepsuje. Będą wracać zbędne poprawki i ciche odstępstwa, a agent, który potraktuje regułę dosłownie, może bez powodu zatrzymać pracę w nocy.

# the way: dwie luki w regułach cyklu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Plan dużej zmiany pomija czasem test, który musi chwilowo padać, bo kawałek planu zrobił to, co kazał mu cel. Reguła każe wtedy powtórzyć dobrą robotę mocniejszym modelem albo zatrzymać cykl, a prowadzący cykl omija ją na własną rękę i nie zawsze to zapisuje.
- Prowadzący cykl zleca poprawkę, choć recenzent napisał, że czegoś nie doczytał. Błąd znaleziony przy późniejszym doczytaniu wymaga drugiej poprawki, której reguły nie przewidują.

### To do

1. Test, który pada dlatego, że kawałek zrobił to, co każe jego *Goal*, jest luką planu: nie uruchamia powtórki mocniejszym modelem, a prowadzący poprawia plan.
   - `task-cycle/skill/SKILL.md`, krok 9.4, po zdaniu, które kończy się słowami „gets the retry above (WAY-229).” (ok. linii 504):
     ```
     A test that passes on the slice's base and fails because the slice did what its *Goal* asks is a gap of the plan, not a failed slice, where the executor's report gives its result on the base and shows the cause in the code or by a probe. It gets no retry. Before the next slice is dispatched, edit the plan: add the test to this slice's *Goal* and to the *Checks* of the slice that repairs it, or add the file to this slice's *Change* and send the same executor back; record the choice. A cause the report only presumes you check yourself first; where it does not hold, the retry above applies.
     ```
   - `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, w miejsce zdania, które zaczyna się od „Where a report shows a test failing on the base too, and no *Goal* names it” (ok. linii 77):
     ```
     Where a report shows a test that no *Goal* names failing on the base too, or failing because the slice did what its *Goal* asks, give it an owner by editing the plan before the next slice is dispatched.
     ```
   - `task-cycle/change/slice.md`, sekcja „A failing test”, na końcu punktu, który zaczyna się od „A test that passes on the base and fails after your change is a failing check of your slice” (ok. linii 33):
     ```
     Where it fails because the slice did what its *Goal* asks, say so in the report and show the cause; the orchestrator decides which slice repairs it.
     ```
   - `task-cycle/change/slice.md`, zaraz po bloku wyżej, dopisek doradcy dnia:
     ```
     It is then no failing check of your slice.
     ```
   - `task-cycle/skill/SKILL.md`, krok 9.3, w miejsce słów „a test that its report shows failing on the base too, and that no *Goal* names,” (ok. linii 479) wchodzi:
     ```
     a test that no *Goal* names and that its report shows failing on the base too, or failing because the slice did what its *Goal* asks,
     ```
   - `task-cycle/plan/SKILL.md`, zdanie, które zaczyna się od „The executor of a slice decides by a measure on its slice's base” (ok. linii 209): w miejsce słów „a test that fails on the base and that no *Goal* names goes into the slice's report” wchodzi:
     ```
     a test that no *Goal* names and that fails on the base, or fails because the slice did what its *Goal* asks, goes into the slice's report
     ```
   - WAY-136, w akapicie, który zaczyna się od „A slice of a plan may leave tests of the product failing”, po słowach „save one that the slice's own *Goal* announces it leaves failing with the slice that makes it pass”:
     ```
     , and save one that fails because the slice did what its *Goal* asks, its cause shown in the code or by a probe, which is a gap of the plan that the orchestrator closes by editing it before the next slice
     ```
   - WAY-229, na końcu akapitu, który zaczyna się od „An executor that returns `blocked` for a fact or permission no source supplies”:
     ```
     A test that passes on the slice's base and fails because the slice did what its *Goal* asks is a gap of the plan and no failing check of the slice (WAY-136), so it gets no retry.
     ```
   - *Verification* obu decyzji zgadza się z wyjątkiem:
     - WAY-136, *complies*: przy „save a test its own *Goal* announces it leaves failing” stoi też test, który pada, bo kawałek zrobił to, co każe jego *Goal*, a przyczynę pokazuje raport albo sprawdzenie prowadzącego.
     - WAY-136, *violates*: „a slice leaves a test failing that no *Goal* of the plan names” jest naruszeniem dopiero wtedy, gdy praca poszła dalej bez poprawienia planu: do następnego kawałka albo, po ostatnim, do przeglądu całej zmiany. Dotyczy to też testu, który pada już na bazie. Test, który pada z winy kawałka, dalej uruchamia powtórkę.
     - WAY-136, *violates*: „takes a test that passes on its base and fails after its change, which no *Goal* of its own slice announces, for no failing check” nie obejmuje testu, który pada przez to, co każe *Goal*, gdy przyczynę pokazuje raport albo sprawdzenie prowadzącego.
     - WAY-229, *violates*: dochodzi powtórka kawałka za sam taki test.
2. Prowadzący cykl domyka nieprzeczytany materiał, zanim zleci poprawkę.
   - `task-cycle/skill/SKILL.md`, sekcja „The end of a code review”, na początku akapitu, który zaczyna się od „A `FAIL` gets one fix and one review of that fix (WAY-162)” (ok. linii 622):
     ```
     Dispatching a fix is acting on the status of the review, after a `FAIL` and after a `PASS` with Minor findings alike. Where the reviewer's report names material that stayed unread, settle that gap first, in one of the ways "Start and record" gives, and put the findings of a completed reading into the same findings file, for the same one fix.
     ```
   - Zaraz po nim, w tym samym akapicie, dopisek doradcy dnia, którego nie ma w tekście przyjętym przez Mariusza:
     ```
     The handoff of the fix, or of the review of that fix, is no place to carry the gap to.
     ```

Bloki do `task-cycle/skill/SKILL.md` krok 9.4, `planning.md`, pierwszy blok do `slice.md` i pierwszy blok punktu 2 przyjął Mariusz. Dopisek do `slice.md`, bloki do kroku 9.3, `task-cycle/plan/SKILL.md`, WAY-136 i WAY-229 oraz dopisek w punkcie 2 przyjął w jego imieniu doradca dnia; prośba o scalenie wymienia je osobno, żeby Mariusz mógł je zmienić. Cykl łamie bloki na linie jak sąsiedni tekst.

### Questions to settle

- Co robi prowadzący cykl z testem, którego plan nie zapowiedział, a który pada, bo kawałek zrobił to, co każe jego *Goal*?
  - Answer: to luka planu, nie nieudany kawałek; bez powtórki mocniejszym modelem prowadzący poprawia plan przed następnym kawałkiem.
  - Not chosen:
    - zostawić regułę jak jest — wracałyby zbędne poprawki i ciche odstępstwa
    - wymagać w raporcie próby pokazującej, że test przejdzie po pracy innego kawałka — takiej próby brakowało w dwóch z czterech sprawdzonych kawałków
    - kazać wykonawcy nazwać kawałek, który test naprawi — wykonawca nie widzi całego planu
  - Source: Mariusz, 2026-12-29, przegląd warstwy AI, sprawa AIR-954 (przyjęte brzmienie)
- Jakie słowa dostaje ten wyjątek w WAY-136 i WAY-229?
  - Answer: taki test nie jest nieudanym sprawdzeniem kawałka, tylko luką planu, i obie decyzje mówią to samo; brzmienie stoi w punkcie 1.
  - Not chosen:
    - test pozostaje nieudanym sprawdzeniem, a tylko WAY-229 zwalnia go z powtórki — WAY-136 dalej nazywałaby naruszeniem to, co każe przyjęty tekst
    - nic nie zmieniać w decyzjach — skill i decyzje mówiłyby co innego
  - Source: doradca dnia, 2026-12-29, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a”, „Jeśli zmieści się krótsze brzmienie o tym samym sensie, weź krótsze.”
- Kiedy prowadzący cykl domyka materiał, którego recenzent nie doczytał?
  - Answer: przed zleceniem poprawki, tak samo po `FAIL` jak po `PASS` z drobnymi uwagami; uwagi z doczytania wchodzą do tego samego pliku uwag i tej samej jednej poprawki.
  - Not chosen:
    - druga poprawka dla uwag ze spóźnionego doczytania, wpisana do WAY-162 — usuwamy przyczynę, czyli doczytanie po poprawce
    - zostawić regułę jak jest — wracałyby zbędne poprawki i ciche odstępstwa
  - Source: Mariusz, 2026-12-29, przegląd warstwy AI, sprawa AIR-953 (przyjęte brzmienie)
- Czy przed poprawką wolno przekazać nieprzeczytany materiał agentowi tej poprawki albo recenzentowi tej poprawki?
  - Answer: nie; mówi to osobne zdanie po przyjętym tekście. Przekazanie późniejszemu recenzentowi, np. z przeglądu kawałka do przeglądu całej zmiany, zostaje dozwolone.
  - Not chosen:
    - przyjęty tekst bez dopisku — prowadzący mógłby dosłownie spełnić regułę i mimo to potrzebować drugiej poprawki
  - Source: doradca dnia, 2026-12-29, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „2 a”, „Zapisz go w opisie osobno jako mój wybór”
- Czy wykonawca kawałka zgłasza taki test jako nieudane sprawdzenie?
  - Answer: nie; `slice.md` mówi to osobnym zdaniem po przyjętym tekście.
  - Not chosen:
    - bez dopisku — wykonawca zgłasza porażkę, której według WAY-136 nie ma, a recenzent zmiany może zgłosić sprzeczność
  - Source: doradca dnia, 2026-12-29, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a, 2 a, przyjmuję całość”
- Czy krok 9.3 wymienia nowy przypadek?
  - Answer: tak, brzmienie stoi w punkcie 1.
  - Not chosen:
    - bez zmiany — prowadzący mógłby przekazać taki test recenzentowi jako zwykłą uwagę, zanim dojdzie do kroku 9.4
  - Source: doradca dnia, 2026-12-29, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a, 2 a, przyjmuję całość”

## Context

- Miejsca sprawdzone na the-way @ bc3ad67e (`origin/foundations`).
- Z dopisanymi słowami WAY-136 ma 588 z dozwolonych 600 słów, a WAY-229 506; `elements/common/foundation_check.py` uruchomiony na kopii z tymi słowami nie zgłosił błędu. W akapicie WAY-136 stoją już trzy zdania, najwięcej, ile wolno, więc wyjątek wchodzi do istniejącego zdania.
- Zapisy cykli loop2 czyta się z historii: `git show <commit>:docs/task-cycles/<zadanie>/cycle.md` w repozytorium loop2.
- AIR-954, `piec-rzemieslnika` (1205d0da, PR #283): kawałki 3, 7 i 27 zostawiły testy, których plan nie zapowiedział, a prowadzący za każdym razem odstąpił od powtórki (`cycle.md:63`, `:162`, `:169`, `:205`). Kawałek 27 robił najmocniejszy model, więc reguła odczytana dosłownie zatrzymałaby cykl.
- AIR-954, `kucharz` (373fc164, PR #287): kawałek 10 zostawił dwa takie testy, a zapis podaje „pass” bez słowa o odstępstwie (`cycle.md:46`, `reports/slice-10-report.md:45-49`).
- AIR-954: to samo obejście jest w cyklach `katalog-przedmiotow`, `rzeczy-z-pieca` i `kamien-i-tluk`.
- AIR-953, `programy-obozowe` (4a6610b2, PR #281): `FAIL`, poprawka, potem doczytanie dziewięciu decyzji i drugi `FAIL`; doszła osobna poprawka z przeglądem (`cycle.md:55-57`, `:64`, `:104`).
- AIR-953, `skrocic-przewodnik-wygladu` (0d640573, PR #269): `PASS` z trzema drobnymi uwagami, poprawka, potem doczytanie i `FAIL`; doszła druga poprawka z przeglądem (`cycle.md:71-78`).
- Trzy sposoby postępowania z nieprzeczytanym materiałem stoją w `task-cycle/skill/SKILL.md`, sekcja „Start and record”, w zdaniu „Where a report says that something its handoff names stayed unread or was read in part, decide before you act on its status” (ok. linii 269). Drugi z nich pozwala wpisać lukę do zlecenia następnego agenta. Żaden zapis nie pokazuje jeszcze szkody z przekazania jej agentowi poprawki.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie zmienia WAY-136 i WAY-229. Pozostałe zostają bez zmian.

- **WAY-136** — „a test that passes on the base and fails after the slice is a failing check of the slice, save one that the slice's own *Goal* announces it leaves failing with the slice that makes it pass”. Zmiana: wiersz 1 w *Settlements to record*.
- **WAY-229** — „An executor that returns `blocked` for a fact or permission no source supplies, reports a failing check of its slice, or fails the orchestrator's mechanical check (no commit in its range, or a repair it was sent back for left undone) gets one retry”. Zmiana: wiersz 2 w *Settlements to record*.
- **WAY-162** — „the findings that block, as WAY-161 grades them, get one fix and one review of that fix”. Punkt 2 stosuje tę regułę: uwagi z doczytania wchodzą do tej samej jednej poprawki. Gdy doczytanie po `PASS` znajduje uwagę wstrzymującą, przegląd ma uwagę wstrzymującą i idzie drogą `FAIL`, bo droga dla samych drobnych uwag dotyczy przeglądu, który „leaves no blocking finding”.
- **WAY-148** — „a slice's executor gets its section of the plan and works without opening the plan”. Dlatego kawałek, który naprawi test, wybiera prowadzący, a nie wykonawca.
- **WAY-401** — „The-way does not test automatically what an agent does when it follows a skill”. Zadanie nie dodaje testów.

## Settlements to record

Candidates: 3 shown, 3 accepted — 2026-12-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Test, który przechodzi na bazie i pada, bo kawałek zrobił to, co każe jego *Goal*, z przyczyną pokazaną w kodzie albo próbą, nie jest nieudanym sprawdzeniem kawałka, tylko luką planu, którą prowadzący zamyka poprawką planu przed następnym kawałkiem. | sentence of WAY-136 | *Questions to settle*, pytania „Co robi prowadzący cykl z testem, którego plan nie zapowiedział” i „Jakie słowa dostaje ten wyjątek w WAY-136 i WAY-229?” (tam *Not chosen*) | czy taki test dalej jest nieudanym sprawdzeniem i czy wystarczy przyczyna przypuszczana |
| 2 | Taki test nie uruchamia powtórki kawałka mocniejszym modelem. | sentence of WAY-229 | *Questions to settle*, te same dwa pytania (tam *Not chosen*) | czy wyjątek stoi w jednej decyzji, czy w obu |
| 3 | Prowadzący cykl domyka materiał nieprzeczytany przez recenzenta przed zleceniem poprawki, po `FAIL` i po `PASS`, i nie przekazuje go agentowi tej poprawki ani jej recenzentowi. | skill or instruction file: `task-cycle/skill/SKILL.md` | *Questions to settle*, pytania „Kiedy prowadzący cykl domyka materiał” i „Czy przed poprawką wolno przekazać nieprzeczytany materiał” (tam *Not chosen*) | czy wolno odłożyć doczytanie do przeglądu poprawki |

## Out of scope

- Zmiana WAY-162.
