**State: ready** — corrected for your answer to an item and for your remarks; nothing waits for your answer.

## What you will see

Three gaps in how a large change is made in pieces by separate agents are closed. All three were found in the review of the AI layer of 1 December.

First, the goal of each piece must now be understandable by the agent that reads only that piece. Where the goal rests on a choice the plan made, it copies the chosen value or the ready wording word for word; what another piece brings, it says in its own words. The review of the plan now checks this.

Second, a piece may put off trying its change in the running product only where the product will not show that change before the later piece that takes the try-out over. The goal of the earlier piece names that later piece and the requirements it leaves to it, and the agent of the later piece draws up the test cases and tries them together with its own. A piece whose change the product already shows tries it itself. The review of the plan checks this too.

Third, when a change alters something a file states, such as a number, a name, a list or a path, the agent now searches the whole repository for other places that state it as true today. A single author of a whole change updates every such place. A fix after a review, or after your remarks, updates every place that states what the fix itself altered, which does not count as the fix growing beyond its findings; other faults it meets it only names. The agent of one piece updates the places in its own files and names the rest, and the leading agent then sends it back to update a file no piece owns, adds the place to the goal of a later piece, or adds a piece at the end. Records of the past, reasons, rejected ways and quotations stay as they are. The report says what was searched, found, changed and only named.

After your answer, four gaps beside the task are closed, together with two of your remarks. A fault that a fix meets and only names now reaches you in the request. The review of the whole change checks that a piece which took a try-out over really tried what was left to it. An old copy of a changed fact that a fix leaves outside its own edits can now block in the review of that fix. The two agents of a large change that the new search did not cover now have a role in it. In a product, the search leaves out the pinned copy of the process, and the missing example of a wrongly put-off try-out is added.

### Underneath

Edits to the instructions of the process, one existing decision about trying a change in the running product rewritten, and one new decision about the search for other places that state a changed fact.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The report of a piece that lacks the new part about the search for other places goes back to its agent to be completed, as it does for the other required parts. The task asked for that part and for the handling of the places named in it; making it required is the cycle's choice, since otherwise the leading agent could pass over a named place.

2. Where the leading agent adds a piece at the end of a plan for a left-over place, no check of the size of that piece is run. Having the planner cut it and run the check was not chosen because the task asks for neither; a piece too large would show only when it is handed out.

3. A search for other places that finds none counts as a successful search and stays out of the notes about the process. The task says only that a successful search stays out of them; reading a search with no finding as successful is the cycle's choice, because such a search leaves no gap to tell about.

4. A piece may put off its try-out only if the running product will not show its change before the very piece that takes the try-out over. The words of the task, "przed późniejszym kawałkiem", can also be read as before any later piece; the cycle took the stricter reading, since the other lets try-outs pile up on a last piece whose agent did not write the code.

5. Your remark put two agents of a large change under the new search rule without naming their role. The cycle gave the one that writes the shared rules before the first piece the role of the agent of one piece, with the files of its entries as its own files, and the one that does the last comparison the role of the single author, who changes every place. Treating both as the single author was not chosen, since the first would then do the pieces' work in their files.

6. A fix, or a correction after your remarks, now has a part of its report that names every other fault it met and left, also one met beside the search; the request lists them. The cycle did not add that part to the ones the leading agent checks by name before going on, leaving it to the general rule that an incomplete report is repaired; the price is that a report without it could slip through.

7. The rewritten decision about trying a change in the running product: a piece of a large change may leave the try-out of named requirements to a later piece where the product will not show its change before then, the agent of that later piece draws up the cases and tries them, and a piece whose change already shows tries it itself. The review of the whole change now also checks that each piece which took a try-out over really tried what was left to it. The author extended its examples of what complies and what breaks it, and agents will compare later changes with them. (Foundation entries, 1)

8. The new decision about changed facts: whoever alters what a file states searches the whole repository for other places stating it as true today, and the role of the agent says which of them it changes itself. After your remarks it also says that a product's pinned copy of the process is left out of the search, that any other fault a fix meets reaches you in the request, that an old copy a fix leaves behind can block in the review of that fix, and which role the two agents of a large change have. The author added its examples of what complies and what breaks it. It also takes precedence over the existing rule on which model works on a piece: the leading agent sets the model of a piece it adds at the end of a plan, although otherwise the planner sets the model of each piece. What you accepted gives this: "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu" and "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu". That the leading agent also sets the model of the added piece is the cycle's reading of adding a piece, since every piece of a plan carries one. (Foundation entries, 2)

9. This correction answered your answer to item 1, about the four gaps, and your remarks about the fifth finding and the missing example, and the cycle judged that neither the task nor the foundation required what it changed.

## Cost

About 1 hour 14 minutes of working time of the orchestrator and its agents over the cycle and its correction, of which about 28 minutes waiting for tools. The one author and the leading agent ran on Claude Sonnet 5.5 (67.5 million tokens), the reviews on Claude Opus 5.5 (17.3 million tokens), together 84.8 million tokens, 82.6 million of them read from cache. Two review rounds with a change: the fix and the correction. The table of stages stands in the record (`stages.md`), linked under *Course of the cycle*.

## How to merge

Merge with a merge commit, keeping the commits: the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowa** — poprawiona po Twojej odpowiedzi na punkt i po Twoich uwagach; nic nie czeka na Twoją odpowiedź.

## Co zobaczysz

Zamknięte są trzy luki w tym, jak duża zmiana powstaje w kawałkach robionych przez osobnych agentów. Wszystkie trzy wyszły z przeglądu warstwy AI z 1 grudnia.

Po pierwsze, cel każdego kawałka musi być teraz zrozumiały dla agenta, który czyta tylko ten kawałek. Gdzie cel opiera się na wyborze zrobionym w planie, przepisuje wybraną wartość albo gotowe brzmienie słowo w słowo, a to, co wnosi inny kawałek, mówi własnymi słowami. Przegląd planu teraz to sprawdza.

Po drugie, kawałek może odłożyć sprawdzenie swojej zmiany w działającym produkcie tylko wtedy, gdy produkt nie pokaże tej zmiany przed późniejszym kawałkiem, który to sprawdzenie przejmuje. Cel wcześniejszego kawałka nazywa ten późniejszy i wymagania, które mu zostawia, a agent późniejszego kawałka układa z nich przypadki i przechodzi je razem ze swoimi. Kawałek, którego zmianę produkt już pokazuje, sprawdza ją sam. Przegląd planu to także sprawdza.

Po trzecie, gdy zmiana zmienia coś, co plik podaje, na przykład liczbę, nazwę, listę albo ścieżkę, agent szuka w całym repozytorium innych miejsc, które podają to jako obowiązujące. Jedyny autor całej zmiany poprawia każde takie miejsce. Poprawka po przeglądzie albo po Twoich uwagach poprawia każde miejsce, które podaje to, co sama zmieniła, i nie liczy się to jako rozrastanie się poprawki; inne usterki tylko nazywa. Agent jednego kawałka poprawia miejsca w swoich plikach, resztę nazywa, a prowadzący albo odsyła go do poprawienia pliku, który nie należy do żadnego kawałka, albo dopisuje to miejsce do celu późniejszego kawałka, albo dodaje kawałek na końcu. Zapisy przeszłości, uzasadnienia, odrzucone warianty i cytaty zostają. Raport mówi, czego szukano, co znaleziono, co zmieniono, a co tylko nazwano.

Po Twojej odpowiedzi zamknięte są cztery luki obok zadania i dwie Twoje uwagi. Usterka, którą poprawka napotka i tylko nazwie, dociera teraz do Ciebie w opisie pull requesta. Przegląd całej zmiany sprawdza, że kawałek, który przejął sprawdzenie, naprawdę przeszedł to, co mu zostawiono. Stara kopia zmienionego faktu, którą poprawka zostawi poza swoimi zmianami, może teraz zablokować w przeglądzie tej poprawki. Dwaj agenci dużej zmiany, których nowe szukanie nie obejmowało, mają teraz w nim rolę. W produkcie szukanie pomija przypiętą kopię procesu, a brakujący przykład błędnie odłożonego sprawdzenia jest dopisany.

### Pod spodem

Zmiany w instrukcjach procesu, przepisana jedna istniejąca decyzja o sprawdzaniu zmiany w działającym produkcie i jedna nowa decyzja o szukaniu innych miejsc podających zmieniony fakt.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

none

### Akceptujesz przez scalenie

Scalenie akceptuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

1. Raport kawałka, w którym brakuje nowej części o szukaniu innych miejsc, wraca do jego agenta do uzupełnienia, tak jak przy innych wymaganych częściach. Zadanie prosiło o tę część i o obsługę miejsc w niej nazwanych; uczynienie jej wymaganą to wybór cyklu, bo inaczej prowadzący mógłby przeoczyć nazwane miejsce.

2. Gdy prowadzący dodaje na końcu planu kawałek dla zaległego miejsca, nikt nie sprawdza rozmiaru tego kawałka. Nie wybrano drogi przez planistę z takim sprawdzeniem, bo zadanie nie prosi o żadne z nich; za duży kawałek wyszedłby dopiero przy zleceniu.

3. Szukanie innych miejsc, które nic nie znajduje, liczy się jako udane i nie trafia do uwag o procesie. Zadanie mówi tylko, że udane szukanie tam nie trafia; uznanie szukania bez znaleziska za udane to wybór cyklu, bo nie zostawia ono żadnej luki do zgłoszenia.

4. Kawałek może odłożyć sprawdzenie tylko wtedy, gdy działający produkt nie pokaże jego zmiany przed właśnie tym kawałkiem, który sprawdzenie przejmuje. Słowa zadania „przed późniejszym kawałkiem” da się też czytać jako przed którymkolwiek późniejszym; cykl wziął czytanie ostrzejsze, bo drugie pozwala sprawdzeniom piętrzyć się na ostatnim kawałku, którego agent nie pisał kodu.

5. Twoja uwaga objęła nową regułą szukania dwóch agentów dużej zmiany, nie nazywając ich roli. Cykl dał temu, który przed pierwszym kawałkiem zapisuje wspólne reguły, rolę agenta jednego kawałka, z plikami jego wpisów jako jego plikami, a temu, który robi końcowe porównanie, rolę jedynego autora, który zmienia każde miejsce. Nie wybrano roli jedynego autora dla obu, bo pierwszy robiłby wtedy pracę kawałków w ich plikach.

6. Poprawka po przeglądzie albo po Twoich uwagach ma teraz w raporcie część, która nazywa każdą inną napotkaną i zostawioną usterkę, także znalezioną obok szukania; opis pull requesta je wymienia. Cykl nie dopisał tej części do tych, których prowadzący szuka po nazwie, zanim pójdzie dalej, i zostawił to ogólnej regule o naprawie niepełnego raportu; ceną jest to, że raport bez niej mógłby się prześlizgnąć.

7. Przepisana decyzja o sprawdzaniu zmiany w działającym produkcie: kawałek dużej zmiany może zostawić sprawdzenie nazwanych wymagań późniejszemu kawałkowi, gdy produkt nie pokaże jego zmiany wcześniej; agent tego późniejszego układa przypadki i je przechodzi, a kawałek, którego zmianę produkt już pokazuje, sprawdza ją sam. Przegląd całej zmiany sprawdza teraz także, że każdy kawałek, który przejął sprawdzenie, naprawdę przeszedł to, co mu zostawiono. Autor rozszerzył jej przykłady zachowania zgodnego i łamiącego; agenci będą z nimi porównywać późniejsze zmiany. (Foundation entries, 1)

8. Nowa decyzja o zmienionych faktach: kto zmienia to, co plik podaje, szuka w całym repozytorium innych miejsc podających to jako obowiązujące, a rola agenta mówi, które z nich zmienia sam. Po Twoich uwagach mówi też, że przypięta w produkcie kopia procesu jest z szukania wyłączona, że każda inna usterka napotkana przez poprawkę dociera do Ciebie w opisie pull requesta, że stara kopia zostawiona przez poprawkę może zablokować w jej przeglądzie, oraz jaką rolę mają dwaj agenci dużej zmiany. Autor dopisał jej przykłady zachowania zgodnego i łamiącego. Ma też pierwszeństwo przed istniejącą regułą o tym, jaki model robi kawałek: model kawałka dodanego na końcu planu ustawia prowadzący, choć poza tym model każdego kawałka ustawia planista. Wynika to z tego, co przyjąłeś: "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu" oraz "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu". To, że prowadzący ustawia też model dodanego kawałka, jest odczytaniem cyklu, bo każdy kawałek planu go ma. (Foundation entries, 2)

9. Ta poprawka odpowiedziała na Twoją odpowiedź na punkt 1, o czterech lukach, i na Twoje uwagi o piątym znalezisku i brakującym przykładzie, a cykl ocenił, że ani zadanie, ani fundament nie wymagały tego, co zmieniła.

## Koszt

Około 1 godziny 14 minut pracy prowadzącego i jego agentów w cyklu i jego poprawce, w tym około 28 minut czekania na narzędzia. Autor i prowadzący pracowali na Claude Sonnet 5.5 (67,5 mln tokenów), przeglądy na Claude Opus 5.5 (17,3 mln tokenów), razem 84,8 mln tokenów, z czego 82,6 mln z pamięci podręcznej. Dwie rundy przeglądu ze zmianą: poprawka po przeglądzie i poprawka po Twoich uwagach. Tabela etapów stoi w zapisie cyklu, do którego prowadzi sekcja *Course of the cycle*.

## Jak scalić

Scal commitem scalającym, zachowując commity: tylko wtedy przetrwa odnośnik do zapisu cyklu.

</details>

## Technical changes

1. The goal of a slice must stand on its own, and the review of a plan checks it: `task-cycle/plan/SKILL.md` (a bullet after "A slice is narrow") and the review sentence of `task-cycle/skill/planning.md` (commit `71cb150b`, WAY-148).
2. A walk through the running product may be left to a later slice under a condition, and both the leaving and the taking slice are instructed: `task-cycle/plan/SKILL.md`, the review sentence of `task-cycle/skill/planning.md`, `task-cycle/change/walkthrough.md` and `task-cycle/change/SKILL.md` section 3 (commits `71cb150b`, `267d4008`; WAY-406 changed).
3. An agent that alters what a file states searches the whole repository for the other places, by role, and reports the search: `task-cycle/change/SKILL.md` sections 1 and 6, `task-cycle/change/fix.md`, the paragraph on named places of `task-cycle/skill/planning.md` and step 9 of `task-cycle/skill/SKILL.md` (commits `71cb150b`, `267d4008`, `6ccbb12e`; WAY-420 new).
4. The fix of the review of the whole change, one blocking finding and three Minor ones: the sentence of WAY-406 now names the slice that takes the walk over, the order of the last paragraph of WAY-420, the plan among what its *Verification* compares, and a stray comma in `task-cycle/change/SKILL.md` (commit `8d733437`).
5. Correction 1 for your answer and remarks (commit `50d3c4bd`): a fault a fix or a correction names reaches the request (`task-cycle/change/SKILL.md`, `task-cycle/skill/SKILL.md`, `task-cycle/skill/request_template.md`); the review of the whole change checks a walk taken over (`task-cycle/review/whole_change.md`, `task-cycle/skill/SKILL.md`); a stale copy a fix left outside its diff is a finding in the fix (`task-cycle/review/fix.md`); the agent of a plan's *Foundation entries* and of a planned return step have a role in the search, and a product's pinned process is left out of it (WAY-420, `task-cycle/change/SKILL.md`, `task-cycle/skill/planning.md`); the violating example of the walk (WAY-406). WAY-406 and WAY-420 changed.

## Checks

1. Final gate: the CI run on this request's last head, which is the final gate; the cycle ran no full gate on its own system. Its result after correction 1 is waited for after the push; the run before the correction (https://github.com/mariusznazar/the-way/actions/runs/47073190961 on `bdef356f`) passed `tests` (Linux) and `tests-windows` on its first attempt.
2. Failing before the change: none. The base `45802dc2` is a merge commit with the tree of its second parent (`1a0924d48f1d45eba1e4cb562fdd2a76dc8c13d0` both), so no gate ran on the base; the list was taken from the *Checks* of the merged request https://github.com/mariusznazar/the-way/pull/162 (CI run https://github.com/mariusznazar/the-way/actions/runs/46298465283, `tests` and `tests-windows` passed).
3. Focused checks of the author, the fix and the correction, last on `50d3c4bd`: `python -B elements/common/foundation_check.py` exit 0 (0 errors); `python -B task-cycle/private_paths_check.py` on `foundations` and `task-cycle/review` exit 0; `python -B gate/run_tests.py task-cycle` exit 0 (620 tests, 2 skipped on Windows), `elements/common` exit 0 (317), `agent-instructions` exit 0 (53), `product-guidelines` exit 0 (14). One mistyped call of the runner with two directories in the first piece of work ran no test; the directories were then run one by one.
4. The reviews' own runs: the review of the whole change ran the instruction-file check, the foundation check, the check of private paths, the change file sizes, the size invariant's test on base and head and the tests of `product-guidelines`, `agent-instructions`, `task-cycle` and `elements/common`, all exit 0; the review of the fix ran the foundation check and the instruction-file check; the review of correction 1 (`PASS 50d3c4bd`) ran the foundation check, the instruction-file check, the check of private paths and the tests of `product-guidelines` and `task-cycle`, all exit 0.
5. Own-work checks: the author searched for places of the-way left stating the old rules and found places the task did not name, which it changed, and probed that a successful search under the new report item is not copied into the process remarks; the fix checked that the condition for leaving a walk reads the same in the entry, the plan skill and the review of the plan; the return step checked that each part of the two entries' binding sentences has an instruction on the head; the correction looked for one sentence for each of 13 links of your remarks (none missing on its head), and its return step for each of 10 added binding parts (none missing).
6. Walk through the running product (WAY-406): the change alters no behaviour a user sees in a running product — it is instruction text and entries of the foundation — so no walk and no case marked unchecked stand for it.
7. The return step ran after the review and again after correction 1 and changed nothing, so it has no review. No merge with the target branch was needed: `origin/foundations` stayed at the base.
8. Failed once and passed again: none.
9. The form check of this description: `python -B task-cycle/request_check.py .runs/task-cycles/ai-review-01-12-fixes/request.md --task .runs/task-cycles/ai-review-01-12-fixes/task.md` and `python -B task-cycle/private_paths_check.py .runs/task-cycles/ai-review-01-12-fixes/request.md`: both exit 0 on each published version of the file, this one included.
10. The checks on the copy of the record: written and checked after this commit.
11. The count of merges since the last review of the foundation: `python -B task-cycle/review_reminder.py origin/foundations`: exit 0, `merges: 36`, `threshold: 60`, `reminder: no`.
12. Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

1. WAY-406 — the cycle's (its binding sentences carry row 1 of the task's settlements): a slice of a plan leaves the walk of requirements to a later slice only where the running product does not show its change before that later slice is made; its goal names that slice and the requirements, the executor of that slice draws the cases and walks them with its own, and a slice whose change already shows walks it itself. After correction 1 the review of the whole change also checks that each slice which took a walk over walked the requirements left to it; it derives from WAY-136 too. Its *Rationale* and *Rejected* speak of the leaving too. The pair, as the entry holds it:
   - complies: the author of a change that alters what an API answers walks through the running product by the way its foundation settles, with cases drawn from the requirements of the task and a last case for what it notices on the way, and reports the verdict of each case; where the foundation settles no way, it reports the walk as not performed for that reason and keeps the cases marked unchecked, and the description holds one item for the walk and the screenshot left unchecked; the executor of a slice that alters a screen the running product shows walks through its slice; the executor of a slice that adds data which only the screen of a later slice shows leaves the walk of the requirements about that data to that slice, which its *Goal* names with them, and reports them as left to it; the executor of that later slice draws cases from those requirements and walks through them with the cases of its own slice; the review of the whole change reads the report of that executor, also where its slice had a review of its own, and finds a requirement left to it that no case walks and no reason leaves unchecked; and the executor of a slice that only moves code reports that its slice alters no behaviour a user sees;
   - violates: the author of a change that alters what a command prints reports only that its tests pass; the executor of a slice whose change the running product already shows leaves its walk to the executor of a later slice; a slice leaves a walk to a later slice while its *Goal* does not name that slice and the requirements left; a slice that adds data leaves its walk to a slice after the one whose screen first shows that data; the executor of the slice that takes a walk over walks through its own slice alone; the review of the whole change passes a change in which a requirement left to a later slice was walked by no one and given no reason; a plan writes into the *Goal* or the *Checks* of a slice the ready cases of a walk left to a later slice; the fix of a review's findings walks through the product again; a cycle stops because the foundation settles no way to the running product; the description shows the screenshot left unchecked and the walk not performed as two items.
2. WAY-420 — the cycle's (new; its binding sentences carry row 2, save its last paragraph): an agent that alters what a file states searches the whole repository for the other places stating it as what holds today; the one author changes each, a fix or a correction those of what it altered itself, the executor of a slice those in its *Change* and names the rest, which the orchestrator routes by the plan. After correction 1: a product's pinned the-way is left out of the search; a fix or a correction leaves other defects uncorrected, names them, and the orchestrator carries them into the request; a stale copy of what a fix altered, left outside its diff, is a finding in the fix; the agent of a plan's *Foundation entries* takes the executor's role and the agent of a planned return step the one author's; it derives from WAY-161 and WAY-162 too. It narrows WAY-229: the orchestrator sets the class of a slice it adds at the end of the plan. The passages of the accepted task that give this: row 2 of *Settlements to record*, "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu"; question 3, *Answer*, "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu"; question 3, *Source*, "plik jest tylko w *Change* wcześniejszego, już zrobionego kawałka → prowadzący dopisuje kawałek na końcu planu". The pair, as the entry holds it:
   - complies: the one author of a change that adds a fourth check to a list of three changes the count in the two other files that state it, one of them an example in the *Verification* of a decision, and leaves as they are the record of an earlier cycle, a quotation of the old text and the *Rejected* of a decision that name three; a fix that renames a script changes every place that names it, in files that no finding names too, and only names in its report a wrong sentence on another matter that it met, which the orchestrator lists among the request's findings outside the task's scope; the review of that fix finds a file outside the fix's diff that still names the old script and grades it as a finding in the fix; the executor of a slice changes the places in the files of its *Change* and names a place outside them; the agent of a plan's *Foundation entries* names a place in a file it writes no entry in, which a slice is to change, and the orchestrator adds it to that slice's *Goal*; the orchestrator sends the same executor back to change a place whose file no slice's *Change* holds, and that executor names the file in its report as changed outside its *Change*; the orchestrator adds a place whose file the *Change* of a later slice holds to the *Goal* of that slice, and, for a place whose file only the *Change* of a slice already made holds, adds a slice at the end of the plan and sets its class; the agent of a planned change's return step changes every place its search finds; an agent in a product searches the product's files and leaves out the pinned the-way;
   - violates: an author changes a count only where the task points and leaves its other statements; a fix leaves the old name in a file it did not otherwise touch and lists it for the human; a fix corrects another defect that it met; the orchestrator writes the request with no word of a defect that a correction named; the review of a fix notes a place outside the fix's diff that still states the old name as an issue outside that diff, which cannot block; the executor of a slice changes a file outside its *Change* before the orchestrator sends it back to it; the agent of a plan's *Foundation entries* changes a file it writes no entry in before the orchestrator sends it back to it; the agent of a planned change's return step only names a place it found; the orchestrator dispatches the next slice with a named place not yet settled, or hands such a place to the fix after a review; an agent in a product changes a line of the pinned the-way that states the old name; an agent rewrites the record of an earlier cycle or the *Rejected* of an earlier decision to the new count.
3. The sentence of the topical section "The work of a cycle's agents" of the decision log gained "which other places it changes with what it alters"; no section was opened. Rows 3 and 4 of the task's settlements stand in `task-cycle/plan/SKILL.md` and `task-cycle/change/SKILL.md`, with no entry. No invariant, surface, Violated mark or test line `decision:` changed; `python -B elements/common/foundation_check.py` lists nothing.

## Minor findings

1. The sentence that keeps a named fault from standing twice in the request can also be read the wrong way round (found by the review of correction 1; not fixed, since a Minor finding of that review does not block). In the reviewer's words: "**m1 — `task-cycle/skill/SKILL.md:684` and `task-cycle/skill/request_template.md:542`**, within the remarks. The text reads: "goes into the list of findings outside the task's scope …, with the report's words and its place, once where the list holds it already". The phrase is meant to keep a defect from standing twice. It can also be read as "goes into the list only where the list already holds it", which would keep every new defect out of the request: the opposite of remark 1. The rest of the paragraph and the remark make the intended reading likely, so this is Minor. A wording such as "and only once, where the list already holds it" removes the second reading."
2. A report of the agent that writes the shared rules of a large change could omit the new part about other places and still pass (found by the review of correction 1; not fixed). In the reviewer's words: "**m2 — `task-cycle/skill/SKILL.md:487-489` and `:497-507`**, within remark 5. The orchestrator now settles the places the report of the *Foundation entries* agent names before slice 1. The mechanical check, which returns a report that lacks **Other places that state what changed**, still covers only the slices' executors. A report of the entries agent that omits the item therefore passes, and its unnamed places reach no slice. The correction names this under its *Concerns*. The item is required by the list of `change/SKILL.md` section 6, which the agent follows, so the gap is in the orchestrator's check only. Minor."

## Findings outside the task's scope

1. A fault a fix leaves may belong to the task and still be listed here, by your own choice. The reviewer of correction 1: "A defect that a fix or a correction meets and leaves may lie within the task, yet it goes into the request's list of findings outside the task's scope. WAY-161's rationale gives the sorting of findings into that list to the reviewer, so here the agent of the fix sorts it instead. Remark 1 places it in that list in so many words, and the remarks bind this correction, so the place is the human's choice and outside what this review judges."

## Course of the cycle

- **Task and sources:** an independent task, "the way: poprawki z przeglądu warstwy AI 1.12", accepted and readied on 2026-12-03; its sources are the review of the AI layer of 1 December (cases AIR-776, AIR-777, AIR-765) and the-way at `45802dc2`.
- **Process pin:** the-way itself at `45802dc2`; the task moves no pin.
- **Spec:** none: the task's answered questions and its four rows of settlements leave no open design choice.
- **Route:** one author without a plan, class `same` (Claude Sonnet 5.5), since one set of interlocking rules runs across the instructions of several stages and two decisions. Correction 1: your remarks https://github.com/mariusznazar/the-way/pull/163#issuecomment-7373614022, made by the same author from the reset base `bdef356f` (commit `50d3c4bd`), reviewed with `PASS 50d3c4bd`.
- **Plan:** none.
- **Choices:** 2 other choices of the cycle, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** written and checked after this commit.
