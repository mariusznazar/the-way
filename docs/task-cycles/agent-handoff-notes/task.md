---
title: "the way: trzy dopiski w instrukcjach agentów — czekanie na plik z poleceniem, numery linii w poleceniu, gdzie stoi Ruff"
status: draft
created: 2026-12-24T10:45
updated: 2026-12-24
tags: [zadanie]
related: "the note of the project of the task"
---

## Po co to

- **Jak jest dziś:** agenci pracujący w the way tracą czas w trzech sytuacjach: zaczynają, zanim zapisze się plik z ich
  poleceniem; dostają w poleceniu złe numery linii; nie znajdują Ruffa, czyli programu, który ustala układ kodu, choć
  jest zainstalowany.
- **Kto to odczuwa:** agenci, a przez nich Mariusz: dłużej czeka na wynik, a recenzent bez polecenia czyta cudze notatki
  i ocenia zmianę mniej niezależnie.
- **Co jeśli nic:** nic się nie zepsuje od razu. Dalej będą zbędne rundy poprawek, a któryś agent może kiedyś zrobić
  zmianę według złego fragmentu.

# the way: trzy dopiski w instrukcjach agentów

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agent cyklu bywa uruchomiony, zanim powstanie plik z jego zleceniem, i zaczyna czytać inne pliki katalogu cyklu, których nie powinien znać.
- Prowadzący cykl, przeliczając numery linii do zlecenia kawałka, przelicza też zakresy podane dla starego commita i ogłasza brak wpisu, który stoi w innym pliku fundamentu.
- Agent zmieniający kod the-way nie znajduje Ruffa w systemie, więc oddaje kod bez sprawdzenia układu albo instaluje własną kopię.

### To do

1. `task-cycle/agent-types/the-way-stage.md` i `task-cycle/agent-types/the-way-author.md` dostają ten sam nowy akapit, zaraz po akapicie, w którym stoi „dispatched you with a handoff file”:
   ```
   If your handoff file is missing or empty, the orchestrator is still writing it. Wait about 20 seconds and read it again, up to three times. Until you have it, read no other file of the cycle's record directory. If you still do not have it after that, end your turn and say so.
   ```
2. Kopie tych definicji w `.claude/agents/` powstają poleceniem `python -B agent-instructions/agent_type_copies.py --write` i wchodzą do tej samej zmiany; ręcznie się ich nie edytuje.
3. `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, dostaje zaraz po słowach „where they differ from the plan's, the current ones hold.” (ok. linii 49):
   ```
   A range the plan gives at a named commit, such as a range of code an earlier slice deleted, stays as the plan gives it. Where your search does not find an entry, look for its heading in every file of the foundation, the part map included, before you call it gone. Where it is gone, name its successor or the slice that writes it.
   ```
4. `guidelines/coding.md`, sekcja „### Formatter”, dostaje na końcu akapitu, po zdaniu „No command of the formatter stands beside the one command of the gate (WAY-16).” (ok. linii 55):
   ```
   Ruff is not on the system's path. It stands in `.runs/quality-venv` of the main checkout, the first path `git worktree list` prints. Do not install a copy of your own. `README.md` tells how to format a file with it, under "Installing the linter". From a worktree, put the path of the main checkout before `.runs`. The one command of the gate, run on one directory, checks the layout: `python -B gate/run_tests.py agent-instructions`.
   ```
5. `foundations/decisions.md`, WAY-148, dostaje zdanie z wiersza 1 w *Settlements to record*.

Teksty z punktów 1, 3 i 4 są przyjęte co do sensu i dopasowane do `guidelines/prose.md`; cykl łamie je na linie jak sąsiedni tekst.

### Questions to settle

- Kto pilnuje, żeby agent nie ruszył bez zlecenia?
  - Answer: agent sam czeka na plik (punkt 1).
  - Not chosen:
    - reguła dla prowadzącego „uruchom agenta dopiero po udanym zapisie” w `task-cycle/skill/SKILL.md` — dodatkowy krok przy setkach zleceń z powodu kilkunastu awarii
    - zmiana hooka, który zatrzymuje zapis, na podawanie zasad bez blokady — zasady przychodziłyby po wykonaniu skryptu
  - Source: Mariusz, 2026-12-24, przegląd warstwy AI, sprawa AIR-928 (przyjął sens tekstu)
- Jak zapobiec złym zakresom w zleceniu kawałka?
  - Answer: dopisek dla prowadzącego w `planning.md` (punkt 3).
  - Not chosen:
    - zakaz pisania „not found” — bywa prawdziwe, np. dla wycofanej decyzji
    - wspólny skrypt do składania zleceń — trafia w przyczynę, ale to osobne zadanie z testami; wraca, gdy błąd powtórzy się mimo dopisku
  - Source: Mariusz, 2026-12-24, przegląd warstwy AI, sprawa AIR-929 (przyjął sens tekstu)
- Jak agent ma sprawdzać układ kodu?
  - Answer: wspólną komendą bramki na jednym katalogu, a Ruffa bierze z głównej kopii repozytorium (punkt 4).
  - Not chosen:
    - bezpośrednie uruchamianie `agent-instructions/test_linter_invariant.py` — osobne polecenie obok jednej wspólnej komendy łamie WAY-16
  - Source: Mariusz, 2026-12-24, przegląd warstwy AI, sprawa AIR-930 (przyjął sens tekstu)

- Czy zakaz czytania innych plików cyklu z punktu 1 może stać w definicjach agentów, skoro WAY-148 odrzuciła umieszczenie tam zdania o tym, czego agent nie czyta?
  - Answer: tak, a WAY-148 dostaje o tym zdanie. Zdanie mówi tylko o czasie, gdy zlecenia brakuje, i nazywa różnicę wobec odrzuconego wariantu: ogólny zakaz dalej niesie zlecenie. Decyzja mówi też wprost, że w Codeksie i w sesji bez typów agentów the-way agent tej reguły nie dostaje.
  - Not chosen:
    - tekst zostaje, a decyzji nie ruszamy — recenzent zmiany może zgłosić sprzeczność z WAY-148 i dołożyć rundę poprawek, a ktoś później może usunąć zdanie jako odrzucone
    - z tekstu wypada zdanie o nieczytaniu innych plików, zostaje samo czekanie — recenzent bez zlecenia dalej może przeczytać dziennik cyklu, co już się zdarzyło w cyklu `project-closing-fixes`
  - Source: doradca dnia, 2026-12-24, w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a: zdanie do WAY-148 niech mówi tylko o czasie, gdy zlecenia brakuje, i niech nazwie różnicę wobec odrzuconego wariantu: ogólny zakaz dalej niesie zlecenie. Słaby punkt o Codeksie i sesjach bez tych typów wpisz do decyzji wprost.”

## Context

- Miejsca sprawdzone na the-way @ 88eec3e7 (`origin/foundations`); żaden otwarty PR ich nie zmienia.
- Notatka źródłowa wskazywała w punkcie 1 pliki `.claude/agents/`; to kopie generowane, a źródłem są definicje w `task-cycle/agent-types/` i test bramki porównuje jedne z drugimi.
- AIR-928: od 22 do 24.12.2026 zdarzyło się to 11 razy w sesjach the-way i loop2; w 8 przypadkach zapis zlecenia zatrzymał osobisty hook Mariusza, który raz na sesję blokuje pierwsze polecenie ze skryptem.
- AIR-928, zapisy: `the-way@505628e:docs/task-cycles/project-closing-fixes/cycle.md:113` (recenzent przeczytał dziennik cyklu, `reports/review-whole-report.md:92`) i `loop2@c6bcb65:docs/task-cycles/zapisy-miedzy-wersjami/cycle.md:441`.
- AIR-929, zapisy: `loop2@c6bcb65`, cykl `zapisy-miedzy-wersjami`: skrypt prowadzącego nie szukał w `foundations/part_map.md`, więc wpis `simulation` dostał w dziesięciu zleceniach dopisek „not found in the worktree” (`reports/executor-12-handoff.md:69`).
- AIR-929, zapisy: `loop2@6c6b35e`, cykl `scena-na-three-js`: skrypt przeliczył linie skasowane, które agent miał czytać ze starego commita 32172129 (`reports/executor-31-handoff.md:63-64`, `reports/executor-32-handoff.md:63-64`).
- AIR-930, zapisy: `the-way@729cc91:docs/task-cycles/audit-drop-two-measures/cycle.md:168-169` i `reports/review-slice-2-findings.md:10`.
- AIR-930: polecenie `python -B gate/run_tests.py agent-instructions` uruchomione z osobnej kopii roboczej przeszło w 28 sekund.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie zmienia jedną decyzję, WAY-148; pozostałe zostają bez zmian.

- **WAY-16** — „One command runs all of a product's tests, the tests of its invariants among them — the same command for an agent, for a human and for whatever runs it when a change is merged — and no list of checks written by hand stands beside it.”
- **WAY-148** — „since only the orchestrator reads `cycle.md`, the handoff tells the agent that `cycle.md` and the other files of the cycle's record directory — other agents' handoffs, reports and findings — are not its to read unless its handoff names them”. Zmiana: decyzja dostaje zdanie z wiersza 1 w *Settlements to record*, a cytowane zdanie zostaje. Jej *Rejected* odrzuca „the sentence that tells the agent what is not its to read placed in the definitions of the agent types of a task cycle — in Codex and in a session without the types the stage would not have it at all” oraz „the same sentence in the handoff and in those definitions”; oba odrzucenia zostają dla ogólnego zakazu.
- **WAY-160** — „The gate's run on the cycle's own system is the orchestrator's alone: no author, executor or reviewer runs it, and neither a plan's *Checks* nor a handoff names a run of it.” Punkt 4 podaje przebieg jednego katalogu, nie pełną bramkę.
- **WAY-368** — „the copies a session on the-way itself loads are generated from them and tracked.”
- **WAY-381** — „Ruff stands in the environment `.runs/quality-venv`, which the section "Running the tests" of `README.md` tells how to install from the requirements file”.
- **WAY-382** — „The code of the parts that WAY-379 names stands in the layout the formatter leaves”.
- **WAY-433** — „One sentence carries one thought.”

## Settlements to record

Candidates: 4 shown, 1 accepted — 2026-12-24

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Definicja typu agenta każe agentowi, któremu brakuje pliku ze zleceniem, czekać na niego i do tego czasu nie czytać innych plików katalogu cyklu; ogólny zakaz czytania tych plików dalej niesie zlecenie, a w Codeksie i w sesji bez typów agentów the-way agent reguły czekania nie dostaje. | sentence of WAY-148 | *Questions to settle*, pytanie „Czy zakaz czytania innych plików cyklu z punktu 1 może stać w definicjach agentów” (tam *Not chosen*) | czy zdanie w definicjach łamie odrzucony wariant WAY-148 i czy decyzję zmienić |

## Out of scope

- Zmiana osobistego hooka Mariusza, który zatrzymuje zapis zlecenia.
- Wspólny skrypt do składania zleceń kawałków.
