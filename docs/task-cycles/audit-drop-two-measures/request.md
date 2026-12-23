**State: ready** — one item below waits for your answer; everything else you accept by merging.

## What you will see

The audit of the process asks and shows less, and its share of the cost of fixes is more truthful.

- It no longer reads or compares how long the tests took. The cycle still records those times.
- It no longer asks whether a contradiction with what was settled came out only after the code was written, and a reviewer no longer marks findings as such contradictions.
- Instead of one share of the cost spent on fixes it gives two: fixes after a review, and corrections after your remarks.
- It finds more of the agent turns that belong to a fix, so eight earlier cycles that had no share now have one. No share that was known before changed.
- A cost that lacks a whole correction is marked as incomplete and stays out of medians and comparisons, with the number of cycles left out shown beside them. Two earlier cycles are marked.
- After a correction, the tables of time and context use are now counted again before the record is copied.

One thing happened outside the repository during the work: an agent ran the audit on your real settings, which overwrote your latest audit result and added a dated one. Both were undone the same day: the latest result was restored from version control and the dated file was removed.

### Underneath

The change sits in the scripts that count the audit and in the instructions of the cycle, the review and the audit; the script that measures the cost is unchanged.

## For you to decide

### Needed from you

none

### Fix or let through

1. When you read the audit for older cycles, some of them count the fixes made after your remarks as fixes after a review. This happens where the record keeps your remarks under another file name than today's; about seventeen older records do, and I did not check how many values it changes. Ways: accept the older names in this request, which costs one more round of fix and review, with the risk that a loose name pattern takes in a file that is not your remarks, and undoing it costs a later change; make a task of it, which costs a later session, undoing it nothing; let it through, which costs nothing now and leaves the second share low for those cycles, undoing it nothing. I recommend letting it through, since new records use one name and the old ones weigh less with each new cycle. Its weak point: a comparison of today's cycles with those old ones overstates how much the share after your remarks grew. Do it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The audit gets two columns for the two shares, a mark "(incomplete)" beside an incomplete cost, and a column with the number of cycles left out beside each median. One column with two numbers was rejected, since no table can sort it.
3. To tie an agent turn to a fix through the file that orders its work, the audit looks only for the files of review findings and of your remarks. With a wider rule the review that raised the findings was counted as part of their fix, and one more cycle would have gained a share it should not have. The price: a round opened by a report alone stays unknown.
4. Where an agent was given twenty files or more in one message, the stage table cuts the list, so the audit marks no missing correction for that cycle. The price: a real gap there goes unmarked.
5. The two shares are rounded separately, so on screen their sum can differ by 0.1 from the old single share.
6. Where every turn of a review round also serves a correction, the share after a review is shown as unknown, not as zero.
7. A cycle whose record cannot be read is still marked incomplete where a file of your remarks was given to no agent, rather than entering a median unmarked.
8. Decision: the cost of a cycle is one amount and two shares; a cost lacking a whole correction is incomplete and enters no median or comparison; a reviewer marks no contradiction.
9. Decision: how an agent turn is tied to a fix round: by the message that started it, then, only where turns are missing, by the file that ordered its work, then by the round's report.
10. Decision: the cycle keeps recording how long the tests take; the audit neither reads nor compares these times, and the comparison can come back.
11. Decision: test times no longer start a series of their own, and an incomplete cost enters no comparison.
12. Decision: the rules of the audit about the file of test times and about the reason of an abandoned attempt are gone.
13. Decision: the audit answers only the two remaining questions, and the median cost leaves out incomplete costs.
14. A rejected way recorded in one decision no longer says that the audit compares test runs.
15. Two decisions are withdrawn: the one on marking contradictions, whose part on the review of a design moved to the decision on cost, and the one on the fixed form of the reason of an abandoned attempt.
16. The check that every script whose history starts a series is tracked by version control no longer covers the test runner and the test timer, which start no series now; its test changed with it.
17. Tests that are tied to decisions were added, changed and, in one case, untied; tests of the removed behaviour were deleted.

## Cost

About 7 hours 20 minutes of agent and orchestrator stage time, some stages side by side, and about 252 million tokens (the smallest model about 119 million, the middle one about 119 million, the strongest about 14 million). Nine slices, six of them needed one round of fix and review; then one round for the minor findings of the review of the whole change and a review of the last documentation step. Table of stages: linked here once the record is committed

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record survives.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — jedna pozycja niżej czeka na Twoją odpowiedź; resztę przyjmujesz scaleniem.

## Co zobaczysz

Audyt procesu pyta i pokazuje mniej, a jego udział kosztu poprawek jest prawdziwszy.

- Nie czyta już i nie porównuje czasów testów. Cykl nadal je zapisuje.
- Nie pyta już, czy sprzeczność z ustaleniami wyszła dopiero po napisaniu kodu, a recenzent nie oznacza uwag jako takich sprzeczności.
- Zamiast jednego udziału kosztu poprawek podaje dwa: poprawki po recenzji i poprawki po Twoich uwagach.
- Znajduje więcej tur agentów należących do poprawek, więc osiem wcześniejszych cykli bez udziału ma go teraz. Żaden znany wcześniej udział się nie zmienił.
- Koszt, w którym brakuje całej poprawki, jest oznaczony jako niepełny i nie wchodzi do median ani porównań, a obok stoi liczba pominiętych cykli. Oznaczone są dwa wcześniejsze cykle.
- Po poprawce po uwagach tabele czasu i użycia kontekstu liczy się od nowa przed skopiowaniem zapisu cyklu.

Jedna rzecz zdarzyła się poza repozytorium: agent uruchomił audyt na Twoich prawdziwych ustawieniach, co nadpisało ostatni wynik audytu i dodało wynik z datą. Oba cofnąłem tego samego dnia: ostatni wynik przywróciłem z historii wersji, a plik z datą usunąłem.

### Pod spodem

Zmiana siedzi w skryptach liczących audyt oraz w instrukcjach cyklu, recenzji i audytu; skrypt mierzący koszt jest bez zmian.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić czy przepuścić

1. Czytając audyt starszych cykli, w części z nich zobaczysz poprawki po Twoich uwagach policzone jako poprawki po recenzji. Dzieje się tak, gdy zapis trzyma Twoje uwagi pod inną nazwą pliku niż dzisiejsza; ma tak około siedemnastu starszych zapisów, a nie sprawdziłem, ile wartości to zmienia. Drogi: przyjąć starsze nazwy w tym żądaniu — kosztuje jedną rundę poprawki i recenzji, z ryzykiem, że luźny wzorzec nazwy wciągnie plik, który nie jest Twoimi uwagami, a cofnięcie to późniejsza zmiana; zrobić z tego zadanie — kosztuje późniejszą sesję, cofnięcie nic; przepuścić — dziś nic nie kosztuje, a drugi udział w tych cyklach zostaje zaniżony, cofnięcie nic. Polecam przepuścić, bo nowe zapisy mają jedną nazwę, a stare ważą coraz mniej. Słaby punkt: porównanie dzisiejszych cykli ze starymi zawyży wzrost udziału po Twoich uwagach. Poprawić w tym żądaniu, zrobić zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Przyjmujesz scaleniem

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie pasuje, napisz która.

2. Audyt dostaje dwie kolumny na dwa udziały, znak „(incomplete)” przy niepełnym koszcie i kolumnę z liczbą pominiętych cykli obok każdej mediany. Jedną kolumnę z dwiema liczbami odrzuciłem, bo tabeli nie da się po niej posortować.
3. Wiążąc turę agenta z poprawką przez plik zlecający pracę, audyt szuka w nim tylko plików z uwagami recenzji i z Twoimi uwagami. Przy szerszej regule recenzja, która zgłosiła uwagi, liczyła się jako część ich poprawki i jeden cykl więcej dostałby udział, którego nie powinien mieć. Cena: runda otwarta samym raportem zostaje nieznana.
4. Gdy agent dostał w jednej wiadomości dwadzieścia plików lub więcej, tabela etapów ucina listę, więc audyt nie oznacza w tym cyklu brakującej poprawki. Cena: prawdziwa luka zostaje tam nieoznaczona.
5. Oba udziały są zaokrąglane osobno, więc ich suma na ekranie może różnić się o 0,1 od dawnego jednego udziału.
6. Gdy każda tura rundy po recenzji służy też poprawce po uwagach, udział po recenzji jest „nieznany”, a nie zero.
7. Cykl, którego zapisu nie da się odczytać, i tak jest oznaczony jako niepełny, gdy pliku z Twoimi uwagami nie dostał żaden agent — zamiast wejść do mediany bez znaku.
8. Decyzja: koszt cyklu to kwota i dwa udziały; koszt bez całej poprawki jest niepełny i nie wchodzi do median ani porównań; recenzent nie oznacza sprzeczności.
9. Decyzja: jak turę agenta wiąże się z rundą poprawek: przez wiadomość, która ją uruchomiła, potem, tylko gdy brakuje tur, przez plik zlecający pracę, potem przez raport rundy.
10. Decyzja: cykl dalej zapisuje czasy testów; audyt ich nie czyta ani nie porównuje, a porównanie można przywrócić.
11. Decyzja: czasy testów nie tworzą już własnej serii, a niepełny koszt nie wchodzi do porównań.
12. Decyzja: znikają reguły audytu o pliku z czasami testów i o powodzie porzuconej próby.
13. Decyzja: audyt odpowiada tylko na dwa pozostałe pytania, a mediana kosztu pomija koszty niepełne.
14. Odrzucony wariant zapisany przy jednej z decyzji nie mówi już, że audyt porównuje przebiegi testów.
15. Dwie decyzje są wycofane: o oznaczaniu sprzeczności (część o recenzji projektu przeszła do decyzji o koszcie) i o stałej formie powodu porzuconej próby.
16. Sprawdzenie, że każdy skrypt, którego historia zaczyna serię, jest śledzony przez system wersji, nie obejmuje już uruchamiania testów ani ich mierzenia, bo nie zaczynają serii; jego test zmienił się razem z nim.
17. Testy powiązane z decyzjami zostały dodane, zmienione, a jeden odpięty; testy usuniętych zachowań skasowano.

## Koszt

Około 7 godzin 20 minut pracy agentów i orkiestratora (część etapów biegła równolegle) i około 252 milionów tokenów (najmniejszy model ok. 119 mln, średni ok. 119 mln, najmocniejszy ok. 14 mln). Dziewięć kawałków, sześć wymagało rundy poprawki i recenzji; potem jedna runda na drobne uwagi przeglądu całości i przegląd ostatniego kroku dokumentacyjnego. Tabela etapów: linked here once the record is committed

## Jak scalić

Scal commitem scalającym, który zachowuje commity, żeby link do zapisu cyklu przetrwał.

</details>

## Technical changes

- The audit no longer reads `gate_times.md`: the series, groups and section of gate times are removed (`process-audit/audit_count.py`, `audit_report.py`, `version_analysis.py`, `series_summary.py`); their tests are deleted.
- The audit no longer answers Q1 and reads neither contradiction marks nor *Discarded attempt* (`record_items.py`, `record_reading.py`); the review, the cycle skill, the record template and the correction and reserved-return instructions drop the marks.
- Three rules tie turns to fix rounds, two of them reading handoff files of the record's copy (`record_reading.py`); the share of fix rounds became two shares.
- A cost lacking a whole correction is marked incomplete and left out of medians, Q3 and comparisons (`record_reading.py`, `series_summary.py`, `version_analysis.py`).
- `task-cycle/skill/correction.md`: `stages.md` and `mechanism_measures.md` are counted again before the new copy.
- `origin/foundations` (#186, #187) was merged into the branch before the review of the whole change, with no conflict.
- Fix of the fourteen Minor findings of the review of the whole change: commits b389989f and 9cb5f728. Return step: c17bfa04.

## Checks

The final gate is the CI run on the request's last head; its result is added here when it ends. Before it, on the merged tree: `python -B -m unittest discover -s process-audit -p 'test_*.py'` exit 0 (342 tests); `python -B -m unittest discover -s agent-instructions -p 'test_*.py'` exit 0 (53 tests); `python -B elements/common/foundation_check.py` 0 errors; ruff check and format check exit 0.

The audit was run once on the real records, at the base and at the head, with results written only into the agent's own directory: no cost differs; eight cycles gain a share (`mapy`, `przyciecie-komentarzy`, `siedziba-i-postac`, `testy-karty-i-python`, `ci-przy-pr`, `przywrocic-decyzje-drogi-agenta`, `spotkanie-rzemieslnika`, `installer-preview-ignores-line-endings`); `wiedza` and `odrzucony-zapis-bez-utraty` are marked incomplete; where both give shares, the two new ones add up to the old one within rounding.

One agent of slice 3 ran `audit_count.py` with the author's own locations file, which overwrote the latest result in the audit results directory and wrote a dated result beside it; the latest result was restored from git and the dated one removed.

No working copy is left behind. Directories of earlier tasks kept by the clean-up script: the one of `misleading-sentences`, which the script could not tell was no longer needed.

## Foundation entries

- WAY-337 (`rows 2-5, 7`; the cycle's): cost is an amount and two shares; a cost lacking a whole correction is incomplete; no mark of contradiction.
  - complies: the cycle writes the errors of a red CI into a findings file and its fix into a sub-item of *Review rounds*, so that its turns count in the share after a review; the reviewer grades a finding and adds no mark about the settlements;
  - violates: the fix of a red CI stands in no sub-item of *Review rounds*; the reviewer marks a finding as a contradiction with the settlements.
- WAY-438 (`row 6`; the cycle's): a turn is tied to a round by its findings file, then by a handoff, then by the round's report, the last two only where turns are lacking.
  - complies: the path of a round's findings file stands in the message of the fix, in that of its review and in the round's sub-item of the record, and in no other message;
  - violates: the message that resumes the agent of a fix names its findings file only inside its handoff; the message to an agent of another step names a round's findings file.
- WAY-350 (`row 1`; the cycle's): the cycle keeps recording the gate times; the audit neither reads nor compares them.
  - complies: a run of the gate records how many other runs went beside it; the cycle keeps the times in its record;
  - violates: the cycle stops recording the times; the count of other runs is taken for the load of the machine as a whole.
- WAY-339 (`row 12`; the cycle's): gate times no longer form a series; an incomplete cost enters no comparison.
  - complies: a later change that adds one more measure of context or cache use adds it to the script and the file of those measures, and the stage report keeps the columns it has; the file of those measures gives for the reviewer of the whole change the bytes of the decision log that entered its context and in how many reads, and the bytes and reads of the index of decisions it wrote, beside its other figures;
  - violates: a change adds to the stage report a column of a measure of context or cache use other than the tokens written to the cache by lifetime that the cost is priced from; the script of those measures writes its numbers into the stage report; the script that measures the cost takes the tokens written to the cache from the file of the measures, or the script of the measures takes them from the stage report; the bytes of the decision log are counted once for the whole cycle and not for each agent, or the reads of the index of decisions are left out of them.
- WAY-416 (`row 13`; the cycle's): the rules on `gate_times.md` and the item *Discarded attempt* are gone.
- WAY-417 (`row 14`; the cycle's): only Q2 and Q3 are given; the median cost leaves out incomplete costs.
- WAY-421 (`row 15`; the cycle's): only *Rejected* changed.
- WAY-404 withdrawn, successor WAY-337 (`row 10`; the cycle's). WAY-405 withdrawn, no successor (`row 11`; the cycle's).
- Invariant `audit-series-script-paths` (`row 16`; the cycle's) and its test `process-audit/test_audit_series_scripts.py`: the gate paths left.
- Tests with a line `decision:` added, altered or removed: `process-audit/test_audit_count.py`, `test_process_versions.py`, `test_series_summary.py`, `test_record_items.py`; the line removed is the one on `test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark`. The return step renamed 17 tests from "share" to "shares" with no assertion changed.

## Minor findings

1. A comment left on one long line: `process-audit/record_reading.py:127`, 134 characters where the file wraps at 100.
2. Comments and docstrings still count what the change removed ("the three questions", "the four kinds", the two other files): `process-audit/version_analysis.py:930`, `process-audit/test_process_versions.py:1352` and `:1717`, `process-audit/test_audit_count.py:689`, `:702`, `:705`.
3. The head of `process-audit/audit_count.py` and of `record_reading.py` say handoffs are read only to tie turns; they are also read to judge whether a cost is incomplete (`audit_count.py:280`).
4. The head of `process-audit/version_analysis.py` still cites WAY-350 for the series the versions are cut into.
5. A unit case of a findings path outside `reports/` was removed with the old mark without cause; another test still holds the check (`process-audit/test_record_items.py`).
6. Smaller branches of the ties have no test: no early return, a handoff given to two turns, the number of times a handoff is read (`process-audit/record_reading.py`).
7. With several unnamed files of remarks the reason names only the first and the number of the others.

## Findings outside the task's scope

1. Older records name the human's remarks otherwise (`correction-remarks.md`, `11-correction-remarks.md`, `remarks.md`); a round that opens with such a file counts after a review.
2. A handoff file can be read twice for one cycle, while the plan said at most once; no value depends on it (`process-audit/record_reading.py`).
3. `task-cycle/cycle_stages.py:68` still describes the old tie of a turn to a fix round; the file was left unchanged, since a change of it starts a new series of the cost.

## Course of the cycle

- **Task and sources:** drop two measures of the process audit and correct the share of fixes in the cost; an independent task, its document updated 2026-12-22.
- **Process pin:** d4770acb.
- **Spec:** none; the task left no open design choice.
- **Route:** planned slices: two removals, a second share, three rules of ties and an incomplete cost across several scripts and instructions.
- **Plan:** nine slices after the foundation step, in the record.
- **Choices:** thirteen, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** linked here once the record is committed
