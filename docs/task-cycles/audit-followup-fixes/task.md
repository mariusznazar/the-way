---
title: "the way: poprawki audytu procesu po pierwszej próbie z czynnościami do usunięcia"
status: draft
created: 2026-12-22T13:46
updated: 2026-12-26
tags: [zadanie]
related: "the author's project note on the work on the process"
---

## Po co to

- **Jak jest dziś:** cotygodniowy audyt procesu działa, ale ma kilka drobnych braków. Może nie pokazać wyniku porównania, które w poprzednim liczeniu miało „nieznany”. Przy szukaniu nowości każe przeczytać dużo tekstu. Nie mówi, od kiedy liczyć przebiegi czynności, która się zmieniła. Agent, który próbuje skryptu audytu, może nadpisać prawdziwe wyniki i raz to zrobił.
- **Kto to odczuwa:** Mariusz przy audycie, bo nie zobaczy liczby, która w wynikach stoi, albo zobaczy wyniki z cudzej próby.
- **Co jeśli nic:** w czterech ostatnich liczeniach luka z „nieznanym” niczego nie ukryła. Nadpisanie wyników może się powtórzyć przy każdej zmianie skryptu audytu.

# the way: poprawki audytu procesu po pierwszej próbie

Status: ready for cycle
Project relation: independent
Defect introduced by: none

## Description

### Need

- Mariusz przy audycie nie zobaczy porównania przed poprawką i po niej, którego odpowiedź w poprzednim liczeniu brzmiała `unknown`, a teraz jest znana. Dotyczy to porównań kosztu, uwag i miar pracy agentów.
- Sesja audytu, szukając nowych porównań, czyta ponad 200 KB wierszy z każdego z dwóch liczeń, a wiersz nie mówi, z której serii jest.
- Skill audytu nie mówi, czy okno 30 przebiegów czynności obejmuje przebiegi sprzed jej zmiany.
- Agent, który próbuje `process-audit/audit_count.py`, może nadpisać prawdziwe wyniki audytu.
- Opisy i komentarze skryptów audytu mówią o rzeczach, które usunął https://github.com/mariusznazar/the-way/pull/188, a dwa zachowania nie mają testów.

### To do

1. Audyt pokazuje też porównanie, którego odpowiedź była dotąd nieznana.
   - Porównanie przed poprawką i po niej jest nowe, gdy poprzednie liczenie go nie ma albo ma w nim odpowiedź `unknown`, a nowe liczenie daje `yes` lub `no`. Odpowiedzią jest ostatnia kolumna wiersza: Q3 przy koszcie, Q2 przy uwagach, *Falls* przy miarach pracy agentów.
   - Zmienia się `process-audit/SKILL.md`, krok 2, akapit od „A cycle, or a comparison before and after a fix, is new where the earlier count lacks it” (ok. linii 151-156), oraz WAY-436: zdanie wiążące, *Verification* i cena w *Rationale* (wiersz 1 w *Settlements to record*).
2. Nowe porównania znajduje gotowe polecenie, a nie agent, który czyta dwie listy.
   - `process-audit/SKILL.md`, krok 3, punkt 4: polecenie zastępuje zdanie „Find the comparisons of every series by a search of both counts for the rows whose *Side* is `before`” (ok. linii 250). `EARLIER` to liczenie, na którym opiera się najnowsza wcześniejsza notatka audytu, a `LATEST` to `count-latest.md`. Skill mówi, że uruchamia się je w powłoce POSIX, takiej jak Git Bash:
     ```bash
     awk -F ' *[|] *' '
     FNR == 1 { file++ }
     /^##/ { series = $0 }
     !/^\|/ { last = 0 }
     /^\|.* Side \|/ { for (i = 2; i < NF; i++) if ($i == "Side") last = $(i + 1) == "Measure" ? i + 1 : i; next }
     last && $(NF - 1) !~ /^(—|-+)$/ {
       key = series
       for (i = 2; i <= last; i++) key = key "|" $i
       if (file == 1) seen[key] = $(NF - 1)
       else if (!(key in seen) || (seen[key] == "unknown" && $(NF - 1) != "unknown")) print series, $0
     }' EARLIER LATEST
     ```
   - Polecenie wypisuje przed każdym wierszem nagłówek jego serii. Porównanie poznaje po serii, repozytorium, sprawie z rejestru, poprawce, stronie i mierze, nigdy po liczbach.
   - Zdanie w kroku 2 od „Look for a comparison by its *Issue* and its *Fix* in the series of the same kind that begins at the same version” mówi zamiast tego, że nowe porównania wypisuje polecenie z kroku 3, punktu 4. Tożsamość porównania opisuje jedno miejsce.
   - Nowe cykle sesja znajduje jak dotąd, po *Record*. Bez wcześniejszej notatki każde porównanie jest nowe i polecenia się nie uruchamia.
3. Niezawinięta linia na końcu *Rejected* w WAY-436, od „later is passed over with no sign” (`foundations/decisions.md`, ok. linii 10186), dostaje łamanie jak reszta pliku, bez zmiany słów.
4. Opisy i komentarze audytu mówią o tym, co skrypty robią dziś. Zachowanie kodu i sprawdzane wartości testów się nie zmieniają. Lista jest zamknięta; inne nieaktualne miejsca wykonawca podaje w raporcie. Poprawka samego opisu lub komentarza nie jest zmianą funkcji w rozumieniu WAY-424.
   - `process-audit/version_analysis.py`: opis na początku podaje WAY-350 jako źródło podziału na serie; dziś mówi o tym sama WAY-339. Opis funkcji `process_versions` mówi „the three questions of each version”; zostały dwa, Q2 i Q3.
   - `process-audit/audit_count.py` („the audit reads of a copy the handoffs of its `reports/` alone, where a round lacks a turn”, ok. linii 280) i `process-audit/record_reading.py` („the handoffs of `reports/` that tie a turn to its round”, ok. linii 5): zlecenia czyta się także po to, żeby ustalić, czy koszt jest niepełny (WAY-337).
   - `process-audit/test_process_versions.py`: „their three questions” (linia 1) i „the three questions” (opis klasy `ProcessVersions`); „each of the four kinds” (opis klasy `SeriesImages`), dziś są trzy rodzaje serii, a WAY-350 nie dotyczy już tej klasy; w teście `test_the_count_of_remarks_gives_the_two_sides_and_no_answer_of_its_own` komentarz „a (yes) and b (no)”, „c (unknown) and d (no)” podaje odpowiedzi na usunięte pytanie Q1.
   - `process-audit/test_audit_count.py`: „the files of the other two groups are read” (opis `own_values`), „the two other files stand as before” i „The files of the other two groups are read as before” (test `test_a_changed_stage_script_gives_the_times_the_cost_and_the_shares_unknown`); poza plikiem kosztu został jeden, `mechanism_measures.md`.
5. Dwa zachowania dostają testy.
   - Pozycja *Review rounds*, która otwiera się słowem `findings` i ścieżką spoza `reports/`, nie jest rundą, a pozycji zapisu nie da się odczytać. Miejsce: `process-audit/test_record_items.py`.
   - Gdy jedno zlecenie wskazujące plik ustaleń rundy dostały dwie tury agentów, a rundzie brakuje tury, obie tury należą do tej rundy (WAY-438). Miejsce: `process-audit/test_audit_count.py`, klasa `Cost`, obok testów zleceń.
6. Próba skryptu audytu nie trafia do prawdziwych wyników. `task-cycle/change/walkthrough.md`, akapit od „In the-way itself there is no walk”, po zdaniu, które kończy się na „run it once on a real record and give the result in your report”, dostaje dosłownie:
   ```text
   Run `audit_count.py` with `--locations` naming a copy of the locations file whose `audit_results`
   is a directory in `.runs/` of your working copy, so that a trial never writes into the real results.
   ```
7. Okno 30 przebiegów czynności liczy się od nowa po zmianie tego, co czynność robi: liczą się tylko przebiegi cykli, których wersja the way ma tę zmianę. Data cyklu nie ma znaczenia. Zmianą jest zmiana tego, co czynność sprawdza albo wytwarza, i zmiana warunku, pod którym się ją wykonuje. Zmiana samego brzmienia opisu, wykonawcy albo modelu okna nie przerywa. Miejsce: `process-audit/SKILL.md`, krok 3, punkt 5, „Which activity to propose”, po zdaniu od „Read then its window, the last 30 runs”.

### Acceptance criteria

- Polecenie z punktu 2, wzięte ze skilla i uruchomione na `count-2026-12-22.md` i `count-2026-12-26.md` z katalogu wyników, wypisuje 214 wierszy: 13 kosztu z serii 8, 6 uwag z serii 66 i 195 miar pracy agentów z serii 8.
- `task-cycle/cycle_stages.py` i `task-cycle/stage_transcripts.py` nie zmieniają się w żadnej linii.

### Questions to settle

- Czy luka z punktu 1, opisana na porównaniu czasu testów, dotyczy porównań, które zostały po PR 188?
  - Answer: Tak. Porównanie kosztu, uwag i miar pracy agentów też może mieć najpierw `unknown`, a potem znaną odpowiedź.
  - Source: `process-audit/SKILL.md:151-156` i `process-audit/series_summary.py:229-289` @ 76a0803e; doradca dnia, 2026-12-26: „Wszystkie ustalenia zrobione bez pytania przyjmuję (punkty 1, 3, 5, 9, 10)”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego
- Jak sesja audytu znajduje nowe porównania?
  - Answer: Skill podaje gotowe polecenie powłoki, które dokleja do wiersza nagłówek serii i wypisuje tylko to, czego poprzednie liczenie nie miało albo miało z odpowiedzią `unknown`.
  - Not chosen:
    - dopisek, który tylko zawęża szukanie, a listy porównuje agent — agent może coś przeoczyć
    - osobny skrypt — nowy plik, testy i utrzymanie przy każdej zmianie formy wyników
    - zostawić — każdy audyt czyta ponad 400 KB wierszy bez nazwy serii
  - Source: doradca dnia, 2026-12-26: „porównanie dwóch list robi polecenie, nie agent wzrokiem”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego
- Czy powód „nieznanego” ma wymieniać wszystkie pliki uwag, których nikt nie wskazuje, zamiast pierwszego i liczby pozostałych?
  - Answer: Nie, zostaje jak jest.
  - Not chosen:
    - wypisywać wszystkie — zmiana kodu i istniejącego testu oraz nowa górna granica, bo zapis jest niezaufanym wejściem
  - Source: doradca dnia, 2026-12-26: „przypadek nie wystąpił w 350 cyklach, a nazwy widać w katalogu zapisu”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego
- Czy usunąć drugi odczyt tego samego zlecenia w jednym cyklu?
  - Answer: Nie, zostaje jak jest.
  - Not chosen:
    - usunąć — przebudowa dwóch funkcji i słabsza ochrona pamięci przed spreparowanym zapisem
  - Source: doradca dnia, 2026-12-26: „wynik się nie zmienia, a ochrona pamięci przed spreparowanym zapisem jest ważniejsza niż ułamek sekundy”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego
- Które z brakujących testów dopisać?
  - Answer: Tylko te, które sprawdzają wynik: ścieżkę ustaleń spoza `reports/` i zlecenie podane dwóm turom.
  - Not chosen:
    - także wyjście bez odczytu zleceń i liczba odczytów jednego zlecenia — test psułby się przy przebudowie bez zmiany zachowania, wbrew `guidelines/testing.md`, „Behaviour, not implementation”
  - Source: doradca dnia, 2026-12-26: „testy tylko tam, gdzie zmienia się wynik, zgodnie z wytycznymi testów”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego

- Co jest zmianą tego, co czynność robi, i zaczyna okno 30 przebiegów od nowa?
  - Answer: Zmianą jest zmiana tego, co czynność sprawdza albo wytwarza, i zmiana warunku, pod którym się ją wykonuje. Zmiana samego brzmienia opisu, wykonawcy albo modelu okna nie przerywa.
  - Not chosen:
    - także zmiana wykonawcy lub modelu — przy częstych zmianach modeli okno może się nigdy nie zapełnić
    - bez definicji — każda sesja audytu rozstrzygałaby to sama, za każdym razem może inaczej
  - Source: doradca dnia, 2026-12-26: „czynność ocenia się po tym, co sprawdza, a okno zrywane przy każdej zmianie modelu nigdy by się nie zapełniło”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego
- Czy lista miejsc w punkcie 4 jest zamknięta?
  - Answer: Tak. Lista jest zamknięta; inne nieaktualne miejsca wykonawca podaje w raporcie. Poprawka samego opisu lub komentarza nie jest zmianą funkcji w rozumieniu WAY-424.
  - Not chosen:
    - przeszukać wszystkie opisy skryptów audytu i ich testów — ponad 12 tys. linii, większa zmiana i przegląd bez zmiany działania
  - Source: doradca dnia, 2026-12-26: „zachowanie się nie zmienia, a przeszukanie 12 tys. linii nie jest tego warte”, w imieniu Mariusza, jeszcze niepotwierdzone przez niego

## Context

- Miejsca sprawdzone na the-way @ 76a0803e (`foundations`).
- Uwagi pochodzą z części „Minor findings” i „Findings outside the task's scope” opisów https://github.com/mariusznazar/the-way/pull/181 i https://github.com/mariusznazar/the-way/pull/188, z AIR-918 oraz z audytu z 2026-12-26.
- Każde uruchomienie `process-audit/audit_count.py` w tym cyklu, także w zleceniach dla agentów, idzie z `--locations` na kopię pliku lokalizacji, w której `audit_results` wskazuje katalog w `.runs/` kopii roboczej. Zlecenia piszą to wprost, bo reguła z punktu 6 jeszcze wtedy nie obowiązuje. W nocy 23.12 agent uruchomił skrypt na prawdziwym pliku i nadpisał `count-latest.md` (AIR-918).
- Zapisane liczenia leżą w katalogu z klucza `audit_results` w `the user's locations file`. Polecenie z punktu 2 tylko je czyta.
- Polecenie z punktu 2 sprawdzono 2026-12-26: na liczeniach z 19.12 i 22.12 nie wypisuje nic, na 22.12 i 26.12 tyle, ile podaje kryterium, a na kopii z jedną odpowiedzią zmienioną z `unknown` na `yes` tylko ten wiersz. Numery i początki serii były takie same w liczeniach z 12.12, 19.12, 22.12 i 26.12.
- W liczeniu z 26.12 odpowiedź `unknown` ma 7 porównań kosztu, 15 porównań uwag i 45 wierszy miar. Od 12.12 żadna nie zmieniła się na znaną, więc luka z punktu 1 niczego dotąd nie ukryła.
- Zmiana `task-cycle/change/walkthrough.md` zaczyna nową serię liczby uwag, a serii kosztu nie zaczyna (WAY-339).
- Około 17 starszych cykli trzyma uwagi Mariusza pod inną nazwą pliku, więc ich udział „po uwagach” jest zaniżony. Trzeba o tym pamiętać, porównując nowe cykle ze starymi.

## Questions carried to cycle

none

## Human actions

none

## Decisions in play

Zadanie zmienia WAY-436. Pozostałe zostają bez zmian.

- **WAY-436** — „The session of the audit shows each series that holds a cycle or a comparison before and after a fix which the count of the earlier audit lacks, and each such comparison. It names the other series in one sentence.” Zmiana: wiersz 1 w *Settlements to record*. Cena w *Rationale* („one that the earlier count already held is not shown again when later cycles change its figures”) dostaje wyjątek dla odpowiedzi, która była `unknown`; reszta zdania o cenie zostaje.
- **WAY-435** — „It proposes only an activity that itself leaves a result in the cycle's record, and only where the return of the error that the activity guards against would show elsewhere.” O oknie 30 przebiegów nic nie mówi, więc punkt 7 zmienia tylko skill.
- **WAY-437** — „The author of a change to a script that reads the records of cycles, the records of sessions or the register of problems, or the agent of a correction that changes such a script, runs it once on a real record and gives the result in the report”. Punkt 6 mówi, dokąd trafia wynik takiej próby.
- **WAY-339** — „a new series of the cost of cycles, the numbers of WAY-337, starts only with a new price list or with a change of the script that measures the cost, `task-cycle/cycle_stages.py` with the module `task-cycle/stage_transcripts.py` that it imports”. Dlatego oba pliki zostają nietknięte.
- **WAY-337** — „The cost is incomplete where the copy of the record holds a file `reports/correction-<n>-remarks.md` and the report of the stages holds no turn whose message or handoff file names it”. Stąd drugi powód czytania zleceń w punkcie 4.
- **WAY-438** — „Where fewer than two turns point to a round, a turn also counts whose handoff file […] names a review's findings file of that round”. Źródło oczekiwanej wartości drugiego testu w punkcie 5.
- **WAY-350** — „The times of the gate stay in the records of the cycles, and the audit of the process neither reads nor compares them.”
- **WAY-424** — „The rule `### Comments` of the-way's coding guidelines reaches the comments a change writes and, with a function a change alters, the docstring and every comment of that function, and the description at the head of a file where the change alters what it says.”

## Settlements to record

Candidates: 4 shown, 4 accepted — 2026-12-26

| # | Settlement | Goes to | Source | What the cycle would otherwise guess |
|---|---|---|---|---|
| 1 | Sesja audytu pokazuje jako nowe także porównanie, którego odpowiedź w poprzednim liczeniu była `unknown`, a teraz jest znana. | sentence of WAY-436 | *Questions to settle*, pytanie „Czy luka z punktu 1” | czy zmienić zdanie wiążące, czy tylko cenę w uzasadnieniu |
| 2 | Nowe porównania wypisuje z nazwą serii gotowe polecenie powłoki w skillu audytu, które poznaje porównanie po jego tożsamości, a nie po liczbach. | skill or instruction file: `process-audit/SKILL.md` | *Questions to settle*, pytanie „Jak sesja audytu znajduje nowe porównania?” (tam *Not chosen*) | skrypt, dopisek czy polecenie |
| 3 | Próba `audit_count.py` idzie na kopię pliku lokalizacji, której `audit_results` leży w `.runs/` kopii roboczej. | skill or instruction file: `task-cycle/change/walkthrough.md` | punkt 6 w *To do* | dokąd agent zapisuje wynik próby |
| 4 | Po zmianie tego, co czynność sprawdza albo wytwarza, lub warunku jej wykonania okno 30 przebiegów liczy się od nowa; zmiana brzmienia, wykonawcy albo modelu go nie przerywa. | skill or instruction file: `process-audit/SKILL.md` | *Questions to settle*, pytanie „Co jest zmianą tego, co czynność robi” (tam *Not chosen*) | czy przebiegi sprzed zmiany się liczą |

## Out of scope

- Za długa linia w `process-audit/record_reading.py` (dawny punkt 5) — poprawił ją już PR 188, dziś żadna linia pliku nie przekracza 100 znaków.
- Wypisywanie wszystkich niewskazanych plików uwag w powodzie „nieznanego” (dawny punkt 7) — przypadek nie wystąpił w 350 cyklach, a nazwy widać w katalogu zapisu.
- Drugi odczyt tego samego zlecenia w jednym cyklu (dawny punkt 8) — wynik się nie zmienia, a ochrona pamięci przed spreparowanym zapisem jest ważniejsza niż ułamek sekundy.
- Nieaktualny opis w `task-cycle/cycle_stages.py` („The audit of the process ties a turn to the fix round whose findings file it names”, ok. linii 68) — zmiana pliku zaczyna nową serię kosztu, więc poprawia go dopiero inna zmiana tego pliku.
- Testy wyjścia bez odczytu zleceń i liczby odczytów jednego zlecenia — to szczegóły wykonania, nie wynik.
- Starsze cykle z uwagami pod inną nazwą pliku — przepuszczone.

## Po scaleniu (poza cyklem the way)

Po scaleniu punktu 6 (dawny punkt 9) skasować wpis pamięci `audit-count-real-locations.md in the agent's memory on the author's machine` i jego linię w `MEMORY.md` obok. Robi to sesja, która odhacza zadanie, bo cykl nie zmienia plików poza repozytorium. Gdy punkt 6 nie wejdzie, wpis zostaje.
