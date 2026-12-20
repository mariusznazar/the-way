---
title: "the way: skrypt mierzący kawałki planu wskazuje zły zakres czytania zamiast przerywać się błędem"
status: draft
created: 2026-12-20T12:50
updated: 2026-12-20
tags: [zadanie]
related: the project note of the task (a note of the author)
---

## Po co to

- **Jak jest dziś:** zanim agenci ruszą z kawałkami dużej zmiany, cykl the way mierzy skryptem, czy każdy kawałek zmieści się w pamięci jednego agenta. Gdy plan kawałka każe czytać fragment pliku, który kończy się dalej niż sam plik — bo wcześniejszy kawałek ten plik skrócił albo zakres wpisano źle — skrypt nie mówi, który zakres jest zły, tylko przerywa się błędem Pythona.
- **Kto to odczuwa:** agent planujący i agent prowadzący cykl — szukają przyczyny w wydruku błędu, a potem przestają mierzyć i liczą rozmiar na oko; Mariusz — gdy kawałek przepuszczony na oko okaże się za duży dla agenta (długi przebieg, plik przeczytany tylko częściowo).
- **Co jeśli nic:** każdy duży cykl, w którym kawałki skracają pliki czytane przez następne, trafi na to samo; w ostatnim miesiącu 3 razy w 2 cyklach gry loop2, raz prowadzący zmierzył kawałek ręcznie.


# the way: skrypt mierzący kawałki planu wskazuje zły zakres czytania zamiast przerywać się błędem

Status: ready for cycle
Project relation: independent
Defect introduced by: https://github.com/mariusznazar/the-way/pull/157

## Description

### Need

- Zanim agenci ruszą z kawałkami planu, orkiestrator cyklu mierzy skryptem `task-cycle/slice_size.py`, czy każdy kawałek zmieści się w pamięci jednego agenta (WAY-136).
- Gdy pole *Read* kawałka podaje zakres linii, który kończy się za ostatnią linią pliku, a plik jest w *Change* tego kawałka i nie należy do fundamentu, skrypt przy kawałku za dużym przez lekturę przerywa się wyjątkiem `TypeError` zamiast dać werdykt `unchecked` z nazwą złego zakresu.
- Przy kawałku, który się mieści, ten sam zakres przechodzi dziś bez słowa jako `fits`, choć opis na początku skryptu mówi: „a range beyond its file leaves the slice unchecked: its size is not known”.
- Zakres za końcem pliku bierze się z planu pisanego przed kawałkami, które ten plik skracają, albo z pomyłki planisty; skrypt jest jedynym miejscem, które może go wskazać przed startem kawałka.
- Odbiorcy: planista i orkiestrator cyklu, którzy dziś szukają przyczyny w wydruku wyjątku, a potem przestają mierzyć i liczą rozmiar na oko; Mariusz, gdy kawałek przepuszczony na oko okaże się za duży dla agenta.

### To do

1. `task-cycle/slice_size.py`: zakres *Read*, który kończy się za ostatnią linią pliku, zostawia kawałek `unchecked` z powodem „`<zakres>` goes beyond the file's N lines” już przy pierwszym pomiarze, także gdy plik liczy się w całości — plik z *Change* spoza fundamentu albo plik, który *Read* wymienia też w całości. Kawałek ponad limitem plików do zmiany zostaje `too large`, a zły zakres stoi wśród jego powodów, jak dziś każdy problem kawałka.
2. Opis na początku `task-cycle/slice_size.py` mówi jednoznacznie, że zakres za końcem pliku zostawia kawałek `unchecked` także wtedy, gdy plik liczy się w całości. Dziś dwa zdania o liczeniu w całości — „A file of *Change* that is no file of the foundation counts whole, as its agent reads it, whatever ranges of it *Read* names” i „a file that *Read* names whole counts whole, whatever ranges of it *Read* names beside” — stoją obok zdania „a range beyond its file leaves the slice unchecked” i razem dają się czytać na dwa sposoby.
3. Pomiar, który szuka werdyktu `fits by ranges of <file>` (funkcja `fitted_by_ranges`), pomija próbę liczenia pliku po zakresach, która ma problemy, zamiast porównywać jej rozmiar — zabezpieczenie na wypadek przyszłej zmiany: przy punkcie 1 taka próba nie może mieć problemów, których nie ma pierwszy pomiar.
4. `task-cycle/test_slice_size.py` dostaje dwa przypadki z plikiem z *Change* spoza fundamentu, któremu *Read* podaje zakres za końcem pliku:
   - (a) kawałek za duży przez lekturę → werdykt `unchecked` z nazwą zakresu, kod wyjścia 1, raport wydrukowany zamiast wyjątku;
   - (b) kawałek, który się mieści → `unchecked` (dziś `fits`).

### Acceptance criteria

- Kawałki, których zakresy mieszczą się w plikach, dostają ten sam werdykt i te same liczby znaków i tokenów co przed zmianą: limity (`READ_LIMIT_TOKENS`, `CHANGE_LIMIT`, `CHARACTERS_PER_TOKEN`) i sposób liczenia rozmiaru zostają.

### Questions to settle

- Czy naprawić tylko wyjątek, czy także wskazywać zły zakres?
  - Answer: wskazywać zły zakres już przy pierwszym pomiarze (punkty 1 i 2), a wyjątek zamknąć dodatkowo zabezpieczeniem z punktu 3.
  - Not chosen:
    - Samo zabezpieczenie w `fitted_by_ranges`, bez sprawdzania zakresów przy pierwszym pomiarze — usuwa wyjątek bez zmiany zachowania, ale kawałek wychodzi „too large” bez słowa o złym zakresie, więc planista dzieli go niepotrzebnie zamiast poprawić zakres.
  - Source: Mariusz, 2026-12-20, „rób” — przyjęcie propozycji sprawy AIR-899 z przeglądu warstwy AI, przeredagowanej po krytyce świeżego agenta (sesja `f7373657-ff03-4b30-8d8d-e7cbf0568793`).
- Czy kawałek, który się mieści, a ma w *Read* zakres za końcem pliku liczonego w całości, dostaje `unchecked`, czy zostaje `fits`?
  - Answer: `unchecked` z nazwą złego zakresu, niezależnie od tego, ile kawałek czyta — także gdy *Read* wymienia plik raz w całości i raz z zakresem za końcem; kawałek ponad limitem plików do zmiany zostaje `too large`, ze złym zakresem wśród powodów (To do 1).
  - Not chosen:
    - Zostaje `fits` — ten sam zły zakres dawałby `unchecked` przy kawałku dużym i `fits` przy małym, agent małego kawałka czytałby nieistniejące linie, a opis skryptu dalej obiecywałby `unchecked`; nie spełnia potrzeby zadania.
    - Osobny werdykt w rodzaju „zakres nieaktualny, rozmiar policzony bez niego” — wychodzi poza dwa pliki zakresu (skill planu, `task-cycle/plan/SKILL.md`, zna tylko `fits`, `fits by ranges`, `too large`, `unchecked`) i dokłada stan bez dowodu, że hurtowe `unchecked` w długim cyklu to realny koszt; jeśli się pojawi, wróci jako osobna sprawa z przeglądu warstwy AI.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-20: „a) — unchecked z nazwą złego zakresu niezależnie od rozmiaru kawałka, także w trzecim przypadku (plik raz w całości, raz z zakresem za końcem). Powód: zły zakres to polecenie czytania nieistniejących linii, a skill planu ma już na unchecked gotowy ruch (poprawić zakres i zmierzyć ponownie); cofnięcie kosztuje jedną linię i test.”

## Context

- Mechanizm w `task-cycle/slice_size.py` (`origin/foundations` @ `fad4c659`), funkcja `measure`: pętla po zakresach zaczyna się od `if path in whole:` / `continue`, więc zakres pliku liczonego w całości nie jest porównywany z długością pliku; sprawdzenie `if last > len(lines):` stoi dopiero za tym `continue`.
- Gdy kawałek wychodzi za duży przez lekturę, `fitted_by_ranges` mierzy go drugi raz, licząc plik z *Change* po zakresach (`measure(item, root, frozenset({found}))`); wtedy zły zakres jest problemem, rozmiar wychodzi `None`, a porównanie `trial.characters < size.characters` kończy się `TypeError: '<' not supported between 'NoneType' and 'int'`.
- Odtworzone na sztucznym przypadku w przeglądzie 2026-12-20: plik z *Change* o 400 tys. znaków, *Read* `:1-9` przy 2 liniach pliku.
- Pomijanie zakresu przy pliku liczonym w całości jest w skrypcie od jego powstania (commit `b2e289f7`); wyjątek doszedł z PR #157 (commit `0b3a8ab1`), który dodał werdykt `fits by ranges of <file>` — stąd *Defect introduced by*.
- Dzisiejszy test `test_range_beyond_the_file_leaves_the_slice_unchecked` sprawdza zakres za końcem tylko dla pliku spoza *Change*, którego nic nie liczy w całości.
- Przypadek pliku, który *Read* wymienia raz w całości i raz z zakresem za końcem, objęty jest punktem 1; czy dostaje własny test obok (a) i (b), wybiera autor zmiany („The author of a change chooses which behaviour gets a permanent test and at which level”, `guidelines/testing.md`, „Choosing the level”).
- Kawałek `unchecked` ma w raporcie znaki i tokeny `unknown` — opis skryptu: „its size is not known”.
- Reguła limitu lektury kawałka stoi w samym skrypcie, nie w dzienniku decyzji: WAY-371 jest wycofana z wpisem „its rule, the answer to "What reading limit does a slice of a plan have?", stands in `task-cycle/slice_size.py`”.
- `task-cycle/slice_size.py` jest w wytycznych kodu rodzaju `measuring-report` ze statusem `do not copy` (`guidelines/coding-measuring-report.md`).
- Ostatnie zmiany tego, co skrypt liczy, weszły osobno (AIR-669, AIR-707).
- Wystąpienia w loop2, PR #223, cykl „samouczek” (19.12), zapis cyklu `docs/task-cycles/samouczek/cycle.md` w commicie `1ea2675`:
  - `:326` — „`task-cycle/slice_size.py` crashes with a `TypeError` on a range past the end of a changed file counted by ranges, instead of reporting `unchecked`.”
  - `:344` — „crashes with a TypeError (None < int) in `fitted_by_ranges` where a range of *Read* runs past the end of a file the slice changes, instead of reporting `unchecked`”
  - `:118` — po kawałkach 1–10, które skróciły pliki, skrypt padł znowu; prowadzący nie puścił go ponownie i kawałek 11 zmierzył ręcznie. Planista wcześniej trafił na to przy zakresie `src/browser/styles.css:2035-2100` (`reports/planner-report.md:76`).
  - W tym samym cyklu cztery pliki wytycznych ekranu stały 2–13 tokenów pod limitem 127 000 — pomiar był tam sprawą rzeczywistą.
- Wystąpienie w loop2, cykl „wyposażenie postaci” (26.11) — ten sam wyjątek w sesji cyklu.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- **WAY-136** — When does a task's change need a plan, and who makes and reviews it? (pierwszy akapit; skrypt mierzy kawałki tego planu):
  > A change that, as the orchestrator judges before implementation from the task document and, where the task moves the pin, from the checks the move breaks (WAY-34), one agent can hold is made without a plan by one author, who writes its foundation entries, its code and its return step; the same judgment follows a reviewed spec, and an author that finds the change too large returns a report without code, its attempt is discarded with the foundation entries it wrote, and a planner divides the change. Every other change gets a plan written with the-way's skill `plan-task`, which divides it into slices and holds no code; the slices are made one after another in the plan's order, each by an agent of its own, and a slice that proves too large for it is discarded with its code and goes back to the planner to be split.
- **WAY-394** — Where does a test of the-way take its expected value from? (testy z punktu 4 biorą `unchecked` z opisu na początku skryptu, stąd punkt 2):
  > A test of the-way takes the value it expects from the entries of the-way's foundation, from its glossary, from the templates and skills that the script under test carries out, or from the description at the head of the script, which gives its exit codes and the form of its result, and from no other document (WAY-232).
- **WAY-424** — Which comments of the-way's code does its rule of comments reach? (zmiana zmienia `measure` i `fitted_by_ranges` oraz opis na początku skryptu):
  > The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says. What agents copy or are told to read stands in the form of the rule also where no change touches it: the exemplar of each kind of the-way's code and the description at the head of `elements/common/decision_index.py`.

## Settlements to record

Candidates: 2 shown, 2 accepted — 2026-12-20

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Skrypt wskazuje zły zakres już przy pierwszym pomiarze, a nie tylko przestaje padać. | data or code: `task-cycle/slice_size.py` — opis na początku skryptu, z testem w `task-cycle/test_slice_size.py` | *Questions to settle*, „Czy naprawić tylko wyjątek, czy także wskazywać zły zakres?” (tam *Not chosen*) | czy wystarczy zabezpieczenie w `fitted_by_ranges`, po którym kawałek wychodzi `too large` bez słowa o zakresie |
| 2 | Zakres za końcem pliku zostawia kawałek `unchecked` niezależnie od tego, ile kawałek czyta, także gdy plik liczy się w całości. | data or code: `task-cycle/slice_size.py` — opis na początku skryptu, z testem w `task-cycle/test_slice_size.py` | *Questions to settle*, „Czy kawałek, który się mieści, a ma w *Read* zakres za końcem pliku liczonego w całości, dostaje `unchecked`, czy zostaje `fits`?” (tam *Not chosen*) | czy kawałek mieszczący się z nieaktualnym zakresem zostaje `fits`, jak dziś, albo dostaje osobny werdykt |

## Out of scope

- Limity (`READ_LIMIT_TOKENS`, `CHANGE_LIMIT`, `CHARACTERS_PER_TOKEN`) i sposób liczenia rozmiaru kawałka.
- Pliki inne niż `task-cycle/slice_size.py` i `task-cycle/test_slice_size.py`.
