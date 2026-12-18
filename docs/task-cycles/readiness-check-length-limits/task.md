---
title: "the way: sprawdzenie gotowości definicji projektu liczy limity długości wpisów decyzji, te same co test fundamentu"
status: draft
created: 2026-12-18T15:20
updated: 2026-12-18
tags: [zadanie]
related: "a project note of the author's backlog"
---

# the way: sprawdzenie gotowości definicji projektu liczy limity długości wpisów decyzji, te same co test fundamentu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Definicja projektu trzyma przewidywane decyzje w brzmieniu, w jakim zadanie projektu zapisze je potem do dziennika decyzji produktu.
- Test fundamentu produktu (`elements/common/foundation_check.py`) odrzuca decyzję, którą zmiana dodaje albo zmienia, gdy jej akapit zdań wiążących ma więcej niż 3 zdania albo 300 słów, albo gdy wszystkie jej zdania wiążące mają razem więcej niż 600 słów (WAY-05).
- Skrypt gotowości definicji (`project-level/readiness_check.py`) tych limitów nie liczy, więc decyzja ponad limitem przechodzi zatwierdzenie definicji i wychodzi dopiero przy przeglądzie planu albo w cyklu zadania.
- Odczuwa to Mariusz przy rundach zatwierdzania definicji i agent prowadzący projekt: poprawka formy po zatwierdzeniu kosztuje drugą rundę zatwierdzenia i ponowne sprawdzenie planu, a gdy przegląd planu jej nie złapie, cykl zadania odpada na teście fundamentu i musi odejść od zatwierdzonego brzmienia.

### To do

1. `project-level/readiness_check.py` zgłasza każdą przewidywaną decyzję pod „Projected foundation changes” definicji (podsekcja `### Decisions`, nagłówek `#### (new) — <pytanie>` albo `#### <PREFIX>-<NN> — <pytanie>`), której akapit zdań wiążących ma więcej niż 3 zdania albo 300 słów, albo której zdania wiążące mają razem więcej niż 600 słów; ustalenie nazywa decyzję jej nagłówkiem, akapit i każdą miarę ponad limitem z jej wartością i limitem, tak jak nazywa je `foundation_check.py`. Z opcją `--before-approval` (zatwierdzanie i ponowne zatwierdzanie definicji) to ustalenie, które zatrzymuje zatwierdzenie i daje kod wyjścia 1; bez niej, w definicji już zatwierdzonej, skrypt tylko wypisuje linię, która kodu wyjścia nie zmienia, tak jak `foundation_check.py` wypisuje starą decyzję ponad limitem (pytanie 1).
2. Liczenie zdań i słów, wycinanie zdań wiążących i trzy limity są jednym kodem, którego używają oba skrypty, `foundation_check.py` i `readiness_check.py`; żaden z nich nie trzyma własnej kopii limitów ani liczenia.
3. `project-level/skill/readiness_approval.md`, punkt 1 (zdanie zaczynające się „Run `python -B <the-way>/project-level/readiness_check.py <definition> --before-approval`”, ok. linii 12–17) kieruje nowe ustalenie do skilla decyzji w trybie przewidywanym, który poprawia brzmienie tak, jak każe trzeci akapit WAY-05 — część, która może zmieniać się osobno, przechodzi do nowej przewidywanej decyzji, bez gubienia znaczenia; dziś takie ustalenie wpadłoby w „any other finding goes back to step 4”.
4. Miejsca, które mówią, co sprawdza skrypt gotowości albo że przewidywanego wpisu nie sprawdza żaden skrypt, mówią o nowym sprawdzeniu: opis na początku `project-level/readiness_check.py` (lista warunków), `elements/common/projected_mode.md` (punkt „Step 4.3”, zdanie „tell the human that no script checked the entry”, ok. linii 24–25), `elements/decisions/template.md` (sekcja „Binding sentences”, punkt zaczynający się „`foundation_check.py` counts the limits”, ok. linii 145) i `project-level/definition_template.md` (sekcja „Projected foundation changes”, punkt „At the readiness approval a projected entry holds whole”, ok. linii 342), oraz każde inne takie miejsce, które znajdzie cykl.
5. `project-level/task/skill/read_sources.md`, punkt zaczynający się „Whenever an approved definition is used, run” (ok. linii 13–15): linia, którą skrypt gotowości wypisuje o przewidywanej decyzji, którą zapisze doprecyzowywane zadanie, trafia do dokumentu zadania pod *Questions carried to cycle*, z nagłówkiem decyzji i miarą ponad limitem, jako decyzja do podziału drogą z trzeciego akapitu WAY-05.

### Questions to settle

- 1. Co skrypt gotowości robi z przewidywaną decyzją ponad limitem: zatrzymuje zatwierdzenie, tylko ostrzega, czy zatrzymuje przed zatwierdzeniem, a w definicji już zatwierdzonej tylko wypisuje?
  - Answer: c — zatwierdzanie i ponowne zatwierdzanie definicji zatrzymuje decyzja ponad limitem; w definicji już zatwierdzonej skrypt tylko wypisuje linię, tak jak test fundamentu przy starej decyzji. Linia ostrzeżenia o decyzji, którą zapisze doprecyzowywane zadanie, trafia do dokumentu tego zadania jako rzecz do podziału (pozycja 5 w To do).
  - Not chosen:
    - a) zatrzymuje zawsze, także w definicji już zatwierdzonej — „a zmusza do ponownego zatwierdzania MVP2 dla decyzji, które dziennik już trzyma krócej”
    - b) tylko ostrzega, bez zmiany wyniku — „b to samo ostrzeżenie, które WAY-118 już odrzuciło”; zatwierdzenie mogłoby przejść z za długą decyzją
  - Source: Mariusz, 2026-12-18, odpowiedź przekazana przez sesję „doradca dnia” w jego imieniu: „1 c. Zatwierdzanie i ponowne zatwierdzanie zatrzymuje decyzja ponad limitem; w definicji już zatwierdzonej skrypt tylko wypisuje linię, tak jak test fundamentu przy starej decyzji. […] Słaby punkt c jest głośny, nie cichy: cykl, który zapisuje taką decyzję, odpadnie na teście fundamentu i ma drogę z trzeciego akapitu WAY-05. Jeśli doprecyzowanie zadania (read_sources) i tak uruchamia skrypt gotowości, niech linia ostrzeżenia o decyzji, którą to zadanie zapisze, trafi do ustaleń zadania jako rzecz do podziału — o ile mieści się w tym zadaniu bez nowej mechaniki; jeśli nie, pomiń.”
- 2. Czy te same limity dotyczą innych wpisów, które definicja przechowuje słowo w słowo — niezmienników, haseł słownika, faktów środowiska?
  - Answer: nie — limity długości stoją tylko w szablonie decyzji i w WAY-05, który mówi o wpisie decyzji; szablony niezmienników, słownika i faktów środowiska nie dają limitu długości, a zadanie limitów nie zmienia.
  - Source: `elements/decisions/template.md:142-144` na `foundations` f9f03314: „Each such paragraph has one to three sentences and at most 300 words, no limit stands on the number of paragraphs, and the binding sentences of one decision, all their paragraphs together, have at most 600 words (WAY-05).”; `elements/invariants/template.md`, `elements/glossary/template.md`, `elements/environment-facts/template.md` na f9f03314 — żadnego limitu słów ani zdań; Mariusz, 2026-12-18, notatka zadania: „Nie zmieniaj samych limitów (WAY-05) ani reguł szablonu decyzji”.
- 3. Czy sprawdzenie planu (`project-level/plan_check.py`) też ma liczyć limity?
  - Answer: nie — plan nie trzyma brzmienia decyzji, tylko ich nagłówki, a każdy skill, który opiera się na zatwierdzonej definicji (planowanie, prowadzenie projektu, doprecyzowanie zadania), najpierw uruchamia na niej skrypt gotowości, więc nowe sprawdzenie dochodzi tam bez zmiany `plan_check.py`.
  - Source: `project-level/plan_check.py:24` na f9f03314: „entries — every projected heading of the definition stands in exactly one row, word for word”; `project-level/plan/skill/read.md:3`, `project-level/lead/skill/SKILL.md:46`, `project-level/task/skill/read_sources.md:14` na f9f03314 — każdy uruchamia `python -B <the-way>/project-level/readiness_check.py <definition>`.

## Context

- Przypadek, z którego zadanie powstało (2026-12-18, loop2, projekt 4, zadanie 5): przegląd planu policzył po zmianie definicji, że nowy akapit przewidywanej D-40 ma 4 zdania, a przewidywana D-288 ma 622 słowa zdań wiążących; skrypt gotowości przepuścił oba, a poprawka kosztowała drugą rundę zatwierdzenia definicji i ponowne sprawdzenie planu, ok. 25 minut. Zapis: `a working note of the author's loop2 project` (ustalenie N1) i `a second working note of the author's loop2 project`.
- Pomiar 2026-12-18 funkcjami `foundation_check.py` na definicjach loop2: definicja projektu 4 (zatwierdzona 2026-12-18) nie ma żadnej przewidywanej decyzji ponad limitem; definicja MVP2 (zatwierdzona 2026-11-13, jej plan ma jeszcze otwarte zadanie 26 „samouczek”) ma trzy — D-280 (akapit 1: 4 zdania), D-96 (akapit 1: 384 słowa), D-246 (akapit 1: 309 słów); definicja MVP (zatwierdzona 2026-10-29, plan zrobiony) ma jedną — „What pays, and what takes from the chest?” (akapit 1: 6 zdań). Dziennik decyzji loop2 na 4fa0249e trzyma D-96, D-246 i D-280 w granicach limitów — zadania zapisały je krócej, niż przewidywała definicja.
- Liczenie dziś: limity `SENTENCE_LIMIT`, `WORD_LIMIT`, `ENTRY_LIMIT` i funkcja `excess` stoją w `elements/common/foundation_check.py` (ok. linii 180–183 i 323), wycinanie zdań wiążących `binding` i początek zdania `begins_sentence` w `elements/common/foundation_text.py`; mapa części (`foundations/part_map.md`, „project-level”, „Depends on”) pozwala `project-level` zależeć od `elements-common`.
- Niezmiennik `project-readiness-check` (`foundations/invariants.md`) wylicza, co skrypt gotowości odrzuca, i wywodzi się z WAY-118; jego test cytuje go w `project-level/test_readiness_check.py`.
- Mariusz, 2026-12-18: „no możesz założyć, doprecyzować i wdrożyć”.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Brzmienia z `foundations/decisions.md` the way na `foundations` f9f03314.

- WAY-05 — „A decision entry opens with one to three binding sentences that answer its question — in the present tense, describing a state that is to be true, concrete enough to check — and one paragraph of one to three binding sentences for each part of another question that it answers, and may carry a further such paragraph for each part of its own question that it sets apart, no paragraph of binding sentences running past 300 words and the binding sentences of one decision together not running past 600, followed by fields a script or an agent reads, then rationale and rejected options in prose, […]. The check of the foundation reports as an error a paragraph of binding sentences that runs past three sentences or past 300 words, or binding sentences that together run past 600 words, in a decision that a change adds or whose binding sentences it alters, a different division of them into paragraphs included; any other decision over a limit stands in a list the check prints, and the list stops no change. Where a sentence does not fit a decision within these limits, the agent writing the entry moves a part that can change on its own (WAY-19) into a new decision, which a task's cycle marks `the cycle's` so that the human sees it at the merge (WAY-114), and neither drops a meaning of the other sentences nor moves a binding sentence into *Verification*, *Rationale*, a pair of examples or a file of guidelines. […]” — zadanie nie zmienia limitów; skrypt gotowości liczy te same.
- WAY-118 — „The readiness approval is blocked by a missing section, unresolved content, an open question without its place of resolution, an unfinished candidate search, or an unsettled human-given part of a projected entry: its binding sentence or definition and a decision's rationale and rejected options; only projected fields awaiting code or the world may read `TODO`. […]” — zadanie dopisuje do tej decyzji, że zatwierdzenie gotowości zatrzymuje także przewidywana decyzja ponad limitami WAY-05, a w definicji już zatwierdzonej taka decyzja jest tylko wypisana (wiersz 1 tabeli ustaleń).
- WAY-344 (fragment) — „The rule binds a script that a change adds and, in a script that a change changes, the whole reading of each file whose way of reading the change reworks — every field of that file, no other file and no other part of the script — […] except that a script whose purpose is to check the form of a file reports a missing field whose presence it checks as a finding of its list, with exit code 1, […]” — skrypt gotowości zaczyna czytać przewidywane decyzje definicji, więc to czytanie podlega tej regule.

## Settlements to record

Candidates: 5 shown, 1 accepted — 2026-12-18

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Zatwierdzanie i ponowne zatwierdzanie definicji zatrzymuje przewidywana decyzja ponad limitami WAY-05; w definicji już zatwierdzonej skrypt gotowości tylko wypisuje linię, tak jak test fundamentu przy starej decyzji. | sentence of WAY-118 | odpowiedź na pytanie 1 (drogi niewybrane: a, b pod nim); wpis do WAY-118 przyjęty przez Mariusza przez doradcę dnia, 2026-12-18: „Wpis do WAY-118 przyjmuję razem z resztą.” | zapisze nowe sprawdzenie tylko w skrypcie i w niezmienniku, bez zdania w WAY-118, którego lista tego, co zatrzymuje zatwierdzenie, przestanie być pełna — a późniejsza zmiana może wtedy wrócić do odrzuconej drogi a albo b bez śladu |

## Out of scope

- Poprawa przewidywanych decyzji ponad limitem w zatwierdzonych definicjach MVP i MVP2 loop2.
- Same limity (WAY-05) i reguły szablonu decyzji — zadanie dotyczy tylko tego, kiedy złamanie limitu wychodzi na jaw.
