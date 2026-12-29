---
title: "the-way: blok w AGENTS.md mówi, że w repozytorium z CI pełnym przebiegiem testów przed scaleniem jest przebieg w CI"
status: draft
created: 2026-12-29
updated: 2026-12-29
tags: [zadanie]
related: "the author's note of the project"
---

## Po co to

- **Jak jest dziś:** blok, który the-way wkleja do `AGENTS.md` produktu, każe przed scaleniem uruchomić wszystkie testy jednym poleceniem („Before a merge, run every test of this repository with its one command”). Dalej mówi, że CI uruchamia je przy każdej prośbie o scalenie, ale nie mówi, że to wystarcza.
- **Kto to odczuwa:** Mariusz: agent spoza cyklu zadania może puścić pełny przebieg na jego komputerze. W loop2 to kilkadziesiąt minut i kilka GB pamięci.
- **Co jeśli nic:** cykl zadania działa już dobrze (implement-task, krok 10: przy CI nie puszcza się pełnych testów lokalnie), a pozostali agenci czytają coś niejasnego.

# the-way: blok w AGENTS.md mówi, że w repozytorium z CI pełnym przebiegiem testów przed scaleniem jest przebieg w CI

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agent, który pracuje w produkcie poza cyklem zadania, czyta w `AGENTS.md`, że przed scaleniem ma uruchomić wszystkie testy, i może puścić pełny przebieg na komputerze Mariusza, choć ten sam przebieg robi CI. W loop2 to kilkadziesiąt minut i kilka GB pamięci.

### To do

1. Blok, który instalator wkleja do `AGENTS.md` produktu, mówi, że gdzie CI uruchamia się na prośbie o scalenie, pełnym przebiegiem testów przed scaleniem jest przebieg w CI, a na komputerze, na którym powstaje zmiana, pełnego przebiegu nikt nie wymaga; gdzie się nie uruchamia, testy puszcza agent, jak dziś. Miejsce: `installation/install.py`, `product_guidance`, akapit, który zaczyna się od „Before a merge, run every test” (ok. linii 210).
   - W miejsce pierwszego zdania akapitu:
     ```
     Before a merge, every test of this repository runs with its one command, which runs `python -B .the-way/elements/common/foundation_check.py` too: in CI where CI runs on the merge request, and by you where it does not. Report what failed and what stayed unchecked.
     ```
   - Po zdaniu, które kończy się słowami „which the repository's owner may bypass.”:
     ```
     That run, on the last commit pushed to the request, is the full run before the merge: wait for its result and report it. No full run is required on the machine where the change is made.
     ```
   - Zaraz po tekście wyżej:
     ```
     Where it gives no result within 30 minutes of the push, because it did not start, waits in a queue or has not ended, run the command yourself and report that CI gave no result in that time.
     ```
2. `installation/README.md`, tabela w sekcji „Files in the product”, wiersz `AGENTS.md`: opis bloku mówi w skrócie, że pełnym przebiegiem jest przebieg w CI, że lokalnego nikt wtedy nie wymaga i kiedy testy puszcza agent. Dziś mówi o uruchamianiu testów „with its one command before a merge” i o tym, że CI uruchamia polecenie przy każdej prośbie o scalenie.
3. Oczekiwane brzmienie bloku w `installation/test_install.py` (tekst, który zaczyna się od „Before a merge, run every test”) i stała `SENTENCE` w `installation/test_styleguide_installation.py` idą za nowym brzmieniem; nowe zdania o przebiegu w CI dochodzą też do fragmentów w teście `test_guidance_names_no_commit_and_covers_the_product_rules`.
4. WAY-16 dostaje osobny akapit z regułą z sekcji *Settlements to record*.

### Questions to settle

- 1. Co robi agent spoza cyklu zadania, gdy CI powinno ruszyć na prośbie o scalenie, ale nie daje wyniku?
  - Answer: Po 30 minutach od wypchnięcia puszcza pełny przebieg sam i mówi, że CI nie dało wyniku. Co jest brakiem wyniku, mówi WAY-160: przebieg nie ruszył, stoi w kolejce, host nie odpowiada albo sprawdzenie ruszyło i się nie skończyło.
  - Not chosen:
    - Nie puszcza nic, zgłasza zmianę jako niesprawdzoną, a decyduje człowiek — przy awarii CI zmiana stoi albo wchodzi bez testów, a agent w cyklu i poza nim robi co innego.
    - Na przebieg, który ruszył i jeszcze trwa, czeka się bez limitu — WAY-160 mówi co innego, a „jednakowa reguła jest tu ważniejsza”.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „1 a”; „Jeśli WAY-160 mówi co innego, zostaw jej brzmienie w obu miejscach, bo jednakowa reguła jest tu ważniejsza”.
- 2. Czy reguła wchodzi też do decyzji WAY-16, czy zostaje tylko w bloku?
  - Answer: Wchodzi też do WAY-16, jako osobny akapit, razem z wyjątkiem z pytania 1.
  - Not chosen:
    - Tylko blok — regułę „wystarczy CI” ma dziś decyzja wyłącznie dla cyklu zadania (WAY-160), więc późniejsza zmiana bloku może ją zgubić i żadna decyzja tego nie wychwyci.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „2 a”.
- 3. Od czego zależy, kto puszcza testy: od pliku CI w repozytorium czy od tego, że CI uruchamia się na tej prośbie o scalenie?
  - Answer: Od tego, że CI uruchamia się na tej prośbie. Inaczej przy scaleniu lokalnym, bez prośby, testów nie puściłby nikt.
  - Source: doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „Warunek „CI uruchamia się na tej prośbie”, a nie „istnieje plik CI”, jest trafny.”

## Context

- Poprawka idzie do szablonu bloku w the-way, a nie osobnym zdaniem do `AGENTS.md` loop2. Mariusz, 2026-12-29: „ale w sumie dlaczego AGENTS.md? nie ma właściwszego miejsca na to?”, a potem „b - daj znać doradcy”, gdzie b znaczyło: w loop2 nic nie dopisuję, a poprawkę bloku zapisuję jako zadanie w the-way. Droga niewybrana: zdanie w `AGENTS.md` loop2 obok zdania z bloku.
- Ustalony sens: „tam, gdzie repozytorium ma CI, pełnym przebiegiem przed scaleniem jest przebieg w CI, a na komputerze, na którym powstaje zmiana, pełnego przebiegu nikt nie wymaga. Gdzie CI nie ma, zostaje jak dziś.” (notatka, od której zaczęło się zadanie, 2026-12-29).
- Zmienia się tylko tekst; działanie instalatora zostaje.
- Całość przyjął z góry doradca dnia za Mariusza, niepotwierdzone przez niego, 2026-12-29: „Całość przyjmuję z góry w tych granicach”.
- Cykl zadania ma już taką regułę: `task-cycle/skill/SKILL.md`, krok 10.
- Praca nad samym the-way też ją ma: `agent-instructions/README.md`, sekcja „Check the change”.
- Loop2 dostaje zmianę przy następnym podbiciu wersji the-way.
- Przebieg CI w loop2 trwał 2026-12-29 od 11 do 16 minut (udane przebiegi `tests.yml`).

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-16, zadanie dodaje akapit z wierszy *Settlements to record*: „One command runs all of a product's tests, the tests of its invariants among them — the same command for an agent, for a human and for whatever runs it when a change is merged — and no list of checks written by hand stands beside it. In CI that command runs on every merge request and on every system the product runs on, with `.the-way` at the commit the product pins (WAY-34), from a file of CI configuration that the product writes itself by the description the-way gives, and the installer writes none. The result of each such run is a check the repository requires before a merge, and the owner of the repository may bypass it.”
- WAY-160, tylko cykl zadania, bez zmiany: „Where CI runs on a request whose code is finished — one open for review, or one that waits only for human actions in the cycle — the CI run on the head pushed last is the final gate, and the orchestrator runs no full gate itself at the end of the cycle or after the merge with the target branch”; „Where the run gives no result within 30 minutes of the push — it does not start, it stands in a queue, a check that started has not ended or the host does not answer — the orchestrator runs the gate itself on the tree of that head”.
- WAY-418: „The product keeps the script that checks its instruction files at no warning: a change that adds a warning corrects the path or names it where the script does not read it, as it corrects an error.” W bloku pilnuje tego niezmiennik `installation-agents-md-warnings`.

## Settlements to record

Candidates: 2 shown, 2 accepted — 2026-12-29

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdzie CI uruchamia się na prośbie o scalenie, jego przebieg jest pełnym przebiegiem przed scaleniem i na komputerze, na którym powstaje zmiana, nikt pełnego przebiegu nie wymaga; gdzie się nie uruchamia, robi go ten, kto robi zmianę. | sentence of WAY-16 | pytania 2 i 3 | czy zmienić decyzję, czy sam blok, i czy warunkiem jest plik CI |
| 2 | Gdzie CI nie daje wyniku w 30 minut od wypchnięcia, pełny przebieg robi ten, kto robi zmianę, i mówi, że CI nie dało wyniku. | sentence of WAY-16 | pytania 1 i 2 | czy przy milczącym CI czekać, puścić testy, czy zostawić zmianę niesprawdzoną |

## Out of scope

- Zmiana `AGENTS.md` w loop2.
- Reguły cyklu zadania o pełnym przebiegu.
