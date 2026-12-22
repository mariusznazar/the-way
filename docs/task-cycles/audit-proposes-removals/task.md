---
title: "the way: audyt procesu proponuje czynności cyklu do usunięcia"
status: draft
created: 2026-12-22T12:22
updated: 2026-12-22
tags: [zadanie]
related: "the project note in the author's vault"
---

## Po co to

- **Jak jest dziś:** the way każe agentom w każdym zadaniu wykonać coraz więcej czynności. Każda powstała z jakiegoś powodu, ale nikt później nie sprawdza, czy jeszcze coś daje. Od końca odchudzania w październiku instrukcje cyklu urosły z 90 do 289 KB, a żadne z 27 scaleń od 20.11 ich nie zmniejszyło.
- **Kto to odczuwa:** agenci, którzy w każdym zadaniu czytają te instrukcje i wykonują te kroki, a Mariusz płaci za to czasem i limitem.
- **Co jeśli nic:** dziś nic się nie psuje i nie ma pomiaru, że cykl działa przez to gorzej. Instrukcji nic jednak nie zmniejsza, więc następne odchudzanie znów będzie dużym, osobnym projektem.


# the way: audyt procesu proponuje czynności cyklu do usunięcia

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- The way każe agentom w każdym cyklu zadania wykonać coraz więcej czynności, a żaden krok procesu nie sprawdza, czy któraś z nich jeszcze coś daje.
- Płacą za to agenci, którzy w każdym zadaniu czytają te instrukcje i wykonują te kroki, a Mariusz czasem i limitem.
- Cotygodniowy audyt procesu pokazuje, co wróciło po poprawce, co czeka i co pokazuje każda wersja procesu; niczego nie proponuje usunąć.
- Audyt ma też instrukcję, której nie da się wykonać: „Then read `count-latest.md` whole” przy pliku o wielkości 1,17 MB.

### To do

Wszystkie punkty zmieniają `process-audit/SKILL.md`; żaden nie dokłada kodu.

1. Sekcja „3. Put the matters before the human”: po czterech dzisiejszych sprawach dochodzi piąta. Audyt sprawdza, które czynności cyklu od poprzedniego audytu nic nie dały albo głównie dawały fałszywe alarmy, i proponuje człowiekowi najwyżej trzy do usunięcia, te o największym opisie w instrukcjach. Gdy pasuje więcej, podaje tylko liczbę pozostałych („pasowało jeszcze n”), bez ich wymieniania. „Żadna” jest pełnoprawnym wynikiem. Czynność to jedna rzecz, którą the way każe agentom zrobić w każdym cyklu zadania albo w każdym, w którym zachodzi jej warunek, razem z jej opisem w instrukcjach i skryptem, jeśli go ma.
2. Wynik czynności audyt bierze z zapisów cykli (`cycle.md` w historii gita, ostatnia kopia według sekcji *Cycles* liczenia) i czyta w nich tylko pola, w których czynność zostawia wynik, takie jak *Strongest class*, *Review rounds*, *Slices*, *Verification*, *Return step* i *Process remarks on the-way*. Fałszywy alarm to zgłoszenie czynności, które według zapisu cyklu albo rejestru problemów okazało się bezpodstawne. Przy każdej liczbie podaje cykle, z których ją wziął.
3. Kandydatów audyt wybiera z cykli od poprzedniego audytu. Zanim zaproponuje kandydata, sprawdza jego ostatnie 30 wykonań, także we wcześniejszych cyklach, których wersja the way miała tę czynność: propozycja jest tylko wtedy, gdy czynność wykonano co najmniej 30 razy i w ostatnich 30 nic nie dała albo głównie dawała fałszywe alarmy. Starsze trafienia nie skreślają, ale stoją w pozycji, obok liczb od poprzedniego audytu i z 30 wykonań. Próg 30 stoi w skillu w jednym miejscu, jako wartość początkowa, przyjęta, nie zmierzona.
4. Audyt proponuje tylko czynność, która sama zostawia wynik w zapisie cyklu, i tylko wtedy, gdy powrót błędu, przed którym chroni, byłoby widać gdzie indziej: w innym sprawdzeniu, w przeglądzie, w rejestrze albo u człowieka. Tym innym miejscem nie może być czynność proponowana na tym samym audycie ani już usunięta. Błąd ustala z decyzji albo z historii zmiany, która dodała czynność. Gdy błąd wróciłby po cichu albo nie da się go ustalić, propozycji nie ma.
5. Pozycja mówi, ile razy czynność wykonano, co z niej wynikło, ile zajmuje jej opis (KB instrukcji i linie skryptu), przed jakim błędem chroni, gdzie ten błąd by się pokazał i co by kosztował, a gdy czynności wymaga decyzja fundamentu, nazywa tę decyzję. Kończy się pytaniem, na które wystarczy „tak” albo „nie”. Propozycje idą do tego samego krytyka, który czyta pozostałe rekomendacje audytu.
6. Piąta sprawa kończy się jednym zdaniem o tym, czego audyt nie umie ocenić: które czynności nic nie dały, ale odpadły, bo ich błąd wróciłby po cichu, nie da się go ustalić albo nie mają jeszcze 30 wykonań. To informacja, nie propozycja i nie pytanie.
7. Sekcja „4. Write the result”: przy „tak” notatka audytu zapisuje błąd, przed którym czynność chroniła; przy „nie” zapisuje powód człowieka, jeśli go podał. Kolejny audyt przegląda wszystkie wcześniejsze notatki audytu pod tym kątem: sprawdza w instrukcjach, czy czynność już zniknęła, a w rejestrze, czy błąd wrócił po usunięciu, i mówi o tym człowiekowi, a czynność zostawioną proponuje znowu tylko wtedy, gdy się zmieniła, zaczęła dawać fałszywe alarmy albo powód człowieka przestał obowiązywać.
8. Sekcja „2. Get the latest count”, zdanie „Then read `count-latest.md` whole.”: sesja czyta spis sekcji, a potem do każdej sprawy tylko sekcje, z których ta sprawa korzysta. Z serii w *Process versions* i *Measure versions* czyta i pokazuje te, które dostały cykl od poprzedniego audytu: obraz serii, wiersze wersji, na których szły nowe cykle, i porównania dla spraw poprawionych od poprzedniego audytu. Pozostałe serie nazywa jednym zdaniem.
9. Zdania skilla, które po punktach 1–8 przestają być prawdą, zmieniają się razem z nimi: opis w nagłówku i wstęp (co audyt pokazuje), „Show each as the rows of the count quoted word for word” (piąta sprawa cytuje zapisy cykli), „The recommendation rests on what the rows show as broken, never on how often the issue came back” razem ze zdaniem wcześniej o tym, co wiersze pokazują jako zepsute albo nieaktualne (propozycja usunięcia opiera się na liczbie wykonań bez wyniku, a krytyk dostaje te same reguły; dla spraw z rejestru reguła zostaje), „Read the newest earlier note […] only to see which matters” (punkt 7) i nakazy cytowania każdej serii w punkcie „What each version of the process shows” (punkt 8). Po zmianie opisu w nagłówku punkty wejścia skilla generuje `python -B agent-instructions/skill_entry_points.py --write`.

### Acceptance criteria

- Zmiana jest krótka: zastępuje zdania, które przestają obowiązywać, zamiast dopisywać obok nich wyjątki.
- Tekst, który skill każe pokazać człowiekowi, mówi o czynności, nie o mechanizmie.

### Questions to settle

- Skąd audyt bierze to, co dała czynność?
  - Answer: agent sesji audytu czyta wybrane pola zapisów cykli i rejestr problemów, a przy każdej liczbie podaje cykle; pierwsza wersja bez nowego kodu.
  - Not chosen:
    - nowa tabela czynności w skrypcie liczącym — nowy kod i testy, a pola są pisane swobodnym tekstem, więc wiele wartości wyjdzie `unknown`; wraca, jeśli liczenie z tekstu okaże się zawodne.
    - wynik każdej czynności zapisywany przez cykl w stałej formie — dokłada czynność do każdego cyklu, czyli robi to, co zadanie ma zmniejszać.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „pierwsza wersja bez nowego kodu. Do skryptu wrócimy, jeśli liczenie z tekstu okaże się zawodne.”
- Z jakiego okresu liczy?
  - Answer: kandydatów wybiera od poprzedniego audytu, a przed propozycją sprawdza też wcześniejsze cykle z tą czynnością i podaje obie liczby; ile wykonań wstecz, mówi następne pytanie.
  - Not chosen:
    - tylko od poprzedniego audytu — kilkanaście cykli bez trafienia to słaby dowód dla czynności, która trafia raz na 30.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 b”.
- Czy audyt może zaproponować czynność, która od poprzedniego audytu nic nie dała, ale wcześniej coś złapała?
  - Answer: tak, gdy wykonano ją co najmniej 30 razy i w ostatnich 30 wykonaniach nic nie dała albo głównie dawała fałszywe alarmy; starsze trafienia stoją w pozycji.
  - Not chosen:
    - każde wcześniejsze trafienie skreśla — czynność, która raz coś złapała, zostaje na zawsze.
    - wcześniejsze trafienie nie skreśla, tylko stoi w pozycji — co tydzień mogą wracać pożyteczne czynności, które akurat nic nie złapały.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 c”; „próg 30 zapisz jako wartość początkową, przyjętą, nie zmierzoną, w jednym miejscu, żeby zmiana była poprawką jednej liczby. Czynność, która nie ma jeszcze 30 wykonań, wchodzi do tego samego zdania „czego audyt nie umie ocenić”.”
- Które trzy czynności audyt pokazuje, gdy pasuje więcej?
  - Answer: te o największym opisie w instrukcjach; o pozostałych podaje tylko liczbę.
  - Not chosen:
    - te, których błąd byłby najtańszy — na początek pójdą drobiazgi, a taki koszt często da się tylko opisać słowami.
    - wybór agenta z jednym zdaniem powodu — wybór co tydzień może być inny.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „celem jest mniej do czytania, więc największy opis pierwszy. Dodaj, że audyt podaje liczbę pozostałych („pasowało jeszcze n”), bez ich wymieniania.”
- Jak audyt odróżnia „nic nie wykryła” od „zapobiegła”?
  - Answer: proponuje tylko czynność z własnym zapisanym wynikiem, której błąd po powrocie byłoby widać gdzie indziej; na końcu sprawy jednym zdaniem mówi, czego nie umie ocenić.
  - Not chosen:
    - propozycja każdej czynności bez wyniku, z samym opisem ryzyka — człowiek dostaje pytania, których nie da się rozstrzygnąć z danych.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 a z dodatkiem”; „audyt kończy tę sprawę jednym zdaniem o tym, czego nie umie ocenić, czyli które czynności nic nie dały w całym okresie, ale odpadły, bo ich błąd wróciłby po cichu (np. próba modelu, 39 razy bez trafienia). To informacja, nie propozycja i nie pytanie. Bez niej wynik „żadna” wyglądałby tak, jakby nie było czego usuwać.”
- Co się dzieje po odpowiedzi człowieka?
  - Answer: po „nie” czynność wraca tylko z nowym faktem, a notatka zapisuje powód człowieka; po „tak” notatka zapisuje błąd, a kolejne audyty sprawdzają, czy wrócił.
  - Not chosen:
    - bez pamięci — co tydzień mogą wracać te same pozycje, a powrotu błędu nikt celowo nie szuka.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „4 a”; „przy „nie” notatka zapisuje też powód Mariusza, jeśli go podał. Wtedy następny audyt widzi, czy powód dalej obowiązuje, i słaby punkt znika.”
- Jak sesja czyta liczenie, które jest za duże, żeby przeczytać je w całości?
  - Answer: spis sekcji, potem do każdej sprawy tylko jej sekcje; z serii tylko te, które dostały cykl od poprzedniego audytu.
  - Not chosen:
    - samo „czytaj po sekcjach”, bez zmiany zakresu pokazywania — czwarta sprawa audytu nadal wymaga ponad 600 KB.
    - zmniejszenie pliku w skrypcie liczącym — osobna zmiana kodu i testów; przy czytaniu wybiórczym rozmiar pliku nie przeszkadza, więc osobnego zadania nie ma.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „5 a”; „jeśli sesja czyta tylko sekcje i serie z nowymi cyklami, rozmiar pliku przestaje przeszkadzać, więc osobnego zadania na c nie zakładamy.”

## Context

- Decyzja Mariusza z 2026-12-22, w rozmowie o analizie frameworka Adama („brzmi sensownie, tak zróbmy”): audyt przy każdym przebiegu sprawdza, które czynności cyklu od poprzedniego audytu nic nie dały albo głównie dawały fałszywe alarmy, i proponuje najwyżej trzy do usunięcia. O każdej decyduje Mariusz, a po „tak” powstaje zwykłe zadanie w the way.
- Znaczenie słowa „czynność” podaje punkt 1 *To do*. Mariusz nie zrozumiał słowa „mechanizm”, więc teksty dla niego go nie używają.
- Od końca odchudzania 27.10 instrukcje cyklu (`task-cycle`) urosły z 90 do 289 KB, a żadne z 27 scaleń od 20.11 ich nie zmniejszyło. Nie ma pomiaru, że cykl działa przez to gorzej.
- Zasada, którą to zadanie wykonuje, już stoi w `instruction-files/judging.md`, sekcja „Mechanisms that clean up”: „A loop that can only add reproduces accretion; withdrawing is an equal outcome of it.”
- Ten sam plik, sekcja „When to remove a rule”, mówi: „A long absence of the mistake does not prove the rule is unnecessary — it may mean the rule works.”
- Pomiar z doprecyzowania, 2026-12-22, na zapisach cykli w historii gita: zapis cyklu mówi wprost, co dała część czynności. W 39 cyklach od 28.11 próba najmocniejszego modelu 39 razy dała ten sam model, o który proszono, a przegląd kroku powrotnego przeszedł 18 razy i 7 razy znalazł coś blokującego.
- Od audytu z 12.12 przybyło 13 cykli (6 loop2, 7 the-way).
- W liczeniu z 19.12 sekcja *Measure versions* ma 619 KB z 1,17 MB. Audyt z 12.12 zapisał: „przy tym rozmiarze to nie działa”.
- Równolegle idzie zmiana https://github.com/mariusznazar/the-way/pull/180, która dodaje `guidelines/prose.md`, zasady pisania tekstu the way; po jej scaleniu obowiązują też tekst tej zmiany.
- Odrzucone wcześniej: limit wielkości instrukcji (limit Adama dotyczy jednego przebiegu, a u nas liczy się liczba instrukcji naraz, nie długość pliku) i druga poprawka po przeglądzie, zanim cykl stanie („zostawmy tak jak jest”, Mariusz, 2026-12-22).
- Źródło: analiza frameworka Adama, przypadek 1, notatka z tą analizą w prywatnych notatkach autora.

## Questions carried to cycle

- Czy zdanie WAY-339 „The audit shows each series as an image of all its cycles” wiąże też sesję audytu, czy tylko liczenie? Jeśli także sesję, cykl zmienia to zdanie zgodnie z punktem 8 *To do*: sesja pokazuje serie, które dostały cykl od poprzedniego audytu, a pozostałe nazywa jednym zdaniem. Zgoda na tę zmianę jest (doradca dnia w imieniu Mariusza, 2026-12-22: „Zgoda na tę zmianę już jest, więc cykl nie musi na tym stawać”).

## Human actions

none

## Decisions in play

Zadanie nie zmienia żadnej z tych decyzji, z jednym możliwym wyjątkiem: WAY-339, jak mówi *Questions carried to cycle*.

- WAY-330: „the audit reads the register that a key of the user's locations file names and gives no problem a class, a weight or a cost of an occurrence itself.” Audyt czyta zapisy cykli po wynik czynności, ale uwagom z nich nie nadaje klasy, wagi ani kosztu.
- WAY-339: „The audit shows each series as an image of all its cycles […] and, inside it, as a comparison before and after a change”. Liczenie dalej daje to dla każdej serii; punkt 8 *To do* wybiera, które z nich sesja czyta i pokazuje. Zmiana, jeśli zdanie wiąże też sesję: sesja pokazuje serie z nowym cyklem od poprzedniego audytu, pozostałe nazywa jednym zdaniem.
- WAY-120: „The recommendations that the audit of the process puts before the human are a completed set for collective human review, though the human sees them one at a time: once every matter that will carry a recommendation is prepared, one critic reads them all, before the first is shown.” Obejmuje też propozycje usunięcia.
- WAY-113: „a decision question gives the available ways, the cost of each, a recommendation and the weak point of the way recommended.” Pytanie „tak” albo „nie” ma dwie drogi, usunąć i zostawić; słabym punktem usunięcia jest błąd, który może wrócić.

## Settlements to record

Candidates: 6 shown, 6 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Audyt procesu przy każdym przebiegu proponuje człowiekowi najwyżej trzy czynności cyklu do usunięcia, i tylko takie, które same zostawiają wynik w zapisie cyklu, a powrót błędu, przed którym chronią, byłoby widać gdzie indziej. | decision | decyzja Mariusza z 2026-12-22 (*Context*) i pytanie „Jak audyt odróżnia „nic nie wykryła” od „zapobiegła”?” | czy wolno zaproponować usunięcie zabezpieczenia, którego brak zawiódłby po cichu |
| 2 | Wynik czynności audyt czyta z zapisów cykli i z rejestru problemów; cykl nie zapisuje w tym celu niczego nowego, a skrypt liczący go nie liczy. | decision (ta sama co wiersz 1) | pytanie „Skąd audyt bierze to, co dała czynność?” | czy dodać tabelę do skryptu albo pole do zapisu cyklu |
| 3 | Kandydatów audyt wybiera od poprzedniego audytu, a przed propozycją sprawdza ich ostatnie 30 wykonań; próg 30 jest przyjęty, nie zmierzony, i stoi w jednym miejscu; na końcu jednym zdaniem mówi, których czynności nie umie ocenić. | skill or instruction file: `process-audit/SKILL.md` | pytania „Z jakiego okresu liczy?”, „Czy audyt może zaproponować czynność, która od poprzedniego audytu nic nie dała, ale wcześniej coś złapała?” i „Jak audyt odróżnia „nic nie wykryła” od „zapobiegła”?” | czy kilkanaście cykli wystarcza za dowód i czy milczeć o czynnościach, które odpadły |
| 4 | Czynność zostawiona przez człowieka wraca tylko z nowym faktem, a po usunięciu kolejne audyty sprawdzają, czy jej błąd wrócił. | skill or instruction file: `process-audit/SKILL.md` | pytanie „Co się dzieje po odpowiedzi człowieka?” | czy co tydzień proponować to samo i kto szuka powrotu błędu |
| 5 | Sesja audytu czyta do każdej sprawy tylko jej sekcje liczenia, a z serii tylko te, które dostały cykl od poprzedniego audytu. | skill or instruction file: `process-audit/SKILL.md` | pytanie „Jak sesja czyta liczenie, które jest za duże, żeby przeczytać je w całości?” | czy zmniejszać plik w skrypcie, czy dalej pokazywać każdą serię |
| 6 | Gdy pasuje więcej niż trzy czynności, audyt pokazuje te o największym opisie, a o pozostałych podaje tylko liczbę. | skill or instruction file: `process-audit/SKILL.md` | pytanie „Które trzy czynności audyt pokazuje, gdy pasuje więcej?” | według czego wybrać trzy i czy wspominać o reszcie |

## Out of scope

- Zmiana skryptu liczącego `process-audit/audit_count.py` i formy zapisu cyklu.
- Usunięcie którejkolwiek czynności cyklu: robi to osobne zadanie po „tak” na audycie.
