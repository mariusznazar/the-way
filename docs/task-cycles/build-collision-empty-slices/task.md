---
title: "the way: dwie drobne poprawki cyklu — bez budowania w katalogu, w którym ktoś inny testuje, i pusta tabela kawałków w zadaniu bez planu"
status: draft
created: 2027-01-02T10:30
updated: 2027-01-02
tags: [zadanie]
related: "the author's note of the project"
---

## Po co to

- **Jak jest dziś:** Sesja prowadząca zadanie potrafi uruchomić naraz dwóch agentów w jednym katalogu. Gdy jeden buduje grę, drugiemu znikają pliki i jego testy padają, choć kod jest dobry. Osobna drobna rzecz: w małym zadaniu, bez planu, sesja usuwa z zapisu przebiegu pustą tabelę kawałków, a skrypt sprawdzający odmawia bez niej działania.
- **Kto to odczuwa:** Agenci i sesja prowadząca, bo powtarzają testy albo poprawiają zapis. Mariusz przez dłuższe zadania.
- **Co jeśli nic:** Zderzenie przy budowaniu zdarzyło się na pewno raz i będzie wracać, gdy dwóch agentów ruszy naraz. Błąd z tabelą wystąpił w 5 sesjach w dwa dni, za każdym razem naprawiony w kilka sekund.

# the way: dwie drobne poprawki cyklu — budowanie w jednym katalogu i pusta tabela kawałków

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Sesja prowadząca cykl może uruchomić agenta, który buduje produkt, gdy inny agent buduje albo testuje w tym samym katalogu zadania. Budowanie podmienia pliki, które wczytuje ten drugi, i jego testy padają mimo dobrego kodu.
- Wzór zapisu cyklu nie mówi, co zrobić z tabelą kawałków w zadaniu bez planu. Sesja usuwa ją razem z sekcją, a skrypt sprawdzający nieprzeczytane materiały kończy się wtedy błędem.

### To do

1. `task-cycle/skill/SKILL.md`, część „Working copies”: po pierwszym akapicie (kończy się słowami „an empty variable turns the removal on the directory the shell stands in.”), a przed akapitem „The handoff gives the directory as `.runs/<name>/`”, staje osobny akapit:
   ```
   Never let a build run in a worktree while anything else builds or runs tests there, whoever started it: the build replaces the files the other loads. Before you dispatch an agent that will build while another still works in the task's worktree, wait for the first to return, or have the new one build in a checkout of its own.
   ```
   Pierwszy akapit zostaje bez zmian, bo prowadzący kopiuje go słowo w słowo do każdego zlecenia.
2. `task-cycle/record_template.md`, sekcja `## Slices`: po zdaniu „Only on the planned route, one row per slice, made in the plan's order.”, w tym samym akapicie, staje zdanie:
   ```
   On the route without a plan, leave the table with its header and no row: the check of unread material reads it.
   ```

Teksty w blokach są przyjęte i wchodzą słowo w słowo. Cykl łamie je na linie jak sąsiedni tekst.

### Questions to settle

- Czego zabrania reguła o wspólnym katalogu?
  - Answer: budowania, gdy ktokolwiek inny buduje albo testuje w tym katalogu, także poleceń sesji prowadzącej; brzmienie z punktu 1.
  - Not chosen:
    - zakaz także równoległych testów bez budowania — takie testy sobie nie szkodzą
  - Source: Mariusz, 2027-01-02, przegląd warstwy AI, sprawa AIR-974 (przyjęte brzmienie)
- Jak zapobiec błędowi skryptu przy braku tabeli kawałków?
  - Answer: wzór zapisu każe zostawić tabelę z nagłówkiem i bez wierszy; brzmienie z punktu 2.
  - Not chosen:
    - zmiana `task-cycle/unread_material_check.py` — odmowa przy brakującej sekcji jest celowa i pilnuje jej test
  - Source: Mariusz, 2027-01-02, przegląd warstwy AI, sprawa AIR-976 (przyjęte brzmienie)

## Context

- Cały dokument przyjął 2027-01-02 doradca dnia w imieniu Mariusza, jeszcze niepotwierdzone przez Mariusza: „1 a, przyjmuję cały dokument.” Oba brzmienia z *To do* przyjął wcześniej sam Mariusz.
- Miejsca sprawdzone na the-way @ bbcd3b94 (`origin/foundations`).
- Zderzenie przy budowaniu: `git -C <a clone of the loop2 repository> show 14a5ed3:docs/task-cycles/zasady-z-kafelka/cycle.md` (linie 59–60 i 115; obok `reports/author-merge-report.md`). Testy z 48 plików nie znalazły modułów. Że `dist/` nadpisał recenzent, autor podaje jako domysł.
- Brak tabeli: `git -C <a clone of the loop2 repository> show 8242bdd:docs/task-cycles/przebieg-podrozy/cycle.md` (linia 125).
- Krok 12 w `task-cycle/skill/SKILL.md` każe zlecić przegląd scalenia i sprawdzenia, ale nie każe robić tego naraz, więc nowy akapit mu nie przeczy.
- Skrypt sprawdzony 2027-01-02: z samym nagłówkiem tabeli kończy się kodem 0, bez sekcji kodem 2. Przyjmuje też zdanie w miejscu tabeli (`test_a_sentence_in_place_of_the_slices_table_stands_for_no_slices`); nowe zdanie wzoru tego nie zmienia.
- Znana granica punktu 1: akapit czyta sesja prowadząca, więc nie pomoże, gdy jeden agent sam uruchomi dwa budowania naraz.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie nie zmienia żadnej decyzji.

- **WAY-373** — „An agent of a task cycle that makes a working copy to check something — a worktree of a commit, a clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own under the ignored `.runs/` directory of the task's worktree”. Osobny katalog z punktu 1 podlega tej regule.
- **WAY-442** — „For each report of a cycle whose **Unread material** is not empty, the cycle record holds the orchestrator's decision on what stayed unread. A script of the-way lists each report that lacks its entry”. Punkt 2 mówi, co ten skrypt ma zastać w zapisie.
- **WAY-344** — „A script of the-way that reads a file an agent or a human writes checks that the file holds each field the script needs”. Dlatego skrypt zostaje bez zmian.
- **WAY-401** — „The-way does not test automatically what an agent does when it follows a skill”. Zadanie nie dodaje testu.

## Settlements to record

Candidates: 2 shown, 2 accepted — 2027-01-02

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | W katalogu zadania nic nie buduje, gdy ktokolwiek inny tam buduje albo testuje; równoległe testy bez budowania są dozwolone. | skill or instruction file: `task-cycle/skill/SKILL.md` | *Questions to settle*, pytanie „Czego zabrania reguła o wspólnym katalogu?” (tam *Not chosen*) | czy zakazać też równoległych testów i czy pisać o tym nową decyzję |
| 2 | W zadaniu bez planu tabela kawałków zostaje w zapisie cyklu z nagłówkiem i bez wierszy. | skill or instruction file: `task-cycle/record_template.md` | *Questions to settle*, pytanie „Jak zapobiec błędowi skryptu przy braku tabeli kawałków?” (tam *Not chosen*) | czy złagodzić skrypt zamiast zmieniać wzór |

## Out of scope

- Zakaz `git submodule deinit` w pierwszym akapicie „Working copies” — odrzucony w tym samym przeglądzie (AIR-975).
- Zmiana `task-cycle/unread_material_check.py` i jego testów.
