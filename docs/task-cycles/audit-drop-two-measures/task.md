---
title: "the way: usunąć z audytu dwa pomiary i naprawić udział poprawek w koszcie"
status: draft
created: 2026-12-22
updated: 2026-12-22
tags: [zadanie]
related: "a note of the author"
---

# the way: usunąć z audytu dwa pomiary i naprawić udział poprawek w koszcie

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Audyt procesu porównuje czasy testów między wersjami the way, choć końcowe testy biegną na GitHubie, a tych czasów nie czyta: w grudniu the way dało jeden taki czas, a loop2 dziesięć.
- Audyt pyta też, czy sprzeczność z ustaleniami wyszła dopiero po napisaniu kodu. Mariusz oglądał odpowiedź na dwóch audytach i nic z niej nie wynikło, a recenzent dalej oznacza na jej potrzeby każdą blokującą uwagę.
- Udział poprawek w koszcie, czyli liczba, która mówi, ile kosztu cyklu poszło na poprawianie, jest często nieznany. Miesza też błędy cyklu z życzeniami człowieka.
- W dwóch cyklach loop2 audyt podaje jako pełny koszt, w którym brakuje całej poprawki po uwagach człowieka.
- Odczuwają to recenzenci, którzy robią oznaczenia bez użytku, i Mariusz, który czyta wyniki audytu.
- Bez zmiany nic się nie psuje, ale dalej płacimy za liczby bez użytku, a pytania „czy tańszy cykl naprawdę jest tańszy, czy koszt przeniósł się do poprawek” nie da się rozstrzygnąć.

### To do

1. Audyt przestaje czytać i porównywać czasy testów.
   - Znika porównanie między wersjami, porównanie przed poprawką i po niej, lista przebiegów (sekcja *Gate runs*) i serie czasów testów w *Measure versions*. Miary użycia kontekstu i pamięci podręcznej (*Mechanism measures*) zostają bez zmian.
   - Audyt nie otwiera pliku `gate_times.md`, więc jego brak, pusta treść ani brakujące pole nie dają już błędu, kodu wyjścia 1 ani wiersza w *Unknown values*.
   - Cykl dalej zapisuje czasy i liczbę testów biegnących obok, bo czyta je ostrzeżenie o długim sprawdzeniu (WAY-421). Sposób działania `task-cycle/gate_times.py` i forma pliku się nie zmieniają; opis na początku skryptu przestaje mówić, że czyta go audyt.
   - WAY-350 zachowuje część o zapisie i rejestrze przebiegów. Zamiast części o porównaniu mówi, że audyt czasów nie porównuje, a do porównania można wrócić, bo dane zostają w zapisach cykli.
   - Miejsca: WAY-350, WAY-339, WAY-416, WAY-417, *Rejected* w WAY-421 („as the audit compares the runs of the gate”); niezmiennik `audit-series-script-paths` z jego testem; `process-audit/SKILL.md`; skrypty i testy w `process-audit/`; `task-cycle/record_template.md`, „Verification”, zdanie „so that the audit of the process tells this cycle from one whose measuring script failed”.
2. Znika pytanie audytu, czy sprzeczność wyszła dopiero po kodzie (w wynikach „Q1”), razem ze wszystkim, co służy tylko jemu.
   - Recenzent nie oznacza już blokujących uwag jako sprzecznych z ustaleniami, a orkiestrator nie przenosi oznaczenia do pliku uwag ani do zapisu. Ocena uwag i to, co blokuje, się nie zmieniają.
   - Podpunkt rundy w *Review rounds* zaczyna się od ``findings `reports/<plik>.md`:``, bez `contradiction yes` albo `no`. Podpunkty przeglądu bez poprawki (`review`) i rundy projektu (`spec`) zostają w dzisiejszej formie.
   - Powód porzuconej próby nie ma już stałej formy: punkt *Discarded attempt* dalej mówi `none` albo podaje powód zwykłymi słowami oraz pozostałe dane próby. Audyt tego punktu nie czyta.
   - Stary podpunkt rundy z oznaczeniem sprzeczności dalej się czyta. Zapis ze starym oznaczeniem i ten sam zapis bez niego dają ten sam udział poprawek i tę samą liczbę rund.
   - Pozostałe odpowiedzi audytu zachowują nazwy Q2 i Q3, żeby dało się je zestawić ze starszymi wynikami i notatkami.
   - WAY-404 i WAY-405 zostają wycofane. To, że runda przeglądu projektu jest rundą poprawek i jak się ją zapisuje, przechodzi z WAY-404 do WAY-337.
   - Miejsca: WAY-404, WAY-405, WAY-417, WAY-337; `task-cycle/review/SKILL.md`, akapit „Each blocking finding also carries its mark of contradiction” i „4. Report”; `task-cycle/skill/SKILL.md`, zdania z `(WAY-404)` i dwa z `(WAY-405)`; `task-cycle/record_template.md`, *Discarded attempt* i *Review rounds*; `task-cycle/skill/correction.md` i `task-cycle/skill/reserved_return.md`, zdania z `(WAY-405)`; `process-audit/SKILL.md`; `process-audit/record_items.py` i pozostałe skrypty oraz testy w `process-audit/`.
3. Skrypt liczący audytu przypisuje turę agenta do rundy poprawek także wtedy, gdy wiadomość do agenta nie wymieniła pliku, od którego zaczyna się podpunkt rundy.
   - Plikiem uwag recenzji jest w tych regułach, jak dziś w skrypcie, plik z `findings` w nazwie. Pliku uwag człowieka (`correction-<n>-remarks.md`) reguła pierwsza nie obejmuje; jego brak w zapisie rozstrzyga punkt 4.
   - Reguła pierwsza: plik uwag recenzji, który stoi tylko w opisie rundy w *Review rounds*, należy do tej rundy. Dziś skrypt uznaje go za niezapisany.
   - Reguła druga, gdy rundę wskazuje mniej niż dwie tury: liczy się też tura, której plik zlecenia wymienia plik tej rundy, także wtedy, gdy jej wiadomość wymienia plik innej rundy. Plik zlecenia to plik z `reports/`, który wiadomość wymienia i który ma w nazwie `handoff`, jak każe krok „Write each dispatch's full handoff” w `task-cycle/skill/SKILL.md`.
   - Reguła trzecia, gdy po drugiej regule rundę wskazuje dokładnie jedna tura: liczy się też każda późniejsza tura, której wiadomość wymienia raport podany w opisie tej rundy, a nie wymienia żadnego pliku uwag, ani recenzji, ani człowieka.
   - Gdy po tych regułach rundę dalej wskazuje mniej niż dwie tury albo zostaje plik uwag recenzji, którego zapis nie wymienia, oba udziały z punktu 4 są nieznane z powodem, jak dziś jeden.
   - Pliki zleceń skrypt czyta z kopii zapisu w historii gita, z tymi samymi zabezpieczeniami co pozostałe pliki zapisu.
4. Zamiast jednego udziału poprawek audyt podaje przy cyklu dwa: poprawki po recenzji i poprawki po uwagach człowieka.
   - Do drugiego należy runda, której podpunkt zaczyna się od pliku `reports/correction-<n>-remarks.md`. Do pierwszego należy każda inna runda, także poprawka czerwonych testów i runda przeglądu projektu.
   - Turę, która służy rundom obu rodzajów, liczy się raz, w udziale po uwagach człowieka. Suma obu liczb to dzisiejszy udział.
   - `0.0%` stoi tylko tam, gdzie zapis mówi, że rund danego rodzaju nie było.
   - Gdy kopia zapisu ma plik `reports/correction-<n>-remarks.md`, a żaden podpunkt rundy się od niego nie zaczyna, udział po uwagach człowieka jest nieznany. Powód mówi, że zapis cyklu i raport etapów się rozchodzą, i wymienia ten plik. Udział po recenzji zostaje podany.
   - Poprawka, którą zapis w *Corrections after the request opened* podaje wyłącznie jako `target-branch · none`, tej niewiadomej nie wywołuje.
   - Udziały stoją tylko przy cyklu, jak dziś. Mediany udziału dla wersji ani serii nie ma i się jej nie dodaje.
   - Kolumna *Fix rounds* dalej podaje jedną liczbę wszystkich rund.
   - Definicja rundy w WAY-337 idzie za szablonem zapisu: runda to poprawka uwag recenzji, poprawka czerwonych testów na własnym komputerze albo na GitHubie, runda przeglądu projektu i poprawka po uwagach człowieka, każda ze swoją recenzją. *Rationale* mówi, że druga liczba to praca zlecona przez człowieka.
   - Miejsca: WAY-337; `process-audit/record_reading.py`, `fix_rounds_share`; `process-audit/audit_report.py`, sekcja *Cost*; opis na początku `process-audit/audit_count.py`; `process-audit/SKILL.md`.
5. Audyt oznacza koszt cyklu jako niepełny, gdy kopia zapisu ma plik `reports/correction-<n>-remarks.md`, a raport etapów (`stages.md`) nie ma żadnej tury tej poprawki, czyli takiej, której wiadomość albo plik zlecenia go wymienia.
   - Sprawdza się każdą poprawkę osobno. Poprawka podana wyłącznie jako `target-branch · none` się nie liczy, bo mogła nie mieć żadnego agenta.
   - Gdy z raportu etapów nie da się odczytać plików, które dostały tury (starsza forma albo tura „nieznana”), audyt nie dodaje oznaczenia.
   - Kwota zostaje widoczna z dopiskiem, że jest niepełna, i z powodem.
   - Kwota niepełna nie wchodzi do median kosztu, do Q3 ani do porównań przed poprawką i po niej. Przy medianie, z której coś wypadło, wynik podaje, ile cykli pominięto jako niepełne.
   - Przy koszcie niepełnym oba udziały są nieznane z tym samym powodem, bo dzieliłoby się przez zaniżoną kwotę.
   - Miejsca: WAY-337; skrypty i testy w `process-audit/`; `process-audit/SKILL.md`.
6. Poprawka po uwagach człowieka kończy się ponownym policzeniem `stages.md` i `mechanism_measures.md`, z sesjami tej poprawki włącznie, zanim powstanie nowa kopia zapisu.
   - Miejsce: `task-cycle/skill/correction.md`, akapit „Before the record's copy is prepared, add the correction's line”. Sposób uruchomienia obu skryptów stoi już w kroku 12 `task-cycle/skill/SKILL.md` i nie powtarza się go.
   - Gdy skrypt kończy się błędem, obowiązuje to, co mówi ten krok: błąd stoi w *Verification* i *Checks*. Stary plik zostaje, a audyt rozpozna go po punkcie 5.
   - Wymóg, żeby wiadomość wymieniała plik uwag, zostaje; reguły z punktu 3 ratują tylko liczenie.

### Acceptance criteria

- Na zapisach cykli the way i loop2 suma obu udziałów w każdym cyklu ze znanym dziś udziałem równa się dzisiejszej wartości. Tam, gdzie udział po uwagach człowieka jest nieznany, dzisiejszej wartości równa się udział po recenzji. Autor porównuje to raz na prawdziwych zapisach i podaje wynik w raporcie.
- W tym samym porównaniu, z dopisanymi cenami modeli 5.6, udział zyskuje osiem cykli: `mapy`, `przyciecie-komentarzy`, `siedziba-i-postac`, `testy-karty-i-python`, `ci-przy-pr`, `przywrocic-decyzje-drogi-agenta`, `spotkanie-rzemieslnika` (tylko po recenzji) i `installer-preview-ignores-line-endings`, a jako niepełne są oznaczone dokładnie `wiedza` i `odrzucony-zapis-bez-utraty`.
- Porównanie nie zapisuje niczego w katalogu wyników audytu.
- `task-cycle/cycle_stages.py` i `task-cycle/stage_transcripts.py` nie są zmienione.

### Questions to settle

- Czy koszt oznaczony jako niepełny wchodzi do median kosztu?
  - Answer: nie; kwotę widać z dopiskiem, a przy medianie, z której coś wypadło, wynik podaje, ile cykli pominięto jako niepełne.
  - Not chosen:
    - kwota z dopiskiem wchodzi do median — mediana jest zaniżona, a przy niej samej tego nie widać.
    - zamiast kwoty stoi „nieznany” — znika liczba, która mówi, ile cykl kosztował co najmniej.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „przy medianie, z której coś wypadło, raport podaje, ile cykli pominięto jako niepełne.”
- Co pokazać jako udział poprawek po uwagach człowieka, gdy zapis nie wymienia takiej poprawki jako rundy?
  - Answer: „nieznany”, z powodem, że zapis cyklu i raport etapów się rozchodzą; udział po recenzji zostaje z dzisiejszą wartością.
  - Not chosen:
    - obie liczby nieznane — znikają wartości, które dziś są znane.
    - skrypt liczy poprawkę z samej nazwy pliku uwag — odchodzi od WAY-337, w której rundę wskazuje zapis, i opiera się na zapisie, który sam sobie przeczy.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „powód »nieznany« ma mówić, że zapis cyklu i raport etapów się rozchodzą, żeby taki cykl dało się znaleźć.”
- Czy audyt po wycofaniu porównania ma w ogóle czytać plik z czasami testów?
  - Answer: nie; czasy dalej zapisuje cykl, a decyzja mówi, że do porównania można wrócić, bo dane zostają.
  - Not chosen:
    - zostaje sama lista przebiegów, bez median i porównań — zostaje kod, testy i opis czytania pliku, w którym grudniowe cykle mają 11 przebiegów na 46 cykli.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 a”; „czasy dalej zapisuje cykl; w decyzji napisz, że do porównania można wrócić, bo dane zostają.”

## Context

- Zakres wybrał Mariusz 2026-12-22. Dowody: a note of the author, pozycje N6, N7 (wariant b) i N8 (wariant c), oraz a note of the author, punkty 12 i 28, przyjęte tego samego dnia („tak jak rekomendujesz po krytyce”). Oba pliki leżą w `_zadania` projektu „Proces pracy nad produktem”.
- Reguły z punktu 3 sprawdzono 2026-12-22 na zapisach 309 cykli the way i loop2, z dopisanymi cenami modeli 5.6. Żaden ze 109 znanych udziałów się nie zmienił, a 8 cykli zyskało udział.
- W tym samym sprawdzeniu 20 cykli (19 ze znanym dziś udziałem i `spotkanie-rzemieslnika`) miało plik uwag człowieka, którego zapis nie wymienia jako rundy. W 17 z nich plik stoi w wiadomości do agenta, w 3 tylko gdzie indziej w zapisie.
- Druga reguła musi działać tylko przy brakujących turach: stosowana zawsze zmieniłaby 8 znanych wartości, nawet o 7 punktów procentowych (pomiar krytyka).
- Przyjęte słabe strony: gdy testy zwolnią, ale nie przekroczą 15 minut, nikt tego nie pokaże; znika jedyna miara, która mówi, czy projekt przed kodem złapałby sprzeczność; trzecia reguła opiera się na opisie słownym rundy.
- Zmiana plików w `task-cycle/review` zaczyna w audycie nową serię liczby uwag, jak każda zmiana tych plików (WAY-339). Serii kosztu nie zaczyna, bo skrypt mierzący koszt się nie zmienia.
- Produkt ze starszą wersją the way dalej zapisuje oznaczenia sprzeczności, dlatego audyt musi czytać obie formy podpunktu.
- Numery i cytaty dotyczą commita `6f52d5af`.
- Cykl rusza dopiero po scaleniu a note of the author i a note of the author oraz po porównaniu cytatów z tego dokumentu ze scalonym stanem. Pole *Verification* zmienianych decyzji pisze się w formie z pierwszego z tych zadań.
- Gdy WAY-337 przekroczy limit długości decyzji (WAY-05), wykonawca może ją podzielić bez pytania, o ile nie zmienia treści (doradca dnia w imieniu Mariusza, 2026-12-22).
- Otwarte zadanie a note of the author zmienia ten sam `process-audit/SKILL.md`; jego punkt 1 opisano na przykładzie porównania czasu testów, które to zadanie usuwa.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Wpisy, które zadanie zmienia, stoją z pełnym brzmieniem wiążącym, a pozostałe ze zdaniem, którego dotyka.

Zadanie zmienia:

- **WAY-337** — zmiana: jeden udział zastępują dwa, definicja rundy obejmuje też poprawkę czerwonych testów, rundę przeglądu projektu i poprawkę po uwagach człowieka, turę wiążą z rundą także trzy reguły z punktu 3 *To do*, dochodzi koszt niepełny i zapis rundy przeglądu projektu z WAY-404, a znika zdanie o sprzeczności z ustaleniami.

  > A cycle's cost is two numbers, neither divided by a measure of the size of the task: its cost at constant prices, computed from a price list of models that carries a date, and the share of that cost spent in fix rounds, a fix round being the fix of a review's findings and the review of that fix. A turn of an agent serves a fix round when the message that dispatches or resumes it names the round's findings file by its path in the cycle's `reports/`, which only the messages of that fix and of the review of that fix do, and the cycle's record names each round by that path. The share is `0.0%` only where the record says the cycle had no fix round, and unknown wherever the record and the stages cannot tie each round to the turns that served it.
  >
  > The record's item *Review rounds* also takes a sub-item for a review that passed with no fix, in a form of its own that opens with the word `review` and holds the result `PASS` and the path of the review's report in `reports/`, with no findings file. Such a sub-item is no fix round for the cost of a cycle and for its share, and the audit of the process reads it as a round with no contradiction with the settlements (WAY-404).

- **WAY-339** — zmiana: znikają czasy testów, skrypt, który je zapisuje, i polecenie uruchamiające testy jako miara i jako początek serii. Kwota niepełna nie wchodzi do porównań.

  > A new series of the cost of cycles, the two numbers of WAY-337, starts only with a new price list or with a change of the script that measures the cost, `task-cycle/cycle_stages.py` with the module `task-cycle/stage_transcripts.py` that it imports; a new series of the count of remarks starts wherever a series of the cost starts and also with a change of the form of a stage report, of the list of classes or of the instructions of the reviewer. The measures of how a cycle's agents use context and the prompt cache and the times of the gate form series of their own: a new series of those starts only with a change of the script that counts them or of the script that records them, and, for the times of the gate, also with a change of the test runner of the process; no change of the instructions of the cycle, the reviewer's and the author's included, starts one.
  >
  > The audit compares each measure only within a series of its own kind, and judges a version of the process by the cycles that ran on it, never one week against another; and where a cycle's own change changes a tool that measures — the script that measures the cost, the script that counts the measures of context and cache use, the script that records the gate times or the test runner of the process — the audit gives the measures of that tool for that cycle as unknown, with the reason that the cycle changed the tool that wrote them, and its other measures as they stand under the version it ran on. The count gives each series as an image of all its cycles - what its kind carries, the answer Q3 and the fall standing only where two groups meet (WAY-417) - and, inside it, as a comparison before and after a change: the cycles on the versions that hold the change against those on the versions that lack it, both groups of that series, the version a cycle ran on, never its date, deciding its group; for the times of the gate both take only the runs that WAY-350 compares. That comparison is made for each fixed issue of the register of problems with a fix commit, and for no other change.
  >
  > Only the cost, the total time of a gate run and the context and cache measures stand apart for each repository wherever shown, so no median or fall of them joins two products' cycles.
  >
  > The measures of how a cycle's agents use the context and the prompt cache of the model — the number of model calls, the size of each call's context, the tokens written to the cache and the tokens written to it again, and, for each agent of the cycle, the bytes of the decision log and of the index of decisions that entered its context and how many times each entered it — are counted by a script of their own into a file of their own in the cycle's record, and are never columns of the stage report of the cycle's stages, the table of its tokens by model. The one exception is that this report holds, for each stage and model, the tokens written to the cache at each lifetime, as an input of the cost (WAY-337) and not as a measure of cache use: the script that measures the cost counts them, the script of the other measures counts the same tokens for its own file, and neither takes its figures from the file of the other.

- **WAY-350** — zmiana: zostaje zapis i rejestr przebiegów, a zdanie o porównaniu zastępuje zdanie, że audyt czasów nie porównuje i że można do tego wrócić; pytanie decyzji idzie za nową treścią.

  > The script that runs the gate records, at each run, how many other gate runs by the script were going at the same time on the machine, from a registry that the script keeps in the user's own directory, outside every repository: an empty file for each run, made when the run starts and marked as ended when it ends, a run that has not ended counting for at most six hours, an ended one kept for a day and a file whose times cannot be, such as an end in the far future, deleted and counted for nothing. The audit compares the times of the gate between versions of the process — the median of each version and whether it falls against the previous version of the same series — only over the runs that passed and during which no other such run was going, and shows the other runs apart.

- **WAY-404** — wycofana; drugi akapit, bez zdania o odpowiedzi audytu, przechodzi do WAY-337.

  > A reviewer of a code review marks each blocking finding as a contradiction with the settlements or as none, and the mark is the reviewer's own. A finding is a contradiction where it says that the change does something against an entry of the foundation, one the change itself writes included, or against a settlement of the task document — an answer under its *Questions to settle*, a row of its *Settlements to record* or a decision of its *Decisions in play* — and a point of *To do* left undone is none. The cycle writes the mark into the sub-item of the round in the record's item *Review rounds*, and the audit of the process takes from that mark, with the marker of a discarded attempt (WAY-405), and never from the text of a reviewer's remarks, whether a contradiction with the settlements came out only after the code was written.
  >
  > The round of the review of a spec — the fix of a spec whose review failed and the review of that fix — stands in the item *Review rounds* as a sub-item that opens with the word `spec` and names the findings file of that review, with no mark of a contradiction with the settlements. Among the rounds, the audit of the process reads for its answer whether a contradiction with the settlements came out only after the code was written those held after the code alone, so that the round of a spec stays out of that answer.

- **WAY-405** — wycofana, bez następcy.

  > The reason of a discarded attempt stands at the start of the record's item *Discarded attempt* as `reason: ` and one of three markers in backticks — `open design choice`, `reserved choice` or `size` — or, where the cycle discarded more than one attempt, at the start of each sub-item under the item, one sub-item for each attempt; the item reads `none` where no attempt was discarded. The audit of the process takes from this item, for its answer whether a contradiction with the settlements came out only after the code was written, the markers alone and never the text of the item, so that an item that reads neither `none` nor a marker, written in any earlier form, gives the answer unknown.
  >
  > Where the lines under the item are not sub-items at one indent alone — the first line a sub-item at that indent and no plain line at that indent or less — or text stands beside the colon, the whole is read as the text of one attempt, and gives the answer unknown unless it reads `none` or opens with `reason: ` and one marker and holds no second `reason: ` followed by a backtick (WAY-404); its later lines are details of that attempt, read for such a second `reason: ` alone, whatever word stands after the backtick, so that a second attempt written in them with no backtick after the `reason: ` or with its reason in other words is not read. Where the lines are sub-items at one indent alone and nothing stands beside the colon, a sub-item that opens with no marker gives the answer unknown unless another sub-item gives yes, and only the first line of each sub-item is read, so that a marker in a line deeper than the sub-item, or in a sub-item under it, is a detail and is not read. The item reads down to the next line at the left margin: a line written there, a continuation of a sub-item included, is no part of the item and is not read.

- **WAY-416** — zmiana: znika trzeci akapit o `gate_times.md`, a z drugiego punkt `Discarded attempt`, którego audyt już nie czyta. Pierwszy akapit zostaje.

  > For the command that counts the audit this decision prevails over WAY-344 in the cases that its sentences give, and in every other case WAY-344 binds that command. The command that counts the audit, in a file of a cycle's record that it reads from git history, gives the values that need a missing field as unknown, writes its result and ends with exit code 1 and a line `Error:` that names the file and the field — a field that an earlier form of the file never had being no missing field where the command reads the file as that form, which it does for a stage report that has no heading of its detailed section and holds a table of tokens by model, for one that has neither of its two time lines, and for one whose detailed section has no column *Files named*, and which gives the values that need that field as unknown, with no line `Error:` and no change of the exit code; a file of a tool that the cycle's own change changed is not read for that cycle (WAY-339), so none of its fields is missing and it gives no line `Error:`. The command that counts the audit, where a table of weights or a table of the costs of an occurrence in the register of problems lacks one of its levels, writes its result, gives the values that depend on the table as unknown and ends with exit code 1 and a line `Error:` that names the missing level.
  >
  > Where a stage report has neither of the two columns of the cache writes in its detailed section, that command reads the report as an earlier form too, with no line `Error:`, giving the cost with the writes standing inside *Input* and priced as input, an approximation, and no value unknown for the missing columns, while a stage report that has one of the two columns and not the other has a missing field, with the line `Error:`. Where the command that counts the audit reads a cycle's record that lacks a line or an item it reads of it — the line `Process pin` or `Target branch and base`, or the item `Process remarks on the-way`, `Discarded attempt`, `Review rounds`, `Plan` or `Slices returned too large` — the record is of an earlier form and no field is missing: the command gives the values that need it as unknown, with a reason that names the line or the item, no line `Error:` and no change of the exit code. Where the locations file has no key `repository` under `the-way`, no field is missing and that command takes the checkout in which its script lies.
  >
  > The command that counts the audit reads a `gate_times.md` of zero bytes, as a run of the gate stopped before it wrote a row leaves it, as it reads a copy of a record with no such file: the values of the runs of the gate are unknown, with a reason that says the file is empty, no field is missing, and the command gives no line `Error:` and no change of the exit code. A `gate_times.md` that holds any byte, white space alone included, is no empty file, and one with no table in it has a missing field.

- **WAY-417** — zmiana: znika Q1 i spadek czasu testów; Q2, Q3 i spadek miar kontekstu zostają, z medianą kosztu bez kwot niepełnych.

  > The answer Q1 of the audit, whether a contradiction with the settlements came out only after the code was written (WAY-404), is given for each group of cycles — the cycles of one version of the process, the cycles of a whole series, the cycles on one side of a comparison before and after a change (WAY-339) — as the number of its cycles that answer yes, the number that answer no and the number that answer unknown, never as one word taken from them. The answer Q2 of such a group is the answer that the sum of the slices planned and the sum of the slices returned too large over its cycles whose plans are read give, and the image of a series and each side of a comparison show the two sums beside it.
  >
  > The answer Q3, whether the median cost of a group is lower than that of the group it is set against, and the fall of a mechanism measure or of a gate time, a median lower than that of the group it is set against, stand only where two groups meet: a version against the previous version of its series, the cycles after a fix against the cycles before it. The image of a series, which sets no two groups against each other, gives a measure as its median and the number of its cycles with a known value.

- **WAY-421** — zmiana tylko w *Rejected*: „as the audit compares the runs of the gate (WAY-350)”. Zdania wiążące zostają.

Niezmiennik, który zadanie zmienia:

- **`audit-series-script-paths`** — zmiana: z listy znika skrypt zapisujący czasy testów i polecenie uruchamiające testy. „Each path of a script whose history `process-audit/audit_count.py` reads through `process-audit/version_analysis.py`, which it imports, to start a new series of the cost of cycles, of the measures of how a cycle's agents use context and the prompt cache or of the gate times — […] — is a file git tracks.”

Zadanie dotyka, a nie zmienia:

- **WAY-436:** „The session of the audit shows each series that holds a cycle or a comparison before and after a fix which the count of the earlier audit lacks, and each such comparison.”
- **WAY-435:** „The cycle records nothing new for this, and the script that counts the audit does not count it.” Sesja audytu dalej może czytać *Review rounds* i *Discarded attempt* jako zwykły tekst.
- **`audit-count-refuses-record-links`** (niezmiennik): „it reads no file through such a link and gives the values that need that file as unknown.” Obejmuje też czytane od teraz pliki zleceń.

## Settlements to record

Candidates: 8 shown, 8 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Audyt nie czyta i nie porównuje czasów testów; cykl dalej je zapisuje, a do porównania można wrócić, bo dane zostają. | sentence of WAY-350 | pytanie „Czy audyt po wycofaniu porównania ma w ogóle czytać plik z czasami testów?”; wybór Mariusza z 2026-12-22, N7 wariant b; odrzucone: dopisać cenę i zostawić porównanie — większość cykli i tak nie daje czasu; czytać czasy z GitHuba — nowe źródło danych i nowa seria | czy zostawić listę przebiegów |
| 2 | Recenzent nie oznacza uwag jako sprzecznych z ustaleniami, a audyt nie pyta, czy sprzeczność wyszła dopiero po kodzie. | sentence of WAY-337 | *To do* 2; wybór Mariusza z 2026-12-22, N8 wariant c; odrzucone: zostawić pytanie — recenzent dalej oznacza każdą blokującą uwagę, a z wyniku nic nie wynika; zawęzić definicję sprzeczności — nowa seria liczby uwag i zmiana instrukcji recenzenta | czy zostawić oznaczenie bez czytelnika i gdzie zapisać odrzucone warianty po wycofaniu WAY-404 |
| 3 | Udział poprawek w koszcie to dwie liczby: poprawki po recenzji i poprawki po uwagach człowieka. | sentence of WAY-337 | *To do* 4; krytyka, punkt 28, przyjęta przez Mariusza 2026-12-22 | czy podać jedną liczbę z szerszą definicją rundy |
| 4 | Gdy zapis nie wymienia poprawki po uwagach człowieka jako rundy, jej udział jest nieznany z powodem, a udział po recenzji zostaje podany. | sentence of WAY-337 | pytanie „Co pokazać jako udział poprawek po uwagach człowieka, gdy zapis nie wymienia takiej poprawki jako rundy?” | czy pokazać 0,0% albo ukryć obie liczby |
| 5 | Koszt cyklu, w którego raporcie etapów brakuje całej poprawki po uwagach człowieka, jest pokazany jako niepełny i nie wchodzi do median ani porównań, a przy medianie stoi liczba pominiętych cykli. | sentence of WAY-337 | pytanie „Czy koszt oznaczony jako niepełny wchodzi do median kosztu?” | czy liczyć go do mediany |
| 6 | Turę wiąże z rundą także plik uwag z opisu rundy, a gdy brakuje tury, plik zlecenia i późniejsza tura z raportem tej rundy. | sentence of WAY-337 | *To do* 3; krytyka, punkt 28, przyjęta przez Mariusza 2026-12-22; odrzucone: mocniej wymagać pliku uwag w wiadomości — reguła już stoi i mimo to została złamana; kontrola zapisu przed commitem — nowy krok w każdym cyklu | czy stosować dwie ostatnie reguły zawsze, co zmienia znane wartości |
| 7 | Turę, która służy rundom obu rodzajów, liczy się raz, w udziale po uwagach człowieka. | sentence of WAY-337 | *To do* 4; propozycja agenta, przyjęta przez doradcę dnia w imieniu Mariusza 2026-12-22: cztery znane cykle mają takie tury (3–5% kosztu) i we wszystkich zaczęła je uwaga człowieka | do której liczby ją dodać |
| 8 | Po poprawce po uwagach człowieka raport etapów i miary użycia kontekstu liczy się od nowa przed nową kopią zapisu. | skill or instruction file: `task-cycle/skill/correction.md` | *To do* 6; krytyka, punkt 28, przyjęta przez Mariusza 2026-12-22 | czy wystarczy skopiować stary plik |

## Out of scope

- Czytanie czasów testów z GitHuba.
- Oznaczenie czasu pracy cyklu i miar użycia kontekstu jako niepełnych tam, gdzie niepełny jest koszt. Punkt 6 *To do* zapobiega temu w następnych cyklach.
- Poprawianie dawnych zapisów cykli i ponowne liczenie ich raportów etapów.
- Kontrola zgodności *Review rounds* z raportem etapów w trakcie cyklu.
- Zmiana `task-cycle/cycle_stages.py`, także jego opisu, bo zaczęłaby nową serię kosztu.
