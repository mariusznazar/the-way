**State: ready** — ready for review; two items under *Fix or let through* wait for your answer.

## What you will see

Four fixes to the way large changes are led, each for a fault seen in three recent changes of a product.

- When the leading agent writes the order for one part of a large change that alters what a user sees, the order now says that the walk through the running product is made, and a limit on other checks, such as a heavy test run held back for memory, no longer holds back that walk.
- An order that forbids a push no longer stops an agent from putting a screenshot in the screenshot store.
- The last step of a change, which compares the written rules with the code, now also corrects every comment, test name or guideline that still says the old thing.
- The script that adds the task's settled points to an order no longer takes a row number of another table of the plan for a settled point. Where the plan's table of rules to write is referred to, it adds the points that table's row comes from. A reference to a row the plan does not have shows a warning.

### Underneath

The script now reads the plan as well as the task, one rule of the foundation says what it reads, and two checking scripts are listed in the coding guidelines as safe to copy.

## For you to decide

### Needed from you

none

### Fix or let through

1. The changed script was never walked through in a real large change, because this repository has no settled way to run itself as a product. It was checked by automatic tests and by running the old and the new script on the orders of three past changes. If something is wrong in real use, whoever leads the next large change of a product sees missing or unrelated settled points in an order. Running the walk in this request costs another session and a round of review; undoing it, nothing. Making a task of it leaves the walk for a later session; undoing it, nothing. Letting it through costs nothing now, and a fault would show at the next large change and cost a correction; undoing it, nothing. I recommend letting it through, since the new script already ran on the orders of three real changes. Its weak point: none of those runs happened while an order was really being sent, so what the leading agent does with the new argument and the warning is untried. Run it in this request, make a task of it, or let it through?

   The steps of the check by hand, whose result you write down as a remark:
   1. In the next large change of a product, open an order the leading agent sent to an agent doing one part.
   2. Find the block of settled points under the copied part of the plan.
   3. Each point there should be named in that part by its number, or come from a row of the plan's table of rules to write that the part refers to.
   4. No point should be there only because the part names a row of another table of the plan right after the table's name.

   (Checks, 6)

2. A fault older than this change: where the text of a settled point holds a vertical bar, written in the table with a backslash before it, the script cuts the text at that bar and still reports success. The agent doing that part gets half a sentence with no sign that anything is missing. Nobody counted how often such a bar stands in a task. Fixing it in this request costs a round of correction with its review; undoing it, nothing. Making a task of it costs a later cycle, and until then the cut can happen; undoing it, nothing. Letting it through costs nothing now, and the cut would show only as a part built from half a point; undoing it, nothing. I recommend fixing it in this request, since the loss is silent and the fix is small. Its weak point: it adds a round to a change that has passed its review, for a case nobody has seen happen. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. The script skips a number of another table of the plan only where the word "row" stands right after the table's name, written with capital letters, plain or marked with asterisks, with or without a comma. Written otherwise, such as in brackets or in small letters, the number still counts and adds an unrelated settled point, which the agent sees. The rule of the foundation now says exactly this. Reading every spelling was not chosen, since an ordinary sentence could then drop a real point without a sign. (Foundation entries, 1)
4. Orders can now carry many more settled points. Over all orders of three past changes, the number of points the script asks for goes from 31 to 24 in one, from 34 to 19 in another, and from 43 to 107 in the third, where one row of the plan's table points at six settled points and many parts refer to it. This follows the task, which asks for those points. Giving fewer was not chosen, since a missing point is lost without a sign. (Checks, 5)
5. Two of the accepted sentences were widened. The one on the walk also covers a part that leaves only some of its walk to a later part. The one on the last comparing step also says what stays unchanged: records of earlier changes, the reasons and rejected ways of decisions, quotations of old text and, in a product, the copy of the process. The task asked for both to be seen by an agent that reads only that sentence. (Technical changes, 1)
6. The task left one risk to judge: the cheapest model may now start a browser on a computer where lack of memory once stopped a heavy test run. The cycle accepted it, since a walk that cannot run must be reported as failed. What stays open: a browser could take memory from a run going on beside it, such as one of another change on the same computer; this was not measured. (Technical changes, 3)
7. Ten new automatic tests are tied to the rule of the foundation on these orders as guards of it. Merging accepts them in that role. (Foundation entries, 2)

## Cost

About 32 minutes of agents working and the leading agent's turns up to the writing of this description: 33.9 million tokens of Claude Sonnet 5.5 (leading agent and author) and 9.6 million of Claude Opus 5.5 (reviewer), 43.5 million in all, 42.4 million of them read from cache. One round of review with a fix. The table of stages stands in the cycle's record.

## How to merge

Merge with a merge commit, not by squash or rebase, so that the link to the cycle's record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — gotowe do przeglądu; dwie pozycje w „Poprawić czy przepuścić” czekają na Twoją odpowiedź.

## Co zobaczysz

Cztery poprawki sposobu prowadzenia dużych zmian, każda na usterkę z trzech ostatnich zmian w jednym produkcie.

- Gdy prowadzący agent pisze zlecenie na jeden kawałek dużej zmiany, który zmienia to, co widzi użytkownik, zlecenie mówi teraz, że obejście działającego produktu się odbywa, a ograniczenie innych sprawdzeń, na przykład ciężki przebieg testów wstrzymany z powodu pamięci, nie wstrzymuje już tego obejścia.
- Zlecenie zabraniające wypychania nie powstrzymuje już agenta przed włożeniem zrzutu ekranu do miejsca na zrzuty.
- Ostatni krok zmiany, który porównuje spisane reguły z kodem, poprawia teraz także każdy komentarz, nazwę testu albo wytyczną, które dalej mówią starą rzecz.
- Skrypt dopisujący do zlecenia ustalenia zadania nie bierze już numeru wiersza innej tabeli planu za numer ustalenia. Przy odesłaniu do tabeli planu z regułami do spisania dopisuje ustalenia, z których pochodzi wskazany wiersz. Odesłanie do wiersza, którego plan nie ma, daje ostrzeżenie.

### Pod spodem

Skrypt czyta teraz oprócz zadania także plan, jedna reguła w spisie decyzji mówi, co on czyta, a dwa skrypty sprawdzające trafiły do wytycznych kodu jako takie, na których wolno się wzorować.

## Do Twojej decyzji

### Potrzebne od Ciebie

brak

### Poprawić czy przepuścić

1. Zmienionego skryptu nikt nie obszedł w prawdziwej dużej zmianie, bo to repozytorium nie ma ustalonego sposobu uruchamiania siebie jako produktu. Sprawdziły go testy automatyczne i przebieg starej i nowej wersji na zleceniach z trzech dawnych zmian. Jeśli w prawdziwym użyciu coś jest źle, prowadzący następną dużą zmianę zobaczy w zleceniu brakujące albo niezwiązane ustalenia. Obejście w tym PR-ze kosztuje kolejną sesję i rundę przeglądu; cofnięcie nic. Osobne zadanie odkłada obejście na później; cofnięcie nic. Przepuszczenie dziś nic nie kosztuje, a błąd wyszedłby przy następnej dużej zmianie i kosztował poprawkę; cofnięcie nic. Rekomenduję przepuścić, bo nowy skrypt przeszedł już na zleceniach z trzech prawdziwych zmian. Słaby punkt: żaden z tych przebiegów nie odbył się przy faktycznym wysyłaniu zlecenia, więc nie wiadomo, co prowadzący zrobi z nowym argumentem i ostrzeżeniem. Obejść w tym PR-ze, zrobić z tego zadanie czy przepuścić?

   Kroki sprawdzenia ręcznego, którego wynik wpisujesz jako uwagę:
   1. Przy następnej dużej zmianie w produkcie otwórz zlecenie, które prowadzący wysłał agentowi robiącemu jeden kawałek.
   2. Znajdź blok ustaleń pod skopiowanym fragmentem planu.
   3. Każde ustalenie powinno być w tym fragmencie nazwane numerem albo pochodzić z wiersza tabeli reguł do spisania, do którego fragment odsyła.
   4. Żadne ustalenie nie powinno tam stać tylko dlatego, że fragment wymienia wiersz innej tabeli planu zaraz po jej nazwie.

   (Checks, 6)

2. Usterka starsza niż ta zmiana: gdy w treści ustalenia stoi pionowa kreska, zapisana w tabeli z ukośnikiem wstecznym przed nią, skrypt ucina treść na tej kresce i mimo to zgłasza powodzenie. Agent robiący ten kawałek dostaje pół zdania bez żadnego sygnału, że czegoś brakuje. Nikt nie policzył, jak często taka kreska trafia do zadania. Naprawa w tym PR-ze kosztuje rundę poprawki z przeglądem; cofnięcie nic. Osobne zadanie kosztuje późniejszy cykl, a do tego czasu ucięcie może się zdarzyć; cofnięcie nic. Przepuszczenie dziś nic nie kosztuje, a ucięcie wyszłoby dopiero jako kawałek zrobiony z połowy ustalenia; cofnięcie nic. Rekomenduję naprawić w tym PR-ze, bo strata jest cicha, a poprawka mała. Słaby punkt: dokłada rundę do zmiany, która przeszła już przegląd, dla przypadku, którego nikt nie widział. Naprawić w tym PR-ze, zrobić z tego zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Akceptujesz, scalając

Scalenie przyjmuje poniższe pozycje; jeśli któraś Ci nie pasuje, napisz która.

3. Skrypt pomija numer wiersza innej tabeli planu tylko wtedy, gdy słowo „row” stoi zaraz po nazwie tabeli, pisanej wielką literą, gołej albo oznaczonej gwiazdkami, z przecinkiem albo bez. Zapisany inaczej, na przykład w nawiasie albo małą literą, numer dalej się liczy i dodaje niezwiązane ustalenie, które agent widzi. Reguła w spisie decyzji mówi teraz dokładnie to. Czytania każdego zapisu nie wybrano, bo zwykłe zdanie mogłoby wtedy po cichu zgubić prawdziwe ustalenie. (Foundation entries, 1)
4. Zlecenia mogą teraz nieść dużo więcej ustaleń. Licząc po wszystkich zleceniach trzech dawnych zmian, liczba ustaleń, których skrypt wymaga, zmienia się w jednej z 31 na 24, w drugiej z 34 na 19, a w trzeciej z 43 na 107, bo tam jeden wiersz tabeli planu wskazuje sześć ustaleń i wiele kawałków do niego odsyła. Wynika to z zadania, które tych ustaleń żąda. Dawania mniejszej liczby nie wybrano, bo brakujące ustalenie ginie bez sygnału. (Checks, 5)
5. Dwa przyjęte zdania zostały rozszerzone. To o obejściu produktu obejmuje także kawałek, który odkłada na później tylko część obejścia. To o ostatnim kroku porównującym mówi też, co zostaje bez zmian: zapisy dawnych zmian, uzasadnienia i odrzucone warianty decyzji, cytaty starego tekstu, a w produkcie także kopia procesu. Zadanie chciało, żeby widział to agent czytający tylko to zdanie. (Technical changes, 1)
6. Zadanie zostawiło do oceny jedno ryzyko: najtańszy model może teraz uruchomić przeglądarkę na komputerze, na którym brak pamięci przerwał kiedyś ciężki przebieg testów. Cykl je przyjął, bo obejście, którego nie da się wykonać, musi być zgłoszone jako nieudane. Zostaje otwarte: przeglądarka może zabrać pamięć przebiegowi idącemu obok, na przykład z innej zmiany na tym samym komputerze; tego nie zmierzono. (Technical changes, 3)
7. Dziesięć nowych testów automatycznych przypięto do reguły o tych zleceniach jako jej strażników. Scalenie przyjmuje je w tej roli. (Foundation entries, 2)

## Koszt

Około 32 minut pracy agentów i tur prowadzącego do chwili pisania tego opisu: 33,9 mln tokenów Claude Sonnet 5.5 (prowadzący i autor) i 9,6 mln Claude Opus 5.5 (recenzent), razem 43,5 mln, z czego 42,4 mln odczytane z pamięci podręcznej. Jedna runda przeglądu z poprawką. Tabela etapów leży w zapisie cyklu.

## Jak scalić

Scal commitem scalającym, nie przez squash ani rebase, żeby odnośnik do zapisu cyklu dalej działał.

</details>

## Technical changes

1. The sentences of the skills and the rule on the orders of a slice (`338f6ba9`): a slice's handoff says that its walk runs the product and that a limit on checks does not hold it back (`task-cycle/skill/planning.md`); a ban on pushing does not keep a screenshot from its place (`task-cycle/change/ui_check.md`); the return step corrects every place that states what the change altered (`task-cycle/skill/return_step.md`); WAY-148 gains the sentence on rows reached through the plan (`foundations/decisions.md`).
2. The script that checks the settled points of a handoff (`41a80339`): `task-cycle/handoff_rows_check.py` takes the plan as a third argument, reads a number after the name of a table of the plan as a row of that table, gives through *Foundation entries* the rows its cell *From* names, warns about a row the plan lacks and ends with exit code 2 on a plan without a field it needs; its tests, the call in `planning.md` and the two rows of `guidelines/coding-check.md`.
3. The fix of the review's blocking finding (`72341ef9`): WAY-148 and its clause `tests:` say no more than the script does, and one phrase of the script's description was corrected. The Minor finding of the same review, a missing judgment of the memory risk, was answered in the author's report and is item 6 of *For you to decide*.

## Checks

1. Final gate: the CI run on this request's last head, which is the final gate; the cycle ran no full gate on its own system. Its result is written here once it ends.
2. Failing before the change: none. The base `196ddca2` is a merge commit with the tree of its second parent (`ad234e2110efd77caa0939f534ca0a523aa9596d` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/164 (CI run https://github.com/mariusznazar/the-way/actions/runs/47528719300 on `ccf152e8`, `tests` and `tests-windows` passed).
3. Checks that failed in a cycle run and passed after the change was corrected: `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` failed once in the author's run (a new pattern of the script read as an absolute path) and passed after the rewrite: it failed in 1 cycle run and passed in 3 later ones, of the author, the reviewer and the fix (22 tests). The rows tests failed before the code was written, as their red run (45 tests, 18 failures), and one test run on a deliberately broken copy failed as meant.
4. Focused checks, all exit 0 on the last head that ran them: `python -B elements/common/foundation_check.py` (0 errors, the return step on `72341ef9`); `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` (46 tests, same head); `ruff check --ignore-noqa` and `ruff format --check` on the script and its test (the fix and its review); `python -B gate/run_tests.py agent-instructions` (the fix), `product-guidelines` and `elements/part-map` (the author); `python -B instruction-files/check_instructions.py` (the review, 0 errors, 0 warnings); the size invariant test on base and head (the review). The whole gate and the other test files of `task-cycle` did not run on the cycle's system; CI runs them.
5. Own-work check (WAY-164): the requirement the author judged most likely unmet, that the script reads real handoffs right. The old and the new script ran over every copied section of every handoff of three product cycles: rows counted from numbers with no table name before them are 3, 19 and 18; all lines named go from 31 to 24, 34 to 19 and 43 to 107; every cell *From* gave the rows its text names. The reviewer repeated one of these handoffs. The references still wrong are the rarer forms with no table name that the task puts out of scope. For the fix: a probe set each form against the new sentence of WAY-148, and they agree.
6. Walk through the running product (WAY-406): not performed, since the foundation of the-way settles no way to the-way as a running product; the author drew the cases from the task (the call with the plan, `--fix`, the warning, a plan without a field) and marked each unchecked with that reason.
7. No screen changes, so no screenshot.
8. The reviews: the review of the whole change `FAIL 41a80339` (1 Important finding on WAY-148, 1 Minor within the task, 1 outside the scope); the review of the fix `PASS 72341ef9` (1 new Minor). The return step compared the foundation and the part map with the code and committed nothing, so it has no review. No merge with the target branch was needed: `origin/foundations` stayed at the base.
9. The foundation check on the finished change without `--skip-test-citations`: `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line.
10. The form check of this description and the check of private paths on it, and the four checks on the copy of the record: filled in after the record is committed.
11. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 38`, `threshold: 60`, `reminder: no`.
12. Working copies left: none. Directories of earlier tasks kept: none. At its start the cycle removed the directory of the cycle `long-check-alarm`, whose branch is merged.

## Foundation entries

1. WAY-148, an existing decision altered, `row 4`. Meaning: the block under a slice's section also holds the rows of the task's settlements that the cell *From* of a row of the plan's *Foundation entries* gives where the section names that row, while a number that names a row of a table of the plan is itself no row of those settlements; a number names such a row only where its word `row` or `rows` stands right after the table's name, written with its capitals, plain or marked with `*`, with or without a comma. The fix of the review added that last limit.
2. Tests that hold a sentence of WAY-148 by a line `decision:`: ten new tests of `task-cycle/test_handoff_rows_check.py` (numbers after `Choices` and `Coverage`, a name in italics over lines, the five readings through a row of *Foundation entries* and its cell *From*, a cell naming no row, and a range of entries).
3. No invariant, environment fact, glossary term or part of the map changed.

## Minor findings

1. One line of the script's description is longer than the width the rest keeps (review of the fix, new in the fix). The reviewer's words: "`task-cycle/handoff_rows_check.py:27` is 105 characters (…), where the rest of that paragraph wraps at 100. The formatter leaves docstrings unwrapped and its invariant and the linter pass, so nothing checks it; it is polish only." Place: `task-cycle/handoff_rows_check.py:27`.

## Findings outside the task's scope

1. A settled point holding an escaped pipe is cut there, and the cut line passes (review of the whole change, named again by the fix among its defects left uncorrected and by the return step). The reviewer's words: "the defect is in the reading of the task's table, which predates the change and which the change leaves as it was. […] `cells("| 1 | a \| b | x |")` gives `["1", "a \\", "b", "x"]`, so a settlement whose words hold `\|` is cut there, and the block line written by `--fix` carries the cut words and still passes the check." Place: `task-cycle/handoff_rows_check.py`, `cells`.

## Course of the cycle

- **Task and sources:** an independent task, "the way: poprawki z przeglądu warstwy AI 5.12 — obejrzenie gry w zleceniu kawałka mimo limitu pamięci, zrzut ekranu mimo zakazu wypychania, krok powrotu poprawia każde miejsce mówiące starą rzecz, skrypt numerów wierszy rozróżnia tabele planu", accepted and readied on 2026-12-05; its sources are the cases of three product cycles and the-way at `a1037baf`; the base `196ddca2` holds one merge more, which changed none of the files the task changes.
- **Process pin:** the-way itself at `196ddca2`; the task moves no pin.
- **Spec:** none: the task's answered questions and its rows of settlements leave no open design choice.
- **Route:** one author without a plan, class `same` (Claude Sonnet 5.5), since the change spans three parts of the map and the script, its description, the instruction and the decision have to say the same.
- **Plan:** none.
- **Choices:** 5 other choices of the cycle, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** written and linked after the commit that adds it.
