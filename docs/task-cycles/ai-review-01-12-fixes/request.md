**State: ready** — nothing is needed from you to go on; item 1, about four gaps the review found outside the task, waits for your answer.

## What you will see

Three gaps in how a large change is made in pieces by separate agents are closed. All three were found in the review of the AI layer of 1 December.

First, the goal of each piece must now be understandable by the agent that reads only that piece. Where the goal rests on a choice the plan made, it copies the chosen value or the ready wording word for word; what another piece brings, it says in its own words. The review of the plan now checks this.

Second, a piece may put off trying its change in the running product only where the product will not show that change before the later piece that takes the try-out over. The goal of the earlier piece names that later piece and the requirements it leaves to it, and the agent of the later piece draws up the test cases and tries them together with its own. A piece whose change the product already shows tries it itself. The review of the plan checks this too.

Third, when a change alters something a file states, such as a number, a name, a list or a path, the agent now searches the whole repository for other places that state it as true today. A single author of a whole change updates every such place. A fix after a review, or after your remarks, updates every place that states what the fix itself altered, which does not count as the fix growing beyond its findings; other faults it meets it only names. The agent of one piece updates the places in its own files and names the rest, and the leading agent then sends it back to update a file no piece owns, adds the place to the goal of a later piece, or adds a piece at the end. Records of the past, reasons, rejected ways and quotations stay as they are. The report says what was searched, found, changed and only named.

### Underneath

Edits to six instruction files of the process, one existing decision about trying a change in the running product rewritten, and one new decision about the search for other places that state a changed fact.

## For you to decide

### Needed from you

none

### Fix or let through

1. The review of this change found four gaps beside the task, and you or whoever works with the process will meet them at later large changes. First, when a piece leaves its try-out to a later piece, nobody is told to check that the later piece really tried it, so a skipped try-out can reach the running product unnoticed. Second, a fix after a review that meets another fault only names it in its own report, and nothing says how that reaches you, so you may never hear of it. Third, the reviewer of such a fix treats whatever lies outside the fix's own edits as minor or out of its job, so an old copy of a changed fact left elsewhere would not stop a request. Fourth, two agents, the one that writes the shared rules at the start of a change made in pieces and the one that does its last comparison, are not covered by the new search, so old copies they leave stay until someone meets them. Fixing them in this request costs one more fix and one more review, about as much as the fix already made here (some ten minutes and seven million tokens), and opens instructions the task did not cover; undoing it, nothing. Making one task of them costs a later session, and until then the four gaps stand and show at the next large change; undoing it, nothing. Letting them through costs nothing today, and each shows only when it bites: a try-out silently skipped, a fault you never hear of, a stale number in a file; undoing it, nothing. I recommend making one task of the four, because each changes the instructions of an agent this task did not open and they are better thought through together. Its weak point: until that task is done, a skipped try-out, the one most likely to reach a user, goes unnoticed. Fix them in this request, make a task of them, or let them through? (Findings outside the task's scope, 1, 2, 3 and 5)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The report of a piece that lacks the new part about the search for other places goes back to its agent to be completed, as it does for the other required parts. The task asked for that part and for the handling of the places named in it; making it required is the cycle's choice, since otherwise the leading agent could pass over a named place.

3. Where the leading agent adds a piece at the end of a plan for a left-over place, no check of the size of that piece is run. Having the planner cut it and run the check was not chosen because the task asks for neither; a piece too large would show only when it is handed out.

4. A search for other places that finds none counts as a successful search and stays out of the notes about the process. The task says only that a successful search stays out of them; reading a search with no finding as successful is the cycle's choice, because such a search leaves no gap to tell about.

5. A piece may put off its try-out only if the running product will not show its change before the very piece that takes the try-out over. The words of the task, "przed późniejszym kawałkiem", can also be read as before any later piece; the cycle took the stricter reading, since the other lets try-outs pile up on a last piece whose agent did not write the code.

6. The rewritten decision about trying a change in the running product: a piece of a large change may leave the try-out of named requirements to a later piece where the product will not show its change before then, the agent of that later piece draws up the cases and tries them, and a piece whose change already shows tries it itself. The author extended its examples of what complies and what breaks it, and agents will compare later changes with them. (Foundation entries, 1)

7. The new decision about changed facts: whoever alters what a file states searches the whole repository for other places stating it as true today, and the role of the agent says which of them it changes itself. The author added its examples of what complies and what breaks it. It also takes precedence over the existing rule on which model works on a piece: the leading agent sets the model of a piece it adds at the end of a plan, although otherwise the planner sets the model of each piece. What you accepted gives this: "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu" and "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu". That the leading agent also sets the model of the added piece is the cycle's reading of adding a piece, since every piece of a plan carries one. (Foundation entries, 2)

## Cost

About 48 minutes of working time of the orchestrator and its agents, of which about 19 minutes waiting for tools. The one author and the leading agent ran on Claude Sonnet 5.5 (37.3 million tokens), the review of the whole change and of its fix on Claude Opus 5.5 (10.4 million tokens), together 47.6 million tokens, 46.2 million of them read from cache. One review round with a fix. The table of stages stands in the record (`stages.md`), linked under *Course of the cycle*.

## How to merge

Merge with a merge commit, keeping the commits: the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowa** — nic nie jest od Ciebie potrzebne, żeby iść dalej; punkt 1, o czterech lukach znalezionych przez przegląd poza zadaniem, czeka na Twoją odpowiedź.

## Co zobaczysz

Zamknięte są trzy luki w tym, jak duża zmiana powstaje w kawałkach robionych przez osobnych agentów. Wszystkie trzy wyszły z przeglądu warstwy AI z 1 grudnia.

Po pierwsze, cel każdego kawałka musi być teraz zrozumiały dla agenta, który czyta tylko ten kawałek. Gdzie cel opiera się na wyborze zrobionym w planie, przepisuje wybraną wartość albo gotowe brzmienie słowo w słowo, a to, co wnosi inny kawałek, mówi własnymi słowami. Przegląd planu teraz to sprawdza.

Po drugie, kawałek może odłożyć sprawdzenie swojej zmiany w działającym produkcie tylko wtedy, gdy produkt nie pokaże tej zmiany przed późniejszym kawałkiem, który to sprawdzenie przejmuje. Cel wcześniejszego kawałka nazywa ten późniejszy i wymagania, które mu zostawia, a agent późniejszego kawałka układa z nich przypadki i przechodzi je razem ze swoimi. Kawałek, którego zmianę produkt już pokazuje, sprawdza ją sam. Przegląd planu to także sprawdza.

Po trzecie, gdy zmiana zmienia coś, co plik podaje, na przykład liczbę, nazwę, listę albo ścieżkę, agent szuka w całym repozytorium innych miejsc, które podają to jako obowiązujące. Jedyny autor całej zmiany poprawia każde takie miejsce. Poprawka po przeglądzie albo po Twoich uwagach poprawia każde miejsce, które podaje to, co sama zmieniła, i nie liczy się to jako rozrastanie się poprawki; inne usterki tylko nazywa. Agent jednego kawałka poprawia miejsca w swoich plikach, resztę nazywa, a prowadzący albo odsyła go do poprawienia pliku, który nie należy do żadnego kawałka, albo dopisuje to miejsce do celu późniejszego kawałka, albo dodaje kawałek na końcu. Zapisy przeszłości, uzasadnienia, odrzucone warianty i cytaty zostają. Raport mówi, czego szukano, co znaleziono, co zmieniono, a co tylko nazwano.

### Pod spodem

Zmiany w sześciu plikach instrukcji procesu, przepisana jedna istniejąca decyzja o sprawdzaniu zmiany w działającym produkcie i jedna nowa decyzja o szukaniu innych miejsc podających zmieniony fakt.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

1. Przegląd tej zmiany znalazł cztery luki obok zadania; Ty albo ktoś pracujący z procesem natkniecie się na nie przy kolejnych dużych zmianach. Po pierwsze, gdy kawałek zostawia sprawdzenie późniejszemu, nikt nie ma polecenia sprawdzić, że ten późniejszy naprawdę je przeszedł, więc pominięte sprawdzenie może niezauważone trafić do działającego produktu. Po drugie, poprawka po przeglądzie, która natknie się na inną usterkę, tylko nazywa ją w swoim raporcie i nic nie mówi, jak to do Ciebie dotrze, więc możesz się o niej nie dowiedzieć. Po trzecie, recenzent takiej poprawki traktuje wszystko poza jej własnymi zmianami jako drobiazg albo nie swoją sprawę, więc stara kopia zmienionego faktu zostawiona gdzie indziej nie zatrzyma pull requesta. Po czwarte, dwóch agentów, ten który na początku zmiany robionej w kawałkach zapisuje wspólne reguły, i ten który robi końcowe porównanie, nie obejmuje nowe szukanie, więc stare kopie po nich zostają, aż ktoś na nie trafi. Poprawienie ich w tym pull requeście kosztuje jeszcze jedną poprawkę i jeden przegląd, mniej więcej tyle co poprawka już tu zrobiona (około dziesięciu minut i siedmiu milionów tokenów), i otwiera instrukcje, których zadanie nie obejmowało; cofnięcie nic nie kosztuje. Zrobienie z nich jednego zadania kosztuje późniejszą sesję, a do tego czasu cztery luki zostają i wyjdą przy następnej dużej zmianie; cofnięcie nic nie kosztuje. Przepuszczenie dziś nic nie kosztuje, a każda luka wyjdzie dopiero, gdy ugryzie: sprawdzenie po cichu pominięte, usterka, o której nie usłyszysz, stara liczba w pliku; cofnięcie nic nie kosztuje. Polecam zrobić z czterech jedno zadanie, bo każda zmienia instrukcje agenta, których to zadanie nie otworzyło, i lepiej przemyśleć je razem. Słaby punkt: do czasu zrobienia zadania pominięte sprawdzenie, najbardziej prawdopodobne do trafienia na użytkownika, przejdzie niezauważone. Poprawić w tym pull requeście, zrobić z tego zadanie, czy przepuścić? (Findings outside the task's scope, 1, 2, 3 i 5)

### Akceptujesz przez scalenie

Scalenie akceptuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

2. Raport kawałka, w którym brakuje nowej części o szukaniu innych miejsc, wraca do jego agenta do uzupełnienia, tak jak przy innych wymaganych częściach. Zadanie prosiło o tę część i o obsługę miejsc w niej nazwanych; uczynienie jej wymaganą to wybór cyklu, bo inaczej prowadzący mógłby przeoczyć nazwane miejsce.

3. Gdy prowadzący dodaje na końcu planu kawałek dla zaległego miejsca, nikt nie sprawdza rozmiaru tego kawałka. Nie wybrano drogi przez planistę z takim sprawdzeniem, bo zadanie nie prosi o żadne z nich; za duży kawałek wyszedłby dopiero przy zleceniu.

4. Szukanie innych miejsc, które nic nie znajduje, liczy się jako udane i nie trafia do uwag o procesie. Zadanie mówi tylko, że udane szukanie tam nie trafia; uznanie szukania bez znaleziska za udane to wybór cyklu, bo nie zostawia ono żadnej luki do zgłoszenia.

5. Kawałek może odłożyć sprawdzenie tylko wtedy, gdy działający produkt nie pokaże jego zmiany przed właśnie tym kawałkiem, który sprawdzenie przejmuje. Słowa zadania „przed późniejszym kawałkiem” da się też czytać jako przed którymkolwiek późniejszym; cykl wziął czytanie ostrzejsze, bo drugie pozwala sprawdzeniom piętrzyć się na ostatnim kawałku, którego agent nie pisał kodu.

6. Przepisana decyzja o sprawdzaniu zmiany w działającym produkcie: kawałek dużej zmiany może zostawić sprawdzenie nazwanych wymagań późniejszemu kawałkowi, gdy produkt nie pokaże jego zmiany wcześniej; agent tego późniejszego układa przypadki i je przechodzi, a kawałek, którego zmianę produkt już pokazuje, sprawdza ją sam. Autor rozszerzył jej przykłady zachowania zgodnego i łamiącego; agenci będą z nimi porównywać późniejsze zmiany. (Foundation entries, 1)

7. Nowa decyzja o zmienionych faktach: kto zmienia to, co plik podaje, szuka w całym repozytorium innych miejsc podających to jako obowiązujące, a rola agenta mówi, które z nich zmienia sam. Autor dopisał jej przykłady zachowania zgodnego i łamiącego. Ma też pierwszeństwo przed istniejącą regułą o tym, jaki model robi kawałek: model kawałka dodanego na końcu planu ustawia prowadzący, choć poza tym model każdego kawałka ustawia planista. Wynika to z tego, co przyjąłeś: "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu" oraz "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu". To, że prowadzący ustawia też model dodanego kawałka, jest odczytaniem cyklu, bo każdy kawałek planu go ma. (Foundation entries, 2)

## Koszt

Około 48 minut pracy prowadzącego i jego agentów, w tym około 19 minut czekania na narzędzia. Autor i prowadzący pracowali na Claude Sonnet 5.5 (37,3 mln tokenów), przegląd całej zmiany i jej poprawki na Claude Opus 5.5 (10,4 mln tokenów), razem 47,6 mln tokenów, z czego 46,2 mln z pamięci podręcznej. Jedna runda przeglądu z poprawką. Tabela etapów stoi w zapisie cyklu, do którego prowadzi sekcja *Course of the cycle*.

## Jak scalić

Scal commitem scalającym, zachowując commity: tylko wtedy przetrwa odnośnik do zapisu cyklu.

</details>

## Technical changes

1. The goal of a slice must stand on its own, and the review of a plan checks it: `task-cycle/plan/SKILL.md` (a bullet after "A slice is narrow") and the review sentence of `task-cycle/skill/planning.md` (commit `71cb150b`, WAY-148).
2. A walk through the running product may be left to a later slice under a condition, and both the leaving and the taking slice are instructed: `task-cycle/plan/SKILL.md`, the review sentence of `task-cycle/skill/planning.md`, `task-cycle/change/walkthrough.md` and `task-cycle/change/SKILL.md` section 3 (commits `71cb150b`, `267d4008`; WAY-406 changed).
3. An agent that alters what a file states searches the whole repository for the other places, by role, and reports the search: `task-cycle/change/SKILL.md` sections 1 and 6, `task-cycle/change/fix.md`, the paragraph on named places of `task-cycle/skill/planning.md` and step 9 of `task-cycle/skill/SKILL.md` (commits `71cb150b`, `267d4008`, `6ccbb12e`; WAY-420 new).
4. The fix of the review of the whole change, one blocking finding and three Minor ones: the sentence of WAY-406 now names the slice that takes the walk over, the order of the last paragraph of WAY-420, the plan among what its *Verification* compares, and a stray comma in `task-cycle/change/SKILL.md` (commit `8d733437`).

## Checks

1. Final gate: the CI run on this request's last head, which is the final gate; the cycle ran no full gate on its own system. Its result is waited for after the request opens.
2. Failing before the change: none. The base `45802dc2` is a merge commit with the tree of its second parent (`1a0924d48f1d45eba1e4cb562fdd2a76dc8c13d0` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/162 (CI run https://github.com/mariusznazar/the-way/actions/runs/46298465283, `tests` and `tests-windows` passed).
3. Focused checks of the author and the fix, on `8d733437`: `python -B elements/common/foundation_check.py` exit 0 (0 errors); `python -B task-cycle/private_paths_check.py foundations` exit 0; `python -B gate/run_tests.py task-cycle` exit 0 (620 tests, 2 skipped on Windows), `elements/common` exit 0 (317), `agent-instructions` exit 0 (53), `product-guidelines` exit 0 (14). One mistyped call of the runner with two directories ran no test; the directories were then run one by one.
4. The reviews' own runs: the review of the whole change ran the instruction-file check, the foundation check, the check of private paths, the change file sizes, the size invariant's test on base and head and the tests of `product-guidelines`, `agent-instructions`, `task-cycle` and `elements/common` on the head, all exit 0; the review of the fix ran the foundation check and the instruction-file check, exit 0.
5. Own-work checks: the author searched for places of the-way left stating the old rules and found places the task did not name, which it changed, and probed that a successful search under the new report item is not copied into the process remarks; the fix checked that the condition for leaving a walk reads the same in the entry, the plan skill and the review of the plan; the return step checked that each part of the two entries' binding sentences has an instruction on the head.
6. Walk through the running product (WAY-406): the change alters no behaviour a user sees in a running product — it is instruction text and entries of the foundation — so no walk and no case marked unchecked stand for it.
7. The return step ran and changed nothing, so it has no review. No merge with the target branch was needed: `origin/foundations` stayed at the base.
8. Failed once and passed again: none.
9. The form check of this description: `python -B task-cycle/request_check.py .runs/task-cycles/ai-review-01-12-fixes/request.md --task .runs/task-cycles/ai-review-01-12-fixes/task.md` and `python -B task-cycle/private_paths_check.py .runs/task-cycles/ai-review-01-12-fixes/request.md`: both exit 0 on the published file.
10. The checks on the copy of the record: written and checked after this commit.
11. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 36`, `threshold: 60`, `reminder: no`.
12. Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

1. WAY-406 — the cycle's (its binding sentences carry row 1 of the task's settlements): a slice of a plan leaves the walk of requirements to a later slice only where the running product does not show its change before that later slice is made; its goal names that slice and the requirements, the executor of that slice draws the cases and walks them with its own, and a slice whose change already shows walks it itself. Its *Rationale* and *Rejected* speak of the leaving too. The pair, as the entry holds it:
   - complies: the author of a change that alters what an API answers walks through the running product by the way its foundation settles, with cases drawn from the requirements of the task and a last case for what it notices on the way, and reports the verdict of each case; where the foundation settles no way, it reports the walk as not performed for that reason and keeps the cases marked unchecked, and the description holds one item for the walk and the screenshot left unchecked; the executor of a slice that alters a screen the running product shows walks through its slice; the executor of a slice that adds data which only the screen of a later slice shows leaves the walk of the requirements about that data to that slice, which its *Goal* names with them, and reports them as left to it; the executor of that later slice draws cases from those requirements and walks through them with the cases of its own slice; and the executor of a slice that only moves code reports that its slice alters no behaviour a user sees;
   - violates: the author of a change that alters what a command prints reports only that its tests pass; the executor of a slice whose change the running product already shows leaves its walk to the executor of a later slice; a slice leaves a walk to a later slice while its *Goal* does not name that slice and the requirements left; the executor of the slice that takes a walk over walks through its own slice alone; a plan writes into the *Goal* or the *Checks* of a slice the ready cases of a walk left to a later slice; the fix of a review's findings walks through the product again; a cycle stops because the foundation settles no way to the running product; the description shows the screenshot left unchecked and the walk not performed as two items.
2. WAY-420 — the cycle's (new; its binding sentences carry row 2, save its last paragraph): an agent that alters what a file states searches the whole repository for the other places stating it as what holds today; the one author changes each, a fix or a correction those of what it altered itself, the executor of a slice those in its *Change* and names the rest, which the orchestrator routes by the plan. It narrows WAY-229: the orchestrator sets the class of a slice it adds at the end of the plan. The passages of the accepted task that give this: row 2 of *Settlements to record*, "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu"; question 3, *Answer*, "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu"; question 3, *Source*, "plik jest tylko w *Change* wcześniejszego, już zrobionego kawałka → prowadzący dopisuje kawałek na końcu planu". The pair, as the entry holds it:
   - complies: the one author of a change that adds a fourth check to a list of three changes the count in the two other files that state it, one of them an example in the *Verification* of a decision, and leaves as they are the record of an earlier cycle, a quotation of the old text and the *Rejected* of a decision that name three; a fix that renames a script changes every place that names it, in files that no finding names too, and only names in its report a wrong sentence on another matter that its search met; the executor of a slice changes the places in the files of its *Change* and names a place outside them; the orchestrator sends the same executor back to change a place whose file no slice's *Change* holds, and that executor names the file in its report as changed outside its *Change*; the orchestrator adds a place whose file the *Change* of a later slice holds to the *Goal* of that slice, and, for a place whose file only the *Change* of a slice already made holds, adds a slice at the end of the plan and sets its class;
   - violates: an author changes a count only where the task points and leaves its other statements; a fix leaves the old name in a file it did not otherwise touch and lists it for the human; a fix corrects another defect that its search met; the executor of a slice changes a file outside its *Change* before the orchestrator sends it back to it; the orchestrator dispatches the next slice with a named place not yet settled, or hands such a place to the fix after a review; an agent rewrites the record of an earlier cycle or the *Rejected* of an earlier decision to the new count.
3. The sentence of the topical section "The work of a cycle's agents" of the decision log gained "which other places it changes with what it alters"; no section was opened. Rows 3 and 4 of the task's settlements stand in `task-cycle/plan/SKILL.md` and `task-cycle/change/SKILL.md`, with no entry. No invariant, surface, Violated mark or test line `decision:` changed; `python -B elements/common/foundation_check.py` lists nothing.

## Minor findings

1. A new violating example is missing from the pair of the walk decision (found by the review of the fix, which the sentence itself covers; the cycle did not fix it, since a Minor finding of that review does not block). In the reviewer's words: "**N1 — `foundations/decisions.md:7343-7350`** (WAY-406, the violating examples of its pair), within the task, blocks nothing. The fix narrows the second paragraph of the binding sentences to "before that later slice is made". The pair still has no violating example for the case the narrowing excludes: a slice leaving its walk to a slice after the one where the running product first shows its change. The nearest example, "the executor of a slice whose change the running product already shows leaves its walk to the executor of a later slice", is about the leaving slice's own change being visible right after it, not about a later slice that shows it. The sentence itself holds the rule, so no reader misreads it. Without an example, though, an agent who compares a plan with the pair alone does not see that case as a violation. A violating example such as "a slice that adds data leaves its walk to a slice after the one whose screen first shows that data" would close it."

## Findings outside the task's scope

1. A fault a fix meets and only names has no way to you. The reviewer: "A defect that a fix or a correction only names in its report has no stated way to the request. The task asks for the naming alone; outside its scope."
2. Nobody is told to check that a put-off walk was walked. The reviewer: "The review of the whole change (`task-cycle/review/whole_change.md`, `task-cycle/review/SKILL.md`) is not told to check that a slice that took a walk over walked the requirements left to it. The task asks for that check in the review of the plan only; outside its scope."
3. A stale copy a fix leaves outside its own edits cannot block. The reviewer: "`task-cycle/review/fix.md:25` makes "an issue outside the fix diff" a Minor or out-of-scope note, so a stale copy that a fix left outside its diff, against WAY-420, could not block. The task does not touch the review of a fix; outside its scope."
4. In a product the search of the whole repository also reaches the pinned process. The reviewer: "In a product, "search the whole repository" also reaches the pinned `.the-way`, which the product does not change. The task does not raise it, and a product's fact is unlikely to stand there; outside its scope."
5. Two agents fall under no role of the new search. The reviewer: "The agent of a plan's *Foundation entries* and the agent of a planned return step read `make-change` but fall under no role of WAY-420. The task scopes the rule to four roles (question 2); outside its scope."

## Course of the cycle

- **Task and sources:** an independent task, "the way: poprawki z przeglądu warstwy AI 1.12", accepted and readied on 2026-12-03; its sources are the review of the AI layer of 1 December (cases AIR-776, AIR-777, AIR-765) and the-way at `45802dc2`.
- **Process pin:** the-way itself at `45802dc2`; the task moves no pin.
- **Spec:** none: the task's answered questions and its four rows of settlements leave no open design choice.
- **Route:** one author without a plan, class `same` (Claude Sonnet 5.5), since one set of interlocking rules runs across the instructions of several stages and two decisions.
- **Plan:** none.
- **Choices:** 2 choices of the cycle, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** written and checked after this commit.
