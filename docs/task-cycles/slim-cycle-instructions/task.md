---
title: "the way: odchudzić instrukcje cyklu zadania"
status: draft
created: 2026-12-22
updated: 2026-12-22
tags: [zadanie]
related: "the project's note in the author's notes"
---

# the way: odchudzić instrukcje cyklu zadania

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Agent prowadzący zadanie czyta za każdym razem około 155 KB reguł. Część każe robić rzeczy, które od dawna nic nie dały, a część mówi to samo w kilku miejscach.
- Odczuwają to agenci w każdym cyklu, bo czytają i wykonują zbędne kroki, oraz Mariusz, bo płaci za to czasem i limitem.
- Bez zmiany nic się nie zepsuje, ale każdy cykl dalej czyta całość, a instrukcje, które od połowy listopada urosły z 206 do 290 KB, rosną dalej.

### To do

1. Cykl nie ustala już listy testów, które padały przed zmianą.
   - Znika bramka uruchamiana na stanie wyjściowym i przepisywanie listy z poprzedniego cyklu: `task-cycle/skill/SKILL.md`, krok 4, od „Record the base commit and the checks already failing on it” (około linii 161), oraz `task-cycle/record_template.md`, *Verification*, od „Record the checks already failing on the base” (około 184). Commit wyjściowy dalej się zapisuje.
   - Zostaje jedno: gdy końcowa bramka jest czerwona, cykl uruchamia na stanie wyjściowym same padające sprawdzenia (testy, linter i każde inne sprawdzenie bramki), żeby odróżnić błąd zmiany od błędu zastanego. Stan wyjściowy to ostatni commit gałęzi docelowej, który gałąź zadania już zawiera (`git merge-base HEAD origin/<gałąź docelowa>`): przed dołączeniem jej nowych zmian początek cyklu, po dołączeniu ostatni dołączony commit. Ten przebieg służy tylko diagnozie i nie zamienia czerwonego wyniku w zielony. Sprawdzenia, które pada także tam, cykl nie naprawia: stoi ono w *Checks* prośby, jak dziś.
   - Krok, w którym zadanie zmienia wersję the way (krok 2, „and is not among the checks failing on the base is work the task carries”, około 57), rozpoznaje tak samo: gdy bramka po zmianie wersji jest czerwona, cykl uruchamia padające sprawdzenia na stanie wyjściowym, a pracą zadania są te, które tam przechodzą.
   - Razem z tym zmieniają się miejsca, które z listy korzystają: WAY-160, `task-cycle/skill/request_template.md` (punkt 4 „save one that fails on the base too”, około 243; *Checks* „the list of failing tests it took from the earlier cycle's final gate”, około 527; wariant „A reserved choice”, około 603) i `task-cycle/skill/reserved_return.md` („the checks failing on it and the record”, „whose failing checks step 4 recorded”).
2. Znika `task-cycle/record_form_check.py` z testami `task-cycle/test_record_form_check.py` i wszystko, co każe go uruchomić albo o nim mówi: `SKILL.md`, „The check of the form of the rounds” (około 899) i jego przebiegi w kroku 12 i w „The record before it is committed”; `request_template.md` (punkt 10, *Checks*, wariant „A remarks listing, or a listing of the check of the form of the rounds, held wrong”); `record_template.md` („or of `task-cycle/record_form_check.py` the cycle holds wrong”); wiersz w `guidelines/coding-check.md`; WAY-287. Forma wpisu *Review rounds* zostaje bez zmian, bo czyta ją audyt.
3. `task-cycle/remarks_check.py` sam dopisuje do uwag o procesie w `cycle.md` te uwagi z raportów agentów, których tam brakuje.
   - Dopisuje każdą brakującą uwagę słowo w słowo, osobno dla każdego raportu, który ją podaje, pod wpisem *Process remarks on the-way*. Przed uwagą stoi sama ścieżka raportu, bez nazwy etapu, liczona od katalogu zapisu (`reports/<plik>.md`), żeby raport dało się otworzyć i z oryginału, i z kopii. Formę wpisu w `record_template.md` zmienia to samo zadanie.
   - Tylko dopisuje: istniejących linii nie zmienia i nie usuwa. Jedyny wyjątek to słowo `none` we wpisie bez uwag, które znika, gdy pojawia się pierwsza uwaga.
   - Wypisuje, ile uwag dopisał i z których raportów. Raport, którego nie da się przeczytać, kończy go błędem, a `cycle.md` zostaje wtedy bez zmian.
   - Dopisuje tylko wtedy, gdy wywołanie wprost o to prosi. Bez tego dalej tylko wypisuje braki i nie zmienia żadnego pliku. Tak działa na oczyszczonej kopii zapisu, na której nic się nie dopisuje.
   - Znika polecenie ręcznego przepisywania po każdym raporcie (`SKILL.md`, „For each stage report, copy every item under”, około 90) i kroki dopisywania z listy skryptu („Append each listed item to the process remarks word for word”, około 890). Prowadzący cykl dalej czyta tę sekcję w każdym raporcie.
   - Zmieniają się WAY-260 i WAY-294, a WAY-295 jest wycofana. Z nią znika droga dla linii, którą prowadzący uznał za pomyłkę skryptu: „A listing you hold wrong” w `SKILL.md`, punkt 10 i jego wariant w `request_template.md` oraz odwołania do WAY-295.
4. Prośba o scalenie nie przypomina o przeglądzie fundamentu, gdy otwarte zadanie przeglądu stoi w backlogu. Gdy zadania nie ma albo backlogu nie da się odczytać, przypomnienie zostaje takie jak dziś. Miejsca: `SKILL.md`, krok 13, „to point to the line where it stands” (około 810); `request_template.md`, *How to merge*, „Where the line stands, the reminder points to it by its name” (około 508); WAY-300.
5. Pięć reguł, które ten sam agent czyta w kilku miejscach, stoi w jednym, a pozostałe miejsca do niego odsyłają:
   - **Brak wyniku z GitHuba w 30 minut:** procedura stoi w `SKILL.md`, krok 12. Odsyłają: krok 10, `record_template.md` (*Verification*), `request_template.md` (punkt 4 i *Checks*), `correction.md`. Oba szablony dalej mówią, co wpisać w swoje pole, razem z rozróżnieniem między brakiem odpowiedzi a sprawdzeniem, które ruszyło i nie skończyło.
   - **Zatrzymanie cyklu w zablokowanej prośbie:** jedna procedura i same różnice przy każdym powodzie. Dziś opisują ją: `SKILL.md`, akapit od „Where none of the four settles it” (około 330) i krok 9, podpunkt 4, „An executor of the strongest class that fails” (około 546); `blocked_finding.md`; `reserved_return.md`, „Open the request”. Różnice, które zostają, wylicza *Context*. Jedna rzecz zmienia zachowanie: zdanie `blocked draft, opened on this commit` wpisuje się do zapisu przy każdym zatrzymaniu, w którym prośba powstaje po zapisie, także po kawałku, który nie udał się dwa razy. Opis prośby o scalenie wymienia to jako zmianę zachowania.
   - **Porzucona próba:** forma wpisu stoi w `record_template.md`, *Discarded attempt*. Cztery inne miejsca (`SKILL.md` dwa razy w „Design and execution choice”, `correction.md`, `reserved_return.md`) podają tylko powód i odesłanie.
   - **Przyczyna poprawki:** reguła źródła i rodzaju stoi w `correction.md`, od „Before the record's copy is prepared, add the correction's line”. W `record_template.md` zostaje sama forma wiersza i odesłanie.
   - **Test, który raz pada, a raz przechodzi:** reguła stoi w `SKILL.md`, krok 10. W `record_template.md` zostaje to, co wpisać, i odesłanie; polecenie ustalenia części mapy, których dotyczy zadanie, stoi raz, w kroku 13.

### Acceptance criteria

- Opis prośby o scalenie podaje rozmiar plików `.md` w `task-cycle/` przed zmianą (289 969 bajtów na commicie `49639a42`) i po niej, a rozmiar po zmianie jest mniejszy.
- Każdą parę łączonych opisów porównano zdanie po zdaniu, a raport autora wymienia każdą znalezioną różnicę i miejsce, w którym teraz stoi. Gdy opisy sobie przeczą, zostaje wersja zgodna z decyzją fundamentu, a gdy decyzja milczy, wersja z miejsca wskazanego w *To do* 5; opis prośby wymienia każdą taką sprzeczność.
- Testy skryptu uwag sprawdzają, że dopisanie nie rusza istniejących linii i że drugie uruchomienie na tym samym zapisie nic nie zmienia.
- Numery rodzajów punktów w `request_template.md` się nie przesuwają: usunięty punkt zostawia lukę, bo po numerze wskazują je zapisy poprawek (`item <n>`).
- Audyt procesu czyta wcześniejsze zapisy cykli tak samo jak przed zmianą.

### Questions to settle

- Co dzieje się z linią, którą skrypt uzna za uwagę agenta, choć nią nie jest?
  - Answer: skrypt dopisuje wszystko, co uzna za uwagę, a decyzja WAY-295 znika w całości razem z punktem prośby o pomyłce skryptu. Skrypt tylko dopisuje, przy drugim uruchomieniu nie powtarza uwagi, podaje liczbę dopisanych uwag i raporty, a raport nie do odczytania kończy go błędem.
  - Not chosen:
    - WAY-295 zostaje dla skryptu uwag, a prowadzący opisuje fałszywą linię we własnej uwadze i w prośbie — zostaje czytanie i około 4 KB opisu rzadkiego przypadku.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „1 a”; „skrypt tylko dopisuje. Nie zmienia i nie usuwa istniejących linii, a drugie uruchomienie nie dopisuje tej samej uwagi ponownie; oba zachowania mają test.”
- Czy dopisana przez skrypt uwaga podaje nazwę etapu, której skrypt nie zna?
  - Answer: nie, podaje samą ścieżkę raportu, która pozwala go otworzyć z samego zapisu cyklu.
  - Not chosen:
    - skrypt wyprowadza nazwę etapu z nazwy pliku — więcej kodu i testów, a wynik powtarza ścieżkę stojącą obok.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „2 a”; „ścieżka ma prowadzić do raportu tak, żeby dało się go otworzyć z samego zapisu cyklu.”
- Czy zatrzymanie po kawałku, który nie udał się dwa razy, wpisuje do zapisu cyklu to samo zdanie o zablokowanej prośbie co pozostałe zatrzymania?
  - Answer: tak, zdanie obowiązuje przy każdym zatrzymaniu, w którym prośba powstaje po zapisie; opis prośby o scalenie wymienia to jako zmianę zachowania.
  - Not chosen:
    - różnica zostaje — o wyjątku trzeba napisać osobno, a stan planu dalej nie wskaże takiej blokady z zapisu.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „3 a”; „wymień to w opisie prośby jako zmianę zachowania, bo reszta punktu 5 to samo łączenie opisów.”
- Na jakim stanie cykl sprawdza padający test, gdy bramka czerwienieje dopiero po dołączeniu zmian z gałęzi docelowej?
  - Answer: na ostatnim commicie gałęzi docelowej, który gałąź zadania już zawiera (`git merge-base HEAD origin/<gałąź docelowa>`); jedna reguła obejmuje stan przed dołączeniem zmian i po nim.
  - Not chosen:
    - zawsze stan z początku cyklu — test zepsuty przez cudzą zmianę wygląda na błąd zadania i cykl może go naprawiać.
    - osobna reguła dla stanu po dołączeniu zmian — kilka zdań więcej w kroku 10.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-22: „jedna reguła zamiast dwóch: stan wyjściowy to ostatni commit gałęzi docelowej, który gałąź zadania już zawiera”.

## Context

- Reguła stanu wyjściowego działa, bo cykl zakłada gałąź zadania z gałęzi docelowej i dołącza jej zmiany scaleniem, nigdy przez rebase (`correction.md`, „merge, never rebase”).
- Zakres przyjął Mariusz 2026-12-22 („wszystko tak jak rekomendujesz”, słowa przekazane przez sesję t2kh).
- Źródła: the note of the review of the foundation of 2026-12-22, sekcja 7 (plik w katalogu `_zadania` projektu „Proces pracy nad produktem”, bo w projekcie Loop leży drugi o tej samej nazwie), a pełne cytaty powtórzeń w that review's appendix of repeated descriptions. Punkt 2 to tam Z31, punkt 3 to Z1, punkt 4 to Z3, a punkt 5 to kolejno Z4, Z20, Z21, Z22 i Z23.
- Numery linii dotyczą commita `49639a42`.
- Dowody: lista testów padających przed zmianą była pusta w 30 ostatnich przebiegach; sprawdzenie formy rund dało jedno zastrzeżenie na 352 wywołania; pierwsze uruchomienie skryptu uwag wypisało braki w około 36 z 55 cykli the way i 57 z 80 cykli loop2, więc ręcznego przepisywania po każdym raporcie zwykle nikt nie robi.
- Punkt 4 zastępuje listopadową decyzję Mariusza, żeby przypomnienie powtarzać: w loop2 powtórzyło się w 41 prośbach, a przeglądu w tym czasie nie było.
- Różnice między powodami zatrzymania poza zdaniem o zablokowanej prośbie, które muszą przetrwać łączenie:
  - kawałek nie udał się dwa razy: gałąź cofa się do stanu wyjściowego kawałka, a bramka idzie na własnym komputerze;
  - pytanie o test albo o przeniesienie kodu przy limicie rozmiaru: gałąź się nie cofa, próba nie jest porzucona, ponownej próby nie ma, a pytanie o test zadane w poprawce wraca otwartą prośbę do stanu roboczego;
  - uwaga blokująca, która została po poprawce: gałąź się nie cofa, nie ma trzeciej rundy, dalszych kawałków, kroku powrotu ani uzgodnienia z gałęzią docelową, a bramka idzie na własnym komputerze;
  - wybór technologii zastrzeżony dla człowieka: próba jest porzucona, a gałąź cofa się do zapisanego stanu wyjściowego; bramka nie idzie wcale, a prośba otwiera się na commicie, który dodaje zapis, przed commitem, który go usuwa; w poprawce cofają się tylko commity tej poprawki.
- `remarks_check.py` importują skrypty audytu (`process-audit/`), które biorą z niego podział zapisu na linie, więc te funkcje zostają.
- Nocny przegląd cykli wycina uwagi z zapisu po nagłówku wpisu i nie czyta z nich nazwy etapu.
- `agent-instructions/README.md` też opisuje brak wyniku z GitHuba w 30 minut, ale czyta go agent pracujący nad the way bez cyklu, więc ten opis zostaje.
- Zadanie on what a decision names when tests hold the rest, in the same backlog idzie po tym, bo oba zmieniają te same decyzje.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Wpisy, które zadanie zmienia, stoją z pełnym brzmieniem wiążącym, a pozostałe ze zdaniem, którego dotyka.

Zadanie zmienia:

- **WAY-160** — zmiana: odpada przebieg bramki na stanie wyjściowym i końcówka ostatniego zdania, o liście padających testów dla następnego cyklu; reszta tego zdania zostaje, bo audyt poznaje po niej cykl z bramką na GitHubie; zostaje też uruchomienie padających sprawdzeń na stanie wyjściowym po czerwonej bramce.

  > The final gate of a task cycle is the product's gate on the tree that goes into the request, and the request gives its command and exit code, or the CI run's, and names each check that failed or did not run; a check that did not run is unchecked, never passed. The gate's run on the cycle's own system is the orchestrator's alone: no author, executor or reviewer runs it, and neither a plan's *Checks* nor a handoff names a run of it. Where CI runs on a request whose code is finished — one open for review, or one that waits only for human actions in the cycle — the CI run on the head pushed last is the final gate, and the orchestrator runs no full gate itself at the end of the cycle or after the merge with the target branch; the run on the base of the task branch and the run after the pin of the-way moves stay the orchestrator's own, since no request stands then, and where CI runs on no request, or the request is left blocked for unfinished code, the orchestrator runs the gate itself on the tree that goes into it, save where that tree is one already run.
  >
  > The orchestrator waits for the result of the CI run on each head it pushes to the request, a correction's included, treats a red result as a failed gate, handled as the cycle's gate gives — a fix and its review and the wait for the run on the new head, save a check outside the task's scope that passes when run again, which WAY-261 governs — and puts the result into the request's description. Where the run gives no result within 30 minutes of the push — it does not start, it stands in a queue, a check that started has not ended or the host does not answer — the orchestrator runs the gate itself on the tree of that head, and the description says that CI did not answer and that the gate ran on the cycle's own system; where a check that started has not ended, the description says, wherever it speaks of that run, that CI gave no result in those 30 minutes and how long each such check had run, in place of saying that CI did not answer; a request the cycle leaves blocked for unfinished code is out of that wait, its description saying that the result of the CI run stands on the request's page and was not waited for. Where CI is the final gate, the cycle's record says so before it is copied, and names the request whose description gives the result, so that the next cycle takes the list of failing tests from there.

- **WAY-260** — zmiana: uwagi dopisuje skrypt, nie prowadzący cykl, a uwadze towarzyszy sama ścieżka raportu, bez nazwy etapu.

  > Every task-cycle stage's report states each thing the agent looked for and did not find, or found unclear, wherever it arose, or `none`; it keeps this separate from the report's account of each reach beyond the dispatch. The orchestrator copies every such item other than `none` word for word, with the stage name and full report path, into the cycle record's *Process remarks on the-way*, without combining repeated items.

- **WAY-294** — zmiana: skrypt sam dopisuje brakujące uwagi, każdą ze ścieżką raportu bez nazwy etapu; na oczyszczonej kopii dalej tylko wypisuje.

  > Before every commit that adds the cycle record to the product's repository, the orchestrator runs the-way's script that lists each item other than `none` under **Searches not found or unclear** in the record's stage reports — the `.md` files of the cycle's `reports/` directory whose name holds neither `handoff` nor `findings` — that the record's process remarks do not hold word for word, appends each listed item word for word with its stage name and full report path, and runs the script again until it lists nothing. The commits that add the record are its copy for a request, the repetition of that copy in a correction after review, and the copy of a request blocked for any cause. The script only lists, and an item that two reports give is listed again until the remarks hold it twice; a report without the section gives no item and does not end the script with an error, which narrows WAY-344 for the reports this script reads.

- **WAY-295** — zmiana: wycofana w całości, numer trafia na listę wycofanych.

  > Where the orchestrator of a cycle holds a listing of the remarks check of WAY-294 to be an error of the script, with evidence it can name, the record is archived all the same and the script is not changed in that cycle: the orchestrator enters the case in the record's process remarks as a case of the script, not as an item of its stage, and names it in the request's section for the human's decisions. In that case the repeated run of WAY-294 does not hold the archive back.
  >
  > A listing of the script that checks the record's item *Review rounds*, `task-cycle/record_form_check.py`, which the orchestrator holds to be an error of that script with evidence it can name, takes the same way: the record is archived all the same, that script is not changed in that cycle, and the orchestrator enters the case in the record's process remarks as a case of the script and names it in the request's section for the human's decisions.

- **WAY-287** — zmiana: z listy odpada zastrzeżenie skryptu uwag i skryptu formy rund (WAY-295).

  > The section of a request's description for the human's decisions holds everything whose merge needs the human's yes — the cycle's choices beyond the task's content, the steps skipped and the checks not run, the incomplete reading of the review of the whole change where its reviewer did not read the index of its whole selection or itself named a decision concerning the change as unread, and the gap was not closed on the way by that reviewer, or a fresh one, reading what stayed unread, the unfixed findings the product's user or the human working with the process will feel, the decisions of the task's own sections, in a blocked request what the cycle needs to go on, the human actions, the changed invariant tests, surfaces and *Violated* marks, the additions a change makes to a product's logging scope, a listing of the remarks check or of the check of the record's item *Review rounds* that the cycle holds wrong (WAY-295), an error of the form check that the cycle holds wrong, the pairs that give the cause of a correction after the request opened, each descriptive `TODO` in an invariant's *Rests on* or *Derives from* or in a decision's *Based on* or *Relations* that stands on the main branch after the change (WAY-71), and the foundation entries the human did not see at the task document.
  >
  > The section stands in three groups, headed *Needed from you*, *Fix or let through* and *You accept by merging*, in this order: what the request cannot go on without, an answer or an action of the human; what the cycle did not do or did not fix and can still be done in this request, which the human has done there, makes a task of or lets through; and what the cycle did within its authority, which the human accepts by merging and which waits for no separate answer. Every group stands, reading `none` where it holds no item, the items are numbered in one run through the three groups, and the section reads `none` alone where no group holds an item, which says that nothing else in the request waits for the human's yes. A blocked request keeps the same skeleton, with `blocked` in its first sentence and what the cycle needs, in plain words, and the stages it did not run because it stopped, under *Needed from you*, while each remaining finding stands with its place in the code in the lower part.
  >
  > Another decision may add a kind of item to one of the three groups, naming the group, and the template of a request's description lists every kind.

- **WAY-300** — zmiana: gdy otwarte zadanie przeglądu stoi w backlogu, prośba nic nie mówi o przeglądzie.

  > At the end of every task cycle the orchestrator counts the merges to the main branch since the last review tag, and from the threshold of the reminder script on, the description of each request the cycle writes says, in its part for the human who merges, that the foundation waits for a review. The reminder blocks nothing, the threshold is one number for every product, which no product sets for itself, and a repository with no review tag counts from the start of its history.
  >
  > From the threshold on, the orchestrator reads the product's backlog for an open line of the review of this repository — a line whose name holds the name of the skill `review-foundation` and the name of the repository, which is the same in every cycle, open as the rules of the task place say (WAY-107). Where no such line stands, or the backlog cannot be read, the sentence asks the human to add the task of the review and gives what its name holds, the number of merges, the tag of the last review and the skill that starts the review; where the line stands, the sentence points to it and does not urge. The cycle adds and changes no line of the backlog (WAY-140).

- **blocked-request-wording** (niezmiennik) — zmienia się tylko wtedy, gdy po połączeniu opisów zdanie o zablokowanej prośbie stanie w innym pliku; razem z nim zmienia się wtedy jego test, `project-level/test_blocked_request_line.py`.

  > The wording that `project-level/plan_state.py` takes for the field *Request URL and status* of a record committed before its request exists stands, word for word and in backticks, in `task-cycle/skill/reserved_return.md` and in `task-cycle/skill/blocked_finding.md`.

Zadanie dotyka, a nie zmienia:

- **WAY-136:** „The executor of a slice decides whether a failing test is the fault of its slice by a measure on the slice's base, running there only the tests that failed for it:”
- **WAY-162:** „Where a blocking finding remains after that review of the fix, no third round runs, the orchestrator does not rule on it, no further slice is made, and the cycle opens a draft request marked `blocked` that lists each remaining blocking finding with its place in the code and its reason, what the fix tried, and the time, models and tokens the cycle has used so far, from its record of stages, with the number of review rounds.”
- **WAY-261:** „The red result of the first run of the gate on the final tree stays the result of the gate, also where the check that failed is one outside the task's scope that passes when run again; the cycle does not stop for it, and the request names that check and the task that fixes it, or proposes that task where none exists.”
- **WAY-269:** „A cycle that meets a reserved choice before its request opens ends with its attempt discarded, its task branch holding, above its base or the commit that moved the pin, only the commit that adds its record and the commit that removes it, and a draft request marked `blocked` that names the choice, says what did not run and why, and settles nothing;”
- **WAY-309:** „The check of WAY-294 runs on the original before the copy is made, the cleaning is one rewriting of every text file of the copy, and the check runs once more on the cleaned copy, where an item it lists is made to read the same in the report and in the remarks, not appended again.”
- **WAY-337:** „the cycle's record names each round by that path”
- **WAY-344:** „a missing field ends the script with exit code 2 and a message that names the file and the field,”
- **WAY-365:** „The work stops to ask the human, in a task's cycle at a blocked draft request, only where no part can be split off so.”
- **WAY-404:** „The cycle writes the mark into the sub-item of the round in the record's item *Review rounds*, and the audit of the process takes from that mark, with the marker of a discarded attempt (WAY-405), and never from the text of a reviewer's remarks, whether a contradiction with the settlements came out only after the code was written.”
- **WAY-405:** „The reason of a discarded attempt stands at the start of the record's item *Discarded attempt* as `reason: ` and one of three markers in backticks — `open design choice`, `reserved choice` or `size` — or, where the cycle discarded more than one attempt, at the start of each sub-item under the item, one sub-item for each attempt; the item reads `none` where no attempt was discarded.”
- **WAY-410:** „The executor of a slice that returns such a question gets no retry on a class higher, which narrows the retry of WAY-229; where no source settles the question, the blocked draft opens at once.”

## Settlements to record

Candidates: 7 shown, 7 accepted — 2026-12-22

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Cykl nie ustala listy testów padających przed zmianą; gdy bramka jest czerwona, uruchamia padające sprawdzenia na ostatnim commicie gałęzi docelowej, który gałąź zadania już zawiera, żeby odróżnić błąd zmiany od błędu zastanego. | sentence of WAY-160 | *To do* 1; wybór „a, usunąć” w notatce audytu procesu z 2026-12-22, pytanie 5.1; odrzucone: dalej ustalać listę, która jest pusta; pytanie „Na jakim stanie cykl sprawdza padający test, gdy bramka czerwienieje dopiero po dołączeniu zmian z gałęzi docelowej?” | czy przebieg na stanie wyjściowym znika całkiem, czy zostaje dla czerwonej bramki |
| 2 | Uwagi agentów dopisuje do zapisu cyklu skrypt, nie prowadzący cykl. | sentence of WAY-294 | *To do* 3; zakres przyjęty 2026-12-22, pozycja Z1 przeglądu | czy skrypt dalej tylko wypisuje braki, a prowadzący je przepisuje |
| 3 | Uwadze w zapisie towarzyszy sama ścieżka raportu, bez nazwy etapu. | sentence of WAY-260 | pytanie „Czy dopisana przez skrypt uwaga podaje nazwę etapu, której skrypt nie zna?” | skąd skrypt ma wziąć nazwę etapu |
| 4 | Skrypt dopisuje wszystko, co uzna za uwagę, a pomyłki skryptu cykl osobno nie zgłasza; WAY-295 jest wycofana. | sentence of WAY-294 | pytanie „Co dzieje się z linią, którą skrypt uzna za uwagę agenta, choć nią nie jest?” | czy zostawić drogę dla linii uznanej za błędną |
| 5 | Prośba nie wymienia zastrzeżeń skryptu uwag ani skryptu formy rund. | sentence of WAY-287 | *To do* 2 i 3 | czy lista spraw dla człowieka dalej je nosi |
| 6 | Prośba nie mówi o przeglądzie fundamentu, gdy otwarte zadanie przeglądu stoi w backlogu. | sentence of WAY-300 | *To do* 4; zakres przyjęty 2026-12-22, pozycja Z3 przeglądu; odrzucone: pisać przypomnienie rzadziej | czy zostawić zdanie wskazujące linię zadania |
| 7 | Zdanie o zablokowanej prośbie wpisuje się do zapisu przy każdym zatrzymaniu, w którym prośba powstaje po zapisie. | skill or instruction file: `task-cycle/skill/` (wspólna procedura zatrzymania) | pytanie „Czy zatrzymanie po kawałku, który nie udał się dwa razy, wpisuje do zapisu cyklu to samo zdanie o zablokowanej prośbie co pozostałe zatrzymania?” | czy zachować różnicę między powodami zatrzymania |

## Out of scope

- Pozostałe pozycje sekcji 7 przeglądu i jego propozycje N, w tym N15: co zrobić, gdy wynik z GitHuba przyjdzie po terminie. Czekają na rozmowę z Mariuszem.
- Opisy testów w decyzjach (pole *Verification*), poza zdaniami, które ta zmiana czyni nieprawdziwymi: osobna sprawa.
- Próba, na jakim modelu pracuje recenzent, zostaje bez zmian (decyzja Mariusza z 2026-12-22).
