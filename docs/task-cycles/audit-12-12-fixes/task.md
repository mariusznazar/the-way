---
title: "the way: drobne poprawki z audytu procesu 12.12 i przeglądu warstwy AI"
status: accepted
created: 2026-12-12T12:40
updated: 2026-12-12
tags: [zadanie]
related: "the author's project note on the work process on a product"
---

# the way: drobne poprawki z audytu procesu 12.12 i przeglądu warstwy AI

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Cotygodniowe liczenie audytu procesu kończy się kodem 1 przy każdym przebiegu od 5.12 przez jeden pusty plik czasów bramki w historii loop2, więc prawdziwe błędy odczytu giną w szumie.
- Pole zapisu cyklu „Slices returned too large” agenci wypełniają tekstem po dwukropku, którego liczenie nie czyta, więc Q2 takich cykli wychodzi `unknown`.
- Zlecenie poprawki potrafi poprosić o obejście działającego produktu, choć poprawka go nie robi — i agent je robi, płacąc zbędnymi krokami.
- Miary mechanizmu (wywołania, kontekst, zapisy do cache) mają jedną medianę dla loop2 i the way razem, która leży między dwoma produktami i przesuwa się z każdym cyklem.
- Agent, który uzupełnia `TODO` w odnośniku zaplanowanego wpisu fundamentu poza polem *Relations* decyzji, nie wie, czy wpis staje się wpisem cyklu, który trafia przed Mariusza do akceptacji.
- Odczuwa to Mariusz przy audycie (szum błędów, wspólna mediana nic nie mówi) oraz agenci cykli i prowadzący (zbędne kroki i zgadywanie).

### To do

1. Liczenie audytu (`process-audit/record_reading.py`, funkcja `read_gate`, ok. linii 1036, i to, co ją woła w `process-audit/audit_count.py`) czyta pusty `gate_times.md` kopii zapisu cyklu tak, jak kopię bez tego pliku: wartości `unknown` z powodem mówiącym, że plik jest pusty, bo przebieg bramki zatrzymał się, zanim zapisał wiersz (np. „empty: a run stopped before it wrote a row”), bez linii `Error:` i bez zmiany kodu wyjścia. Pusty to tylko plik o zerowej liczbie bajtów; plik z samymi białymi znakami dalej daje błąd (pytanie 1). Wzór: obsługa kopii bez pliku (`read_optional` w `record_reading.py` i akapit docstringu `audit_count.py`, który otwiera „The two other files of a copy are read in the form their scripts write”, ok. linii 286–290).
2. W `process-audit/SKILL.md` opis odczytu mówi o pustym `gate_times.md`: krok „2. Get the latest count”, punkt kodu `1` (zdanie „A copy's missing field gives one `Error:` line…”, ok. linii 136–141), i krok „3. Put the matters before the human”, punkt 1 (zdanie „A copy with no `mechanism_measures.md` or `gate_times.md` is an earlier cycle or one whose measuring script failed…”, ok. linii 217–220).
3. Liczenie (`process-audit/record_reading.py`, funkcja `read_too_large`, ok. linii 573) czyta tekst stojący po dwukropku pola „Slices returned too large” jako jeden kawałek zwrócony jako za duży — także gdy pod linią stoją dalsze linie, które są szczegółami tego jednego kawałka, jak w polu „Discarded attempt” (WAY-405); `none` daje 0, `none` z liniami pod nim nie jest kawałkiem (jak dziś: `unknown`), a same podpunkty bez tekstu po dwukropku — po jednym kawałku na podpunkt, jak dziś.
4. W `task-cycle/record_template.md` pole „Slices returned too large” (zdanie „<for each, the slice, its agent's report, … | none>”, ok. linii 53–54) dostaje zdanie na wzór pola „Discarded attempt” tuż nad nim: jeden kawałek — tekst po dwukropku; kilka — nic po dwukropku i pod linią po jednym podpunkcie na kawałek, wszystkie na jednym wcięciu.
5. W `task-cycle/change/fix.md` staje jedno zdanie po stronie agenta, na wzór zdania o wypychaniu w `task-cycle/change/ui_check.md` („A handoff that forbids a push forbids the push of the task's branch; it does not keep the screenshot from that place.”): zlecenie, które prosi o obejście działającego produktu, nie każe poprawce go robić — poprawka obejścia nie powtarza (WAY-406).
6. Miary mechanizmu (`mechanism_measures.md`) stoją osobno dla każdego repozytorium tak jak koszt: w obrazie serii, w porównaniu przed i po poprawce, w wierszach wersji, a spadek liczony jest względem tego samego repozytorium. Jak przy koszcie: tabele zaczynają się kolumną *Repository*, para wierszy porównania stoi dla repozytorium, które ma cykle po obu stronach poprawki, a wiersz wersji bez wartości stoi osobno dla każdego repozytorium. Pliki: `process-audit/audit_count.py` z modułami, które składają serie i raport (m.in. `series_summary.py`, `version_analysis.py`, `audit_report.py`), oraz `process-audit/SKILL.md`, krok 3, punkt 4 — akapit „*The image* of a series…” (ok. linii 237–244) i akapit „The series of *Measure versions* follow in the same matter…” (ok. linii 298–318).
7. Zdanie WAY-339 „Only the cost and the total time of a run of the gate stand apart for each repository wherever the audit shows them, so that no median of either joins two products' cycles.” (`foundations/decisions.md`, ok. linii 9220) i odpowiadający mu fragment jej *Verification* („that the cost and the total time of a run of the gate stand apart for each repository in the image of a series, …”, ok. linii 9256–9258) obejmują też miary mechanizmu — zmiana przez skill zapisu decyzji. *Rationale* i *Rejected* WAY-339 opisują decyzję po zmianie: zdanie „Both stand apart for each repository, while the other measures stay common: …” (ok. linii 9313–9315) i odrzucony wariant „every series split by repository, the count of remarks and the measures of context and cache use included — …” (ok. linii 9356–9358) przestają mówić, że miary mechanizmu zostają wspólne; wspólna zostaje liczba uwag.
8. Zdanie WAY-416 o brakującym polu dostaje przypadek pustego `gate_times.md` z punktu 1: taki plik nie ma brakującego pola, tylko jest czytany jak kopia bez pliku — zmiana przez skill zapisu decyzji. Przypadek dostaje też swój fragment w *Verification*, swój powód i cenę w *Rationale* (jak każdy inny wyjątek tej decyzji), a *Rejected* — warianty odrzucone w pytaniach A1 i 1.
9. W `task-cycle/skill/foundation_step.md` (zdanie „…a field the projected entry left `TODO` — makes the entry `the cycle's`, save a pair kept only until a test of the same change holds the sentence, and a link written into its *Relations* does not;”, ok. linii 33–34) fragment „and a link written into its *Relations* does not” brzmi: „and a link written into its *Relations* or *Based on*, or into an invariant's *Derives from* or *Rests on*, does not”.

### Questions to settle

- 1. Co liczenie uznaje za pusty `gate_times.md` (punkt 1 *To do*)?
  - Answer: a — tylko plik o zerowej liczbie bajtów, jaki zostawia przerwana bramka; plik z samymi białymi znakami dalej daje błąd z nazwą brakującego pola (punkty 1 i 8 *To do*).
  - Not chosen:
    - b) także plik z samymi białymi znakami — żaden skrypt the-way takiego pliku nie pisze, więc pojawiłby się tylko po ręcznej edycji albo uszkodzeniu, a wtedy zamiast błędu wyszedłby cichy `unknown`.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-12: „1 a — pusty to tylko plik o zerowej liczbie bajtów; plik z samymi białymi znakami dalej daje błąd (głośny błąd lepszy od cichego unknown).”
- A1. Jak liczenie ma traktować pusty `gate_times.md`, który zostaje w historii po przerwanej bramce?
  - Answer: a — tylko w liczeniu: pusty plik czytany jak brak pliku, wartości `unknown` z powodem, bez błędu (punkty 1, 2 i 8 *To do*).
  - Not chosen:
    - b) jak a plus skrypt bramki zakłada plik dopiero po testach — każda zmiana `task-cycle/gate_times.py` zaczyna nową serię czasów bramki (WAY-339), a sprzątanie pliku na końcu skryptu nie zadziała przy przerwanym przebiegu.
    - c) zostawić — liczenie co tydzień kończy się tym samym kodem 1, który zagłusza prawdziwe błędy odczytu.
  - Source: Mariusz, audyt procesu 2026-12-12, sprawa 1.1, „Wybór: a.” (notatka z sesji audytu 2026-12-12 w notatkach Mariusza).
- A2. Jak pogodzić pole „Slices returned too large” wpisywane w jednej linii z liczeniem?
  - Answer: a — liczenie czyta tekst po dwukropku jako jeden kawałek, a szablon dostaje zdanie o kilku kawałkach w podpunktach, jak „Discarded attempt” (punkty 3 i 4 *To do*); przyjęty słaby punkt: kilka kawałków wpisanych w jednej linii liczenie policzy jako jeden, a sprawdzenia formy tego pola nie dodajemy.
  - Not chosen:
    - b) tylko szablon i sprawdzenie formy — trzy zapisy z historii zostają nieodczytane.
    - c) zostawić — Q2 takich cykli dalej `unknown`.
  - Source: Mariusz, audyt procesu 2026-12-12, sprawa 1.2, „Wybór: a.” (ta sama notatka z sesji audytu).
- A3. Jak sprawić, żeby poprawka nie robiła obejścia, o które prosi zlecenie?
  - Answer: a — jedno zdanie po stronie agenta w `task-cycle/change/fix.md` (punkt 5 *To do*); „nic więcej nie wydaje się potrzebne”.
  - Not chosen:
    - b) zdanie po stronie prowadzącego — działa tylko, gdy prowadzący go przestrzega.
    - c) zdanie ogólne „żadne zlecenie nie przeczy metodzie” — czytane za szeroko zakaże uprawnionych ograniczeń, np. wstrzymania sprawdzeń z braku pamięci w `task-cycle/skill/planning.md`.
    - d) zostawić — poprawki dalej robią niepotrzebne obejście.
  - Source: Mariusz, audyt procesu 2026-12-12, sprawa 2, „Wybór: a; „nic więcej nie wydaje się potrzebne”.” (ta sama notatka z sesji audytu).
- A4. Czy rozdzielić miary mechanizmu na repozytoria?
  - Answer: a — tak, jak koszt: zmiana liczenia, skilla audytu i WAY-339, bez nowej serii (punkty 6 i 7 *To do*); przyjęty słaby punkt: the way ma 18 cykli w serii, więc w wierszach wersji więcej `unknown`, a spadki dla the way oprą się na 1–2 cyklach.
  - Not chosen:
    - b) zostawić — mediana łączna leży między produktami i przesuwa się z każdym cyklem.
  - Source: Mariusz, audyt procesu 2026-12-12, sprawa 4, „Wybór: a.” (ta sama notatka z sesji audytu).
- AIR-846. Które uzupełnione odnośniki nie robią z zaplanowanego wpisu wpisu cyklu?
  - Answer: odnośnik wpisany w *Relations* albo *Based on* decyzji albo w *Derives from* albo *Rests on* niezmiennika, bez warunku (punkt 9 *To do*).
  - Not chosen:
    - wersja z zastrzeżeniem „…that names what the field's `TODO` expected” — zawęża zwolnienie, które dla *Relations* działa dziś bez warunku, i pomija *Based on*.
    - zostawić — agent przy każdym takim wpisie wybiera sam; dziś bez skutku.
  - Source: Mariusz, przegląd warstwy AI 2026-12-12, sprawa AIR-846, przyjęta w kształcie po krytyce (zeszyt przeglądów warstwy AI w notatkach Mariusza, historia sprawy, wpis z 2026-12-12).

## Context

- Źródła: audyt procesu z 2026-12-12 (notatka z sesji audytu 2026-12-12 w notatkach Mariusza; A1–A4 to jego sprawy 1.1, 1.2, 2 i 4; każdą rekomendację przed pokazaniem sprawdził świeży krytyk) i sprawa AIR-846 z przeglądu warstwy AI 2026-12-12 (zeszyt przeglądów warstwy AI, po 14 dniach archiwum).
- Miejsca w plikach cytowane są z the-way na `origin/foundations` @ `c81d2fa3`.
- A1: plik powstał w cyklu loop2 `katalog-przedmiotow` (4.12, rekord `533a759b`) — Claude Code zatrzymał bramkę na bazie z braku pamięci, a `task-cycle/gate_times.py` otwiera plik `--output` w trybie `"ab"` przed uruchomieniem polecenia (ok. linii 135), więc został pusty (0 bajtów) i wszedł do commita.
- A1: dziś pusty plik przechodzi przez `read_optional` jako tekst, a `gate_header` nie znajduje tabeli i zapisuje brakujące pole „table of the runs” — stąd linia `Error:` i kod 1.
- A1: dzisiejsze zachowanie przypina test `test_an_empty_gate_file_is_a_missing_field_and_not_an_empty_list_of_runs` (`process-audit/test_audit_count.py`, ok. linii 2757); pusty `stages.md` zostaje brakującym polem (ten sam plik, przypadek „an empty file”, ok. linii 2132).
- A1: gdy cykl sam zmienił skrypt bramki, jego `gate_times.md` nie jest czytany i powód „the cycle changed the tool” wygrywa także z pustym plikiem (`withdraw_values` w `process-audit/version_analysis.py` działa na plikach, które kopia trzyma).
- A2: trzy zapisy z historii to loop2 `983ac32e`, `fc1ef97f`, `6ac4827a`; w `fc1ef97f` (`konta-graczy-i-logowanie`) jedna linia opisuje dwa kawałki („original slice 4 … Revised slice 6 then returned before code …”), więc po zmianie ten cykl policzy jeden — to przypadek przyjętego słabego punktu.
- A2: `task-cycle/record_template.md` nie należy do plików, których zmiana zaczyna nową serię liczby uwag (`COUNT_PATHS` w `process-audit/version_analysis.py`, ok. linii 92).
- A3: poprawka 0e88493b (PR #165) objęła tylko zakaz wypychania; zasadę, że poprawka nie robi obejścia, podają dziś `task-cycle/change/SKILL.md` („the fix and a correction report no walk”, ok. linii 217) i `task-cycle/change/walkthrough.md` („the fix of a review's findings does not repeat it (WAY-406)”, ok. linii 6), a `task-cycle/change/fix.md` milczy.
- A3: powroty po poprawce — loop2 `warunki-i-laczniki-regul` (etap fix) i `specjalizacja-w-drzewach` (fix of the whole change), oba Minor, koszt `steps`, wersja c81d2fa3, 10.12.
- A3: zmiana w `task-cycle/change` zaczyna nową serię liczby uwag — tak jest przy każdej poprawce tego katalogu.
- A4: rozdzielone w sesji audytu (nie wiersz liczenia) — wywołania: loop2 1768, the way 289,5; średni kontekst na wywołanie 272 726 i 179 695; udział kontekstu w wywołaniach powyżej 200k 83,0% i 60,4%.
- A4: `task-cycle/cycle_measures.py` się nie zmienia, więc seria miar mechanizmu się nie urywa.
- A4: 13 testów cytuje zdanie WAY-339 jego początkiem, `# decision: WAY-339 "Only the cost and the total time of a run of the gate stand apart"` (`process-audit/test_process_versions.py` i `process-audit/test_series_summary.py`); zmiana początku zdania wymaga zmiany tych cytatów.
- AIR-846: w loop2 (PR #210, `wprawa-za-mape-dla-postaci`, `cycle.md`, ok. linii 157) autor uzupełnił `TODO` w *Derives from* zaplanowanego niezmiennika i nie wiedział, która reguła go obejmuje; koszt zerowy, bo decyzja, do której prowadził odnośnik, i tak stała przed Mariuszem.
- AIR-846: pola tego samego kształtu z `TODO` to *Relations* i *Based on* decyzji (`elements/decisions/template.md`, ok. linii 40–41) oraz *Rests on* i *Derives from* niezmiennika (`elements/invariants/template.md`, ok. linii 33–34); `task-cycle/skill/foundation_step.md` nie należy do plików serii liczby uwag.
- Wytyczne the-way dla dotykanych części (`guidelines/coding.md`, `coding-measuring-report.md`, `coding-shared-module.md`, `testing.md`) istnieją i nic nie zgłaszają.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- **WAY-339** — zmienia się (punkt 7 *To do*): miary mechanizmu też stoją osobno dla każdego repozytorium, a jej *Rationale* i *Rejected* przestają mówić, że zostają wspólne. Dziś: „Only the cost and the total time of a run of the gate stand apart for each repository wherever the audit shows them, so that no median of either joins two products' cycles.”
- **WAY-416** — zmienia się (punkt 8 *To do*): pusty `gate_times.md` nie jest plikiem z brakującym polem, tylko kopią bez pliku. Dziś: „The command that counts the audit, in a file of a cycle's record that it reads from git history, gives the values that need a missing field as unknown, writes its result and ends with exit code 1 and a line `Error:` that names the file and the field […]”
- **WAY-405** — bez zmiany; wzór dla punktu 3 *To do*: „Where the lines under the item are not sub-items at one indent alone […] or text stands beside the colon, the whole is read as the text of one attempt […]”
- **WAY-417** — bez zmiany; punkt 3 *To do* zmienia tylko, z ilu cykli Q2 da się policzyć: „The answer Q2 of such a group is the answer that the sum of the slices planned and the sum of the slices returned too large over its cycles whose plans are read give, and the image of a series and each side of a comparison show the two sums beside it.”
- **WAY-406** — bez zmiany; punkt 5 *To do* powtarza ją po stronie agenta poprawki: „[…] the fix of a review's findings does not repeat the walk.”
- **WAY-114** — bez zmiany; punkt 9 *To do* dookreśla, które wpisy cyklu idą przed Mariusza: „[…] and that of every other entry at the merge of the change that holds it […]”

## Settlements to record

Candidates: 6 shown, 5 accepted — 2026-12-12

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Pusty `gate_times.md` — tylko plik o zerowej liczbie bajtów — liczenie audytu czyta jak kopię bez tego pliku: wartości `unknown` z powodem, bez linii `Error:` i bez kodu 1; plik z samymi białymi znakami dalej daje błąd. | sentence of WAY-416 | *Questions to settle*, pytania A1 i 1 (z *Not chosen*); informacja o WAY-416 przyjęta przez doradcę dnia w imieniu Mariusza, 2026-12-12 | czy pusty plik obejmuje też białe znaki i czy zmiana należy tylko do kodu, z WAY-416 mówiącą dalej „zawsze błąd” |
| 2 | Jeden kawałek zwrócony jako za duży pisze się po dwukropku pola „Slices returned too large” i liczenie czyta go jako jeden; kilka — nic po dwukropku i po podpunkcie na kawałek. | skill or instruction file: `task-cycle/record_template.md` | *Questions to settle*, pytanie A2 (z *Not chosen*) | czy dodać sprawdzenie formy pola zamiast odczytu jednej linii, i jak czytać tekst po dwukropku z liniami pod nim |
| 3 | Zlecenie, które prosi o obejście działającego produktu, nie każe poprawce go robić. | skill or instruction file: `task-cycle/change/fix.md` | *Questions to settle*, pytanie A3 (z *Not chosen*) | czy postawić zdanie po stronie prowadzącego albo zdanie ogólne o zleceniach sprzecznych z metodą |
| 4 | Miary mechanizmu stoją osobno dla każdego repozytorium tak jak koszt i łączny czas bramki — w obrazie serii, w porównaniu przed i po poprawce i w wierszach wersji, a spadek liczony jest względem tego samego repozytorium. | sentence of WAY-339 | *Questions to settle*, pytanie A4 (z *Not chosen*) | czy rozdzielić tylko obraz serii, czy też porównanie i wiersze wersji, i czy zmieniać WAY-339 |
| 5 | Odnośnik wpisany w *Relations* albo *Based on* decyzji albo w *Derives from* albo *Rests on* niezmiennika nie robi z zaplanowanego wpisu wpisu cyklu. | skill or instruction file: `task-cycle/skill/foundation_step.md` | *Questions to settle*, pytanie AIR-846 (z *Not chosen*) | czy zwolnienie obejmuje *Based on* i czy wiązać je z tym, co zapowiadało `TODO` |

## Out of scope

- Zmiana `task-cycle/gate_times.py` (A1, wariant b odrzucony).
- Sprawdzenie formy pola „Slices returned too large” w `task-cycle/record_form_check.py`.
- Poprawki rejestru problemów (przeniesienie wiersza pod `air-515`) — zrobione 12.12 w sesji ai-review.
- Oznaczenie `air-515` jako poprawionej i zmiana WAY-16 — Mariusz zostaje przy ustaleniu z 14.11 (bramka przed PR-em łapie zepsute testy, audyt liczy przypadki).
