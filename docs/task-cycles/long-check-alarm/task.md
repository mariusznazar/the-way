---
title: "the way: cykl zadania alarmuje o długim sprawdzeniu przed scaleniem i proponuje zadanie na jego przyspieszenie"
status: draft
created: 2026-12-05T13:00
updated: 2026-12-05
tags: [zadanie]
related: "the project's note in the author's second brain"
---

## Po co to

- **Jak jest dziś:** nikt nie pilnuje, ile trwają sprawdzenia przed scaleniem ani czy biegną równolegle. W loop2 pełny pomiar balansu gry trwa około 25 minut na jednym rdzeniu z dwudziestu dostępnych i zauważono to dopiero przy doprecyzowaniu zadania, które ma go wydłużyć.
- **Kto to odczuwa:** Mariusz i agent w cyklu zadania. Każde długie sprawdzenie wymagane przed scaleniem to czekanie przy każdej prośbie o scalenie, a przy wielokrotnym strojeniu robią się z tego godziny.
- **Co jeśli nic:** każdy produkt odkrywa problem sam, zwykle późno, i łata go osobnym zadaniem. Do 30 minut czas cykli rośnie po cichu; sprawdzenie dłuższe niż 30 minut cykl przerywa i oznacza jako niewykonane.

# the way: cykl zadania alarmuje o długim sprawdzeniu przed scaleniem i proponuje zadanie na jego przyspieszenie

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Cykl zadania the way nie mówi człowiekowi, że sprawdzenie przed scaleniem trwa długo, więc wydłużenie wychodzi na jaw późno albo dopiero wtedy, gdy cykl przerwie sprawdzenie po 30 minutach (WAY-255) i odda je jako niewykonane.
- W loop2 pełny pomiar balansu trwa 23 min 21 s na jednym rdzeniu z dwudziestu i ma się wydłużyć; Mariusz: „zastanawiam się czy to nie powinno być właściwością the way, żeby dążyć do zoptymalizowania wykonywania testów dbając o dodawanie do wytycznych optymalizacji i równoleglenia testów” (2026-12-05).

### To do

1. Cykl zadania zna czas każdego przebiegu bramki produktu, na który czeka: przebiegu na własnym komputerze, który dziś mierzy `task-cycle/gate_times.py` razem z liczbą innych przebiegów bramki idących obok, i każdego sprawdzenia CI, które jest bramką końcową (WAY-160), liczonego od jego startu do końca, bez czasu w kolejce (pytanie 4).
2. Agent cyklu, którego polecenie sprawdzenia trwało dłużej niż 15 minut albo zostało przerwane po 30 minutach (WAY-255), podaje w swoim raporcie to polecenie i jego czas (pytanie 2).
3. Gdy przebieg bramki, sprawdzenie CI albo polecenie z punktu 2 trwało dłużej niż 15 minut — także przebieg spowolniony przez inne przebiegi obok (pytanie 3) i sprawdzenie CI, które wystartowało i po 30 minutach od wysłania zmian nie ma wyniku (pytanie 4) — opis prośby o scalenie pokazuje to człowiekowi jedną pozycją na każde długie sprawdzenie, z jego najdłuższym przebiegiem w cyklu: które sprawdzenie, ile trwało, ile innych przebiegów bramki szło obok, i propozycję zadania na jego przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić (pytanie 1).
4. Gdy w liście zadań produktu stoi już otwarte zadanie przyspieszające to sprawdzenie, pozycja z punktu 3 tylko je wskazuje, jedną linią, zamiast proponować nowe; gdy listy nie da się odczytać, pozycja proponuje zadanie i mówi, że listy nie sprawdzono (pytanie 3).
5. Polecenie przerwane po 30 minutach (WAY-255) stoi w opisie prośby raz: jako niewykonane sprawdzenie, z dopiskiem „przerwane po 30 minutach” i propozycją przyspieszenia albo wskazaniem otwartego zadania z punktu 4 (pytanie 5).

### Questions to settle

- 1. Czy i w jakiej postaci the way pilnuje czasu sprawdzeń przed scaleniem?
  - Answer: d — cykl sam mierzy czas bramki i każdego innego sprawdzenia przed scaleniem i gdy coś przekroczy próg poniżej 30 minut, prośba o scalenie pokazuje to z propozycją zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić; wytyczne testowania produktu się nie zmieniają.
  - Not chosen:
    - a) nic nie zmieniać — dziś nic nie kosztuje, ale każdy produkt odkrywa problem sam, a sprawdzenie dłuższe niż 30 minut wypada jako niesprawdzone; brakuje tego, czego chce zadanie: problem dalej rośnie po cichu.
    - b) reguła w szablonie wytycznych testowania, tylko o bramce (ile może trwać pełny przebieg i co biegnie równolegle, przegląd wytycznych o to pyta) — jedna reguła więcej w każdym produkcie; nie obejmuje przypadku loop2, bo pomiar balansu nie jest w bramce.
    - c) reguła w szablonie wytycznych testowania o wszystkich długich sprawdzeniach wymaganych przed scaleniem, z sufitem poniżej 30 minut i sposobem zrównoleglenia — każdy produkt wypełnia regułę, nawet bez długich sprawdzeń; przyrząd, który nie jest testem, ląduje w wytycznych testowania; reguła powstaje raz, często zanim cokolwiek się wydłuży (w loop2 wytyczne powstały, zanim pomiar urósł).
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „1 d. Uzasadnienie: problem to wydłużenie, którego nikt nie zauważa, a reguła spisana raz w wytycznych go nie wykryje; pomiar przy każdym cyklu wykryje go w każdym produkcie i nic nie każe wypełniać (lepiej i taniej naraz). Cel Mariusza, czyli optymalizacja i równoleglenie, realizuje propozycja zadania na przyspieszenie, którą d pokazuje przy przekroczeniu progu — niech ta propozycja mówi, które sprawdzenie jest długie i czy da się je zrównoleglić.”
- 2. Przy jakim czasie cykl alarmuje?
  - Answer: 15 minut jednego przebiegu bramki albo jednego polecenia sprawdzenia — połowa sufitu 30 minut z WAY-255 — oraz każde polecenie przerwane po 30 minutach.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „Próg ustaw tak, żeby alarm przyszedł wyraźnie przed sufitem 30 minut z WAY-255”; wartość 15 minut ustawił agent doprecyzowania na to polecenie.
- 3. Czy alarm liczy przebieg bramki spowolniony przez inne przebiegi na tym samym komputerze? Bramka samego the way trwała 751,870 s bez towarzystwa (`docs/task-cycles/recommendation-not-below-goal/gate_times.md`, 2026-11-25) i 23–40 minut obok kilku sesji (uzasadnienie WAY-350).
  - Answer: a — liczy każdy przebieg, a opis prośby podaje, ile innych przebiegów szło obok; przy otwartym zadaniu na przyspieszenie alarm tylko na nie wskazuje, jedną linią.
  - Not chosen:
    - b) liczy tylko przebieg bez towarzystwa, jak porównanie audytu (WAY-350) — mniej alarmów, ale umyka przypadek, w którym czeka się najdłużej.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „3 a — liczby takie, jakie są (Mariusz naprawdę tyle czeka); szum ogranicza to, co już opisałaś: przy otwartym zadaniu na przyspieszenie alarm tylko na nie wskazuje, jedną linią.”
- 4. Czy alarm dotyczy sprawdzenia w CI, które wystartowało i po 30 minutach od wysłania zmian nadal nie ma wyniku?
  - Answer: a — tak; sprawdzenie, które ruszyło i trwa ponad 15 minut, dostaje alarm, a kolejka i awaria serwera CI nie. GitHub podaje dla każdego sprawdzenia stan (`queued`, `in_progress`, `completed`) i pola `started_at` i `completed_at` (`gh api repos/{owner}/{repo}/commits/2230b956/check-runs`, repozytorium the way, odczyt 2026-12-05: `tests` 19:01:08–19:03:07, `tests-windows` 19:01:08–19:13:58, oba `completed`); start od kolejki odróżnia stan `in_progress`. Nie sprawdzono, co pole `started_at` zawiera dla sprawdzenia, które jeszcze stoi w kolejce.
  - Not chosen:
    - b) nie, wynik CI zostaje tylko jako niewykonany — umyka dokładnie długie sprawdzenie, o które chodzi w zadaniu.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „4 a — sprawdź teraz, czy GitHub podaje moment startu sprawdzenia (check runs mają pole started_at) i zapisz to w dokumencie”.
- 5. Czy polecenie przerwane po 30 minutach stoi w opisie prośby raz, jako niewykonane sprawdzenie z dopiskiem o czasie i propozycją przyspieszenia, czy dwa razy: osobno jako niewykonane i osobno jako alarm?
  - Answer: a — raz.
  - Not chosen:
    - b) dwa razy — człowiek dostaje to samo pytanie dwa razy.
  - Source: doradca dnia w imieniu Mariusza, 2026-12-05: „5 a.”

## Context

- Decyzja WAY-255 (`foundations/decisions.md` repozytorium the way, nagłówek „WAY-255 — How does an agent of a task's cycle wait for a command that runs long?”) każe agentowi przerwać polecenie po 30 minutach; sprawdzenie, które ono reprezentowało, cykl wpisuje jako niewykonane. Zdanie wiąże agentów, których wysyła orkiestrator, więc przebiegu bramki uruchamianego przez samego orkiestratora nie przerywa.
- `task-cycle/gate_times.py` zapisuje już czas każdego przebiegu bramki na komputerze cyklu, z kolumną „Other gate runs at the same time”, do `gate_times.md` w zapisie cyklu (WAY-350), ale służy to tylko audytowi procesu, który porównuje wersje the way.
- Przebieg bramki na bazie gałęzi zadania nie odbywa się w każdym cyklu: krok 4 skilla `implement-task` (`task-cycle/skill/SKILL.md`, akapit, który zaczyna się od „from. If the base is no such commit”, ok. wiersza 180) pomija go, gdy scalona gałąź niesie wynik bramki końcowej poprzedniego cyklu; gdy bramką końcową jest CI (WAY-160), jedynym czasem bramki w cyklu bywa więc czas sprawdzeń CI.
- Dziś cykl traktuje sprawdzenie CI bez wyniku po 30 minutach jak kolejkę albo awarię serwera: „A run that gives no result within the 30 minutes — no check starts, a check stands in a queue, or the host does not answer — is a check that did not run” (`task-cycle/skill/SKILL.md`, ok. wiersza 750).
- Listę zadań produktu cykl czyta tak, jak podaje `project-level/backlog_place.md`; tak samo robi już przypomnienie o przeglądzie fundamentu (`task-cycle/skill/SKILL.md`, akapit, który zaczyna się od „decisions (WAY-287). When its last line reads `reminder: yes`”, ok. wiersza 765).
- Pomiar balansu w loop2 nie jest w bramce (`npm test`): wymaga go decyzja gry D-438 w części, którą agent porównuje ręcznie („a measurement of the balance instrument showing it”).
- Liczby z loop2: pełny pomiar 23 min 21 s (2026-12-04) i 1626 s w skillu `loop2-balance`, sekcja „Timing”; komputer ma 20 rdzeni, pomiar używa jednego.
- Loop2 przyspiesza swój pomiar własnym zadaniem: `the note of loop2's task that speeds up its measurement, in the author's backlog`; pomiar ma się wydłużyć przez pytanie 6.1 c zadania `the note of another task of loop2 in the author's backlog`.
- Pole *Time limit* szablonu wytycznych testowania (`product-guidelines/testing/template.md`, pole 9 w „`## Recipes`”, ok. wiersza 249) mówi o limicie, po którym test się przerywa, nie o czasie całości; zadanie go nie zmienia.
- Zapis sesji loop2, w której powstał pomysł (wygasa ok. 2027-03-05): `the record of a loop2 session on the author's disk`.

## Questions carried to cycle

- Pod którą częścią opisu prośby o scalenie stoi alarm o długim sprawdzeniu, które nie zostało przerwane (`task-cycle/skill/request_template.md`, rodzaje pozycji pod „## For you to decide” i niżej).
- Po czym cykl poznaje w liście zadań produktu otwarte zadanie przyspieszające dane sprawdzenie.

## Human actions

none

## Decisions in play

- WAY-255 — How does an agent of a task's cycle wait for a command that runs long? — zadanie opiera alarm na jej suficie 30 minut i go nie zmienia:
  > An agent the orchestrator dispatches waits for a command that may run longer than its harness keeps its prompt cache — a container build, a mutation run, a test suite a check names — by running it in the background and reading its output between waits each shorter than that lifetime, never in one wait past it, and ending its turn only after the command has ended and it has read its result; in Claude Code a subagent's cache lives five minutes by default, so each wait stays under about four. The one author's cache lives an hour, which the author's type sets (WAY-368), and its waits stay under about four minutes as well, since Claude Code falls back to five minutes where a subscription spends usage credits. Where the harness states no cache lifetime, the agent waits as the harness allows.
  >
  > An agent that waits for such a command stops it where it has not ended 30 minutes after it started, the same for every product, and reports it as unfinished with the command and the last lines of its output in place of waiting on; the orchestrator enters the check that command stood for as one that did not run.
- WAY-160 — How does the task-cycle orchestrator run the finished change's gate? — przebieg CI jako bramka końcowa, którego czas zadanie też liczy (fragment):
  > Where CI runs on a request whose code is finished — one open for review, or one that waits only for human actions in the cycle — the CI run on the head pushed last is the final gate, and the orchestrator runs no full gate itself at the end of the cycle or after the merge with the target branch; the run on the base of the task branch and the run after the pin of the-way moves stay the orchestrator's own, since no request stands then, and where CI runs on no request, or the request is left blocked for unfinished code, the orchestrator runs the gate itself on the tree that goes into it, save where that tree is one already run.
  >
  > […] Where the run gives no result within 30 minutes of the push — it does not start, it stands in a queue or the host does not answer — the orchestrator runs the gate itself on the tree of that head, and the description says that CI did not answer and that the gate ran on the cycle's own system […]
- WAY-350 — Which runs of the gate does the audit compare between versions of the process? — zapis czasów bramki, z którego zadanie korzysta, bez zmiany tego, co porównuje audyt:
  > The script that runs the gate records, at each run, how many other gate runs by the script were going at the same time on the machine, from a registry that the script keeps in the user's own directory, outside every repository: an empty file for each run, made when the run starts and marked as ended when it ends, a run that has not ended counting for at most six hours, an ended one kept for a day and a file whose times cannot be, such as an end in the far future, deleted and counted for nothing. The audit compares the times of the gate between versions of the process — the median of each version and whether it falls against the previous version of the same series — only over the runs that passed and during which no other such run was going, and shows the other runs apart.

## Settlements to record

Candidates: 1 shown, 1 accepted — 2026-12-05

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Gdy przebieg bramki, sprawdzenie CI, które wystartowało, albo polecenie sprawdzenia w cyklu trwa dłużej niż 15 minut — także spowolnione przez inne przebiegi obok — albo zostaje przerwane po 30 minutach, prośba o scalenie pokazuje to człowiekowi z propozycją zadania na przyspieszenie, która mówi, które sprawdzenie jest długie i czy da się je zrównoleglić, albo jedną linią wskazuje otwarte zadanie, które je przyspiesza; wytyczne testowania produktu nie dostają o tym reguły. | decision | pytania 1–5 pod *Questions to settle* (wybory doradcy dnia w imieniu Mariusza; drogi niewybrane w ich *Not chosen*) | czy zapisać próg i alarm jako regułę samego skilla `implement-task`, bez powodu ani odrzuconych dróg — następna sesja mogłaby wtedy dopisać regułę do szablonu wytycznych testowania (drogi b albo c pytania 1) albo liczyć tylko przebiegi bez towarzystwa |

## Out of scope

- Przyspieszenie pomiaru balansu w loop2 — ma własne zadanie, `pomiar_na_wielu_rdzeniach_loop2.md`.
