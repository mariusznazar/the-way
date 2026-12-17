---
title: "the way: przyjęte zadanie, którego źródła się zmieniły, wraca do doprecyzowania zwykłą drogą planu, bez odstępstwa na słowo człowieka"
status: draft
created: 2026-12-13T15:40
updated: 2026-12-16
tags: [zadanie]
related: "the author's note of the project"
---

# the way: przyjęte zadanie, którego źródła się zmieniły, wraca do doprecyzowania zwykłą drogą planu, bez odstępstwa na słowo człowieka

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Zadanie projektu ma przyjęty dokument i wiersz planu `ready for cycle`, a przed startem jego cyklu zmienia się coś, na czym ten dokument stoi — wybór człowieka w doprecyzowaniu innego zadania albo scalone inne zadanie.
- `refine-task` już doprecyzowuje taki dokument z jego tekstu i cofa jego `Status:` do `refining` (WAY-124), ale plan nie ma przejścia, którym jego wiersz wraca do `to refine`: szablon planu pozwala na ten ruch tylko drogą `lead-project` po zamkniętym przez człowieka zgłoszeniu zablokowanego cyklu (WAY-269).
- Agent prowadzący projekt wpisuje więc przy każdym takim cofnięciu do dziennika planu nazwane odstępstwo od szablonu, a Mariusz dostaje pytanie o zgodę na to odstępstwo; w planie projektu 4 loop2 zdarzyło się to dwa razy.
- Jeśli nic: każde cofnięcie to ręczne odstępstwo, a bez niego plan mówi „gotowe do cyklu” o dokumencie w przeróbce.

### To do

1. `project-level/plan/template.md`, akapit pod tabelą stanów, który brzmi „A row goes back to `to refine` from `in cycle` or `ready for cycle` only as `lead-project` gives, on the human's word (WAY-269).” (ok. linii 108): druga droga — wiersz `ready for cycle`, którego przyjęty dokument stoi na źródle, które się zmieniło, wraca do `to refine`, dopóki cykl zadania nie ruszył, na słowo człowieka, bez zamkniętego zgłoszenia i bez śladu cyklu do usunięcia; słowo może paść z góry, z warunkiem (np. „po scaleniu zadania 8 zadanie 4 wraca”), i wtedy ruch następuje, gdy warunek się spełni; szablon podaje stałe słowo kluczowe `return on condition` linii dziennika zmian planu, która zapisuje takie słowo (zadanie, warunek, słowa człowieka), i linii, która je wykonuje, wskazując pierwszą po jej dacie.
2. `project-level/lead/skill/SKILL.md`, krok „1. Reconcile progress”, punkt, który zaczyna się od „One more transition is supported, only on the human's word (WAY-269)” (ok. linii 76): ta droga jako przejście wspierane, z linią dziennika zmian planu, która nazywa zmienione źródło i słowo człowieka; gdy zmianę źródła widzi sam orkiestrator projektu, pyta człowieka z gotowym dowodem: co się zmieniło i które miejsce dokumentu zadania tego dotyka; słowo dane z góry orkiestrator zapisuje w dzienniku zmian planu w chwili, gdy pada, linią ze słowem kluczowym z punktu 1, a przy każdym uzgadnianiu stanu jednym wyszukaniem tego słowa znajduje linie bez linii wykonania i, gdy warunek się spełnił, cofa wiersz linią wykonania.
3. Ten sam ruch zapisuje w kolejności: `Status:` dokumentu zadania na `refining`, linię zadania w miejscu zadań, jak punkt 5 daje, i dopiero na końcu wiersz planu — tak żeby przerwany zapis nie zostawił ani gotowego dokumentu, ani gotowej linii przy cofniętym wierszu, i cykl nie ruszył na starym dokumencie.
4. `project-level/lead/skill/SKILL.md`, krok „1. Reconcile progress”: orkiestrator projektu czyta `Status:` dokumentu każdego wiersza `ready for cycle` i rozjazd — dokument nie `ready for cycle` przy wierszu `ready for cycle` — pokazuje człowiekowi, zamiast traktować wiersz jako gotowy do cyklu.
5. `project-level/task_line.md`, nowa sekcja obok „Move to ready”, która tej sekcji ani jej zdania „A change of the line that follows from the task's later states in the plan (`in cycle`, `done`) is not made here.” nie zmienia: gdy dokument zadania wraca do `refining` drogą akapitu `project-level/task/skill/draft.md`, który zaczyna się od „A task document written before and not yet in its cycle, an accepted one included, is refined from its text”, jego linia w miejscu zadań wraca tym samym ruchem do statusu, który reguły miejsca zadań dają zadaniu w doprecyzowaniu — dla każdego zadania, z planu i spoza niego; w zadaniu z planu robi to orkiestrator projektu w zapisach z punktu 3, w innym agent, który doprecyzowuje dokument; gdzie reguły milczą, agent pyta raz, jak ten plik już każe. Akapit otwierający plik, który mówi, kto go czyta i kiedy, wymienia ten ruch przy `refine-task` i `lead-project`.

### Questions to settle

- Czy powrót wymaga słowa człowieka, czy wystarczy, że agent wykaże zmianę źródła?
  - Answer: na słowo człowieka, jako zwykła droga planu: orkiestrator projektu pokazuje, co się zmieniło i które miejsce dokumentu zadania tego dotyka, a po słowie człowieka cofa wiersz z linią dziennika, która nazywa zmianę i słowo; słowo może paść z góry, z warunkiem, i wtedy ruch następuje, gdy warunek się spełni; gdy zmianę widzi tylko agent, pyta z gotowym dowodem.
  - Not chosen:
    - agent sam, gdy wykaże zmianę źródła — agent może cofnąć zadanie z powodu, którego człowiek nie uznałby za istotny, i człowiek płaci przyjęciem dokumentu, który się nie zmienił; the way musiałby też określić, co jest źródłem, na którym dokument stoi
  - Source: Mariusz przez doradcę dnia (tryb samodzielny), 2026-12-16: „a. Kierunek zapisał Mariusz 13.12 (Q3 c w zmiana-planu-przewodnik-2026-12-13.md): »drogę powrotu przyjętego dokumentu do doprecyzowania na słowo człowieka, bez zamkniętego pytania«. Słaby punkt nie jest nowym faktem, który by to otwierał. Gdy zmianę widzi tylko agent, pyta z gotowym dowodem: co się zmieniło i które miejsce opisu tego dotyka. Słowo z warunkiem, podane z góry, zostaje jak w twoim opisie."
- Czy skrypt stanów planu ma tę drogę rozpoznawać?
  - Answer: nie — `project-level/plan_state.py` i WAY-153 zostają bez zmian; zapisy idą w ustalonej kolejności (najpierw `Status:` dokumentu, potem wiersz planu), a przeciw cichemu utknięciu zadania orkiestrator projektu w kroku „1. Reconcile progress” czyta `Status:` dokumentu każdego wiersza `ready for cycle` i rozjazd pokazuje człowiekowi; orkiestrator ma dostęp do miejsca zadań.
  - Not chosen:
    - skrypt czyta `Status:` dokumentu każdego wiersza `ready for cycle` i zgłasza rozjazd jako konflikt — nowy odczyt i testy, zmiana WAY-153 („a reader using git alone”) i wyjścia, na którym polegają produkty przypinające the way; dokument w prywatnym miejscu bywa nieczytelny, co daje kolejną linię `unchecked`
  - Source: Mariusz przez doradcę dnia, 2026-12-16: „a, z jednym zdaniem przeciw cichemu utknięciu, bez zmiany skryptu. W kroku »1. Reconcile progress« (który i tak zmieniasz w punkcie 2) agent prowadzący, zanim zaproponuje wiersz »ready for cycle« do cyklu, czyta Status: jego dokumentu. Rozjazd pokazuje człowiekowi zamiast startować. Agent prowadzący ma dostęp do notatek, więc WAY-153 i skrypt zostają bez zmian."
- Co dzieje się z linią zadania w miejscu zadań, gdy dokument wraca do `refining`?
  - Answer: jedno zdanie w `project-level/task_line.md` dla każdego zadania: linia wraca tym samym ruchem do statusu, który reguły miejsca zadań dają zadaniu w doprecyzowaniu; w zadaniu z planu robi to orkiestrator projektu, w innym agent, który doprecyzowuje dokument; gdzie reguły milczą, agent pyta raz.
  - Not chosen:
    - to samo tylko dla zadań z planu projektu — przy zadaniu spoza projektu, przyjętym i otwartym na nowo, linia zostaje gotowa przy dokumencie w doprecyzowaniu
    - the way linii nie rusza, zostawia to regułom miejsca zadań — cofnięte zadanie stoi na liście gotowych do podjęcia, a cykl odmawia w pierwszym kroku; tura stracona
  - Source: Mariusz przez doradcę dnia, 2026-12-16: „a. Ta sama luka przy zadaniach spoza projektu zamyka się tym samym zdaniem, a osobne zadanie na jedno zdanie byłoby droższe. Przesunięcie w punkcie 4 (porównanie przy uzgadnianiu stanu, nie przed startem) przyjmuję."
- Gdzie czeka słowo człowieka dane z góry, z warunkiem, i kto zauważa, że warunek się spełnił?
  - Answer: w dzienniku zmian planu: orkiestrator projektu zapisuje je w chwili, gdy pada, linią, która zaczyna się stałym słowem kluczowym podanym przez szablon planu (`return on condition`), z zadaniem, warunkiem i słowami człowieka; linia wykonania wskazuje ją tym samym słowem; przy każdym uzgadnianiu stanu orkiestrator jednym wyszukaniem znajduje linie bez linii wykonania i, gdy warunek się spełnił, cofa wiersz.
  - Not chosen:
    - w pliku rozmowy zadania, zachowanym albo założonym po to — osobny plik trzymany dla jednej linii i wyjątek od usuwania go przy przyjęciu dokumentu
    - bez słowa z góry, pytanie dopiero przy spełnionym warunku — tura przy każdym powrocie; daje mniej niż odpowiedź na pytanie „Czy powrót wymaga słowa człowieka…”
  - Source: Mariusz przez doradcę dnia, 2026-12-16: „a, ze stałym znacznikiem na słaby punkt. Linia słowa z warunkiem zaczyna się stałym słowem kluczowym, które podaje szablon planu, a linia wykonania wskazuje ją tym samym słowem. Agent szuka wtedy niezamkniętych linii jednym wyszukaniem, a nie czytaniem rosnącego dziennika. Słowo kluczowe dobierz sam."; słowo kluczowe `return on condition` dobrał agent doprecyzowujący

## Context

- Zadanie pisane na `foundations` 1bc75435 (ta sama treść w kopii przypiętej w loop2, c81d2fa3); brzmienia z *To do* sprawdzone na `foundations` 87f1e647, 2026-12-16.
- `project-level/task/skill/draft.md`, akapit, który zaczyna się od „A task document written before and not yet in its cycle, an accepted one included, is refined from its text”: „Its status returns to `refining` and is not `ready for cycle` again until the human accepts the whole changed document (WAY-124)”; ten sam akapit mówi, że zadanie już w cyklu zostawia swój zamrożony dokument, a zmiana zakresu idzie przez pytanie cyklu.
- Dzisiejsza jedyna droga: `project-level/lead/skill/task_return.md` — wiersz `in cycle` albo `ready for cycle` idzie do `to refine` po zamkniętym zgłoszeniu zablokowanego cyklu, po usunięciu śladu tego cyklu; wiersz `ready for cycle` bez cyklu żadnego śladu nie ma.
- Start cyklu wymaga dokumentu w stanie gotowym: `task-cycle/skill/SKILL.md`, krok 1, „Require `Status: ready for cycle`”; stanu wiersza w planie start cyklu nie sprawdza (`task-cycle/skill/plan_member.md` sprawdza tylko zatwierdzenie definicji i zależności).
- Ten sam krok 1 cyklu godzi zadanie ze źródłem zmienionym po przyjęciu: „If a source changed since the task was accepted, reconcile the task against it and record the effect; stop only when the required outcome can no longer be established.” — powrót do doprecyzowania jest dla zmiany, którą człowiek chce rozstrzygnąć przed cyklem.
- `project-level/plan_state.py` nie czyta `Status:` dokumentów zadań; przejścia proponuje tylko ze śladu cyklu w gicie (`report_verdict`), a wiersz `to refine` bez śladu zostawia z linią `unchecked … no progress inferred`, bez konfliktu.
- `lead-project`, krok „2. Confirm a round”, proponuje do rundy zadania, które wciąż wymagają doprecyzowania; wiersz z powrotem w `to refine` trafia tam bez osobnego kroku.
- Reguły miejsca zadań (klucz `task-rules` pod `the-way`) wiążą `refining` i `waiting for human` z jednym statusem linii, a `ready for cycle` z innym; o ruchu linii z powrotem do doprecyzowania nie mówią. `project-level/task_line.md`, sekcja „Move to ready”: „A change of the line that follows from the task's later states in the plan (`in cycle`, `done`) is not made here.”
- Przypadki w planie projektu 4 loop2 (plan w prywatnych notatkach autora, dziennik zmian):
  - linia 171, 2026-12-11: „zadanie 3: `ready for cycle` → `to refine` — na słowo człowieka”, bo wybrane drogi zadania 2 zmieniły przyjęty dokument zadania 3; bez zamkniętego zgłoszenia;
  - linia 191, 2026-12-13: „po scaleniu zadania 8 wiersz 4 ekran-wyprawy przechodzi `ready for cycle` → `to refine` na słowo człowieka, jak wiersz 3 w pozycji z 2026-12-11 […] — nazwane odstępstwo od `template.md:108–109` (WAY-269)”.
- Pytanie Q3 w pliku rozmowy plik rozmowy zadania w repozytorium loop2 (Turn 4; katalog, którego git loop2 nie śledzi), drogi dla zadania 4 loop2 z kosztami podanymi wtedy:
  - a — wybrana: odstępstwo w dzienniku planu, „Koszt: drugie takie odstępstwo w tym planie. Skrypt stanu planu tego przejścia nie zna, więc orkiestrator nanosi je ręcznie.”;
  - b — odrzucona: wiersz zostaje `ready for cycle` przez całe ponowne doprecyzowanie, „Przez całą rundę plan mówi »gotowe do cyklu« o dokumencie w przeróbce, a po scaleniu zadania 8 nic w planie nie powstrzymuje startu cyklu zadania 4 na tym dokumencie.”;
  - c — odłożona jako to zadanie: „Dodać do the way drogę powrotu przyjętego dokumentu do doprecyzowania na słowo człowieka, bez zamkniętego pytania.”
  - Odpowiedź Mariusza, 2026-12-13: „2a i zaparkujmy temat c”.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Brzmienia z `foundations/decisions.md` the way na `foundations` 87f1e647; „(fragment)” przy decyzji cytowanej w części, której zadanie dotyka.

- WAY-269 (fragment) — „Once the human closes the request, the task returns to refinement with its accepted answers and rows, […] and a new cycle starts only after the human accepts the whole changed document, on a new branch and, for a task of a project plan, under the same name. For a task of a project plan, on the human's word, the project orchestrator removes by name that one cycle's worktree or working directory, its local branch, its branch on the host and that branch's remote-tracking ref, and then moves the plan's row back to `to refine`, with a line in the plan's log of changes naming the request.” — dziś jedyna droga powrotu wiersza; zadanie dodaje drugą, bez zgłoszenia i bez śladu cyklu.
- WAY-124 (fragment) — „It is ready when the human has seen and accepted its complete document, […]” — dokument, który wraca do doprecyzowania, przestaje być gotowy, dopóki człowiek nie przyjmie go całego na nowo.
- WAY-142 (fragment) — „Each task stands in one row of one table of tasks, with the columns and states the plan template gives […].” — przejście między stanami stoi w szablonie planu.
- WAY-153 — „At each leading session's start a reader using git alone proposes plan state transitions only from evidence that ties a cycle trace to the plan's task, establishes the product's integration ref without guessing, changes no plan or task document and reports what it cannot establish. The project orchestrator applies supported transitions with a reason and evidence in the plan's log, resolves outcomes Git cannot establish through the product's chosen PR tool or asks the human when that tool is absent, and brings a closed-unmerged PR or a trace conflicting with the plan to the human without automatically correcting the plan.” — skrypt zostaje przy samym gicie; zadanie dopisuje do tej decyzji zdanie o sprawdzeniu rozjazdu wiersza i dokumentu przez orkiestratora projektu (wiersz 2 tabeli ustaleń).
- WAY-154 (fragment) — „[…] no agent other than the project orchestrator, after the human's word, takes a step that belongs to acceptance, which is moving the line to ready and `ready for cycle`; the project orchestrator records human answers in conversations, owns ordinary plan updates and their log […]” — ruch wiersza, `Status:` dokumentu i linii zadania z powrotem należy do orkiestratora projektu.
- WAY-107 (fragment) — „How a task's line is handled — the status of a new line, its move to ready, […] — is taken from the rules of the task place itself, never from text written at the product or in the-way's skills […].” — punkt 5 mówi tylko, kiedy i kto przestawia linię; status bierze z reguł miejsca zadań.
- WAY-315 (fragment) — „A decision of the foundation binds the work on a task from the start of the task's cycle […]” — nowa droga działa tylko przed startem cyklu; zadanie w cyklu zostaje przy drodze przez pytanie cyklu.

## Settlements to record

Candidates: 5 shown, 2 accepted — 2026-12-16

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Wiersz planu `ready for cycle`, którego przyjęty dokument stoi na źródle, które się zmieniło, wraca do `to refine` przed startem cyklu na słowo człowieka, dane od razu albo z góry z warunkiem; gdy zmianę widzi sam orkiestrator projektu, pyta z dowodem: co się zmieniło i które miejsce dokumentu tego dotyka. | decision | odpowiedź na pytanie „Czy powrót wymaga słowa człowieka…” | zapisze drogę tylko w szablonie planu i `lead-project`, bez decyzji, więc późniejsza zmiana może oddać powrót samemu agentowi, co człowiek odrzucił |
| 2 | Skrypt stanów planu nie czyta `Status:` dokumentów zadań; rozjazd wiersza `ready for cycle` i jego dokumentu sprawdza orkiestrator projektu przy uzgadnianiu stanu i pokazuje człowiekowi. | sentence of WAY-153 | odpowiedź na pytanie „Czy skrypt stanów planu ma tę drogę rozpoznawać?”; przyjęty przez Mariusza przez doradcę dnia, 2026-12-16: „2 a (jako zdanie WAY-153)” | przeniesie sprawdzenie rozjazdu do `plan_state.py` albo zapisze je tylko w `lead-project`, bez zdania w decyzji, więc rozważona i odrzucona droga przez skrypt mogłaby wrócić bez śladu |

## Out of scope

- Plan projektu 4 loop2: jego odstępstwo dla zadania 4 (linia 191 dziennika zmian) zostaje, jak zapisano.
