---
title: "the way: zlecenie dla agenta kawałka nazywa decyzje, których dotyczy, i mówi, który duży plik czytać tylko zakresami"
status: draft
created: 2026-12-22T10:54
updated: 2026-12-22
tags: [zadanie]
related: "the note of the author's project the task belongs with"
---

## Po co to

- **Jak jest dziś:** dużą zmianę dzieli się na kawałki i każdy robi osobny agent. Jego zlecenie zawodzi w dwóch miejscach. Odsyła do „wpisu nr 11”, a pod spodem ma inną listę z tymi samymi numerami i bez nazwy decyzji. Przy bardzo dużym pliku plan każe czytać tylko fragmenty, a ogólna instrukcja agenta każe czytać cały plik.
- **Kto to odczuwa:** agenci kawałków, którzy sami zgadują, o którą decyzję chodzi i której instrukcji słuchać; Mariusz, gdy agent zgadnie źle i test pilnuje innego zdania niż zamierzone.
- **Co jeśli nic:** zgadywanie numerów powtórzyło się w trzech dużych cyklach loop2 z rzędu, około 30 uwag, i raz skończyło się testem przypiętym do złej decyzji. Sprzeczność o czytaniu dużego pliku dotąd nic nie kosztowała, ale dotyczyła sześciu kawałków jednego cyklu. Przed nami duże zadania rzemieślnika, które pójdą tym samym cyklem.


# the way: zlecenie dla agenta kawałka nazywa decyzje, których dotyczy, i mówi, który duży plik czytać tylko zakresami

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Dużą zmianę plan dzieli na kawałki, a każdy kawałek robi osobny agent, który nie otwiera planu i zna go tylko ze swojego zlecenia (WAY-148).
- Plan numeruje osobno ustalenia zadania (*Settlements to record*) i wpisy fundamentu, które zmiana zapisze (*Foundation entries*); zlecenie odsyła do „Foundation entries, row 11”, a pod spodem skrypt dopisuje ustalenia zadania z ich własnymi numerami „row 1”, „row 2”, „row 5”, bez nazwy decyzji.
- Agent kawałka zgaduje więc z treści, o którą decyzję chodzi; w jednym cyklu loop2 zacytował w testach D-204 zamiast D-206 i zdanie o znaczniku zapisu zostało bez testu.
- Gdy plik do zmiany jest za duży, żeby agent przeczytał go w całości, pomiar planu przepuszcza kawałek z werdyktem `fits by ranges of <file>`, a instrukcja agenta każe czytać każdy zmieniany plik w całości i o tym wyjątku nie wie; nie mówi o nim też zlecenie.
- Agent kawałka wybiera wtedy sam między instrukcją a swoim limitem czytania; gdy wybierze instrukcję, dostaje długi przebieg i ucięte czytanie, przed którymi pomiar ma chronić.

### To do

1. `task-cycle/handoff_rows_check.py`: dla każdego numeru wiersza tabeli *Foundation entries* planu, który nazywa skopiowana sekcja kawałka, skrypt wymaga pod tą sekcją linii w drugim bloku, a z `--fix` ją dopisuje. Blok otwiera linia `Rows of the plan's *Foundation entries* that the section above names:`, a linia ma postać `- Foundation entries, row <n> — <komórka Entry tego wiersza>`. Linię dostaje także wiersz, którego komórka *From* nie wskazuje żadnego ustalenia zadania.
2. Ten sam skrypt kończy linię drugiego bloku identyfikatorem (` — D-416`), gdy komórka *Entry* zaczyna się od identyfikatora decyzji w postaci, którą zna sprawdzenie fundamentu (`[A-Z][A-Z0-9]*-` i cyfry, np. `D-416`, `WAY-148`), także po numerze porządkowym „1.” albo „(1)” („1. D-213 changed: …”, „(1) D-130, whole”). Przy innym wpisie identyfikator dopisuje prowadzący cykl.
3. Linie dotychczasowego bloku zaczynają się od `- Settlements to record, row <n> — ` zamiast `- row <n> — `; linia otwierająca ten blok zostaje bez zmian.
4. Skrypt wypisuje ostrzeżenie dla każdej linii obu bloków należącej do wiersza, który sekcja nazywa — wprost albo, jak w WAY-148, przez komórkę *From* wiersza *Foundation entries* — gdy po słowach tej linii nic nie stoi, także po dopisaniu linii przez `--fix`. Ostrzeżenie nazywa tę linię i mówi, co wpisać: identyfikator wpisu albo `no entry`, gdy wiersz nie daje wpisu lub jego wpis jeszcze nie istnieje. Ostrzeżenie nie zmienia kodu wyjścia, a skrypt nie sprawdza, czy to, co dopisano, jest poprawne.
5. Opis na początku skryptu i przypadki w `task-cycle/test_handoff_rows_check.py` mówią i sprawdzają to samo co punkty 1–4 (*Changing an existing test* w `guidelines/testing.md`: przyczyną zmiany oczekiwanych linii jest punkt 3).
6. `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, akapit „Where the copied section names a row of the task's *Settlements to record* by its number” (ok. linii 49–60): opisuje oba bloki, a po słowach „you add only the identifier to each line where the row's entry stands” mówi, że dotyczy to obu bloków i że linia wiersza *Foundation entries*, którego wpis krok fundamentu już zapisał, dostaje identyfikator przed wysłaniem zlecenia, z raportu tego kroku, a linia bez wpisu dostaje `no entry`.
7. `task-cycle/skill/foundation_step.md`, zdanie „The writer keeps in its report, for each entry, one sentence of its meaning in English and one in the task document's language, and marks the entry `row <n>`, `projected` or `the cycle's`” (ok. linii 29–31): obok dochodzi jedno zdanie, że tam, gdzie cykl ma plan, raport podaje przy każdym wpisie także jego wiersz w planie, w formie `Foundation entries, row <n>`. Dotychczasowe oznaczenie zostaje.
8. `task-cycle/change/SKILL.md`, sekcja „1. Read”, punkt „Every file you change, whole, before you change it” (ok. linii 37–38), dostaje drugi wyjątek. Szkic przyjęty co do sensu:
   ```
   Every file you change, whole, before you change it — of a file of the foundation, the entries you change and the section a new entry goes into, by the ranges your dispatch names; of a file your handoff says the plan's measure fits only by its ranges, those ranges, and you change it by search: find each place your change touches by its words and read the passage around it before you change it.
   ```
9. `task-cycle/skill/planning.md`, sekcja „A slice's handoff”, po zdaniu „Give the current ranges beside the copied section; where they differ from the plan's, the current ones hold.” (ok. linii 47–48), dostaje zdanie. Szkic przyjęty co do sensu:
   ```
   Where the plan's measure gave the slice `fits by ranges of <file>`, its handoff says so beside the copied section, naming the file.
   ```

### Acceptance criteria

- Odesłanie do wiersza *Foundation entries*, którego plan nie ma, dalej daje samo ostrzeżenie i nie zmienia kodu wyjścia.
- Drugi przebieg skryptu na zleceniu, które `--fix` właśnie uzupełnił, kończy się kodem 0 i niczego nie dopisuje.

### Questions to settle

- Czy skrypt ma pokazywać wpisy planu w osobnym bloku, czy wystarczy zdanie w instrukcji prowadzącego?
  - Answer: osobny blok w skrypcie i nowa forma linii dotychczasowego bloku, razem ze zdaniem w instrukcji (To do 1–6).
  - Not chosen:
    - samo zdanie w `task-cycle/skill/planning.md` — tańsze, ale dopisywanie identyfikatora przy liniach ustaleń jest dziś regułą i nie było robione w żadnym z trzech cykli; zderzenia numerów zdanie nie usuwa.
  - Source: Mariusz, 2026-12-22, przyjęcie propozycji (a) sprawy AIR-902 w rozmowie z doradcą dnia; doradca dnia, 2026-12-22: „Mariusz przyjął obie sprawy, AIR-902 i AIR-903, w wariantach zapisanych w notatce jako propozycja (a).”
- Skąd agent kawałka ma wiedzieć, że duży plik czyta tylko zakresami?
  - Answer: z wyjątku w swojej instrukcji i ze zdania w zleceniu, które nazywa plik (To do 8 i 9).
  - Not chosen:
    - sam wyjątek w `task-cycle/change/SKILL.md` — agent nie wie, który plik objął wyjątek, więc zdanie zostaje martwe.
  - Source: Mariusz, 2026-12-22, przyjęcie propozycji (a) sprawy AIR-903 w rozmowie z doradcą dnia; doradca dnia, 2026-12-22, zdanie jak wyżej.
- Co się dzieje, gdy prowadzący nie dopisze identyfikatora do linii bloku?
  - Answer: skrypt wypisuje ostrzeżenie, które nazywa konkretną linię i mówi, co wpisać: numer decyzji albo „no entry”; dotyczy obu bloków, kod wyjścia bez zmian (To do 4).
  - Not chosen:
    - błąd (kod wyjścia 1), dopóki czegoś się nie dopisze — najszczelniejszy, ale karałby dodatkowym przebiegiem każde poprawne zlecenie.
    - bez sygnału, sama reguła w `task-cycle/skill/planning.md` — samo zdanie w instrukcji zawiodło w trzech cyklach, a nowe decyzje dalej szłyby bez nazwy.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a: samo zdanie w instrukcji zawiodło w trzech cyklach, a błąd (b) karałby dodatkowym przebiegiem każde poprawne zlecenie. Ostrzeżenie ma nazywać konkretną linię i mówić, co wpisać: numer decyzji albo „no entry”.”
- Skąd prowadzący wie, który identyfikator należy do którego wiersza planu?
  - Answer: z raportu kroku fundamentu, który przy każdym wpisie podaje też jego wiersz w planie; dotychczasowe oznaczenie zostaje (To do 7).
  - Not chosen:
    - raport bez zmian, prowadzący dopasowuje wpisy po treści — bez kosztu zmiany, ale zderzenie numerów zostaje w miejscu, z którego bierze się identyfikator, więc prowadzący może wpisać zły.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a: wychodzi poza dwa punkty propozycji, ale usuwa źródło pomyłki, z którego prowadzący bierze numer. Jedno zdanie, dotychczasowe oznaczenie zostaje.”
- Czy skrypt rozpoznaje identyfikator także po numerze porządkowym wiersza, a agent poprawek po przeglądzie zostaje poza zakresem?
  - Answer: tak, oba (To do 2 i *Out of scope*).
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „Oba założenia bez pytania przyjęte.”; o postaci „(1)” ten sam, 2026-12-22: „tak, przyjmuję cały dokument, razem z numeracją „(1)” i czterema ustaleniami.”

## Context

- Obie sprawy pochodzą z przeglądu warstwy AI (AIR-902 i AIR-903 w zeszycie przeglądów w prywatnej notatce Mariusza); przyjęty jest sens szkiców z *To do*, a ostateczne brzmienie ustala cykl.
- Miejsca w plikach the-way podane są dla `origin/foundations` @ `52807c1d`.
- `Defect introduced by` to `none`: skrypt i instrukcja robią to, co kazały im wcześniejsze zadania (PR #157, #167 i wcześniejsze); obie sprawy są lukami tamtych zadań.
- AIR-902, skala: 12 uwag z 2 cykli loop2 (stan na 2026-12-21), a w cyklu samouczek 14 takich uwag odpadło jako załatwione — trzeci cykl z rzędu.
- AIR-902, cykl `wiedza` (loop2 PR #226, `git -C <loop2> show da27cf3:docs/task-cycles/wiedza/<plik>`): wiersz 11 tabeli wpisów to nowa decyzja D-534 z ustaleń 1, 2 i 5 (`plan.md:21`); zlecenie kawałka 11 ma „Foundation entries, row 11”, a pod nim linie „row 1”, „row 2”, „row 5” bez D-534 (`reports/executor-11-handoff.md:34-43`); wiersze 1 (D-416), 2 (nowa decyzja) i 3 (D-04) nie dostają w zleceniu nic, bo ich *From* nie wskazuje ustalenia; dziewięciu wykonawców szukało, o który wpis chodzi (`cycle.md:162-216`).
- AIR-902, cykl `odrzucony-zapis-bez-utraty` (loop2 PR #227, commit `8192a22`): kawałek 17 odsyła do „Foundation entries, row 7”, pod nim stoi „row 5 — …”, a raport kroku fundamentu znaczy D-206 jako „row 5”, bo numeruje ustaleniami (`cycle.md:162`, `:215`); stąd błędny cytat w testach (uwaga m-2, `cycle.md:214`).
- Komórki *Entry* w planach loop2 mają różne początki: „D-416 — …”, „1. D-213 changed: …”, „(1) D-130, whole” (cykl `ekran-wyprawy`, loop2 commit `d2087c67`), „(new) …”, „A new decision …”, „5. Invariant `previous-save-slot` changed: …”, „Settlements to record, row 3 — …”; bywają długie na kilkaset znaków. Część wierszy nie daje wpisu (tekst w kodzie, wytyczne), a wpis innych zapisuje dopiero późniejszy kawałek.
- AIR-902, stan skryptu: funkcja `entry_sources` czyta z tabeli planu tylko kolumnę *From*, `entry_rows` zamienia wiersz planu na ustalenia z tej kolumny, a `covers` rozpoznaje linię bloku po numerze i słowach.
- Blok pod sekcją kończy się na pierwszej linii, która nie jest pozycją listy ani pustą linią, więc linia otwierająca drugi blok kończy pierwszy.
- Zlecenia ze starą formą linii (`- row <n> — `) po zmianie nie zaliczają się jako uzupełnione; produkt używa przypiętego the-way, więc dotyczy to tylko cyklu, w którym przypięcie zmieni się w trakcie.
- Kolizja z formą `row <n>` w opisie PR-a (`task-cycle/skill/request_template.md`) nie powstaje: tam numer zawsze znaczy ustalenie zadania.
- AIR-903, wystąpienie: loop2 PR #227, `cycle.md:158` — „The method's "Every file you change, whole, before you change it" conflicts with a 5991-line test file; I read the named ranges (above). Flagged so the orchestrator sees the gap.” Werdykt `fits by ranges` miało sześć kawałków tego cyklu (3, 4, 6, 15, 16, 17; `plan-size.md:9-23`); wszystkie przeczytały zakresy, jeden zgłosił sprzeczność.
- AIR-903: wyjątek opisują dziś tylko `task-cycle/slice_size.py` (opis na początku: „its agent changes that file by search”) i `task-cycle/plan/SKILL.md` (sekcja „4. Check the size of each slice”), a agent kawałka nie czyta żadnego z nich.
- AIR-903: ryzyko, że zmiana przez wyszukiwanie przeoczy powtórzenie w nieczytanej części pliku, ogranicza szukanie innych miejsc w całym repozytorium, które ten sam rozdział instrukcji już nakazuje (WAY-420).

## Questions carried to cycle

- Czy nowe zdania mieszczą się w WAY-148: jej zdania wiążące mają dziś około 515 słów przy limicie 600, a akapit o bloku ma już trzy zdania (WAY-05); jeśli nie, część o blokach zleceń przechodzi do nowej decyzji, jak każe trzeci akapit WAY-05.

## Human actions

none

## Decisions in play

- **WAY-148** — zmienia się drugi akapit: zlecenie niesie pod sekcją kawałka także blok z linią dla każdego wiersza *Foundation entries*, który ta sekcja nazywa, ze słowami tego wpisu z planu i jego identyfikatorem tam, gdzie wpis stoi; linie obu bloków nazywają swoją tabelę przed numerem. Zmienia się też końcówka „the script does not check the identifier”: skrypt ostrzega o linii, po której słowach nic nie stoi, bez zmiany kodu wyjścia, a poprawności identyfikatora nadal nie sprawdza. Dzisiejsze brzmienie:
  > Where the section of the plan that a slice's handoff carries names a row of the task's *Settlements to record* by its number, the handoff carries under that section, apart from its copied words, a block with one line for each such number that gives the words of that row from the task and, where the foundation step wrote an entry for the row, the entry's identifier beside them. Such a number is also each one that the cell *From* of a row of the plan's *Foundation entries* gives where the section names that row, while a number that names a row of a table of the plan is itself no number of a row of *Settlements to record*; a number names a row of a table of the plan only where its word `row` or `rows` stands right after the table's name, written with its capitals, plain or marked with `*`, with or without a comma between. Before the orchestrator sends such a handoff it runs on it a script of the-way that ends with an error where a number has no line with the words of its row, prints the lines missing and, with its switch `--fix`, writes them into the block itself; the script does not check the identifier.
- **WAY-344** — bez zmiany; skrypt zaczyna czytać z tabeli planu kolumnę *Entry*, więc jej brak kończy go błędem z nazwą pliku i kolumny, z testem: „where a field is missing or stands under another name the script ends with an error that names it, never guessing and never reading the absence as an empty value”.
- **WAY-394** — bez zmiany; oczekiwane linie testów biorą się z opisu na początku skryptu: „A test of the-way takes the value it expects from the entries of the-way's foundation, from its glossary, from the templates and skills that the script under test carries out, or from the description at the head of the script, which gives its exit codes and the form of its result, and from no other document (WAY-232).”
- **WAY-12** — bez zmiany; testy z linią `decision: WAY-148` cytują początek zdania tej decyzji, więc zmiana zdania zmienia cytat: „A test that holds a sentence of a decision carries beside it a line `decision:` that gives the number of the decision and the start of that sentence”.
- **WAY-424** — bez zmiany; opis na początku skryptu i zmieniane funkcje podlegają regule komentarzy: „The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says.”
- **WAY-150** — bez zmiany; na niej stoi, że agent kawałka czyta to, co nazywa jego zlecenie: „every other agent of the cycle reads what its handoff names and reaches for what is missing selectively”.

## Settlements to record

Candidates: 4 shown, 4 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Zlecenie niesie pod sekcją kawałka osobny blok z linią dla każdego nazwanego w niej wiersza *Foundation entries*, ze słowami wpisu z planu i jego identyfikatorem, a linie obu bloków nazywają swoją tabelę przed numerem. | sentence of WAY-148 | *Questions to settle*, pytanie 1 (tam *Not chosen*) | czy wystarczy dopisać identyfikator w dotychczasowym bloku i czy linia bez nazwy tabeli może zostać |
| 2 | Skrypt ostrzega o każdej linii obu bloków, po której słowach nie stoi ani identyfikator, ani „no entry”, bez zmiany kodu wyjścia. | sentence of WAY-148 | *Questions to settle*, pytanie 3 (tam *Not chosen*) | czy brak identyfikatora jest błędem, ostrzeżeniem czy niczym |
| 3 | Raport kroku fundamentu podaje przy każdym wpisie także jego wiersz w planie, gdy cykl ma plan. | skill or instruction file: `task-cycle/skill/foundation_step.md` | *Questions to settle*, pytanie 4 (tam *Not chosen*) | czy zmieniać raport i czy nowe oznaczenie zastępuje `row <n>` |
| 4 | Agent kawałka czyta tylko zakresy pliku, o którym zlecenie mówi, że mieści się w pomiarze tylko po zakresach, i zmienia go przez wyszukiwanie. | skill or instruction file: `task-cycle/change/SKILL.md`, `task-cycle/skill/planning.md` | *Questions to settle*, pytanie 2 (tam *Not chosen*) | czy wystarczy wyjątek w instrukcji agenta bez zdania w zleceniu |

## Out of scope

- Limity i sposób liczenia rozmiaru kawałka w `task-cycle/slice_size.py`.
- Czytanie dużego pliku przez agenta poprawek po przeglądzie i przez jedynego autora zmiany bez planu: pomiar planu ich nie obejmuje, a uwaga dotyczyła tylko kawałków.
- Sprawdzanie, czy dopisany identyfikator istnieje w fundamencie produktu.
