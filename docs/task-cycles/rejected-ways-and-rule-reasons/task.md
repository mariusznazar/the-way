---
title: "the way: odrzucone warianty przy zmianie części decyzji i powody reguł ekranu, których nikt nie zapisał"
status: draft
created: 2026-12-19T13:50
updated: 2026-12-19
tags: [zadanie]
related: "the author's project note"
---

# the way: odrzucone warianty przy zmianie części decyzji i powody reguł ekranu, których nikt nie zapisał

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agenci cyklu the way, którzy zmieniają albo dopisują jedno zdanie istniejącej decyzji, albo składają nowy wpis z wierszy ustaleń zadania i zdań własnych, nie wiedzą, co ma stać w polu *Rejected* (odrzucone drogi): instrukcja opisuje tylko decyzję pisaną w całości z jednego wiersza albo w całości przez cykl.
- Skutek: kolejne etapy tego samego cyklu rozstrzygają to pole różnie — uwagi blokujące, rundy poprawek i pytania do Mariusza przy scaleniu, w co najmniej czterech sprawdzonych cyklach (loop2 PR #219, the-way PR #175, loop2 `uklad-na-telefon`, the-way `long-check-alarm`).
- Agenci, którzy zamieniają opis gotowego ekranu na krótką listę reguł w przewodniku stylu, muszą przy każdej regule podać powód; gdy żadne źródło powodu nie podaje, wymyślają go i wpisują jak fakt.
- Skutek: Mariusz dostaje w opisie PR-a kilkanaście wymyślonych powodów do przyjęcia w ciemno (loop2 PR #217), a wymyślony powód zaczyna bronić reguły, której nikt nie uzasadnił.
- Przebudowa ekranów loop2 zmienia w jednym zadaniu dziesiątki decyzji i dopisuje kolejne listy reguł, więc obie luki wrócą w prawie każdym jej zadaniu; w najgorszym razie ktoś przeczyta dzisiejszą regułę dosłownie i odrzucone przez Mariusza drogi po cichu znikną z dziennika decyzji.

### To do

1. Szablon decyzji `elements/decisions/template.md`, po punkcie, który zaczyna się „The *Rejected* of a decision marked `the cycle's` takes `unknown`” (około linii 106): *Rejected* idzie za źródłem każdej części decyzji, nie za znacznikiem całego wpisu. Zmiana istniejącej decyzji zachowuje odrzucone drogi części, których nie dotyka; zdanie napisane z wiersza ustaleń dokłada drogi, które zachowało źródło tego wiersza; zdanie napisane przez cykl samodzielnie dokłada linię, że nie wiadomo, co przy nim rozważano. Nowy wpis złożony z wierszy i zdań cyklu dostaje tę samą mieszankę; `unknown` dla całego pola dostaje tylko wpis, który cykl pisze w całości sam. Zdanie, które zmiana przepisuje, zachowuje swoje stare odrzucone drogi poza tą, którą nowe brzmienie przyjmuje, i dostaje dodatkowo drogi z wiersza albo linię „nie wiadomo” jak zdanie dopisane (pytanie 1). Wzór pola w szkielecie decyzji tego szablonu (`*Rejected:* <…> | none considered | unknown`, około linii 49) dopuszcza tę postać mieszaną.
2. Decyzja WAY-134, drugi akapit, fragment „gives a decision written from a row as its rejected options only the ways not chosen that the row's source keeps”: obejmuje także każde zdanie, które wiersz wpisuje do wpisu, nie tylko decyzję napisaną z wiersza w całości (wiersz 1 *Settlements to record*), a WAY-07 dostaje zdanie o odrzuconych drogach zdania przepisanego (wiersz 2) — obie zmiany przez skill zapisu decyzji the way, w tej samej zmianie co punkt 1.
3. Szablon wspólny wytycznych `product-guidelines/template.md`, w punkcie „A rule carries no rationale and no rejected options”, przy zdaniu „A rule with *Decision* `none` carries its reason in one sentence instead (WAY-168)” (około linii 89): powód reguły, której zmiana nie ustanawia, a którego nie podaje żadne źródło — stary tekst wytycznych, decyzja, opis commita albo PR-a, który regułę wprowadził, człowiek — brzmi `reason unknown`; powód, który agent by podał, idzie do człowieka jako pytanie w opisie PR-a, jak WAY-29 każe dla decyzji człowieka; zmiana pisze powód tylko reguły, którą agent ustalił sam, a reguła z ustalenia człowieka bez powodu idzie tą samą drogą co reguła bez źródła (pytania 2, 3 i 4).
4. Decyzja WAY-168, fragment „a rule that only says how to write code, tests or the look of the product reads `none` in *Decision* and gives its reason in one sentence”: dostaje regułę z punktu 3 — przez skill zapisu decyzji the way, w tej samej zmianie.
5. Szablon przewodnika stylu `product-guidelines/styleguide/template.md`, pod `## Rules`, w punkcie listy, który zaczyna się „a short list of the rules of this screen that no decision and no general rule states” (około linii 166): powód reguły z listy idzie za regułą z punktu 3, a ekran, którego wszystkie reguły stoją w decyzjach i regułach ogólnych, zapisuje listę jako `none`.

### Questions to settle

- 1. Co dzieje się z odrzuconymi drogami, które pole *Rejected* trzyma dla zdania, które zmiana **przepisuje** (nie zostawia i nie dopisuje nowego)?
  - Answer: stare drogi zostają, dopóki nowe brzmienie którejś z nich nie przyjmuje; ta, którą przyjmuje, wypada, bo przestała być odrzucona; do nich dochodzą drogi z wiersza albo linia „nie wiadomo”, jak przy zdaniu dopisanym.
  - Not chosen:
    - stare drogi znikają razem ze starym brzmieniem, a ich miejsce zajmują drogi z wiersza albo linia „nie wiadomo” — odrzucenia Mariusza po cichu znikają z dziennika, przy przebudowie loop2 wiele razy, a odtworzenie wymaga historii gita.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-19: „1 a — odrzucenia Mariusza nie mogą po cichu znikać z dziennika; martwa linia kosztuje mniej niż odtwarzanie z gita.”
- 2. Gdzie staje reguła `reason unknown` — tylko przy liście reguł gotowego ekranu, czy przy każdej regule wytycznych, której *Decision* brzmi `none`?
  - Answer: w szablonie wspólnym wszystkich wytycznych (`product-guidelines/template.md`) i w WAY-168, dla każdej reguły z *Decision* `none`; szablon przewodnika stylu przy liście reguł ekranu odsyła do tej reguły.
  - Not chosen:
    - tylko przy liście ekranu, w szablonie przewodnika stylu i w WAY-422 — reguła z `reason unknown` przeniesiona do reguł ogólnych łamie dosłowne brzmienie WAY-168, a przegląd zmiany zgłosi sprzeczność; w wytycznych kodu i testów luka zostaje.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-19: „2 b — reguła z listy ekranu przechodzi do reguł ogólnych (WAY-422), więc musi stać tam, gdzie obowiązuje WAY-168; inaczej przegląd zmiany zgłosi sprzeczność.”
- 3. Co dzieje się z powodem, który agent by podał, gdy żadne źródło powodu nie podaje?
  - Answer: w regule stoi `reason unknown`, a powód, który agent by podał, idzie do człowieka jako pytanie, tak jak WAY-29 każe dla decyzji człowieka; człowiek odpowiada na te, które zna, reszta zostaje `reason unknown`.
  - Not chosen:
    - powód agenta nie trafia nigdzie, opis PR-a wymienia tylko reguły bez powodu — wraca ryzyko odrzucone 2026-12-16 („agent nie wie, po co reguła, i w przypadku granicznym zgaduje”), mniej powodów zostaje odzyskanych od człowieka.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-19: „3 a — zgodnie z WAY-29 i z odrzuceniem reguł bez powodu z 2026-12-16; pytanie w opisie PR-a jest uczciwie podpisane jako zgadywanie.”
- 4. Kto pisze powód reguły, którą zmiana wprowadza z ustalenia człowieka (wiersz ustaleń, odpowiedź w doprecyzowaniu), gdy człowiek powodu nie podał?
  - Answer: zmiana pisze powód tylko reguły, którą agent ustalił sam; reguła z ustalenia człowieka bez powodu dostaje `reason unknown`, a powód, który agent by podał, idzie jako pytanie do opisu PR-a, jak w odpowiedzi 3.
  - Not chosen:
    - zmiana pisze powód każdej reguły, którą wprowadza, także z ustalenia człowieka — wraca wada, którą zadanie naprawia (powód wymyślony dla reguły człowieka, wpisany jak fakt), a WAY-168 rozjeżdża się z WAY-29.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-19: „a — zgodnie z WAY-29 i z odpowiedzią 3; wariant b przywraca wadę, którą zadanie naprawia.”

## Context

- Źródło: sprawy AIR-891 (część 1) i AIR-885 (część 2) z przeglądu warstwy AI, przyjęte 2026-12-19 po niezależnej krytyce; zeszyt `Notes/Areas/(A) Claude code/ai_review_ledger.md`, po 14 dniach archiwum `ai_review_ledger_archive.md`.
- Stan the way przy doprecyzowaniu: `origin/foundations` @ 0a0ec260; cytowane miejsca nie zmieniły się od 33adedc8, przy którym powstał szkic spraw.
- Dzisiejsza reguła *Rejected* decyzji z wiersza: `elements/decisions/template.md`, punkt „The *Rejected* of a decision written from a row of a task's *Settlements to record* holds the ways not chosen that the row's source keeps” (około linii 93).
- Dzisiejsza reguła *Rejected* wpisu cyklu: tamże, punkt „The *Rejected* of a decision marked `the cycle's` takes `unknown`, unless it takes ways that move to it from another entry with a part of that entry, or a statement of the human names the ways weighed” (około linii 106).
- `task-cycle/skill/foundation_step.md` (około linii 30) oznacza `the cycle's` każdy wpis, którego żaden wiersz ani wpis zaprojektowany nie niesie w całości — więc także istniejącą decyzję zmienioną w części; znacznik dotyczy całego wpisu, a źródło odrzuconych dróg — pojedynczego zdania.
- Już obowiązujące i pokrewne: odrzucone drogi przechodzą razem z przeniesioną częścią decyzji (`elements/decisions/template.md`, „The reasons and the rejected ways that the old entry holds for the moved part move with it”, około linii 153) oraz *Rejected* opisuje decyzję w obecnym kształcie (tamże, „describe the decision as it then stands, never the change”, około linii 234; WAY-07).
- Żaden skrypt the way nie czyta treści pola *Rejected*: `elements/common/foundation_check.py` (około linii 637) sprawdza tylko obecność linii, `project-level/readiness_check.py` zgłasza tylko `TODO`; postać mieszana niczego w nich nie zepsuje.
- Wystąpienia części 1: loop2 PR #219 `ekran-wyprawy` — trzy etapy nad polem D-178 i pytanie 3 do Mariusza w opisie PR-a, przyjęta postać mieszana; the-way PR #175 `readiness-check-length-limits` — uwaga blokująca I2 za brak odrzuconych dróg przy zdaniu dopisanym do WAY-118; loop2 `uklad-na-telefon` (2026-11-22), `cycle.md:211`; the-way `long-check-alarm` (2026-12-05), `cycle.md:177`. Kopie ostatnich zapisów cykli: `Notes/Areas/(A) Claude code/scripts/cycle_records/`.
- Wcześniejsza sprawa o tym samym polu: AIR-573 (the-way PR #84, 2026-11-07) — przykład dodany wtedy do WAY-134 tej sytuacji nie objął.
- Dzisiejsza reguła listy ekranu: `product-guidelines/styleguide/template.md`, „a short list of the rules of this screen that no decision and no general rule states, prohibitions of the form "not X but Y" and commands alike, each with its short reason” (od `ca72e7ad`, 2026-12-16); o braku źródła powodu i o pustej liście nie mówi nic.
- Dzisiejsza reguła ogólna wytycznych: `product-guidelines/template.md`, „A rule with *Decision* `none` carries its reason in one sentence instead (WAY-168)” (około linii 89); o braku źródła powodu też nic.
- Reguła listy ekranu, która trafia na drugi ekran, przechodzi do reguł ogólnych przewodnika (WAY-422), więc reguła z `reason unknown` może tam trafić.
- Wcześniejsza decyzja Mariusza (zadanie `zadanie_the_way_przewodnik_stylu_reguly_ogolne_ekrany_z_kodu.md`, ten sam folder, około linii 97): każda reguła listy ma krótki powód; odrzucony wariant „linie bez powodu … agent nie wie, po co reguła, i w przypadku granicznym zgaduje”; przypadku, w którym powodu nie zna nikt, wtedy nie rozważano.
- Wzór dla decyzji: WAY-29 — powód, który agent proponuje dla decyzji człowieka, idzie do człowieka jako pytanie, nigdy do wpisu; powód decyzji, którą agent podejmuje w zadaniu, pisze agent. Skille wytycznych już stosują to do decyzji wydobytych z kodu (`product-guidelines/coding/SKILL.md`, `product-guidelines/styleguide/audit.md`).
- Wystąpienia części 2: loop2 PR #217 `przewodnik-reguly-ogolne` — powody wpisane przez agenta (`cycle.md:231`, `:234-236`), pusta lista ekranu Programy (`cycle.md:182`), `reports/slice-7-report.md:65-67`, pozycja 6 opisu PR-a, przyjęta przy scaleniu; loop2 PR #219 `ekran-wyprawy`, `reports/slice-27-report.md:58`.
- Szkic brzmień z sesji przeglądu (materiał, ostateczne brzmienie pisze cykl), dla części 1: „*Rejected* follows the source of each part of a decision, not the mark of its entry. A change to a current decision keeps the ways its *Rejected* holds for the parts the change leaves; for a sentence written from a row it adds the ways that row's source keeps, as for a decision written from a row; for a sentence the cycle writes on its own it adds a line that says what was weighed for that sentence is unknown. A new entry made of rows and of the cycle's own sentences takes the same mix. Only an entry the cycle writes whole on its own takes `unknown` for the whole field.”
- Szkic dla części 2: „A reason no source gives for a rule the change did not set — the old text of the section, a decision, the description of the commit that brought it, the human — reads `reason unknown`; the reason the agent would give goes to the human as a question, as WAY-29 has it for a human's decision. The reason of a rule the change itself sets is the change's to write. A screen whose rules all stand in decisions and general rules writes the list as `none`.” Zdanie „The reason of a rule the change itself sets is the change's to write” zawęża odpowiedź na pytanie 4.
- Odrzucone w sesji przeglądu: dla części 1 reguła tylko dla zmiany zdania istniejącej decyzji (nowy wpis mieszany dostałby `unknown` dla całego pola, a ten przypadek wystąpił w dwóch cyklach) oraz wariant „stare drogi zostają, gdy zmiana nie dotyka pytania, na które odpowiadają” (zostawia otwarte, czy drogi nowego zdania z wiersza dopisać — przypadek z PR #175); dla części 2 `reason unknown` dla każdego powodu bez źródła (obejmuje też reguły ustalane przez sam cykl, wbrew drugiej połowie WAY-29) oraz reguła bez powodu (wariant odrzucony przez Mariusza 2026-12-16).
- Pełny zapis sesji przeglądu, w której zadanie powstało (wygasa ~2027-03-19, plik lokalny poza repo, 2,3 MB): a local transcript of the review session, outside the repository; czytać przez `extract_session.py --format text`, nie surowo.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-134 — How does a task carry what its refinement settles for the foundation? Zmieniany fragment drugiego akapitu: „The task's cycle writes each kept row whole in the place its column gives, … and gives a decision written from a row as its rejected options only the ways not chosen that the row's source keeps, `none considered` where the human said so, or `unknown`; …”. Zmiana: obejmuje także każde zdanie, które wiersz wpisuje do wpisu (To do 2).
- WAY-07 — How is a foundation entry changed? „A foundation entry of any element carries no version: it is edited in place, on the main branch as before it, and holds only its current wording; the decision log has one entry for each number, and git keeps the earlier wordings.” Zmiana: zdanie, które zmiana przepisuje, zachowuje stare odrzucone drogi poza tą, którą nowe brzmienie przyjmuje (To do 2, wiersz 2).
- WAY-29 — How is a decision recovered from an existing product written? „… A rationale an agent proposes for a human's decision goes to the human as a question, never into the entry; the rationale of a decision an agent takes in a task is the agent's to write. The description of the commit, or of the merged request, that brought the shape of the code is such a source: an agent looks there before it writes `unknown`, and quotes what it finds with the identifier of the commit.”
- WAY-422 — What does a product's styleguide hold of one screen? „… and a short list of the rules of that screen that no decision and no general rule states, each with its reason. A rule of that list that a second screen takes moves, in the change that gives it to that screen, to a general rule of the styleguide. …” Bez zmiany zdań: WAY-422 wyprowadza się z WAY-168 (*Relations*: „derives from WAY-168”), więc „each with its reason” podlega regule `reason unknown` dopisanej do WAY-168 (pytanie 2).
- WAY-168 — What does a rule of a product's guidelines hold beside the foundation entries that carry it? „… a rule that only says how to write code, tests or the look of the product reads `none` in *Decision* and gives its reason in one sentence. …” Zmiana: powód, którego nie podaje żadne źródło, dla reguły, której zmiana nie ustanawia, oraz dla reguły z ustalenia człowieka, brzmi `reason unknown`, a powód, który agent by podał, idzie do człowieka jako pytanie; powód pisze zmiana tylko dla reguły, którą agent ustalił sam (To do 4, pytania 2, 3 i 4).
- WAY-114 — What does a human accept of an entry, and when? „… that of an entry written whole from an accepted row of a task's *Settlements to record* with the task document, the row being the human's own settlement; and that of every other entry at the merge of the change that holds it …”

## Settlements to record

Candidates: 6 shown, 5 accepted — 2026-12-19

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Odrzucone drogi idą za źródłem każdego zdania, nie za znacznikiem całego wpisu: zdanie, które wiersz ustaleń wpisuje do wpisu nowego albo istniejącego, dokłada drogi zachowane przez źródło tego wiersza, zdanie, które cykl pisze sam, dokłada linię „nie wiadomo”, a `unknown` dla całego pola dostaje tylko wpis pisany w całości przez cykl. | sentence of WAY-134 | To do 1 i 2; drogi odrzucone w sesji przeglądu w *Context* („Odrzucone w sesji przeglądu: dla części 1 …”) | czy decyzja zmieniona w jednym zdaniu albo wpis mieszany dostaje `unknown` dla całego pola, czy drogi wiersza — spór z PR #175 i #219 |
| 2 | Zdanie, które zmiana przepisuje, zachowuje stare odrzucone drogi poza tą, którą nowe brzmienie przyjmuje. | sentence of WAY-07 | pytanie 1 | czy „holds only its current wording” z WAY-07 każe skasować drogi przepisanego zdania |
| 3 | Powód reguły wytycznych z *Decision* `none`, której zmiana nie ustanawia, a której powodu nie podaje żadne źródło, brzmi `reason unknown`; dotyczy każdej takiej reguły, także z listy reguł ekranu. | sentence of WAY-168 | pytanie 2 | czy reguła z `reason unknown` przeniesiona z listy ekranu do reguł ogólnych łamie WAY-168 |
| 4 | Powód, który agent by podał dla takiej reguły, idzie do człowieka jako pytanie, nie do reguły. | sentence of WAY-168 | pytanie 3 | czy wpisać do reguły powód odgadnięty przez agenta z dopiskiem, czy nie zapisywać go nigdzie |
| 5 | Zmiana pisze powód tylko reguły, którą agent ustalił sam; reguła z ustalenia człowieka bez powodu dostaje `reason unknown` i pytanie. | sentence of WAY-168 | pytanie 4 | czy „powód reguły ustanawianej przez samą zmianę pisze zmiana” obejmuje regułę ustaloną przez Mariusza w doprecyzowaniu |

## Out of scope

- Naniesienie reguły z części 2 na przewodnik stylu loop2 (`guidelines/styleguide-browser-view.md`, reguła sekcji ekranów) — inne repozytorium; miejsce do ustalenia osobno.
- Powody wpisane w loop2 PR #217 — Mariusz przyjął je przy scaleniu; to zadanie ich nie czyści.
- Pytanie o powód reguły już przy wierszu ustaleń w doprecyzowaniu, zamiast przy scaleniu — możliwa osobna zmiana skilla doprecyzowania the way.
- Sprawy odrzucone w tej samej sesji przeglądu: limit rozmiaru wytycznych loop2 (AIR-884) i zdanie o komentarzach, które twierdzą więcej niż kod (AIR-886).
