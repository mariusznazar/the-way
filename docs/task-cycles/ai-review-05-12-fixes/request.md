**State: ready** — corrected for your answer to an item; nothing waits for your answer.

## What you will see

Four fixes to the way large changes are led, each for a fault seen in three recent changes of a product.

- When the leading agent writes the order for one part of a large change that alters what a user sees, the order now says that the walk through the running product is made, and a limit on other checks, such as a heavy test run held back for memory, no longer holds back that walk.
- An order that forbids a push no longer stops an agent from putting a screenshot in the screenshot store.
- The last step of a change, which compares the written rules with the code, now also corrects every comment, test name or guideline that still says the old thing.
- The script that adds the task's settled points to an order no longer takes a row number of another table of the plan for a settled point. Where the plan's table of rules to write is referred to, it adds the points that table's row comes from. A reference to a row the plan does not have shows a warning.

After your answer, one older fault is fixed as well: where the text of a settled point holds a vertical bar, written in the table with a backslash before it, the script now keeps the whole text, and no longer reports success on a text cut at that bar. You let it through that the changed script was never walked through in a real large change, with no task.

### Underneath

The script now reads the plan as well as the task, one rule of the foundation says what it reads, and two checking scripts are listed in the coding guidelines as safe to copy.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which. You accepted items 1 to 4 in your remarks, and ten of the tests of item 5; its three newest tests and item 6 are new.

1. The script skips a number of another table of the plan only where the word "row" stands right after the table's name, written with capital letters, plain or marked with asterisks, with or without a comma. Written otherwise, such as in brackets or in small letters, the number still counts and adds an unrelated settled point, which the agent sees. The rule of the foundation says exactly this. Reading every spelling was not chosen, since an ordinary sentence could then drop a real point without a sign. (Foundation entries, 1)
2. Orders can now carry many more settled points. Over all orders of three past changes, the number of points the script asks for goes from 31 to 24 in one, from 34 to 19 in another, and from 43 to 107 in the third, where one row of the plan's table points at six settled points and many parts refer to it. This follows the task, which asks for those points. Giving fewer was not chosen, since a missing point is lost without a sign. (Checks, 5)
3. Two of the accepted sentences were widened. The one on the walk also covers a part that leaves only some of its walk to a later part. The one on the last comparing step also says what stays unchanged: records of earlier changes, the reasons and rejected ways of decisions, quotations of old text and, in a product, the copy of the process. The task asked for both to be seen by an agent that reads only that sentence. (Technical changes, 1)
4. The task left one risk to judge: the cheapest model may now start a browser on a computer where lack of memory once stopped a heavy test run. The cycle accepted it, since a walk that cannot run must be reported as failed. What stays open: a browser could take memory from a run going on beside it, such as one of another change on the same computer; this was not measured. (Technical changes, 3)
5. Thirteen new automatic tests are tied to the rule of the foundation on these orders as guards of it: the ten you saw, and three added with the fix of the vertical bar. Merging accepts them in that role. (Foundation entries, 2)
6. This correction answered your answer to the item on the settled point cut at a vertical bar, and the cycle judged that the foundation required what it changed, since a rule there says that the order carries the words of the point, although the fault is older than this change.

## Cost

About 50 minutes of working time of the leading agent and its agents over the cycle and its correction, of which about 12 minutes waiting for tools: 58.4 million tokens of Claude Sonnet 5.5 (leading agent and author) and 12.1 million of Claude Opus 5.5 (reviewers), 70.5 million in all, 69.1 million of them read from cache, measured up to the writing of this description. Two review rounds with a change: the fix of the review of the whole change and the correction for your answer. The table of stages stands in the cycle's record.

## How to merge

Merge with a merge commit, not by squash or rebase, so that the link to the cycle's record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — poprawione po Twojej odpowiedzi na pozycję; nic nie czeka na Twoją odpowiedź.

## Co zobaczysz

Cztery poprawki sposobu prowadzenia dużych zmian, każda na usterkę z trzech ostatnich zmian w jednym produkcie.

- Gdy prowadzący agent pisze zlecenie na jeden kawałek dużej zmiany, który zmienia to, co widzi użytkownik, zlecenie mówi teraz, że obejście działającego produktu się odbywa, a ograniczenie innych sprawdzeń, na przykład ciężki przebieg testów wstrzymany z powodu pamięci, nie wstrzymuje już tego obejścia.
- Zlecenie zabraniające wypychania nie powstrzymuje już agenta przed włożeniem zrzutu ekranu do miejsca na zrzuty.
- Ostatni krok zmiany, który porównuje spisane reguły z kodem, poprawia teraz także każdy komentarz, nazwę testu albo wytyczną, które dalej mówią starą rzecz.
- Skrypt dopisujący do zlecenia ustalenia zadania nie bierze już numeru wiersza innej tabeli planu za numer ustalenia. Przy odesłaniu do tabeli planu z regułami do spisania dopisuje ustalenia, z których pochodzi wskazany wiersz. Odesłanie do wiersza, którego plan nie ma, daje ostrzeżenie.

Po Twojej odpowiedzi naprawiona jest też jedna starsza usterka: gdy w treści ustalenia stoi pionowa kreska, zapisana w tabeli z ukośnikiem wstecznym przed nią, skrypt zachowuje teraz całą treść i nie zgłasza już powodzenia przy treści uciętej na tej kresce. Przepuszczone zostało, bez osobnego zadania, to, że zmienionego skryptu nikt nie obszedł w prawdziwej dużej zmianie.

### Pod spodem

Skrypt czyta teraz oprócz zadania także plan, jedna reguła w spisie decyzji mówi, co on czyta, a dwa skrypty sprawdzające trafiły do wytycznych kodu jako takie, na których wolno się wzorować.

## Do Twojej decyzji

### Potrzebne od Ciebie

brak

### Poprawić czy przepuścić

brak

### Akceptujesz, scalając

Scalenie przyjmuje poniższe pozycje; jeśli któraś Ci nie pasuje, napisz która. Pozycje 1–4 i dziesięć testów z pozycji 5 są już przyjęte w uwagach; nowe są trzy ostatnie testy z pozycji 5 i pozycja 6.

1. Skrypt pomija numer wiersza innej tabeli planu tylko wtedy, gdy słowo „row” stoi zaraz po nazwie tabeli, pisanej wielką literą, gołej albo oznaczonej gwiazdkami, z przecinkiem albo bez. Zapisany inaczej, na przykład w nawiasie albo małą literą, numer dalej się liczy i dodaje niezwiązane ustalenie, które agent widzi. Reguła w spisie decyzji mówi dokładnie to. Czytania każdego zapisu nie wybrano, bo zwykłe zdanie mogłoby wtedy po cichu zgubić prawdziwe ustalenie. (Foundation entries, 1)
2. Zlecenia mogą teraz nieść dużo więcej ustaleń. Licząc po wszystkich zleceniach trzech dawnych zmian, liczba ustaleń, których skrypt wymaga, zmienia się w jednej z 31 na 24, w drugiej z 34 na 19, a w trzeciej z 43 na 107, bo tam jeden wiersz tabeli planu wskazuje sześć ustaleń i wiele kawałków do niego odsyła. Wynika to z zadania, które tych ustaleń żąda. Dawania mniejszej liczby nie wybrano, bo brakujące ustalenie ginie bez sygnału. (Checks, 5)
3. Dwa przyjęte zdania zostały rozszerzone. To o obejściu produktu obejmuje także kawałek, który odkłada na później tylko część obejścia. To o ostatnim kroku porównującym mówi też, co zostaje bez zmian: zapisy dawnych zmian, uzasadnienia i odrzucone warianty decyzji, cytaty starego tekstu, a w produkcie także kopia procesu. Zadanie chciało, żeby widział to agent czytający tylko to zdanie. (Technical changes, 1)
4. Zadanie zostawiło do oceny jedno ryzyko: najtańszy model może teraz uruchomić przeglądarkę na komputerze, na którym brak pamięci przerwał kiedyś ciężki przebieg testów. Cykl je przyjął, bo obejście, którego nie da się wykonać, musi być zgłoszone jako nieudane. Zostaje otwarte: przeglądarka może zabrać pamięć przebiegowi idącemu obok, na przykład z innej zmiany na tym samym komputerze; tego nie zmierzono. (Technical changes, 3)
5. Trzynaście nowych testów automatycznych przypięto do reguły o tych zleceniach jako jej strażników: dziesięć już widzianych i trzy dodane razem z poprawką pionowej kreski. Scalenie przyjmuje je w tej roli. (Foundation entries, 2)
6. Ta poprawka odpowiada na Twoją odpowiedź w sprawie ustalenia uciętego na pionowej kresce, a cykl ocenił, że to, co zmieniła, było wymagane przez spis decyzji, bo reguła mówi tam, że zlecenie niesie słowa ustalenia, choć sama usterka jest starsza niż ta zmiana.

## Koszt

Około 50 minut pracy prowadzącego i jego agentów w całym cyklu z poprawką, z czego około 12 minut czekania na narzędzia: 58,4 mln tokenów Claude Sonnet 5.5 (prowadzący i autor) i 12,1 mln Claude Opus 5.5 (recenzenci), razem 70,5 mln, z czego 69,1 mln odczytane z pamięci podręcznej, mierzone do chwili pisania tego opisu. Dwie rundy przeglądu ze zmianą: poprawka po przeglądzie całej zmiany i poprawka po Twojej odpowiedzi. Tabela etapów leży w zapisie cyklu.

## Jak scalić

Scal commitem scalającym, nie przez squash ani rebase, żeby odnośnik do zapisu cyklu dalej działał.

</details>

## Technical changes

1. The sentences of the skills and the rule on the orders of a slice (`338f6ba9`): a slice's handoff says that its walk runs the product and that a limit on checks does not hold it back (`task-cycle/skill/planning.md`); a ban on pushing does not keep a screenshot from its place (`task-cycle/change/ui_check.md`); the return step corrects every place that states what the change altered (`task-cycle/skill/return_step.md`); WAY-148 gains the sentence on rows reached through the plan (`foundations/decisions.md`).
2. The script that checks the settled points of a handoff (`41a80339`): `task-cycle/handoff_rows_check.py` takes the plan as a third argument, reads a number after the name of a table of the plan as a row of that table, gives through *Foundation entries* the rows its cell *From* names, warns about a row the plan lacks and ends with exit code 2 on a plan without a field it needs; its tests, the call in `planning.md` and the two rows of `guidelines/coding-check.md`.
3. The fix of the review's blocking finding (`72341ef9`): WAY-148 and its clause `tests:` say no more than the script does, and one phrase of the script's description was corrected. The Minor finding of the same review, a missing judgment of the memory risk, was answered in the author's report and is item 4 of *For you to decide*.
4. Correction 1, for your answer (`6ac24b0e`, `a90723d4`): the script reads a pipe written with a backslash before it as text of its cell, in the task's table and in the plan's, so a settled point holding one keeps its whole words; three tests.

## Checks

1. Final gate: the CI run on this request's last head, which is the final gate; the cycle ran no full gate on its own system. Its result is written here once it ends. The run before the correction (https://github.com/mariusznazar/the-way/actions/runs/47533734042 on `5ed1cbc6`) passed `tests` (Linux, 1m29s) and `tests-windows` (12m39s) on its first attempt.
2. Failing before the change: none. The base `196ddca2` is a merge commit with the tree of its second parent (`ad234e2110efd77caa0939f534ca0a523aa9596d` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/164 (CI run https://github.com/mariusznazar/the-way/actions/runs/47528719300 on `ccf152e8`, `tests` and `tests-windows` passed).
3. Checks that failed in a cycle run and passed after the change was corrected: `python -B -m unittest discover -s task-cycle -p "test_tracked*.py"` failed once in the author's run (a new pattern of the script read as an absolute path) and passed after the rewrite: it failed in 1 cycle run and passed in 4 later ones, of the author, the reviewer, the fix and the correction (22 tests). The rows tests failed before the code was written, as their red runs (45 tests, 18 failures; in the correction 49 tests, 3 failures), and test runs on deliberately broken copies failed as meant.
4. Focused checks, all exit 0 on the last head that ran them: `python -B elements/common/foundation_check.py` (0 errors, `a90723d4`); `python -B -m unittest discover -s task-cycle -p "test_handoff_rows_check.py"` (49 tests, `a90723d4`); `ruff check --ignore-noqa` and `ruff format --check` on the script and its test (`a90723d4`); the tracked-path tests (22), `python -B gate/run_tests.py agent-instructions` and `python -B instruction-files/check_instructions.py` (`6ac24b0e`; `a90723d4` adds one comment line); the size and linter invariant tests (the review of the correction); `python -B gate/run_tests.py product-guidelines` and `elements/part-map` (the author, before the correction). The whole gate and the other test files of `task-cycle` did not run on the cycle's system; CI runs them.
5. Own-work check (WAY-164): the requirement the author judged most likely unmet, that the script reads real handoffs right. The old and the new script ran over every copied section of every handoff of three product cycles: rows counted from numbers with no table name before them are 3, 19 and 18; all lines named go from 31 to 24, 34 to 19 and 43 to 107; every cell *From* gave the rows its text names. The reviewer repeated one of these handoffs. The references still wrong are the rarer forms with no table name that the task puts out of scope. For the fix of the review: a probe set each form against the new sentence of WAY-148, and they agree. For the correction: a probe set an escaped pipe in several places of a settled point, and the new script keeps each text whole where the one before cut it; the 35 settled points of the three frozen tasks read the same by both, so none of them holds the case.
6. Walk through the running product (WAY-406): not performed, since the foundation of the-way settles no way to the-way as a running product; the author drew the cases from the task (the call with the plan, `--fix`, the warning, a plan without a field) and marked each unchecked with that reason. Your answer let it through, with no task. A correction repeats no walk.
7. No screen changes, so no screenshot.
8. The reviews: the review of the whole change `FAIL 41a80339` (1 Important finding on WAY-148, 1 Minor within the task, 1 outside the scope, the cut at an escaped pipe, fixed by the correction); the review of the fix `PASS 72341ef9` (1 new Minor); the review of the correction `PASS a90723d4` (no finding; it did not follow how a Markdown renderer shows the rare form of two backslashes before a pipe, which the script reads as the check of a project plan does). The return step compared the foundation and the part map with the code and committed nothing, both before and after the correction, so it has no review. No merge with the target branch was needed: `origin/foundations` stayed at the base.
9. The foundation check on the finished change without `--skip-test-citations`, after the correction: `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line.
10. The form check of this description and the check of private paths on it, and the four checks on the copy of the record after the correction: filled in after the record is committed.
11. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 38`, `threshold: 60`, `reminder: no`.
12. Working copies left: none. Directories of earlier tasks kept: none. At its start the cycle removed the directory of the cycle `long-check-alarm`, whose branch is merged.

## Foundation entries

1. WAY-148, an existing decision altered, `row 4`. Meaning: the block under a slice's section also holds the rows of the task's settlements that the cell *From* of a row of the plan's *Foundation entries* gives where the section names that row, while a number that names a row of a table of the plan is itself no row of those settlements; a number names such a row only where its word `row` or `rows` stands right after the table's name, written with its capitals, plain or marked with `*`, with or without a comma. The fix of the review added that last limit.
2. Tests that hold a sentence of WAY-148 by a line `decision:`: thirteen new tests of `task-cycle/test_handoff_rows_check.py` (numbers after `Choices` and `Coverage`, a name in italics over lines, the five readings through a row of *Foundation entries* and its cell *From*, a cell naming no row, a range of entries, and, from the correction, a block line cut at a pipe of the cell, `--fix` writing whole words that hold pipes and a pipe that ends a line with no closing bar).
3. No invariant, environment fact, glossary term or part of the map changed.

## Minor findings

1. One line of the script's description is longer than the width the rest keeps (review of the fix, new in the fix). The reviewer's words: "`task-cycle/handoff_rows_check.py:27` is 105 characters (…), where the rest of that paragraph wraps at 100. The formatter leaves docstrings unwrapped and its invariant and the linter pass, so nothing checks it; it is polish only." Place: `task-cycle/handoff_rows_check.py:29` after the correction.

## Findings outside the task's scope

1. One more line of a description in the script is longer than the width the rest keeps (named by the correction among its defects left uncorrected, beside the line listed under *Minor findings*). Its words: "`task-cycle/handoff_rows_check.py:279`, a line of the description of `section_lacks`, 101 characters, of the same kind; the formatter leaves such descriptions as they are." Place: `task-cycle/handoff_rows_check.py:279`. The cut of a settled point at an escaped pipe, listed here before, is fixed by the correction.

## Course of the cycle

- **Task and sources:** an independent task, "the way: poprawki z przeglądu warstwy AI 5.12 — obejrzenie gry w zleceniu kawałka mimo limitu pamięci, zrzut ekranu mimo zakazu wypychania, krok powrotu poprawia każde miejsce mówiące starą rzecz, skrypt numerów wierszy rozróżnia tabele planu", accepted and readied on 2026-12-05; its sources are the cases of three product cycles and the-way at `a1037baf`; the base `196ddca2` holds one merge more, which changed none of the files the task changes.
- **Process pin:** the-way itself at `196ddca2`; the task moves no pin.
- **Spec:** none: the task's answered questions and its rows of settlements leave no open design choice.
- **Route:** one author without a plan, class `same` (Claude Sonnet 5.5), since the change spans three parts of the map and the script, its description, the instruction and the decision have to say the same. Correction 1: your remarks https://github.com/mariusznazar/the-way/pull/165#issuecomment-7440278217, made by the same author from the head `5ed1cbc6` (commits `6ac24b0e`, `a90723d4`), reviewed `PASS a90723d4`; the final comparison step repeated and changed nothing.
- **Plan:** none.
- **Choices:** 7 other choices of the cycle, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** written and linked after the commit that adds it.
