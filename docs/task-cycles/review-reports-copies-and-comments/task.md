---
title: "the way: przegląd zmiany zgłasza kopiowany kod i zbędne komentarze także w plikach poniżej limitu długości"
status: draft
created: 2026-12-13T15:10
updated: 2026-12-16
tags: [zadanie]
related: "the process project note"
---

# the way: przegląd zmiany zgłasza kopiowany kod i zbędne komentarze także w plikach poniżej limitu długości

Status: ready for cycle
Project relation: independent
Defect introduced by: https://github.com/mariusznazar/the-way/pull/171

## Description

### Need

- Recenzent całej zmiany w cyklu the way czyta regułę „ustalenie o budowie kodu poniżej progu długości jest Minor” jako „takiego ustalenia nie zgłaszam” i przemilcza kopie kodu oraz zbędne komentarze w plikach krótszych niż limit.
- Lista tego, co recenzent ocenia w budowie kodu, nie wymienia kodu skopiowanego z istniejącego ani komentarzy, więc recenzent nie ma pytania, które by go do nich doprowadziło.
- Ustalenie Minor w zakresie zadania jest naprawiane przed otwarciem prośby o scalenie (WAY-161), więc samo zgłoszenie wystarcza, żeby kopia została scalona, a komentarz poprawiony — przemilczane nie jest naprawiane nigdy.
- Odczuwa to Mariusz: kod loop2 zbiera kopie i rozwlekłe komentarze, których nikt nie zgłosił, a od zadania o przewodniku stylu kod zbudowanych ekranów jest wzorcem, który agenci czytają i naśladują, więc jego wady przejdą dalej razem z nim.
- Przy okazji zadanie domyka trzy drobne ustalenia z przeglądu PR #171 (reguły komentarzy i scalania kopii), których runda poprawek tamtego PR-a już nie objęła.

### To do

1. `task-cycle/review/SKILL.md`, akapit zaczynający się od „A finding about the structure of code that lies below the threshold of the rule of size” (ok. linii 156): ustalenie o budowie kodu poniżej progu, i każde takie ustalenie w produkcie bez reguły rozmiaru, jest Minor **i recenzent je zgłasza** — waga zostaje, przemilczenie odpada.
2. `task-cycle/review/whole_change.md`, sekcja „The structure of the code the change leaves”, pierwsze zdanie (lista: wzrost funkcji albo pliku, kod bez użytkownika po zmianie, nazwa, która przestała być prawdziwa, ok. linii 43–44): lista dostaje kod, który zmiana powtarza z kodu już istniejącego zamiast go scalić (WAY-420), oraz komentarz, który łamie regułę `### Comments` z wytycznych kodowania produktu (pytanie 2).
3. Powtórzony kod, który znalazła poprawka PR #171, zostaje scalony tak, jak WAY-420 każe scalać kod przejęty: funkcja `display` w `task-cycle/image_files_check.py`, `task-cycle/private_paths_check.py`, `task-cycle/remarks_check.py`, `task-cycle/request_check.py` i `project-level/plan_state.py`; klasa `Parser(argparse.ArgumentParser)` we wzorcach `task-cycle/gate_times.py` i `task-cycle/remove_merged_worktrees.py`, które agenci kopiują z założenia, razem z każdym innym miejscem, które trzyma ten sam kod. Funkcja `cell` w `task-cycle/cycle_stages.py` zostaje osobno — ma ten sam cel, ale inne zachowanie.
4. Opis na początku `task-cycle/markdown_cell.py` (zdanie „Imported by `gate_times.py` and `cycle_measures.py`, never run.”, ok. linii 4) przestaje wymieniać skrypty, które moduł importują — to stan kodu, który się zestarzeje; opis spełnia regułę `### Comments` z `guidelines/coding.md`.
5. Test `test_script_imports_one_module_of_the_repository_and_starts_no_other_program` w `task-cycle/test_gate_times.py` (klasa `TextTest`, ok. linii 1042–1052) obejmuje też `task-cycle/markdown_cell.py`, z którego skrypt woła kod, tak że obietnica „skrypt nie uruchamia innego programu” nie pęknie po cichu przez zmianę w module.
6. Instrukcja korekty po zatrzymaniu „nic nie da się wydzielić” dostaje brakujące kroki (PR https://github.com/mariusznazar/the-way/pull/172, scalony 2026-12-17, „Minor findings” 2–5; dopisane przez doradcę dnia w imieniu Mariusza po przyjęciu dokumentu, bo runda poprawek w #172 była wykorzystana): w `task-cycle/skill/correction.md` (ok. linii 63–70) przegląd poprawki kawałka idzie przed następnym kawałkiem, zdanie o odpowiedzi „najpierw spec” mówi, co dzieje się z kodem już zrobionym i co biegnie po kroku 7, a lista kroków po odpowiedzi obejmuje przegląd korekty; wiersz wariantu prośby w `task-cycle/skill/request_template.md` (ok. linii 603) pokazuje człowiekowi pełną listę kroków, które potem biegną.

### Questions to settle

- 1. Czy ustalenie o budowie kodu poniżej progu dostaje inną wagę, osobny wyjątek albo dodatkowe pytanie w przeglądzie?
  - Answer: nie — waga zostaje Minor, recenzent ma tylko je zgłaszać, a lista tego, co ocenia, dostaje kopie i komentarze. Przesłanka „nie da się ocenić wyżej niż Minor” była błędna, bo Minor w zakresie zadania jest naprawiany (WAY-161).
  - Not chosen:
    - ustalenie o budowie poniżej progu oceniane jak każde inne — WAY-363 odrzucił to świadomie: „a finding of structure can block the change and give a round of fixes on the reviewer's impression”
    - pytanie w przeglądzie „czy osoba spoza projektu zrozumie kod bez dziennika decyzji” — zależy od wrażenia recenzenta i nagradza komentarze, które same tłumaczą reguły, czyli kierunek przeciwny do reguły o komentarzach
    - osobny wyjątek dla nazwy albo komentarza, który przestał być prawdziwy — pokrywa go już WAY-420
  - Source: Mariusz, 2026-12-13, notatka zadania (wersja przed doprecyzowaniem, sekcje „Rozważone i odrzucone” i „Podjęcie”: „Nie zmieniaj wagi ustaleń o budowie (zostaje Minor) i nie dodawaj pytania o czytelność — oba warianty odrzucone wyżej z powodem.”); `Notes/Projects/(P) Loop/audyt_jakosci_kodu_2026_12_13/propozycje_po_krytyce.md`, „P4”, 2026-12-13: „Pytanie czytelności odrzucone — zależne od wrażenia i pcha w dłuższe komentarze (przeciw P1). Wyjątek od oceny odrzucony — WAY-363 świadomie go odrzucił.”
- 2. Jaki komentarz recenzent zgłasza jako ustalenie o budowie kodu?
  - Answer: komentarz, który łamie regułę `### Comments` z wytycznych kodowania produktu — lista recenzenta odsyła do reguły produktu, nie powtarza jej części.
  - Not chosen:
    - lista recenzenta powtarza dwie części reguły („komentarz, który powtarza kod albo opisuje historię zmian”) — druga, niepełna wersja tej samej reguły, która pomija identyfikator decyzji zamiast wyjaśnienia i docstring przy każdej funkcji, rozjedzie się z regułą przy jej zmianie i zgłasza uwagi produktowi, który od reguły odszedł decyzją
    - odesłanie do reguły produktu, a gdy wytyczne produktu nie mają nagłówka `### Comments` wcale, zapasowo dwie części reguły — dłuższe zdanie i zapasowa reguła, której żaden produkt nie przyjął; zbędna, bo przyjęcie reguły w loop2 jest pewne
  - Source: Mariusz, 2026-12-16, odpowiedź przekazana przez sesję „doradca dnia” w jego imieniu: „a. Przyjęcie reguły w loop2 jest pewne. Zadanie loop2 „przyciąć komentarze w najczęściej zmienianych plikach i przenieść regułę o komentarzach do wytycznych kodowania” […] stoi w kolejce zaraz po przepięciu."

## Context

- Dowód przemilczenia: przegląd całej zmiany cyklu `dwie-komendy-wlasciciela` w loop2 (commit `68aaae4c`, `docs/task-cycles/dwie-komendy-wlasciciela/reports/review-whole-report.md:49`): „The two commands now hold a third copy of `existingFile`, `noFileSentence` and `noTablesSentence` beside `account-block.ts`; the author stated the choice; below any threshold, so at most Minor and I do not raise it as a finding.” Poprawka tych narzędzi weszła potem dwa razy (`48c0d52c`, `ec7004e1`, 2026-11-18), a w pozostałych kopiach osobno (`fc94ef7e`, 2026-11-19).
- Pomiar krytyka na 87 przeglądach całej zmiany loop2 z 2026-11-07…2026-12-12: 2 przypadki przemilczenia z powołaniem na próg (drugi: cykl `wprawa-za-mape-dla-postaci`, `c3fe9585`, `game.ts` na 796/800 — „below the threshold, so no finding”) i 6 prawdziwych ustaleń o skopiowanym kodzie, z nich co najmniej jedno naprawione (`src/browser/view/capitalized.ts`); `Notes/Projects/(P) Loop/audyt_jakosci_kodu_2026_12_13/raport_critique.md`, „P4” i „Dodatek D2–D3”.
- Zadanie o przewodniku stylu (`_zadania/zadanie_the_way_przewodnik_stylu_reguly_ogolne_ekrany_z_kodu.md`, Context, ostatni punkt) liczy, że błąd ekranu-wzorca „łapie recenzja zmiany wobec decyzji fundamentu i reguł ogólnych” — wada budowy kodu nie łamie ani decyzji, ani reguły wyglądu, więc dziś tej recenzji umyka.
- PR #171 (scalony 2026-12-16) wprowadził wymaganą regułę `### Comments` do szablonu wytycznych kodowania produktu (`product-guidelines/coding/template.md`, punkt „**Comments** — rule.”, ok. linii 262: „the review of each change compares its comments with the rule (WAY-168)”) i do `guidelines/coding.md` samego the way; loop2 tej reguły jeszcze nie ma (`the coding guidelines of the other product repository`, stan 2026-12-16) — dostanie ją zadaniem loop2 „przyciąć komentarze w najczęściej zmienianych plikach i przenieść regułę o komentarzach do wytycznych kodowania” (`Notes/Projects/(P) Loop/_zadania/zadanie_loop2_przyciecie_komentarzy.md`), które stoi w kolejce zaraz po przepięciu `.the-way`; do tego czasu przegląd w loop2 nie ma czym mierzyć komentarzy.
- Klasa `Parser`, która tylko podnosi błąd parsera jako błąd skryptu, stoi dziś w dziesięciu skryptach: siedmiu w `task-cycle/` (oprócz dwóch wzorców `image_files_check.py`, `private_paths_check.py`, `remarks_check.py`, `request_check.py`, `review_reminder.py`), w `process-audit/audit_count.py` oraz w `elements/common/compare_log_entries.py` i `elements/common/decision_index.py`; różni się w nich tylko klasą błędu. Czy to ten sam kod, czy celowo różny, ocenia cykl według WAY-420; mapa części (`foundations/part_map.md`, „Depends on”) nie pozwala `elements-common` importować z `task-cycle`.
- Pięć funkcji `display` ma ten sam `return`, a różne docstringi i, w `project-level/plan_state.py`, sygnaturę bez typów. `task-cycle/markdown_cell.py` jest w mapie części granicą zaufania (`foundations/part_map.md`, „task-cycle”, „Trust boundary”), a jego opis mówi o komórce tabeli Markdown — gdzie trafi scalony kod, wybiera cykl.
- Pozycje 3–5 pochodzą z opisu PR #171 (https://github.com/mariusznazar/the-way/pull/171): „Findings outside the task's scope”, 2, oraz „Minor findings”, 2 i 3; doradca dnia dopisał je tu w imieniu Mariusza, bo runda poprawek tamtego PR-a była wykorzystana.
- Termin: scalić na `foundations` przed przepięciem `.the-way` w loop2, inaczej drugie przepięcie wypadnie w środku projektu 4.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-363 — „A reviewer grades as Minor a finding about the structure of code that lies below the threshold of the rule of size in the product's coding guidelines, and every such finding in a product that has no rule of size […]. The reviewer judges its scope as for any finding (WAY-161).” Zadanie dopisuje, że recenzent takie ustalenie zgłasza; waga się nie zmienia.
- WAY-161 — „a Minor finding that the review lists and the reviewer has not marked so is fixed before the request opens” — na tym zdaniu stoi, że zgłoszenie wystarcza do naprawy.
- WAY-168 — „A rule names an invariant only where a cheap test of the product's suite checks the rule on a convention of the product's code; a rule no such test can check names none, and the review of each change the rule reaches compares the change with it.” — na tym zdaniu stoi pozycja 2 (komentarz mierzony regułą `### Comments` produktu, która nie ma niezmiennika).
- WAY-420 — „An agent whose change takes over code that exists merges it, in that change, with its source and every other place holding the same code that it finds, also in files outside the task. Code that is similar but deliberately different is left apart […].” — miara pozycji 2 (kopia) i pozycji 3.
- WAY-424 — „The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says.” — miara pozycji 4.

## Settlements to record

Candidates: 2 shown, 2 accepted — 2026-12-16

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Ustalenie o budowie kodu poniżej progu zostaje Minor i recenzent je zgłasza; nie dostaje innej wagi, osobnego wyjątku ani pytania o czytelność. | sentence of WAY-363 | *Questions to settle*, pytanie 1 | czy dopisać zgłaszanie tylko do skilla przeglądu i zostawić w WAY-363 samo „grades as Minor”, które recenzent czyta jako „wolno nie zgłaszać” |
| 2 | Funkcja `cell` w `task-cycle/cycle_stages.py` zostaje osobno od `task-cycle/markdown_cell.py`, bo ma ten sam cel, ale inne zachowanie. | data or code: komentarz przy `cell` w `task-cycle/cycle_stages.py` | *To do*, pozycja 3; opis PR #171, „Findings outside the task's scope”, 2; przyjęty przez Mariusza 2026-12-16 (przez sesję „doradca dnia”: „To dokładnie komentarz, który reguła o komentarzach dopuszcza, bo mówi dlaczego, nie co.”) | następny agent, który według WAY-420 znajdzie dwie funkcje `cell`, scali je i zmieni to, co `cycle_stages.py` wypisuje |

## Out of scope

- Pozostałe zmiany the way z audytu jakości kodu loop2 z 2026-12-13 — cięcie plików po sensie ma osobne zadanie (`_zadania/zadanie_the_way_ciecie_plikow_po_sensie.md`); reguła o komentarzach, scalanie kopii i los odrzuconych danych weszły w PR #171.
