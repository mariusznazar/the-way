---
title: "the way: poprawić zamykanie projektu po pierwszym użyciu"
status: draft
created: 2026-12-22
updated: 2026-12-23
tags: [zadanie]
related: "the note of the project this task belongs to"
---

# the way: poprawić zamykanie projektu po pierwszym użyciu

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Skrypt, który ma mówić, które zadania planu projektu są już scalone, nie potwierdza żadnego z 33 zadań zrobionych w projektach 2, 3 i 4 gry loop2 (25 + 3 + 5; pomiar na głównej gałęzi loop2, 2026-12-23).
- Agent prowadzący projekt sprawdza więc każde scalenie ręcznie na początku każdej sesji i przy zamykaniu, a plan pokazuje nieaktualny stan.
- Zamykanie projektu nie pyta, co z zakresu dowieziono tylko w części ani czy projekt spełnił swój cel. Projekt 2 dał 29 map przy „około trzydziestu” i nic tego nie zapisało.
- Zamykanie pyta o miejsce porzuconego zadania, nie sprawdzając, czy następny projekt już o nim rozstrzygnął, i nie mówi, ile kosztuje dopisanie go do zatwierdzonej definicji.

### To do

1. Skrypt stanu planu (`project-level/plan_state.py`) wiąże zapis cyklu z zadaniem po nazwie pliku planu i nazwie zadania, gdy linia `Task source:` zapisu nie podaje ścieżki bezwzględnej, a kolumna *Document* planu nie wskazuje zamrożonej kopii zadania.
   - Nazwy bierze z linii `Task relation:` zapisu i `Project relation:` zamrożonej kopii zadania. Z `Task relation:` czyta je w dwóch formach: `plan item: <plan> — <zadanie>` i `plan item — <plan> (…), item <n> <zadanie>`. Przy każdej innej formie, także samym `plan item`, rozstrzyga kopia.
   - Bez zamrożonej kopii w zapisie zadanie zostaje niepotwierdzone, jak dziś.
   - Zapis ze ścieżką bezwzględną i plan z linkiem do zamrożonej kopii działają jak dziś, poza punktami 3 i 4.
2. Skrypt znajduje zamrożoną kopię także wtedy, gdy tabela *Artifacts* zapisu podaje ją od katalogu repozytorium: `.runs/task-cycles/<zadanie>/<plik>` albo `docs/task-cycles/<zadanie>/<plik>`. Szuka jej wyłącznie w katalogu i w commicie tego zapisu.
3. Zapis zadania o tej samej nazwie z innego planu nie jest ani śladem tego zadania, ani sprzecznością.
   - Zapis należy do innego planu, gdy nazwy planu w zapisie i w kopii są zgodne ze sobą, a wskazują inny plik planu. Gdy `Task relation:` nie podaje planu w żadnej z dwóch form z punktu 1, rozstrzyga kopia.
   - Skrypt nie wypisuje o takim zapisie nic, a gdy innego zapisu nie ma, mówi to samo co przy zadaniu bez śladu cyklu. Dotyczy to także planu z linkiem do zamrożonej kopii, gdzie dziś wcześniejsze porównanie treści dałoby sprzeczność.
   - Sprzecznością, jak dziś, zostają: zapis i kopia, które przeczą sobie nawzajem, oraz zapis, którego ścieżka bezwzględna wskazuje dokument tego zadania, a kopia inny plan.
4. Skrypt nigdy nie zgaduje: gdy do zadania pasuje więcej niż jeden zapis albo nie da się ustalić planu, zostawia zadanie niepotwierdzone (`unchecked`) i mówi dlaczego.
   - „Więcej niż jeden zapis” to dwa pliki zapisu w tym samym katalogu i commicie. Kolejne wersje tego samego zapisu w historii to jeden zapis.
   - Niepewny jest wtedy ten jeden commit, jak dziś: skrypt wypisuje przy nim powód, a inny commit z jednym pewnym zapisem nadal potwierdza zadanie.
5. Teksty, które mówią, że oczyszczonego zapisu nie da się powiązać, dopóki plan nie wskazuje zamrożonej kopii, mówią to, co robi skrypt po zmianie.
   - Miejsca: *Rationale* WAY-308 od „reads it with one loss” do „it fails closed and proposes nothing it cannot prove” i słowa „the reader's loss above”, gdzie dawną stratę zastępuje słaba strona nazwana w *Context*; `task-cycle/skill/SKILL.md`, „The record before it is committed”, punkt zaczynający się od „the line `Task source:` is cleaned like any other”; `task-cycle/record_template.md`, opis pola `Task source:`.
6. W podglądzie zamknięcia (`project-level/lead/skill/closure.md`) agent zadaje jedno krótkie pytanie: które pozycje zakresu dowieziono tylko w części i które miary z sekcji `Success` definicji są już znane.
   - Odpowiedź „jeszcze nie wiadomo” wystarcza. Agent nie zbiera dowodów i sam niczego nie ocenia.
   - Odpowiedź stoi słowami człowieka w dwóch nowych podpunktach wpisu zamknięcia w dzienniku planu: `delivered in part:` i `success:`. Podpunkt, do którego człowiek nic nie podał, ma `none`.
   - `delivered in part:` ma osobną linię na każdą pozycję zakresu, z jej numerem i treścią, jak dziś `not delivered:`, i ze słowami człowieka. `success:` to jedna linia ze słowami człowieka o wszystkich miarach.
   - Pozycja dowieziona w części stoi tylko w `delivered in part:`, nie w `not delivered:`. Gdy nie wymienia jej żadne zrobione zadanie planu, wpis mówi przy niej, że podał to człowiek, a plan nie ma dla niej zrobionego zadania.
   - Wpis ma wtedy sześć podpunktów zamiast czterech. Sekcja 8 `closure.md`, zdanie „the closing item alone says so”, obejmuje także pozycje dowiezione w części.
7. Zanim agent zapyta o miejsce porzuconego zadania, sprawdza, czy następny projekt już o nim rozstrzygnął.
   - Czyta notatkę, definicję i plan następnego projektu, te z nich, które istnieją, a gdy plan przypisuje pytanie o to zadanie któremuś ze swoich zadań, także dokument tamtego zadania. Gdy z miejsca projektów nie wynika, który projekt jest następny, pyta człowieka. Gdy następnego projektu nie ma, nie ma czego sprawdzać.
   - Znalezione rozstrzygnięcie pokazuje z cytatem i miejscem przy pytaniu. Wybór zostaje przy człowieku.
   - Gdy pytanie stoi tam bez odpowiedzi albo agent nic nie znalazł, mówi to jednym zdaniem, z miejscem otwartego pytania.
8. Gdy notatka następnego projektu, do której miałaby trafić sekcja o porzuconym zadaniu, jest definicją z linią `Status:` mówiącą `approved`, agent mówi przy pytaniu, że dopisek zmienia odcisk definicji i wymaga jej ponownego zatwierdzenia i ponownego sprawdzenia planu, i poleca osobne zadanie. Wybór zostaje przy człowieku. Inna notatka i definicja przed zatwierdzeniem ostrzeżenia nie potrzebują.
   - Gdy człowiek mimo to wybierze dopisek, sekcja staje przed `## Approval record`, pod nagłówkiem `###`, bo `project-level/readiness_check.py` nie dopuszcza innych nagłówków `##` ani dodatkowych linii w zapisie zatwierdzenia.
9. `closure.md` nazywa decyzje, na których stoi, przy zdaniach, które niosą ich wybór: WAY-411, WAY-412, WAY-413, WAY-414 i WAY-415 — te z nich, które przy starcie cyklu są w dzienniku decyzji.

### Acceptance criteria

- Skrypt potwierdza wszystkie zadania o stanie `done` z planów projektów 2, 3 i 4 loop2 w brzmieniu z 2026-12-23: 33 z 33. Każde potwierdzenie zgadza się z ręcznym sprawdzeniem, czyli wskazany zapis należy do tego zadania i tego planu, a prośba o scalenie tego zadania jest scalona.
- Pomiar idzie na kopiach planów i definicji poza repozytorium i poza notatkami, bo skrypt nie czyta historii dla planu zamkniętego (projekt 2) i odrzuca plan o nieaktualnym odcisku definicji (projekt 4). W kopiach zmienia się tylko linia `Status:` planu 2 oraz odcisk projektu 4: w planie i w zapisie zatwierdzenia definicji. Oryginałów cykl nie zmienia.
- Zadanie `samouczek` w planie projektu 2 i w planie projektu 4 jest wiązane każde z własnym zapisem, bez sprzeczności.

### Questions to settle

- Po czym skrypt ma poznać, że zapis cyklu należy do zadania z planu?
  - Answer: po nazwie pliku planu i nazwie zadania. Gdy do zadania pasuje więcej niż jeden zapis albo nie da się ustalić planu, skrypt zostawia zadanie niepotwierdzone i mówi dlaczego; nigdy nie zgaduje.
  - Not chosen:
    - link do zamrożonej kopii wstawiany do planu po każdym scaleniu — dodatkowa czynność po każdym scaleniu, plan traci link do notatki zadania, a nowo scalonego zadania skrypt nadal sam nie rozpozna
    - zostaje, jak jest — ręczne sprawdzanie każdego scalenia w każdej sesji prowadzącej projekt
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, „1 a”; „gdy do zadania pasuje więcej niż jeden zapis albo nie da się ustalić planu, skrypt zostawia zadanie niepotwierdzone i mówi dlaczego; nigdy nie zgaduje. Kryterium przyjęcia: 33 z 33 na dzisiejszych planach loop2, a każde potwierdzenie zgodne z ręcznym sprawdzeniem.”
- Czy zamykanie ma pytać o rzeczy dowiezione w części i o miary sukcesu, i gdzie zapisać odpowiedź?
  - Answer: jedno krótkie pytanie w podglądzie, bez zbierania dowodów; odpowiedź słowami człowieka w dwóch nowych podpunktach wpisu zamknięcia.
  - Not chosen:
    - to samo pytanie bez zapisu — odpowiedź ginie z rozmową, autor następnego projektu jej nie zobaczy
    - nie pytać — braki widać tylko wtedy, gdy ktoś sam je zauważy
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, „2 a”; „pytanie jest jedno i krótkie, bez zbierania dowodów, jak piszesz. Odpowiedź człowieka agent zapisuje jego słowami.”
- Czy pozycję zakresu wycofaną z definicji podpisywać „wycofana”?
  - Answer: nie.
  - Not chosen:
    - podpisywać — reguła rozpoznawania wycofania dla jednego przypadku, którego projekty 3 i 4 nie mają
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, „3 a”
- Czy przed pytaniem o miejsce porzuconego zadania sprawdzić, czy następny projekt już o nim rozstrzygnął?
  - Answer: tak, w definicji i planie następnego projektu oraz w dokumencie zadania, do którego plan przypisał pytanie; wybór zostaje przy człowieku.
  - Not chosen:
    - nie sprawdzać — człowiek rozstrzyga drugi raz i może sobie zaprzeczyć
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, „4 a”
- Czy ostrzegać, gdy porzucone zadanie miałoby trafić do zatwierdzonej definicji?
  - Answer: tak, przy pytaniu, z poleceniem osobnego zadania; wybór zostaje przy człowieku.
  - Not chosen:
    - nie ostrzegać — człowiek wybiera dopisek, nie znając jego ceny
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, „5 a”
- Co agent mówi, gdy następny projekt ma to pytanie bez odpowiedzi albo nic o zadaniu nie ma?
  - Answer: mówi to jednym zdaniem, z miejscem otwartego pytania.
  - Not chosen:
    - milczy — człowiek nie wie, że następny projekt już przejął sprawę ani czy sprawdzenie w ogóle było
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, druga tura pytań, „1 a”
- Gdzie we wpisie zamknięcia stoi pozycja, którą człowiek podaje jako dowiezioną w części, a której według planu nie dowiozło żadne zrobione zadanie?
  - Answer: tylko na liście „dowiezione w części”, ze słowami człowieka i z informacją, że podał to człowiek, a plan nie ma dla niej zrobionego zadania.
  - Not chosen:
    - na liście niedowiezionych, z dopisanymi słowami człowieka — następny projekt może wziąć ją za nietkniętą i zrobić od nowa
    - na obu listach — jedna pozycja liczona dwa razy
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, druga tura pytań, „2 a”; „wpis mówi przy tej pozycji, że podał to człowiek, a plan nie ma dla niej zrobionego zadania.”
- Jak zapisać odpowiedź o miarach sukcesu?
  - Answer: jedną linią, słowami człowieka o wszystkich miarach.
  - Not chosen:
    - osobna linia na każdą miarę — przy „jeszcze nie wiadomo” kilka takich samych linii i nacisk, żeby ocenić każdą
  - Source: doradca dnia w imieniu Mariusza, 2026-12-23, druga tura pytań, „3 a”

## Context

- Numery, cytaty i pomiar dotyczą the way na commicie `6f52d5af` (gałąź `foundations`).
- **Do porównania przed startem.** Wcześniej wchodzą inne gotowe zadania the way. Cykl porównuje `6f52d5af` ze swoim commitem startowym (`git diff 6f52d5af..<start> -- <pliki>`) i poprawia w tym dokumencie cytaty i miejsca, które się rozjechały:
  - another task's note in the author's backlog: pole *Verification* w WAY-153, WAY-308 i WAY-412 pisać w formie, którą wprowadza to zadanie; sprawdzić też nową wersję `elements/decisions/template.md`;
  - another task's note in the author's backlog: `project-level/lead/skill/SKILL.md` (kroki 0 i 3) i `task-cycle/skill/request_template.md`;
  - another task's note in the author's backlog: `task-cycle/skill/SKILL.md` i `task-cycle/skill/request_template.md`;
  - another task's note in the author's backlog: `task-cycle/skill/SKILL.md` i `task-cycle/record_template.md`;
  - another task's note in the author's backlog: nie dotyka tych samych plików;
  - niezależnie od powyższych: `project-level/plan_state.py` z testami, `project-level/lead/skill/closure.md`, brzmienie WAY-153, WAY-308 i WAY-411–415 oraz niezmiennik `project-plan-state-evidence`. Przegląd fundamentu proponuje przenieść WAY-414 do `closure.md`; gdyby to weszło, punkt 9 pomija ten numer.
- Dowód do punktów 1–3: próba na kopii w pamięci, tylko odczyt, wiązała po nazwach 33 z 33 zadań. W każdym commicie katalog zapisu miał dokładnie jeden plik z liniami `Task source:` i `Task relation:`. W katalogu `samouczek` stoją w historii zapisy planów projektu 2 i 4.
- Przyjęta słaba strona punktu 1: dwóch projektów jednego produktu z planem o tej samej nazwie pliku i zadaniem o tej samej nazwie skrypt nie odróżni po oczyszczonym zapisie. `project-level/task_line.md`, „The identifier”, już zakłada różne nazwy plików planów.
- Testy, które dziś trzymają stare zachowanie i zmieniają się z jego powodu: `test_cleaned_copy_of_an_unfinished_plan_item_is_unchecked_until_the_copy_is_linked` i `test_source_without_a_leading_absolute_path_is_unchecked` w `project-level/test_plan_state.py` oraz `test_unanchored_same_basename_provenance_remains_unchecked` w `project-level/test_plan_state_invariant.py`. Testy innych planów ze ścieżką bezwzględną (`test_other_plans_…`) zostają: tam plan ma tę samą nazwę pliku, więc sprzeczność zostaje. Zostaje też `test_frozen_membership_cannot_point_to_another_plan`: jego zapis wskazuje ścieżką dokument tego zadania, a kopia inny plan.
- Przykład do punktu 7: zadanie 15 projektu 2; pytanie o nie stoi w definicji projektu 3, a odpowiedź w dokumencie jego zadania 2 (Q5).
- Przykład do punktu 8: definicja projektu 4 zmieniła się po zatwierdzeniu i skrypt odrzuca dziś jego plan. Stan tego planu prowadzi doradca dnia; to zadanie go nie zmienia.
- Dowód do punktu 9: the list of a foundation review in the author's notes, pozycja N19.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie zmienia:

- **WAY-153** — zmiana: dochodzi zdanie z wiersza 1 *Settlements to record*; reszta zostaje.

  > At each leading session's start a reader using git alone proposes plan state transitions only from evidence that ties a cycle trace to the plan's task, establishes the product's integration ref without guessing, changes no plan or task document and reports what it cannot establish.

- **WAY-308** — zmiana tylko w *Rationale* (punkt 5); zdania wiążące zostają.

  > The line `Task relation:` of the record and the line `Project relation:` of the copy of the task document stay as they are unless the check of WAY-309 lists them; a line it lists is cleaned like any other, and the request tells the human, since the reader of a plan's state may then report a conflict.

Zadanie dotyka, a nie zmienia:

- **WAY-411:** „The closing of a project is a step of the skill that leads the project's plan, described in a file beside that skill”. *Rejected* mówi, że osobny skill wraca, „when the closing grows by a review of the foundation or a retrospective of the project”; jedno pytanie bez zbierania dowodów retrospektywą nie jest.
- **WAY-412:** „At the closing of a project the human chooses, for each task of its plan that stands `dropped — approved by human`, one of three places”. Punkty 7 i 8 dodają informację przed wyborem, nie zmieniają miejsc ani tego, kto wybiera.
- **WAY-413:** „The closing of a project first shows the human the whole of what it writes […] and writes anything only after the human has accepted it.” Odpowiedź na pytanie z punktu 6 stoi w pokazanym podglądzie, zanim człowiek go przyjmie.
- **WAY-414** i **WAY-415:** tylko numery w `closure.md` (punkt 9).
- **WAY-118:** zmiana zatwierdzonej definicji wymaga ponownego zatwierdzenia; stąd ostrzeżenie w punkcie 8.
- **WAY-142:** dziennik zmian planu trzyma wpis zamknięcia; jego kształt podaje `closure.md`.
- Niezmiennik `project-plan-state-evidence`: „each tied to the task by its recorded provenance; […] reports missing or ambiguous provenance as unchecked and contradictory provenance for the human to reconcile”. Zdanie zostaje prawdziwe; zmieniają się testy.

## Settlements to record

Candidates: 6 shown, 5 accepted — 2026-12-23

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Oczyszczony zapis cyklu skrypt wiąże z zadaniem po nazwie pliku planu i nazwie zadania, a gdy pasuje więcej niż jeden zapis albo planu nie da się ustalić, zostawia zadanie niepotwierdzone i mówi dlaczego. | sentence of WAY-153 | *Questions to settle*, pytanie 1 | czy wiązać po nazwach, czy po linku w planie, i co zrobić przy dwóch zapisach |
| 2 | Zamykanie zadaje jedno pytanie o części i miary sukcesu, bez zbierania dowodów, i zapisuje odpowiedź słowami człowieka we wpisie zamknięcia. | skill or instruction file: `project-level/lead/skill/closure.md` | *Questions to settle*, pytanie 2 | czy oceniać miary samemu i gdzie zapisać odpowiedź |
| 3 | Przed pytaniem o miejsce porzuconego zadania agent sprawdza, czy następny projekt już o nim rozstrzygnął, i pokazuje to przy pytaniu. | skill or instruction file: `project-level/lead/skill/closure.md` | *Questions to settle*, pytanie 4 | czy znalezione rozstrzygnięcie zastępuje wybór człowieka |
| 4 | Gdy porzucone zadanie miałoby trafić do zatwierdzonej definicji, agent mówi, co to kosztuje, i poleca osobne zadanie. | skill or instruction file: `project-level/lead/skill/closure.md` | *Questions to settle*, pytanie 5 | czy zabronić dopisku, czy tylko ostrzec |
| 5 | Pozycja, którą człowiek podaje jako dowiezioną w części, stoi tylko na liście „dowiezione w części”, a gdy plan nie ma dla niej zrobionego zadania, wpis to mówi. | skill or instruction file: `project-level/lead/skill/closure.md` | *Questions to settle*, pytanie 7 | na której liście postawić pozycję, gdy człowiek i plan mówią co innego |

## Out of scope

- Podpis „wycofana” przy pozycji zakresu wycofanej z definicji.
- Zebranie dowodów na miary sukcesu i ich ocena.
- Zakaz dopisywania do definicji następnego projektu.
- Czas działania skryptu (około półtorej minuty na planie projektu 3).
- Stan `done` bez wpisu w dzienniku planu i oznaczenie projektu jako skończonego w notatce, która zbiera projekty.
- Poprawianie planów i definicji loop2.
