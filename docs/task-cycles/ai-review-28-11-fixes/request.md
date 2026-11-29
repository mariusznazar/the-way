**State: draft** — the code is finished and reviewed; the request is marked ready once the CI run on its last head has passed

## What you will see

Seven things change in how the process works, all found in the review of the AI layer and in the weekly audit of 28 November.

First, an agent that changes a rule's quotation in a test, or the rule itself, is now told to run the check of the foundation straight after, and the plan of a large change has to name that check for such a piece. An error that the check shows on the state before the piece is not the piece's fault, the same as a failing test.

Second, a plan names a row of the task's list of settlements only by its number, which an agent doing one piece cannot read. A new small script now checks each handoff of a piece before it goes out: where the copied piece names a row by its number, the handoff must carry under it the words of that row (and, where the entry for it already stands, its identifier). The script prints the missing lines, and with one switch writes them itself; the orchestrator adds only the identifier.

Third, a reviewer now grades as Important, whatever the form of the entry, a change that leaves a part of a binding sentence with neither a test nor a pair of examples where the earlier state or the foundation step gave it one. Before, such a loss was graded Minor and the cycle did not fix it.

Fourth, the script that writes the index of decisions an agent reads no longer fails when the folder for its output file does not exist yet; it makes the folder, like the other scripts of the cycle.

Fifth, the cycle's record is checked for the form of its rounds of review. A round of review of a spec, a round that fixes a red gate or a red CI run, and a correction after your remarks now each have one stated form. A new script reads the record the way the weekly audit does, and the orchestrator runs it beside the check of the process remarks. The audit counts a spec round in the share of cost spent on fixes and leaves it out of the question whether a contradiction with the settlements came out only after the code.

Sixth, the weekly audit now shows the cost of a cycle, and the total time of a run of the gate, separately for each repository: the image of a series, the comparison before and after a fix and the rows per version. Before, one median joined cycles of two products that cost about seven times as much as one another, and the audit could show cycles getting dearer when they had got cheaper in each product.

Seventh, the audit's recommendations now go, as one set and before the first is shown to you, to one fresh critic, who is given the audit's rules on what a recommendation may rest on.

### Underneath

Seven fixes to the process in one change: eight pieces of code and text, two new scripts with tests, one new rule of grading and edits to seven existing rules.

## For you to decide

### Needed from you

none

### Fix or let through

1. Two small defects of the new checks stay unfixed, both found by the last review. The first: the new handoff script reads its list block only where each line starts at the left margin, as the script itself writes it. If an orchestrator ever writes the block with an indent, the script reports rows that are there and its repair writes every row a second time — a handoff with duplicated lines, which an agent reads past. The cycle's own handoffs never had it, since they come from the script at the margin. The second: most tests of the script's behaviour quote the start of the first sentence of the rule on handoffs, while they hold the second sentence; a reader following the second sentence from the rule to its tests finds them only through the paragraph's opening. Nothing wrong runs. Fixing both in this request costs one more round of fix and review, about as long as the last one; undoing it, nothing. Making a task of them leaves a rare duplicated line and a harder search until someone takes the task; undoing it, nothing. Letting them through accepts the same, with no task to remind you. I recommend letting them through, since neither has shown in any handoff of this cycle. Its weak point: the first defect turns up exactly when someone edits a block by hand, which is when a mistake is hardest to see. Fix both in this request, make a task of them, or let them through? (Minor findings, 1 and 2)
2. The weekly audit may keep showing the cost share of a correction round as unknown. The instructions for a correction after your remarks give the reviewer of the correction your remarks in place of a findings file, and nothing says that the messages of the correction name that file, which is how the audit ties a turn of an agent to a round. No item of this task asks to change that, so it stands as it was. Make a task of it? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. Entries of the foundation you have not seen at the task. The cycle wrote one new decision and added to four others beyond what the task's rows carry. The new decision says that a reviewer grades as Important a change that leaves a part of a binding sentence with neither test nor pair of examples where the earlier state or the foundation step gave it one, and that in this area it takes precedence over the earlier rule that a departure from an entry's form is Minor; it carries a pair of examples I wrote, which agents will compare later changes with. The rule on how a spec round stands in the record opens its line with the word `spec`: the task left the word to the cycle. The list in the rule on what a request puts before you now names a listing of the new record check held wrong, beside the listing of the remarks check. Three existing rules — on the critique of a set, on the check of the foundation in a slice, and on a listing of the new record check held wrong — each gained a clause in their pair of examples. To make room for the sentence on cost by repository, the cycle also cut about thirty words of an approved rule on how the audit's measures are compared: a parenthesis that another rule already states and a clause that described the test runner and bound nothing. The meaning stays. The cycle did not leave the rule over its word limit, which the foundation check would report. The entries and the pairs word for word stand in the lower part (Foundation entries).
4. Choices beyond the task's words. (a) In the audit's rows per version, a repository's cost is set against the same repository's row of the previous version, and reads unknown where that version has no cycle of the repository; a repository with few cycles will show unknown there more often, while the image and the comparison before and after a fix are not affected. The other reading, against the last version that has the repository's cycles, needs a sentence the task does not carry. (b) A series with no gate run now shows the image of its gate times as a header with no rows, with a sentence saying so; before it showed one row of zeros. (c) The new record check lives with the cycle's scripts but uses the audit's reader of the record, so the map of the parts now lets the cycle's part depend on the audit's part. (d) The handoff script reads every piece in a handoff that holds several pieces, each with its own block, instead of stopping with an error. (e) The correction instructions are left as they were (see item 2). The count is under Course of the cycle, Choices.
5. Changed tests that hold a rule's sentence. The change adds tests that hold sentences of three rules by a line naming the rule: the audit's reading of the spec round and its answer on a contradiction, the cost and gate time by repository, and the new handoff script. A few existing tests of the audit's tables have changed expected rows, each naming this task as the cause. No test of an invariant changed, no invariant gained or lost a mark, and the check of the foundation, run without its switch, ends with no error and lists nothing.

## Cost

The cycle's working time was about three hours, of which about one hour waiting for tools. Eight pieces were made one after another by agents on Claude Haiku 5.5 (pieces 1 to 5) and Claude Sonnet 5.5 (pieces 6 to 8, and the fix of the whole-change review); the plan, the entries, every review and the return step ran on Claude Opus 5.5, as asked, which the table of stages confirms. In all, about 195 million tokens were used, most of them read again from the cache: about 88 million on Opus, 90 million on Sonnet and 18 million on Haiku. Review rounds: the review of piece 4 blocked on one point, which one fix closed and its review passed; the reviews of pieces 7 and 8 passed; the review of the whole change passed with fifteen Minor remarks, which one fix closed, and the review of that fix passed with two new Minor remarks (item 1). The table of stages is in the record of the cycle (link under Course of the cycle). Copies left behind by agents: three folders of text outputs of their runs stay in the ignored working directory of the task; nothing waits for them, and they go when the task's directory goes or when you remove them by hand; the paths stand in Checks. No directory of an earlier task was left standing.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then. Nothing else waits for you.

<details>
<summary>Po polsku</summary>

**Stan: wersja robocza** — kod jest skończony i przejrzany; prośba zostanie oznaczona jako gotowa, gdy przejdzie przebieg CI na jej ostatnim stanie

## Co zobaczysz

W pracy procesu zmienia się siedem rzeczy, wszystkie z przeglądu warstwy AI i cotygodniowego audytu z 28 listopada.

Po pierwsze, agent, który zmienia cytat zasady w teście albo samą zasadę, ma teraz polecenie puścić zaraz potem sprawdzenie fundamentu, a plan dużej zmiany musi wpisać to sprawdzenie do kawałka, który to robi. Błąd, który sprawdzenie pokazuje także na stanie sprzed kawałka, nie jest błędem kawałka — tak samo jak padający test.

Po drugie, plan nazywa wiersz listy ustaleń zadania samym numerem, którego agent robiący jeden kawałek nie umie odczytać. Nowy mały skrypt sprawdza teraz każde zlecenie kawałka przed wysłaniem: gdy skopiowany kawałek nazywa wiersz numerem, zlecenie musi nieść pod nim słowa tego wiersza (a gdzie wpis dla niego już stoi, także jego identyfikator). Skrypt wypisuje brakujące linie, a z jednym przełącznikiem sam je dopisuje; prowadzący dopisuje tylko identyfikator.

Po trzecie, recenzent ocenia teraz jako Important, bez względu na formę wpisu, zmianę, która zostawia część zdania wiążącego bez testu i bez pary przykładów, gdy wcześniejszy stan albo krok fundamentu dawał jej jedno z nich. Dotąd taka utrata była Minor i cykl jej nie poprawiał.

Po czwarte, skrypt, który zapisuje indeks decyzji do przeczytania, nie pada już, gdy folder na jego plik wyjściowy jeszcze nie istnieje; zakłada go, jak pozostałe skrypty cyklu.

Po piąte, zapis cyklu jest sprawdzany pod kątem formy rund przeglądu. Runda przeglądu specu, runda poprawki czerwonej bramki albo czerwonego przebiegu CI i korekta po Twoich uwagach mają teraz po jednej określonej formie. Nowy skrypt czyta zapis tak, jak robi to cotygodniowy audyt, a prowadzący puszcza go obok sprawdzenia uwag procesu. Audyt wlicza rundę specu do udziału kosztu poprawek, a pomija ją w pytaniu, czy sprzeczność z ustaleniami wyszła dopiero po kodzie.

Po szóste, cotygodniowy audyt pokazuje teraz koszt cyklu i łączny czas przebiegu bramki osobno dla każdego repozytorium: obraz serii, porównanie przed i po poprawce i wiersze wersji. Dotąd jedna mediana łączyła cykle dwóch produktów, których koszty różnią się mniej więcej siedmiokrotnie, i audyt mógł pokazać, że cykle zdrożały, choć w każdym produkcie potaniały.

Po siódme, rekomendacje audytu idą teraz jako komplet, przed pokazaniem pierwszej Tobie, do jednego świeżego krytyka, który dostaje zasady audytu o tym, na czym wolno oprzeć rekomendację.

### Pod spodem

Siedem poprawek procesu w jednej zmianie: osiem kawałków kodu i tekstu, dwa nowe skrypty z testami, jedna nowa reguła oceny i zmiany w siedmiu istniejących regułach.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Do poprawy albo przepuszczenia

1. Dwa drobne błędy nowych sprawdzeń zostają niepoprawione; oba znalazł ostatni przegląd. Pierwszy: nowy skrypt do zleceń czyta blok z listą tylko wtedy, gdy każda linia zaczyna się przy lewym marginesie, tak jak sam ją pisze. Gdyby prowadzący kiedyś napisał blok z wcięciem, skrypt zgłosiłby wiersze, które tam są, a jego naprawa dopisałaby każdy wiersz drugi raz — zlecenie z powielonymi liniami, które agent przeczyta mimochodem. Zlecenia tego cyklu nigdy tego nie miały, bo powstają ze skryptu przy marginesie. Drugi: większość testów zachowania skryptu cytuje początek pierwszego zdania reguły o zleceniach, a trzyma jej drugie zdanie; kto idzie od drugiego zdania reguły do jej testów, znajduje je dopiero przez początek akapitu. Nic złego się nie wykonuje. Poprawa obu w tej prośbie kosztuje jeszcze jedną rundę poprawki i przeglądu, mniej więcej tak długą jak ostatnia; cofnięcie — nic. Zrobienie z nich zadania zostawia rzadką powieloną linię i trudniejsze szukanie, aż ktoś weźmie zadanie; cofnięcie — nic. Przepuszczenie przyjmuje to samo, bez zadania, które by przypominało. Zalecam przepuszczenie, bo żaden z błędów nie wystąpił w żadnym zleceniu tego cyklu. Słaby punkt: pierwszy błąd wychodzi właśnie wtedy, gdy ktoś poprawia blok ręcznie, czyli gdy pomyłkę najtrudniej zauważyć. Poprawić oba w tej prośbie, zrobić z nich zadanie, czy przepuścić? (Minor findings, 1 i 2)
2. Cotygodniowy audyt może dalej pokazywać udział kosztu rundy korekty jako nieznany. Instrukcja korekty po Twoich uwagach daje recenzentowi korekty Twoje uwagi zamiast pliku uwag i nigdzie nie mówi, że wiadomości korekty nazywają ten plik, a po nim audyt przypina turę agenta do rundy. Żaden punkt tego zadania nie prosi o zmianę tego, więc zostaje, jak było. Zrobić z tego zadanie? (Findings outside the task's scope, 1)

### Przyjmujesz przez scalenie

Scalenie przyjmuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

3. Wpisy fundamentu, których nie widziałeś przy zadaniu. Cykl napisał jedną nową decyzję i dopisał coś do czterech innych ponad to, co niosą wiersze zadania. Nowa decyzja mówi, że recenzent ocenia jako Important zmianę, która zostawia część zdania wiążącego bez testu i bez pary przykładów, gdy wcześniejszy stan albo krok fundamentu dawał jej jedno z nich, i że w tym zakresie ma ona pierwszeństwo przed wcześniejszą regułą, że odstępstwo od formy wpisu to Minor; niesie parę przykładów, którą napisałem i z którą agenci będą porównywać późniejsze zmiany. Reguła o tym, jak runda specu stoi w zapisie, otwiera linię słowem `spec`: zadanie zostawiło to słowo cyklowi. Lista w regule o tym, co prośba stawia przed Tobą, nazywa teraz także listę nowego sprawdzenia zapisu, którą cykl uważa za błąd, obok listy sprawdzenia uwag procesu. Trzy istniejące reguły — o krytyce kompletu, o sprawdzeniu fundamentu w kawałku i o liście nowego sprawdzenia zapisu uznanej za błąd — dostały po klauzuli w parze przykładów. Żeby zrobić miejsce na zdanie o koszcie osobno dla repozytorium, cykl wyciął też około trzydziestu słów zatwierdzonej reguły o porównywaniu miar audytu: nawias, który inna reguła już podaje, i klauzulę opisującą program uruchamiający testy, która niczego nie wiązała. Sens zostaje. Cykl nie zostawił reguły ponad jej limitem słów, o czym zgłosiłoby sprawdzenie fundamentu. Wpisy i pary dosłownie są w dolnej części (Foundation entries).
4. Wybory ponad słowa zadania. (a) W wierszach wersji audytu koszt repozytorium jest zestawiony z wierszem tego samego repozytorium z poprzedniej wersji i czytany jako nieznany, gdy tamta wersja nie ma jego cyklu; repozytorium z małą liczbą cykli będzie tam pokazywać „nieznany” częściej, a obraz serii i porównanie przed i po poprawce tego nie dotyczy. Inne czytanie, z ostatnią wersją mającą cykle tego repozytorium, wymaga zdania, którego zadanie nie niesie. (b) Seria bez przebiegu bramki pokazuje teraz obraz swoich czasów jako nagłówek bez wierszy, ze zdaniem o tym; dotąd pokazywała jeden wiersz zer. (c) Nowe sprawdzenie zapisu leży wśród skryptów cyklu, ale używa czytnika zapisu z audytu, więc mapa części pozwala teraz części cyklu zależeć od części audytu. (d) Skrypt do zleceń czyta każdy kawałek w zleceniu z kilkoma kawałkami, każdy z własnym blokiem, zamiast kończyć się błędem. (e) Instrukcja korekty zostaje, jak była (zob. punkt 2). Liczba wyborów stoi w Course of the cycle, Choices.
5. Zmienione testy trzymające zdanie reguły. Zmiana dodaje testy trzymające zdania trzech reguł przez linię z nazwą reguły: czytanie rundy specu przez audyt i jego odpowiedź o sprzeczności, koszt i czas bramki osobno dla repozytorium oraz nowy skrypt do zleceń. Kilka istniejących testów tabel audytu ma zmienione oczekiwane wiersze, każdy z przyczyną w tym zadaniu. Żaden test niezmiennika się nie zmienił, żaden niezmiennik nie zyskał ani nie stracił oznaczenia, a sprawdzenie fundamentu puszczone bez przełącznika kończy się bez błędu i niczego nie wypisuje.

## Koszt

Czas pracy cyklu to około trzech godzin, z czego około godziny czekania na narzędzia. Osiem kawałków zrobiły kolejno agenty na Claude Haiku 5.5 (kawałki 1–5) i Claude Sonnet 5.5 (kawałki 6–8 oraz poprawka przeglądu całej zmiany); plan, wpisy, każdy przegląd i krok powrotu poszły na Claude Opus 5.5, jak zlecono, co potwierdza tabela etapów. W sumie zużyto około 195 milionów tokenów, w większości czytanych ponownie z pamięci podręcznej: około 88 milionów na Opusie, 90 milionów na Sonnecie i 18 milionów na Haiku. Rundy przeglądu: przegląd kawałka 4 zablokował jeden punkt, który zamknęła jedna poprawka, a jej przegląd przeszedł; przeglądy kawałków 7 i 8 przeszły; przegląd całej zmiany przeszedł z piętnastoma uwagami Minor, które zamknęła jedna poprawka, a przegląd tej poprawki przeszedł z dwiema nowymi uwagami Minor (punkt 1). Tabela etapów jest w zapisie cyklu (link w Course of the cycle). Kopie po agentach: trzy foldery z tekstowymi wynikami ich uruchomień zostają w ignorowanym katalogu roboczym zadania; nic na nie nie czeka, znikną razem z katalogiem zadania albo gdy usuniesz je ręcznie; ścieżki stoją w Checks. Żaden katalog wcześniejszego zadania nie został.

## Jak scalić

Scal commitem scalającym, który zachowuje commity, bo tylko wtedy zostaje działający link do zapisu cyklu. Nic więcej nie czeka na Ciebie.

</details>

## Technical changes

The request changes the files in these groups, by commit.

1. Foundation entries (`c6066e61`, then `744e8b98`; `foundations/decisions.md`). WAY-148 gets the paragraph on the block under a copied section and the check of it; the new WAY-419 narrows WAY-364 with the grade Important for a part of a binding sentence left with neither test nor pair; WAY-404 gets the spec round and the rule that Q1 reads only rounds after the code; WAY-295 and WAY-287 take a listing of the new record check held wrong; WAY-339 gets the sentence that only the cost and the total time of the gate stand apart for each repository (with about 30 words of existing text cut to keep it within the limit); WAY-120 puts the audit's recommendations through one critic and gets `process-audit` in its *Scope*; WAY-136 gets the sentence that an error of the foundation check shown on the slice's base too is not the slice's. After the review of the whole change, `744e8b98` added `tests:` clauses and pair clauses to these entries, reworded WAY-337's *Rationale* for three forms of a round and WAY-339's and WAY-404's *Verification*.
2. `elements/common/decision_index.py` and its test (`0bc5863f`): the missing folder of `--output` is made first.
3. The four sentences of the task (`f2aa9461`): `task-cycle/change/SKILL.md`, `task-cycle/plan/SKILL.md`, `task-cycle/review/SKILL.md` and `process-audit/SKILL.md`.
4. `task-cycle/handoff_rows_check.py` with `task-cycle/test_handoff_rows_check.py`, and the run of it in `task-cycle/skill/planning.md` (`8173cdea`; the fix `df95b1e3` ends a block at its last list line and reads every `### Slice ` section of a handoff).
5. The reader of the audit (`process-audit/record_items.py`, `process-audit/audit_count.py`, `process-audit/SKILL.md`, `process-audit/test_record_items.py`) reads the spec round as a fix round that Q1 leaves out (`f87397d4`, the fix `6fa2d56c` of WAY-404's *Verification*).
6. The record template, `task-cycle/skill/spec_review.md` and `task-cycle/spec/SKILL.md` state the three forms of a round and the file `reports/spec-findings.md` (`392f02f0`).
7. `task-cycle/record_form_check.py` with `task-cycle/test_record_form_check.py`, its run beside the remarks check in `task-cycle/skill/SKILL.md`, its listing held wrong in `task-cycle/skill/request_template.md` and `task-cycle/record_template.md`, and `process-audit` named in the *Depends on* of `task-cycle` in `foundations/part_map.md` (`8ee14923`, `c837d161`, `b2434c4c`; the fix `8b85663e` counts four checks on the copy).
8. The audit's cost series by repository (`6b0588ef`: `process-audit/version_analysis.py`, `series_summary.py`, `audit_report.py`, `audit_count.py`, `SKILL.md` and their tests) and the total time of the gate by repository (`26756f33`; the fix `6b9dd7a3` says that an image with no run has no row and pins the order of the totals).
9. The fix of the Minor findings of the review of the whole change: `df95b1e3`, `8b85663e`, `cb3b62a6`, `6b9dd7a3`, `744e8b98` (all fifteen findings; nothing reverted).

## Checks

1. Final gate: the CI run on this request's last head is the final gate; the cycle ran no full gate on its own system. Its result is written here once the run ends.
2. Failing before the change: none. The base `6ed3cb36` is a merge commit with the tree of its second parent (`91718edbf78a4257d7adf5d6fa6b890f942eb36f` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/161 (CI run https://github.com/mariusznazar/the-way/actions/runs/45838586312, `tests` and `tests-windows` passed; its item 2 names none failing before).
3. The orchestrator ran `python -B elements/common/foundation_check.py` without `--skip-test-citations` on `744e8b98`: exit 0, `0 errors`, no `listed:` line.
4. The authors' focused checks on each piece: every check of each slice ran with its command and exit 0 (the new tests failing first on the slice's base, where the slice changes behaviour); the gates of `task-cycle`, `process-audit`, `agent-instructions`, `product-guidelines` and `elements/part-map` and the unit tests of the changed files passed at the authors' heads. The `task-cycle` gate of piece 6 ran before a formatting-only edit of its new test file and was not rerun after it; the new test file, `elements/part-map` and the foundation check were rerun after it (exit 0 each).
5. Failed once and passed again: `RegisterCount.test_a_table_of_weights_that_lacks_a_level_names_the_level` (`process-audit/test_audit_count.py`, a file of the task's own part) came back with an empty *Problems by cycle* once, in the reviewer of piece 7's first run of `gate/run_tests.py process-audit` while its base run went on at the same time on the same machine; it passes alone at the head and the base and on the second full run (363 tests), and in every other run of the cycle that ran that file. The reviewer found no cause; the change touches nothing the test checks. Per the rule on flaky tests the rerun serves only to diagnose, and the failure stays named here.
6. The reviews' own runs: the review of piece 4 (first review `FAIL f87397d4`, fix review `PASS 6fa2d56c`), of piece 7 (`PASS 6b0588ef`) and of piece 8 (`PASS 26756f33`) each ran the tests of the changed files and their gates and a probe of crafted input at the trust boundary of the audit (lines up to a million characters, keys with odd characters); the review of the whole change (`PASS 26756f33`, then `PASS 744e8b98` for its fix) ran the gates of `process-audit`, `task-cycle`, `elements/common`, `elements/part-map`, `agent-instructions` and `product-guidelines`, the foundation check and the check of instruction files, all exit 0; it read 23 of the 173 selected decisions whole and the index of its whole selection; its fix review did not rerun the gates of `process-audit` and `task-cycle`, which the fix reports as exit 0.
7. Own-work checks: each author named the requirement likeliest not met and checked it (reports of the executors of pieces 1 to 8 and of the fix); the weakest-point of piece 4 (a spec sub-item with trailing text and no colon is in no form) was judged by its reviewer.
8. Walk through the running product (WAY-406): the change alters no behaviour a user sees in a running product — it is process text, scripts of the process and its audit, and entries of the foundation — so no walk and no case marked unchecked stand for it.
9. Not run: the audit has not been run on real records of both repositories after the change (the change is covered by tests with costs written out by hand); the new per-repository tables show only in the next weekly audit. The return step ran and changed nothing, so it has no review. No merge with the target branch was needed: `origin/foundations` stayed at the base.
10. The form check of this description: `python -B task-cycle/request_check.py .runs/task-cycles/ai-review-28-11-fixes/request.md --task .runs/task-cycles/ai-review-28-11-fixes/task.md` and `python -B task-cycle/private_paths_check.py .runs/task-cycles/ai-review-28-11-fixes/request.md`: runs recorded in the record's *Request handoff* once the file passes.
11. The checks on the copy of the record (`docs/task-cycles/ai-review-28-11-fixes` at its commit): written here once the copy is committed.
12. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 35`, `threshold: 60`, `reminder: no`.
13. Working copies left: `.runs/executor-7/`, `.runs/executor-8/` and `.runs/reviewer-7/`, text outputs of those agents' runs kept as evidence (22 files), no copy of the repository. Directories of earlier tasks kept: none.

## Foundation entries

- WAY-148, `row 1`: where a section of the plan copied into a slice's handoff names a row of the task's *Settlements to record* by its number, the handoff carries under it a block with each such row's words, and the identifier of its entry where it stands; the orchestrator runs a script of the-way on the handoff before sending it, which ends with an error for a number without its line, prints the missing lines and with `--fix` writes them, and checks no identifier. A `tests:` clause in its *Verification* names the script's tests.
- WAY-419, `the cycle's` (a new decision, narrows WAY-364; the pair of examples is the cycle's own): a reviewer grades as Important a finding that a change leaves a part of a binding sentence with neither a test nor a pair of examples where the base or the foundation step gave that part one, whatever the form of the entry; in this area it prevails over WAY-364. Its pair of examples, word for word:

  ```markdown
  - **Verification:** an agent compares a review finding with the decision:
    - complies: a reviewer of the return step finds that the step removed the whole pair of examples
      of a decision while no test holds one part of the sentence that the pair held, and grades the
      finding Important; a reviewer finds that a change deleted the test that held a part of a
      sentence and put neither a test nor a pair in its place, and grades it Important too; a pair
      whose part a test of the change now holds by a line `decision:` is removed and the reviewer
      reports nothing; a part that neither the base nor the foundation step held by a test or a pair
      gives no such finding;
    - violates: a reviewer grades as Minor a finding that a pair was removed with no test in its
      place, because a pair of examples is optional or because the finding is about the form of the
      entry; a reviewer grades such a finding Important only where it also cites a sentence a reader
      would read wrongly.
  ```

- WAY-404, `the cycle's` (the opening word `spec` is the cycle's choice): the round of the review of a spec stands in *Review rounds* as a sub-item opening with the word `spec` and naming that review's findings file, with no mark of a contradiction; for Q1 the audit reads only rounds held after the code. Its *Verification* clause `tests:` now names the spec round (the fix `6fa2d56c`).
- WAY-295, `the cycle's` (a clause added to its pair): the listing of `task-cycle/record_form_check.py` that the orchestrator holds to be an error of the script, with evidence it can name, has the same way out as the remarks check. The clauses added to its pair, word for word, *complies* after "…and the request's section for the human's decisions names it;": "the script that checks the item *Review rounds* lists a sub-item that is in its form, the orchestrator names what shows it, the record is archived, and the process remarks and the request hold the case as a case of that script;" and *violates* after "…it holds a listing wrong with no evidence it can name;": "the orchestrator changes the script that checks the item *Review rounds* in the same cycle, or holds the archive back until that script stops listing."
- WAY-287, `the cycle's` (a correction made by the search of the whole foundation): the kind of item in the section for the human's decisions that names a listing held wrong also names a listing of the check of the record's item *Review rounds*, beside that of the remarks check.
- WAY-339, `row 5`: only the cost and the total time of a run of the gate stand apart for each repository wherever the audit shows them, so that no median of them joins two products' cycles; every other measure stays common. About 30 words of its existing binding text were cut to keep it within the limit: a parenthesis stated in WAY-416 and a clause on the test runner that the *Rationale* keeps. A `tests:` part in its *Verification* names the new tests.
- WAY-120, `the cycle's` (a clause added to its pair) and `row 6`: the recommendations of the audit of the process are a completed set for collective review, though shown one at a time; once every matter that will carry a recommendation is prepared, one critic reads them all before the first is shown; `process-audit` is in its *Scope*. The clauses added to its pair, word for word, *complies* after "…before presenting corrected proposals and open questions;": "the audit of the process, once every matter that will carry a recommendation is prepared, sends all its recommendations with the rows they rest on to one fresh critic before it shows the first;" and *violates* after "…the merge of a change to the foundation waits for a critique of its diff;": "the audit of the process shows its first recommendation before one critic has read them all, or leaves the critique to the human's asking."
- WAY-136, `the cycle's` (a clause added to its pair) and `row 7`: an error of the check of the foundation that the check shows on the slice's base too is no failing check of the slice, like a failing test. The clauses added to its pair, word for word, *complies* after "…giving the base result of each,": "and reports an error of the check of the foundation that the check shows on its base too as no failing check of its slice;" and *violates* after "…its report gives no base result of a test it excuses;": "the executor of a slice takes an error of the check of the foundation that the check shows on its base too for a failing check of its slice, and is retried for it;".
- WAY-337 (no binding sentence changed): its *Rationale* now reads for three forms of a round instead of two.
- The new tests that hold sentences by a line `decision:` (WAY-404, WAY-339, WAY-148): the tests of `process-audit/test_record_items.py` (the spec round and Q1), of `process-audit/test_series_summary.py` and `process-audit/test_process_versions.py` (cost and total gate time by repository) and of `task-cycle/test_handoff_rows_check.py`; the foundation check lists none of them. No invariant, glossary term or environment fact was written; the part map line of `task-cycle` gained `process-audit`.

## Minor findings

1. A block of the handoff check written with an indent ends at its first line, and the repair then writes every row a second time (`task-cycle/handoff_rows_check.py:146-152`, `block_end`; found by the review of the fix of the review of the whole change, new in the fix `df95b1e3`). The reviewer's words: "`block_end` keeps in the block only lines that start with `- ` at the left margin, while `covers` (`:171-174`) still folds whitespace and reads a line indented under the marker as a line of its row. Before the fix such a block ran to the next heading and passed. Now the check exits 1 listing rows that stand, and `--fix` writes them again at the marker, so the handoff carries each row twice. The second run then passes, since the new lines are at the margin. Why it matters: a block the orchestrator writes or edits by hand with an indent — the script itself writes at the margin — gets a false listing and duplicate lines." The proposed fix: take a line whose stripped text starts with `- ` as a list line, as `covers` reads it.
2. The `decision:` lines of WAY-148 quote the start of the paragraph's first sentence where most of the tests hold its second (`task-cycle/test_handoff_rows_check.py`, ten tests, commit `744e8b98`). The reviewer's words: "The tests of exit 1, of the printed lines and of `--fix` hold the next sentence … WAY-12 has the line give "the start of that sentence", the one the test holds; the template allows the start of a paragraph, so the foundation check accepts it. The block tests hold the first sentence as well, so it is not wrong for all ten. Why it matters: a reader who follows the sentence on the script to its tests finds them only through the paragraph's opening, and a later change of the second sentence names no test by its words."

## Findings outside the task's scope

1. A correction's rounds may keep an unknown cost share (`task-cycle/skill/correction.md:44-46`): it gives the reviewer of a correction the human's remarks in place of a findings file, and nothing says that a correction's messages name `reports/correction-<n>-remarks.md`, by which the audit ties a turn to a round (WAY-337). The reviewer of the whole change set it aside as outside the task, since no item names it. A task for the human to create, or to let through.

## Course of the cycle

- **Task and sources:** the task "the way: poprawki z przeglądu warstwy AI 28.11" (`Status: ready for cycle`, independent), seven items from the review of the AI layer of 28 November and the audit of the process of that day; sources: the task's *To do*, *Questions to settle*, *Settlements to record* (seven rows) and the foundation at `6ed3cb36`.
- **Process pin:** the-way itself; no pin to move; base `6ed3cb36` of `foundations`.
- **Spec:** none: the task leaves no open design choice; its carried questions (the form of the handoff block, the first word of the spec round) are choices of how to make what the task settles.
- **Route:** planned slices: seven independent items across the cycle, the audit, the decision log and the shared scripts, two new scripts with tests and seven entries; no attempt was discarded.
- **Plan:** `plan.md` in the record: eight slices and the foundation entries; slices 6 to 8 on class `same`, the rest on `cheaper`.
- **Choices:** 7 rows of the questions table (Q1 to Q7), most of them judgments of the plan's classes and of the planner's concerns; the table is in the record.
- **Blocking findings left:** none.
- **Record:** the link to the record by the SHA of the commit that adds it is written once the copy is committed.
