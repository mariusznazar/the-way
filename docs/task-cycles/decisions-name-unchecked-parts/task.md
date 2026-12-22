---
title: "the way: decyzja zapisuje tylko to, czego testy nie sprawdzają"
status: draft
created: 2026-12-22
updated: 2026-12-22
tags: [zadanie]
related: "the author's private note of the project"
---

# the way: decyzja zapisuje tylko to, czego testy nie sprawdzają

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Każda decyzja opisuje słowami, co sprawdzają jej testy, choć testy same wskazują swoją decyzję.
- W grze te opisy zajmują do jednej piątej dziennika decyzji, a co najmniej pięć razy mówiły o teście, którego nie było albo który sprawdzał mniej.
- Odczuwają to agenci, którzy w każdym większym zadaniu przepisują te opisy, recenzenci, którzy porównują je z testami, oraz Mariusz, bo za to płaci.
- Bez zmiany nic się nie zepsuje, ale dziennik dalej rośnie, a kolejne zadania i przeglądy dalej poprawiają nieaktualne opisy.

### To do

1. Pole *Verification* decyzji nie opisuje już, co sprawdzają testy (znika człon `tests:`).
   - Zostają niezmienniki (`invariants:`) i część zdań wiążących, której nie sprawdza żaden niezmiennik ani test, nazwana krótko słowami, w zwykłym zdaniu, bez nowej etykiety. Test znajduje się po linii `decision:`, jak dziś; część, której test nie ma takiej linii, uchodzi za niesprawdzoną, dopóki autor linii nie dopisze.
   - Para przykładów `complies:` / `violates:` stoi przy takiej części tylko tam, gdzie granica jest niejasna. Decyzja, której nie trzyma ani test, ani niezmiennik, dalej musi mieć parę. Istniejącej pary nie usuwa się tylko dlatego, że granica jest jasna.
   - Gdy żadnej części decyzji nie sprawdza test ani niezmiennik, wystarcza jedno stwierdzenie dla całej decyzji, bez wyliczania części.
   - `none` znaczy „bez niezmienników i bez części niesprawdzonych”, a nie „nic tego nie trzyma”. Szablon mówi to wprost.
   - Miejsca w `elements/decisions/template.md`: wzór wpisu w „Decision entry” (wiersz `- **Verification:** invariants:`), wiersz *Verification* w tabeli „Fields and their readers”, koniec sekcji „Decision or invariant” („by the clause `tests:`, the tests that hold its sentences”) oraz sekcja „Verification”: punkt „*Verification* names the tests that hold the sentences”, punkt „A pair of examples is optional”, punkt „With none of these, *Verification* is `none`” i przykład z `tests:`.
   - Pozostałe miejsca: `elements/decisions/skill/SKILL.md`, „3. Draft”, oba punkty *Verification*; WAY-12; WAY-03, bo `elements/decisions/examples.md` wskazuje ją jako jedyny wzór wpisu, a ma ona stary opis testów.
2. Krok powrotu i przegląd sprawdzają, czy każda część zdania wiążącego, którą zmiana pisze albo zmienia, ma niezmiennik, test albo stoi w decyzji jako niesprawdzona.
   - Zmianą zdania jest także samo przeredagowanie i przeniesienie zdania do nowej decyzji.
   - Tak samo sprawdza się część, której zmiana zabrała niezmiennik, choć jej zdania nie tknęła.
   - Autor kroku powrotu podaje w swoim raporcie przy każdej takiej części niezmiennik albo test, który ją trzyma, albo to, że jest niesprawdzona. Zestawienie stoi tylko w raporcie, nie w decyzji.
   - Recenzent otwiera wskazany test i sprawdza, czy naprawdę trzyma tę część.
   - Regułę stosuje każdy recenzent, w którego zakresie zmieniły się zdania decyzji, także recenzent całej zmiany. Gdy nie ma zestawienia, sam znajduje test po linii `decision:` i go otwiera. Gdy krok powrotu nic nie zapisał, wystarcza przegląd całej zmiany.
   - Recenzent całej zmiany wymienia w raporcie części, dla których nie znalazł niezmiennika, testu ani wzmianki, że są niesprawdzone. Pustą listę też pisze wprost.
   - Część, która nie ma żadnej z tych trzech rzeczy, to uwaga Important.
   - Dla części, której zmiana zabrała test albo parę przykładów, reguła WAY-419 zostaje bez zmian: samo nazwanie jej niesprawdzoną nie wystarcza. Niezmiennik, który przejął tę część, wystarcza.
   - Miejsca: `task-cycle/skill/return_step.md`, zdanie „names that test by the clause `tests:`” i ostatni akapit o raporcie kroku; `task-cycle/review/SKILL.md`, „3. Grade”, akapit „A finding that a change leaves a part of a binding sentence”, „2. Review”, punkt „Against the foundation”, i „4. Report”; `task-cycle/review/whole_change.md`, „Review of the whole change”; WAY-419.
3. Stary opis testów znika z wpisu dopiero wtedy, gdy zmiana dotyka jego zdań wiążących, pola *Verification* albo testu, który trzyma jego zdanie: tego, co test sprawdza, albo jego linii `decision:`. Samo przeniesienie albo zmiana nazwy pliku testu się nie liczy. Pozostałe wpisy czekają bez terminu.
   - Zanim autor usunie stary opis, otwiera testy decyzji i sprawdza, czy opis nie nazywa części, której żaden test nie sprawdza. Taka część przechodzi do niesprawdzonych.
   - Reszta pola zostaje.
   - Szablon mówi, że stary opis nie jest dowodem, że test istnieje.
   - Miejsca: `elements/decisions/template.md`, „Verification”; `task-cycle/skill/return_step.md`.
4. Samo nazwanie części niesprawdzoną nie oznacza wpisu jako `the cycle's`, więc nie stawia go przed człowiekiem w prośbie o scalenie. Dopisana para przykładów dalej to robi.
   - Gdy zmiana zabrała tej części test, to utrata kontroli, a nie samo stwierdzenie: obowiązuje reguła WAY-419 o utracie, a prośba pokazuje zabrany test, jak dziś w punkcie 7 (*Changed invariant tests, surfaces and Violated marks*).
   - Miejsce: `task-cycle/skill/foundation_step.md`, zdanie „a part the writer adds that its row or projected entry does not give”.

### Acceptance criteria

- Zmiana nie usuwa opisów testów z wpisów, których sama nie dotyka z innego powodu, poza WAY-03.
- Po zmianie żadna instrukcja the way nie każe pisać członu `tests:` w decyzji.
- Wpisy, które ta zmiana pisze albo zmienia, WAY-03, WAY-12 i WAY-419 także, mają już nową formę.

### Questions to settle

- Jak decyzja wymienia część, której żaden test nie sprawdza?
  - Answer: zawsze krótko słowami, a para przykładów stoi tylko tam, gdzie granica jest niejasna. Tak czytamy słowa „z parą przykładów” z notatki, od której zaczęło się zadanie; to rozstrzygnięcie doradcy dnia. Obowiązek pary zostaje przy decyzji, której nie trzyma ani test, ani niezmiennik. Gdy żadnej części nie sprawdza test, wystarcza jedno stwierdzenie dla całej decyzji.
  - Not chosen:
    - słowami i zawsze z parą przykładów — para do każdej niesprawdzonej części, więc dziennik oddaje część zysku.
    - sama para, bez nazwania części — z przykładu trzeba zgadywać, której części zdania dotyczy, więc *To do* 2 nie da się rzetelnie sprawdzić.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „obowiązek pary zostaje tam, gdzie jest dziś, czyli przy decyzji, której nie trzyma ani test, ani niezmiennik”; „wystarczy jedno stwierdzenie dla całej decyzji, bez wyliczania części”.
- Które części zdań sprawdza krok powrotu i przegląd, i jak recenzent ocenia brak?
  - Answer: każdą część zdania, którą zmiana pisze albo zmienia; brak niezmiennika, testu i wzmianki, że część jest niesprawdzona, blokuje (Important). Dla części, które straciły test albo parę, reguła zostaje jak dziś. Zestawienie części z testami stoi tylko w raporcie autora, a recenzent otwiera wskazany test.
  - Not chosen:
    - tylko utrata testu albo pary, jak dziś — nowe zdania bez testu przechodzą niezauważone, a znika opis, przy którym je dotąd łapano.
    - cała decyzja przy każdej jej zmianie — zadanie płaci za stare zaległości w zdaniach, których nie dotyka.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „Zestawienie »część → test« stoi tylko w raporcie autora, nie w decyzji. Recenzent otwiera wskazany test i sprawdza, czy naprawdę trzyma tę część, bo opisy, które znikają, bywały nieprawdziwe właśnie tu.”
- Jak długo stara i nowa forma mogą stać obok siebie?
  - Answer: bez terminu. Wpis traci opis testów, gdy zmiana dotyka jego zdań wiążących, pola *Verification* albo testu, który go trzyma. Autor najpierw przenosi do niesprawdzonych każdą część, którą stary opis nazywa, choć nie ma ona testu.
  - Not chosen:
    - jak wyżej, a do tego błąd skryptu sprawdzającego fundament, gdy opis zostaje w zmienianym wpisie — kod i testy dla przypadku, który zniknie po porządkach.
    - termin, po którym zostaje tylko nowa forma — porządki w loop2 czekają na koniec projektu 3, którego data nie jest znana, więc termin byłby zgadywany.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 a”; „przy usuwaniu starego opisu autor najpierw sprawdza, czy nie nazywa on części bez testu; taka część przechodzi na listę niesprawdzonych”.
- Kto sprawdza części zdań, gdy krok powrotu niczego nie zmienia i dlatego nie ma przeglądu?
  - Answer: każdy recenzent, który widzi zmienione zdania decyzji, także recenzent całej zmiany; gdy nie ma zestawienia, sam znajduje test po linii `decision:`. Recenzent całej zmiany wymienia w raporcie części bez testu i bez wzmianki, a pustą listę pisze wprost.
  - Not chosen:
    - krok powrotu zawsze dostaje recenzenta — dodatkowy agent najmocniejszej klasy w każdym takim zadaniu, sprawdzający to, co mógł sprawdzić przegląd całej zmiany.
    - bez zmian — w takich zadaniach zestawienie jest tylko słowem autora.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „recenzent całej zmiany wymienia w raporcie części, dla których nie znalazł testu ani wpisu na liście; pusta lista też ma być napisana wprost”.
- Czy samo nazwanie części niesprawdzoną stawia decyzję przed człowiekiem w prośbie o scalenie?
  - Answer: nie; dopisana para przykładów dalej to robi. Gdy zmiana zabrała części test, obowiązuje reguła o utracie i prośba to pokazuje.
  - Not chosen:
    - tak — prawie każda prośba, która zmienia decyzje, dostaje dodatkowe punkty do przeczytania.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „gdy dopisek dotyczy części, która miała test, a ta zmiana go zabrała, to nie jest samo stwierdzenie, tylko utrata kontroli”.
- Co znaczy `none` w polu *Verification*?
  - Answer: „bez niezmienników i bez części niesprawdzonych”, a nie „nic tego nie trzyma”; szablon mówi to wprost.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „`none` przyjęte. Szablon ma mówić, że znaczy ono »bez niezmienników i bez części niesprawdzonych«, a nie »nic tego nie trzyma«.”

## Context

- Kierunek przyjął Mariusz 2026-12-22, pod warunkiem że agenci z tych opisów nie korzystają.
- Sprawdzenie warunku: przeszukano 1887 zapisów sesji loop2 z ostatnich 30 dni i znaleziono 1511 różnych wzmianek o tym polu, w 327 zapisach.
- Przejrzana próbka to prawie wyłącznie utrzymanie: pisanie opisów, przenoszenie do nich części z par przykładów i sprawdzanie, czy zgadzają się z testami.
- Plany i doprecyzowania mają 33 wzmianki, głównie o przepisywaniu pola. Raz opis posłużył jako jeden z dwóch cytatów przy ustaleniu, czy ekran Wiedza zmienia stan gry; drugim było uzasadnienie tej samej decyzji.
- Porównywanie opisu z testami wykrywało zdania bez testu, na przykład przy D-481 (przegląd całej zmiany `specjalizacja-w-drzewach`, 10.12.2026, uwaga Important) i D-451 (`czary-maga`, 30.11.2026). Dlatego *To do* 2 musi zostać.
- Przeszukanie nie pokaże agenta, który przeczytał opis i skorzystał z niego bez wzmianki.
- Rozmiar i przykłady nieprawdziwych opisów: pozycja T-4 w sekcji H przeglądu fundamentu loop2, the author's private note of the foundation review of loop2.
- Doradca dnia przyjął 2026-12-22 w imieniu Mariusza także sześć doprecyzowań, które weszły do *To do*: WAY-03 przechodzi na nową formę; przeredagowanie i przeniesienie zdania to zmiana; część po zabranym niezmienniku sprawdza się jak nową, a niezmiennik może zastąpić test albo parę; test bez linii `decision:` się nie liczy; jasna granica nie jest powodem do usunięcia pary; przeniesienie pliku testu nie wymusza usunięcia opisu.
- Dziś opis testów ma 469 z 533 decyzji loop2 i 17 z 257 decyzji the way (loop2 na commicie `32172129`, the way na `49639a42`).
- WAY-18 stoi w szablonie przy regule o opisie testów, ale jej zdania o nim nie mówią, więc jej treść się nie zmienia.
- Po usunięciu starego opisu wpis może milczeć o części bez testu, której stary opis nie nazywał, a zmiana nie dotknęła; to koszt wyboru, żeby nie sprawdzać całej decyzji.
- Skrypt `elements/common/foundation_check.py` nie czyta opisu testów, więc jego kod się nie zmienia.
- Wpisy ze starym opisem, których dotknie zadanie o odchudzeniu instrukcji, przechodzą na nową formę dopiero przy następnej zmianie, jak każdy inny wpis.
- Zadanie idzie po the task that slimmed the cycle's instructions, bo oba zmieniają instrukcje cyklu.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Wpisy, które zadanie zmienia, stoją z pełnym brzmieniem wiążącym, a pozostałe ze zdaniem, którego dotyka.

Zadanie zmienia:

- **WAY-12** — zmiana w pierwszym akapicie: decyzja nie nazywa już testów, które trzymają jej zdania, tylko część, której nie sprawdza żaden niezmiennik ani test; para przykładów stoi przy tej części tam, gdzie granica jest niejasna. Akapity o tym, kiedy decyzja jest trzymana i co zgłasza skrypt, zostają. Pole *Verification* tego wpisu przechodzi na nową formę, a jego przykłady i *Rationale* przestają mówić, że decyzja nazywa testy słowami. Cytaty w liniach `decision:` w `elements/common/test_foundation_check.py` idą za zmienionym początkiem zdania.

  > A decision names in *Verification* the invariants derived from it, by the identifiers of their entries, where such invariants exist, and the tests that hold its sentences, by a clause that gives the parts of the sentences they hold in words and no path, no test name and no number. A test that holds a sentence of a decision carries beside it a line `decision:` that gives the number of the decision and the start of that sentence, and the decision keeps its rationale and its rejected options whole. A decision may also carry a pair of examples — a change that complies and one that violates — only for the part of its sentences that no invariant and no test checks, with which an agent compares a change with that part; the violating example is a change whose code goes against the decision while its entry stays as it is, never one that replaces the decision together with its code.
  >
  > A decision is held when its *Verification* names an invariant, when a test holds a sentence of it by a line `decision:` that names its number, or when it carries a pair of examples. The check of the foundation reports as an error a decision that a change adds, or whose binding sentences the change alters, and that nothing holds. Any other decision that nothing holds stands in a list the check prints, and the list stops no change.
  >
  > The check of the foundation reports as an error an invariant whose *Derives from* names a decision whose *Verification* does not name that invariant, where a change adds or alters either of the two entries as a whole, and its message gives the identifier to add to the *Verification* of which decision, after `invariants:`. Any other such invariant stands in the list the check prints, and the list stops no change.

- **WAY-419** — zmiana: dochodzi reguła dla części, którą zmiana pisze albo zmienia: brak niezmiennika, testu i wzmianki, że część jest niesprawdzona, to też uwaga Important. Reguła o utracie testu albo pary zostaje. Nagłówek obejmuje oba przypadki, a przykład „a part that neither the base nor the foundation step held by a test or a pair gives no such finding” zostaje tylko dla części, których zmiana nie pisze ani nie zmienia.

  > A reviewer grades as Important a finding that a change leaves a part of a binding sentence with neither a test nor a pair of examples, where the base of the change or its foundation step gave that part one of them, whatever the form of the entry: no later review can see that part broken. In this area this decision prevails over WAY-364, so that such a finding is no departure from the form of the entry's template, though the template leaves a pair of examples optional.

- **WAY-03** — zmiana tylko w polu *Verification*, które przechodzi na nową formę; zdania wiążące zostają. „A change that alters an invariant test, or a test that holds a sentence of a decision by a line `decision:`, names that test in its request, so that the agent reviewing the change and the human merging it see it.”

Zadanie dotyka, a nie zmienia:

- **WAY-02:** „The one reference that carries more than the identifier is the line `decision:` of a test that holds a sentence of a decision: it gives the number and, in straight double quotation marks, the start of that sentence”
- **WAY-05:** „A field stays in the template only while someone or something reads it, and what a decision forces on later work stands in a binding sentence or a field, never in prose.”
- **WAY-11:** „an agent compares with the code the foundation entries the change writes or changes, those its task names and those the search of the foundation found, and the part map of the parts the task touched, and corrects in the same change whatever no longer matches.”
- **WAY-18:** „A link between entries is written at one end only; the one exception is a decision's invariants, which its *Verification* names while each of them names the decision in *Derives from*.”
- **WAY-22:** „A rule that records a choice is a decision, and what of it a commit can make false is written as an invariant derived from it, unless a test holds that sentence by a line `decision:`, in which case the decision gets no derived invariant for it”
- **WAY-114:** „an entry that is marked as the cycle's because of a pair of examples its writer added has that pair there word for word under it.”
- **WAY-364:** „A reviewer grades as Minor a finding that a foundation entry departs from the form of its template, where the entry's content agrees with the code, unless the finding cites a sentence a reader would read wrongly through the departure; a finding that cites such a sentence is graded as any other.”

## Settlements to record

Candidates: 8 shown, 8 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Decyzja nie opisuje, co sprawdzają jej testy; test znajduje się po linii `decision:`. | sentence of WAY-12 | *To do* 1; kierunek przyjęty przez Mariusza 2026-12-22 | czy skrócić opis testów, zamiast go usunąć |
| 2 | Decyzja nazywa krótko słowami część, której nie sprawdza żaden niezmiennik ani test, a parę przykładów daje tam, gdzie granica jest niejasna; decyzja, której nie trzyma ani test, ani niezmiennik, dalej musi mieć parę. | sentence of WAY-12 | pytanie „Jak decyzja wymienia część, której żaden test nie sprawdza?” | czy para jest obowiązkowa przy każdej takiej części |
| 3 | Część zdania, którą zmiana pisze albo zmienia, bez niezmiennika, testu i wzmianki, że jest niesprawdzona, to uwaga Important. | sentence of WAY-419 | pytanie „Które części zdań sprawdza krok powrotu i przegląd, i jak recenzent ocenia brak?” | czy taki brak blokuje i czy sprawdzać także zdania nietknięte |
| 4 | Zestawienie części zdań z testami stoi tylko w raporcie autora kroku powrotu, a recenzent otwiera wskazany test. | skill or instruction file: `task-cycle/skill/return_step.md`, `task-cycle/review/SKILL.md` | pytanie „Które części zdań sprawdza krok powrotu i przegląd, i jak recenzent ocenia brak?” | gdzie stoi zestawienie i czy recenzent wierzy mu na słowo |
| 5 | Stary opis testów znika z wpisu, gdy zmiana dotyka jego zdań wiążących, pola *Verification* albo testu, który go trzyma; pozostałe wpisy czekają bez terminu. | skill or instruction file: `elements/decisions/template.md` | pytanie „Jak długo stara i nowa forma mogą stać obok siebie?” | czy przepisać od razu wszystkie wpisy the way |
| 6 | `none` w *Verification* znaczy „bez niezmienników i bez części niesprawdzonych”. | skill or instruction file: `elements/decisions/template.md` | pytanie „Co znaczy `none` w polu *Verification*?” | co wpisać, gdy testy trzymają całą decyzję |
| 7 | Samo nazwanie części niesprawdzoną nie stawia wpisu przed człowiekiem w prośbie o scalenie; dopisana para i zabrany test dalej to robią. | skill or instruction file: `task-cycle/skill/foundation_step.md` | pytanie „Czy samo nazwanie części niesprawdzoną stawia decyzję przed człowiekiem w prośbie o scalenie?” | czy każdy wpis z takim dopiskiem trafia do spraw dla człowieka |
| 8 | Części zmienionych zdań sprawdza każdy recenzent, także bez zestawienia autora, a recenzent całej zmiany wymienia w raporcie części bez testu i bez wzmianki albo pisze, że ich nie ma. | skill or instruction file: `task-cycle/review/SKILL.md`, `task-cycle/review/whole_change.md` | pytanie „Kto sprawdza części zdań, gdy krok powrotu niczego nie zmienia i dlatego nie ma przeglądu?” | czy dodać recenzenta do kroku powrotu bez zapisów |

## Out of scope

- Porządki w dzienniku loop2: osobne zadanie, dopiero po projekcie 3, żeby nie zderzyć się z jego zadaniami.
- Usunięcie opisów testów z tych decyzji the way, których zmiana nie dotyka z innego powodu, poza WAY-03.
