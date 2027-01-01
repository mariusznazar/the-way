---
title: "the way: gdy w trakcie zadania zmieni się ustalenie, sesja prowadząca poprawia plan, zamiast dopisywać obok, że stare nie obowiązuje"
status: draft
created: 2027-01-01T17:13
updated: 2027-01-01
tags: [zadanie]
related: "the project note in the author's private notes"
---

## Po co to

- **Jak jest dziś:** Duże zadanie ma plan podzielony na kawałki, a każdy agent dostaje w zleceniu kopię swojego. Gdy w trakcie pracy zmieni się jakieś ustalenie, np. numer wersji zapisu gry, sesja prowadząca potrafi zostawić w planie stare zdanie i dopisać obok, że już nie obowiązuje. Agent dostaje wtedy zlecenie, które samo sobie przeczy.
- **Kto to odczuwa:** Agenci piszący i recenzujący kod w długich zadaniach, bo muszą zgadywać, która wersja jest ważna. Gracze odczuliby to dopiero wtedy, gdyby któryś agent wybrał źle przy wczytywaniu zapisów gry.
- **Co jeśli nic:** Sprzeczności będą wracać, głównie gdy kilka zadań idzie naraz. W dwóch znanych przypadkach agenci wybrali dobrze, więc dotąd kosztowało to tylko kilka dodatkowych kroków.

# the way: sesja prowadząca poprawia plan, gdy w trakcie zadania zmieni się ustalenie

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Gdy odpowiedź, wiadomość albo scalenie zmienia fakt zapisany w planie, sesja prowadząca cykl zostawia czasem w planie stare zdanie, a w zleceniu kawałka dopisuje, że obowiązuje co innego.
- Wykonawca i recenzent kawałka dostają wtedy zlecenie, które samo sobie przeczy, i muszą zgadywać, która wersja jest ważna.

### To do

1. `task-cycle/skill/planning.md`, sekcja „A slice's handoff”: nowy akapit zaraz po akapicie, który zaczyna się od „The handoff of a slice lists no failing test” (ok. linii 82), a przed akapitem, który zaczyna się od „A report of a slice's executor, or of the agent of the plan's”:
   ```
   Where an answer, a message or a merge changes a fact that the section of a slice not yet made states, such as a number, a name or a command, correct that section in `plan.md`, its heading and its *Goal* included, before you build the slice's handoff, and record the change in *Events*. Do not hand over the old words with a note that something else holds. Correct facts only, never what the slice makes. Ranges of lines are the exception: give the current ones beside the copied section, as above. The slice's agent does not open the plan, and two accounts of one fact in its handoff leave it to guess which holds.
   ```

Brzmienie przyjął Mariusz 2027-01-01, poza dwoma dopiskami, które przyjął w jego imieniu doradca dnia: słowami „and its *Goal*” i ostatnim zdaniem, które zaczyna się od „The slice's agent does not open the plan”. Prośba o scalenie wymienia oba dopiski osobno, żeby Mariusz mógł je zmienić. Cykl łamie blok na linie jak sąsiedni tekst.

### Questions to settle

- Co robi sesja prowadząca, gdy w trakcie zadania zmieni się fakt zapisany w sekcji kawałka jeszcze nie zrobionego?
  - Answer: poprawia tę sekcję w planie, zanim zbuduje zlecenie, i zapisuje zmianę w *Events*; brzmienie stoi w punkcie 1.
  - Not chosen:
    - wersja ze zdaniem „Never leave the old words and add beside them that something else holds” bez wyjątku dla numerów linii — przeczyła akapitowi tego samego pliku, który każe podawać aktualne zakresy obok skopiowanej sekcji
  - Source: Mariusz, 2027-01-01, przegląd warstwy AI, sprawa AIR-970 (przyjęte brzmienie)
- Czy reguła obejmuje też zadania bez planu?
  - Answer: nie, tylko zadania z planem.
  - Not chosen:
    - także bez planu, drugim zdaniem w `task-cycle/skill/SKILL.md` — czytałaby je prowadząca każdego zadania, a bez planu nie ma kopiowanego kawałka do poprawienia
  - Source: doradca dnia, 2027-01-01, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „oba znane przypadki miały plan, a bez planu nie ma kopiowanego kawałka do poprawienia. Zdanie można dodać, gdy taki przypadek się pojawi.”
- Czy liczbę zapisaną w *Goal* kawałka poprawia się jak każdy fakt?
  - Answer: tak; akapit mówi „its heading and its *Goal* included”.
  - Not chosen:
    - przyjęte brzmienie „its heading included” bez dopisku — prowadząca czytająca „never what the slice makes” dosłownie zostawiłaby stary numer w *Goal*
  - Source: doradca dnia, 2027-01-01, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „Bez tego reguła czytana dosłownie zostawia 46, czyli przypadek, dla którego powstała. Reszta przyjętego brzmienia bez zmian.”
- Czy akapit podaje powód reguły?
  - Answer: tak, jednym zdaniem na końcu; brzmienie stoi w punkcie 1.
  - Not chosen:
    - bez powodu — recenzent zmiany może zgłosić brak, bo szablon decyzji the-way (`elements/decisions/template.md`, „Where it goes”) każe regule w skillu stać „with one sentence of its reason”, a cykl dopisałby wtedy zdanie, którego nikt wcześniej nie przyjął
  - Source: doradca dnia, 2027-01-01, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „zdanie z powodem w brzmieniu z Twojej wiadomości; lepiej ustalić je teraz, niż żeby cykl dopisał własne”

## Context

- Miejsce wstawienia sprawdzone na the-way @ a9321276 (`origin/foundations`).
- Sekcja planu przechodzi do zlecenia słowo w słowo, więc nieaktualne zdanie przechodzi razem z resztą: `task-cycle/skill/SKILL.md`, zdanie „copy a section of the plan, spec or task into the handoff word for word, never restated in other words” (ok. linii 236).
- Wykonawca kawałka nie otwiera planu, więc sprzeczności sam nie rozstrzygnie.
- Wyjątek dla zakresów linii odpowiada zdaniu „Give the current ranges beside the copied section; where they differ from the plan's, the current ones hold.” w tej samej sekcji `planning.md` (ok. linii 54).
- Zapisy cykli loop2 czyta się z historii repozytorium loop2: `git show <commit>:docs/task-cycles/<zadanie>/cycle.md`.
- Przypadek `walka-z-zapowiedzia` (6d02ba7, PR #319): cel kawałka 18 mówi „`SAVED_GAME_VERSION` is 46”, a wiadomość doradcy dnia zmieniła numer na 47. Prowadząca zapisała „read as 47; make_handoff.py updated” (`cycle.md:196`), a kawałki 18–20 planu zostały przy 46. Rozjazd zgłosiło pięć raportów (`cycle.md:361`, `:364`, `:387`, `:393`, `:394`). Wcześniej w tym samym zadaniu plan poprawiano (`cycle.md:133`, `:169`).
- Przypadek `walka-cios-po-ciosie` (b288e0eab): *Checks* planu puszczają `npm run typecheck` i `npm run build` przez wspólną kolejkę. Odpowiedź doradcy dnia kazała puszczać je poza nią (`cycle.md:191`), a plan został bez zmiany. Rozjazd zgłosili wykonawcy kawałków 6, 7, 8, 12 i 17 (`cycle.md:250`, `:256`, `:275`, `:277`, `:281`) i recenzent kawałka 6 (`cycle.md:285`).
- Źródło zadania: sprawa AIR-970 z przeglądu warstwy AI.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie nie zmienia żadnej decyzji.

- WAY-148: „it may carry a section of the plan, spec or task copied word for word, never restated in other words, with its file named as its address, so that a slice's executor gets its section of the plan and works without opening the plan” oraz „an answer or choice that binds an agent goes into that agent's handoff or the message that resumes it”. Po poprawce planu skopiowana sekcja sama niesie aktualny fakt.
- WAY-136: „a gap of the plan that the orchestrator closes by editing it before the next slice or the whole-change review”. Prowadząca już dziś poprawia plan w innym przypadku.
- WAY-420: „The orchestrator settles each place so named by the plan as it takes that agent's work in, before it dispatches the next slice.” Ta reguła dotyczy miejsc z raportów i zostaje bez zmian.
- WAY-401: „The-way does not test automatically what an agent does when it follows a skill”. Zadanie nie dodaje testów.

## Settlements to record

Candidates: 1 shown, 1 accepted — 2027-01-01

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdy odpowiedź, wiadomość albo scalenie zmienia fakt zapisany w sekcji kawałka jeszcze nie zrobionego, prowadząca poprawia tę sekcję w planie razem z nagłówkiem i *Goal*, zanim zbuduje zlecenie, zamiast dopisywać obok, że obowiązuje co innego. | skill or instruction file: `task-cycle/skill/planning.md` | *Questions to settle*, pytania „Co robi sesja prowadząca, gdy w trakcie zadania zmieni się fakt” i „Czy liczbę zapisaną w *Goal* kawałka poprawia się” (tam *Not chosen*) | czy pisać o tym nową decyzję i czy numer w *Goal* wolno poprawić |

## Out of scope

- Zadania bez planu.
- Zasady zakresów linii i listy padających testów, które stoją obok w `planning.md`.
