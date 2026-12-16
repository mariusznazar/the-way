---
title: "the way: plik zbliżony do limitu długości jest dzielony według części, która zmienia się sama, a nie według długości"
status: draft
created: 2026-12-13T15:20
updated: 2026-12-16
tags: [zadanie]
related: "the project's note in the author's backlog"
---

# the way: plik zbliżony do limitu długości jest dzielony według części, która zmienia się sama, a nie według długości

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Produkt na the way ma twardy limit długości funkcji i pliku; gdy zmiana dopisuje do funkcji albo pliku ponad progiem, agent najpierw wydziela kawałek „bez zmiany zachowania” (WAY-365), a reguła nie mówi nic o tym, gdzie ciąć.
- W loop2 tak pocięto edytor programów: operacje, które zmieniają się razem, trafiły do dwóch plików, a jeden plik zaczął przekazywać dalej (re-eksportować) funkcje drugiego.
- Odczuwa to Mariusz i każdy agent, który potem zmienia taki plik: rzecz, która powinna być w jednym miejscu, jest w dwóch.
- Główny plik logiki gry loop2 ma 796 z 800 linii, więc następne zadanie, które go dotknie, wymusi kolejne cięcie.
- Jeśli nic: pliki dalej będą cięte w przypadkowych miejscach przy każdym zbliżeniu do limitu, a agent pracujący bez planu nie ma żadnej wskazówki, jak ciąć.

### To do

1. `foundations/decisions.md`, WAY-365 („What does a change do where it adds to a function or a file that stands over the threshold of the rule of size?”, ok. linii 7193): przenosiny robione z powodu progu wydzielają część, która może zmieniać się sama, z warunkami z odpowiedzi na pytania „Jakie kryterium cięcia” i „Czy cykl importów…”; zasięg reguły — kogo obejmuje i od kiedy — z odpowiedzi na pytania „Kogo obejmuje reguła cięcia”, „Czy reguła cięcia obowiązuje przenosiny w obrębie jednego pliku” i „Kiedy przenosiny są obowiązkowe”; zatrzymanie cyklu tylko wtedy, gdy nic nie da się wydzielić; uzasadnienie powołuje się na akapit WAY-05, który zaczyna się od „Where a sentence does not fit a decision within these limits”, i na cenę limitu nazwaną w WAY-360; *Verification* podaje cięcie edytora programów loop2 jako przykład naruszenia.
2. `task-cycle/plan/SKILL.md`, punkt, który zaczyna się od „Where a slice adds to a function or a file that stands over the threshold of the rule of size” (ok. linii 219): planista tnie według WAY-365 w nowym brzmieniu; punkt obejmuje także funkcję albo plik, który obecną długością plus szacowanym dopisaniem przekroczyłby próg, a planista zapisuje w *Choices* cięcie razem z tym szacunkiem.
3. `task-cycle/change/SKILL.md`, akapit, który zaczyna się od „As the one author, where the change adds to a function or a file” (ok. linii 81): reguła cięcia obowiązuje każdego agenta tego skilla, który przenosi kod z powodu progu — jedynego autora, wykonawcę kawałka, agenta poprawki i agenta korekty — a nie tylko jedynego autora; jedyny autor przenosi przed dopisaniem także zawczasu, na warunkach z odpowiedzi na pytanie „Kiedy przenosiny są obowiązkowe”, i zapisuje szacunek obok przenosin wśród wyborów w raporcie.
4. `guidelines/coding.md`, sekcja „Size of a function and a file”, zdanie „A change that adds to a function or a file over its threshold begins with a move of a part of it out” (ok. linii 94): mówi to samo co WAY-365 w nowym brzmieniu; pola *Good* i *Bad* tej sekcji (ok. linii 89–90) dostają nowe kryterium z odpowiedzi na pytanie „Co z przykładem dobrego cięcia w wytycznych kodu the way”.

### Questions to settle

- Jakie kryterium cięcia: co wydziela agent, który przenosi kod z powodu progu, i po czym przegląd pozna złe cięcie?
  - Answer: wydzielana jest część, która może zmieniać się sama; warunki sprawdzalne w przeglądzie: każda przeniesiona funkcja trafia do pliku z tym, z czym zmienia się razem; żaden plik nie re-eksportuje drugiego; importy i testy przepięte w tym samym kroku; cykl zatrzymuje się (prośba ze statusem `blocked`, pytanie w formie „How a skill asks” z `elements/common/way_of_working.md`: drogi — cięcie po części ze specem, wyjątek w decyzji produktu o rozmiarze, podniesienie progu — koszt każdej z kosztem cofnięcia, rekomendacja ze słabym punktem) tylko wtedy, gdy nic nie da się wydzielić. Kształt przejęty z ustalenia o zdaniu, które nie mieści się w decyzji (WAY-05).
  - Not chosen:
    - kryterium „wydzielany fragment nazywa jeden rzeczownik z dziedziny” — cięcie `7dd290d5` je spełnia (każdy przeniesiony kawałek da się tak nazwać), więc nie zadziałałoby w przypadku źródłowym;
    - odesłanie do specu albo do człowieka, gdy cięcia po sensie nie widać — przywraca wariant, który WAY-365 odrzucił („two further stages … at each such addition”), a przy 17 przenosinach w 25 dni to realny koszt;
    - jedna wspólna reguła dla każdego twardego limitu (słowa decyzji, linie pliku, lektura kawałka) teraz — otworzyłaby przyjęte doprecyzowanie zadania o przewodniku stylu i przesunęła jego cykl; wraca jako pytanie, gdy pojawi się trzeci tekst o tym samym wzorcu.
  - Source: notatka tego zadania z 2026-12-13, sekcje „Co zmienić” i „Rozważone i odrzucone”, zapisana w sesji z Mariuszem nad audytem jakości kodu loop2 (`the audit's critique report`, „P3” i „Dodatek D1”).
- Kogo obejmuje reguła cięcia?
  - Answer: każde przenosiny robione z powodu progu, niezależnie od roli: planistę, jedynego autora, wykonawcę kawałka planu, agenta poprawki po przeglądzie i agenta korekty po uwagach człowieka do prośby o scalenie; reguła działa tam, gdzie tnie się z powodu progu.
  - Not chosen:
    - tylko planista i jedyny autor, jak w notatce zadania — wykonawca kawałka, który trafi na próg w trakcie, i agent poprawki po ustaleniu „funkcja ponad progiem” dalej tną bez wskazówki, więc cel „agent pracujący bez planu nie ma żadnej wskazówki, jak ciąć” zostaje domknięty tylko częściowo.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „b. […] Reguła cięcia ma działać tam, gdzie tnie się z powodu progu, niezależnie od roli. Zdanie, które pokrywa rzadki przypadek, kosztuje mniej niż złe cięcie u agenta bez wskazówki.” Agent korekty: doradca dnia w imieniu Mariusza, 2026-12-16: „2 a. […] moja odpowiedź »niezależnie od roli« obejmowała już agenta korekty, więc to tylko domknięcie wyliczenia.”
- Czy reguła cięcia obowiązuje przenosiny w obrębie jednego pliku, np. wydzielenie kawałka za długiej funkcji do nowej funkcji w tym samym pliku?
  - Answer: tak, w części: w obrębie pliku obowiązuje warunek pierwszy — wydzielony kawałek to część, która zmienia się sama, razem z tym, z czym zmienia się razem; warunki o plikach (brak re-eksportu, brak wzajemnego korzystania z definicji, przepięte importy) obowiązują, gdy kod opuszcza plik.
  - Not chosen:
    - reguła cięcia tylko dla przenosin między plikami — funkcję wolno przeciąć w dowolnej linii, byle stała pod progiem, czyli zły przykład z wytycznych kodu the way.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „1 a” na pytanie o przenosiny w obrębie jednego pliku.
- Kiedy przenosiny są obowiązkowe: tylko gdy funkcja albo plik już stoi ponad progiem, czy także gdy dopisanie by go przekroczyło?
  - Answer: także zawczasu — przenosiny przed dopisaniem są obowiązkowe, gdy obecna długość plus szacowane dopisanie przekracza próg; planista zapisuje ten szacunek w *Choices* obok cięcia; bez takiego zapisu przenosin „na wszelki wypadek” się nie robi; szacunek widać w przeglądzie i da się go porównać z tym, co faktycznie dopisano.
  - Not chosen:
    - obowiązek tylko dla funkcji i plików już ponad progiem, a przenosiny zawczasu objęte jedynie regułą cięcia — plan dopisuje od razu, bramka nie przepuszcza zmiany i tnie agent po czerwonym wyniku: dodatkowa runda w cyklu i cięcie w pośpiechu.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „a, z granicą na słaby punkt. Przenosiny zawczasu są obowiązkowe, gdy obecna długość plus szacowane dopisanie przekracza próg, a planista zapisuje ten szacunek w Choices obok cięcia. Bez takiego zapisu przenosin »na wszelki wypadek« się nie robi.”
- Gdzie szacunek dopisania zapisuje jedyny autor, który nie ma planu?
  - Answer: jedyny autor przenosi zawczasu na tych samych warunkach, a szacunek zapisuje obok przenosin wśród wyborów w raporcie.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „Tak, jedyny autor przenosi zawczasu na tych samych warunkach, a szacunek zapisuje obok przenosin wśród wyborów w raporcie.”
- Czy cykl importów między plikiem, z którego kod wyszedł, a plikiem, do którego trafił, jest warunkiem złego cięcia?
  - Answer: tak, czwarty warunek sprawdzalny w przeglądzie, w brzmieniu niezależnym od języka: po przenosinach plik, z którego kod wyszedł, i plik, do którego trafił, nie korzystają nawzajem ze swoich definicji, także samych typów; wspólne definicje mogą trafić do trzeciego pliku.
  - Not chosen:
    - warunek tylko dla cyklu w działającej aplikacji, cykl samych typów dozwolony — przypadek źródłowy (`item-target-pick.ts` ↔ `program-editor.ts`, cykl samych typów) przeszedłby przegląd;
    - bez czwartego warunku — cykl łapie co najwyżej ocena recenzenta z warunku „funkcja trafia do pliku z tym, z czym zmienia się razem”; przypadek źródłowy przeszedłby.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „a, w brzmieniu niezależnym od języka: plik korzysta z definicji drugiego. Zależność w obie strony da się sprawdzić bez oceniania, a to ona pokazuje, że wydzielona część nie zmienia się sama. Koszt trzeciego pliku na wspólne typy jest mały i jednorazowy.”
- Co z przykładem dobrego cięcia w wytycznych kodu the way?
  - Answer: zmienić parę przykładów sekcji „Size of a function and a file” w `guidelines/coding.md` na nowe kryterium: dobry — wydzielona część trafia do pliku z tym, z czym zmienia się razem, a oba pliki nie korzystają nawzajem ze swoich definicji; zły — funkcje zmieniane razem rozdzielone między dwa pliki, z których jeden przekazuje dalej funkcje drugiego.
  - Not chosen:
    - zostawić przykłady („Good: a function that grows past its threshold is divided where its parts have a name of their own”) — w jednej sekcji dwa kryteria, a przykład przepuszcza przypadek źródłowy obok reguły, która go zakazuje.
  - Source: doradca dnia w imieniu Mariusza (tryb samodzielny), 2026-12-16: „a. Przykłady to pierwsze, co agent czyta. Przykład, który przepuszcza przypadek źródłowy obok reguły, która go zakazuje, to sprzeczność, którą każdy następny agent rozstrzygnie na korzyść przykładu.”

## Context

- Źródło: audyt jakości kodu loop2 z 2026-12-13, indeks `the index of the audit of loop2's code quality, in the author's notes`; pomiar przenosin i porównanie z WAY-05 w `the audit's critique report`, „P3” i „D1”; weryfikacja cięcia edytora w `the audit's verification report`, „C2”; skąd twarda bramka i reguła przenosin w `the audit's report on origins`, „W3”.
- Przypadek źródłowy: commit loop2 `7dd290d5` (2026-12-10) przeniósł „the condition edits, the rule sentences, the pick grid and the number row out of the two longest editor files”; tuż przed nim `src/browser/view/program-editor.ts` miał 793 linie kodu przy limicie 800 (D-425 w loop2), czyli stał poniżej progu.
- Po tym cięciu `replaceRule(s)` stoi w `condition-edits.ts`, edycje czynności zostały w edytorze, edytor re-eksportuje (`program-editor.ts:54-67`), a między `item-target-pick.ts:18` i `program-editor.ts:40-47` powstał cykl importów samych typów (w czasie działania 0 cykli według madge) — według `the audit's verification report`, „C2”.
- Pomiar krytyka: od 2026-11-18 do 2026-12-12 w loop2 17 commitów przenosin z rozmiarem jako powodem; potwierdzone złe cięcie — 1 (`7dd290d5`); pozostałych nikt nie audytował, po nazwach wiele to cięcia po pojęciu, a recenzent podał `solving.ts` jako dobry wzór.
- WAY-360 sam nazywa cenę limitu: „a count of lines says nothing of whether a function is well made, and a function can be split only to stand under a threshold”; nowe od jego wejścia (2026-11-13): jeden potwierdzony przypadek i `game.ts` na 796/800.
- `task-cycle/change/SKILL.md` służy czterem agentom: jedynemu autorowi, wykonawcy kawałka planu, agentowi poprawki po przeglądzie i agentowi korekty po uwagach człowieka; dzisiejszy akapit WAY-365 w nim zwraca się tylko do jedynego autora.
- WAY-385 (rozmiar skryptów samego the way, ok. linii 11902) dwa razy odsyła do WAY-365; inne miejsca, które go powtarzają, cykl znajduje według WAY-420.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

- WAY-365 — zmieniana przez to zadanie. Brzmienie dziś: „Where a slice of a plan adds to a function or a file that stands over the threshold of the product's rule of size, the plan begins with a slice that moves a part of that function or file out without a change of behaviour, writes the choice in its table of choices, and puts the slice that adds after it. The author of a change without a plan makes that move the first commit that changes the code. Such an addition is a choice of how to make the change and no open design choice, so it gets no spec (WAY-135).” Zmiana: przenosiny są obowiązkowe także wtedy, gdy obecna długość plus szacowane dopisanie przekracza próg, z szacunkiem zapisanym przy przenosinach (planista w *Choices*, jedyny autor wśród wyborów w raporcie), a bez takiego zapisu przenosin zawczasu się nie robi; każde przenosiny z powodu progu, kto by ich nie robił, wydzielają część, która może zmieniać się sama, z czterema warunkami sprawdzalnymi w przeglądzie (w obrębie jednego pliku tylko warunek „zmienia się razem”); cykl zatrzymuje się pytaniem tylko wtedy, gdy nic nie da się wydzielić — według odpowiedzi pod *Questions to settle*. Pytanie decyzji („stands over the threshold”) obejmie też dopisanie, które próg przekroczy.
- WAY-05, akapit wzorcowy, bez zmiany: „Where a sentence does not fit a decision within these limits, the agent writing the entry moves a part that can change on its own (WAY-19) into a new decision, which a task's cycle marks `the cycle's` so that the human sees it at the merge (WAY-114), and neither drops a meaning of the other sentences nor moves a binding sentence into *Verification*, *Rationale*, a pair of examples or a file of guidelines. It stops to ask the human, in a task's cycle at a blocked draft request, only where no part can be split off.”
- WAY-360, bez zmiany — bramka rozmiaru i jej cena: „The price: a product learns of the rule only at a change of its guidelines or when it opens an extension, a count of lines says nothing of whether a function is well made, and a function can be split only to stand under a threshold.”
- WAY-135, bez zmiany — przenosiny są wyborem sposobu, nie otwartym wyborem projektowym, więc nie dostają specu (powołane w WAY-365).
- WAY-363, bez zmiany — ocena ustaleń o budowie kodu: „A finding about a function or a file over a threshold is graded as any other finding.”

## Settlements to record

Candidates: 5 shown, 5 accepted — 2026-12-16

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Przenosiny z powodu progu wydzielają część, która może zmieniać się sama: każda przeniesiona funkcja trafia do pliku z tym, z czym zmienia się razem, żaden plik nie re-eksportuje drugiego, importy i testy są przepięte w tym samym kroku, a cykl zatrzymuje się pytaniem w prośbie `blocked` tylko wtedy, gdy nic nie da się wydzielić. | sentence of WAY-365 | pytanie „Jakie kryterium cięcia” | gdzie ciąć — np. po rzeczowniku z dziedziny, który przepuszcza cięcie `7dd290d5`, albo odesłanie każdego niejasnego cięcia do specu |
| 2 | Po przenosinach plik, z którego kod wyszedł, i plik, do którego trafił, nie korzystają nawzajem ze swoich definicji, także samych typów. | sentence of WAY-365 | pytanie „Czy cykl importów…” | czy cykl samych typów, jak `item-target-pick.ts` ↔ `program-editor.ts`, przechodzi przegląd |
| 3 | Reguła cięcia obejmuje każde przenosiny robione z powodu progu, niezależnie od roli: planistę, jedynego autora, wykonawcę kawałka, agenta poprawki i agenta korekty; w obrębie jednego pliku obowiązuje warunek „zmienia się razem”, a warunki o plikach — gdy kod opuszcza plik. | sentence of WAY-365 | pytania „Kogo obejmuje reguła cięcia” i „Czy reguła cięcia obowiązuje przenosiny w obrębie jednego pliku” | czy zdanie o cięciu stoi tylko w akapicie jedynego autora w `task-cycle/change/SKILL.md` |
| 4 | Przenosiny przed dopisaniem są obowiązkowe także wtedy, gdy obecna długość plus szacowane dopisanie przekracza próg; planista zapisuje szacunek w *Choices* obok cięcia, jedyny autor obok przenosin wśród wyborów w raporcie, a bez takiego zapisu przenosin „na wszelki wypadek” się nie robi. | sentence of WAY-365 | pytania „Kiedy przenosiny są obowiązkowe” i „Gdzie szacunek dopisania zapisuje jedyny autor” | czy plan dla pliku na 793/800 zaczyna się od przenosin, czy dopisuje i czeka na bramkę; czy wolno przenosić z pliku na 700/800 bez szacunku |
| 5 | Przykład dobrego cięcia w wytycznych kodu the way: wydzielona część trafia do pliku z tym, z czym zmienia się razem, a oba pliki nie korzystają nawzajem ze swoich definicji; przykład złego: funkcje zmieniane razem rozdzielone między dwa pliki, z których jeden przekazuje dalej funkcje drugiego. | guidelines: coding | pytanie „Co z przykładem dobrego cięcia w wytycznych kodu the way” | czy zostawić *Good* „divided where its parts have a name of their own” obok nowej reguły |

## Out of scope

- Sama bramka rozmiaru (WAY-360) i progi produktów.
- Waga ustaleń przeglądu o budowie kodu (WAY-363) — osobne zadanie `the task on how a review reports weaknesses of the code's structure`.
- Podział `game.ts` w loop2 — osobne zadanie w `(P) Loop`.
