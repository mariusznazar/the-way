**State: ready** — one item under *Fix or let through* waits for your answer; the rest you accept by merging.

## What you will see

When a change meets the size limit of a function or a file, the agent no longer cuts wherever the count allows. It takes out a part that can change on its own, and a review can check this: each moved function goes with what it changes with; when code leaves its file, neither of the two files passes the other's content on, the imports and tests are repointed in the same step, and the two files do not use each other's definitions.

The rule covers every agent that moves code because of the limit. The move now also comes before an addition that would take a function or a file over the limit, with the estimate written down. Only where nothing can be split off does the work stop and ask you.

### Underneath

One recorded decision is rewritten, the instructions of the planner and of the author of a change say the same, the coding guidelines of the process take the new examples, and the process learns how to open and answer the new kind of stop.

## For you to decide

### Needed from you

none

### Fix or let through

1. In a product that uses the process, the agent that reviews a change is not told what makes a good cut. It hits you or a developer of that product when an agent cuts a file badly: the review may let it through, which is how the case that started this task went. In this repository the reviewer does see the rule. Adding it to the review instructions in this request costs one more correction with its review, about a quarter of an hour; undoing it, nothing. Making a task of it costs a later cycle, and until then bad cuts in products can pass review; undoing it, nothing. Letting it through leaves the rule checked in products only by what the author of the change follows; undoing it, a later task. I recommend adding it in this request, since the task asked how a review tells a bad cut and one short passage closes that. Its weak point: the task named four places and the review instructions are not among them, so this widens it after the reviews. Add it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. When the agent that looked finds nothing to split off, the work stops for you without first trying a stronger model; a retry still happens if that agent also broke a check. The other way, always retrying, might find a part but costs another run, and the task asks for a stop.
3. Such a stop opens a request that says not to merge, because the code made so far has not been reviewed, and your answer goes back to the agent that asked. The form used for a question asked before any code was not used, since it would have told you how to merge unreviewed code.
4. A part is moved ahead of the limit only where an estimate of the addition is written down. An agent fixing a review finding, or working on a part of a plan that wrote no estimate, adds without moving ahead, and the automatic check catches an excess. Letting every agent estimate on its own was not taken: nothing asks for it.
5. The coding guidelines of the process now repeat the decision nearly word for word, because the task asked for that. The price is that a later change of the rule has several places to keep in step.
6. The rewritten decision is one you have not read in its final words. It says when a part is moved out, what the part must be, and when to stop and ask. The writer also added two lists of examples, what complies and what breaks the rule, and the three ways offered to you at a stop: cut along a part designed first, make an exception, or raise the limit. The examples are quoted in the lower part. (Foundation entries)

## Cost

About 40 minutes of work of the orchestrator and its agents up to this description, of which about 17 minutes waiting for tools. About 28.7 million tokens, 27.8 million of them read from a cache and 0.17 million written: about half on `claude-sonnet-5-5` (orchestrator and author) and half on `claude-opus-5-5` (reviews). One round of fixing after a review, and one further review that passed with no fix. The table of stages is linked once the record is committed.

## How to merge

With a merge commit that keeps the commits, since the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — jeden punkt z „Popraw albo przepuść” czeka na Twoją odpowiedź; resztę przyjmujesz, scalając.

## Co zobaczysz

Gdy zmiana dochodzi do limitu długości funkcji albo pliku, agent nie tnie już tam, gdzie pozwala liczba linii. Wydziela część, która może zmieniać się sama, i da się to sprawdzić w przeglądzie: każda przeniesiona funkcja trafia do tego, z czym zmienia się razem; gdy kod opuszcza plik, żaden z dwóch plików nie przekazuje dalej zawartości drugiego, importy i testy są przepięte w tym samym kroku, a oba pliki nie korzystają nawzajem ze swoich definicji.

Reguła obejmuje każdego agenta, który przenosi kod z powodu limitu. Przenosiny następują teraz także przed dopisaniem, które przekroczyłoby limit, z zapisanym szacunkiem. Praca staje i pyta Cię tylko wtedy, gdy nic nie da się wydzielić.

### Pod spodem

Przepisana jest jedna zapisana decyzja, instrukcje planisty i autora zmiany mówią to samo, wytyczne kodu procesu mają nowe przykłady, a proces wie, jak otworzyć i obsłużyć nowy rodzaj zatrzymania.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Popraw albo przepuść

1. W produkcie, który używa tego procesu, agent przeglądający zmianę nie dowiaduje się, po czym poznać dobre cięcie. Odczujesz to Ty albo programista takiego produktu, gdy agent źle przetnie plik: przegląd może to przepuścić, tak jak w przypadku, od którego zaczęło się to zadanie. W tym repozytorium recenzent regułę widzi. Dopisanie jej do instrukcji przeglądu w tym pull requeście kosztuje jeszcze jedną poprawkę z jej przeglądem, około kwadransa; cofnięcie — nic. Osobne zadanie kosztuje późniejszy cykl, a do tego czasu złe cięcia w produktach mogą przechodzić przegląd; cofnięcie — nic. Przepuszczenie zostawia regułę w produktach pilnowaną tylko przez to, że stosuje ją autor zmiany; cofnięcie — późniejsze zadanie. Rekomenduję dopisać teraz, bo zadanie pytało, po czym przegląd pozna złe cięcie, a zamyka to krótki fragment. Słaby punkt: zadanie wymieniało cztery miejsca i instrukcji przeglądu wśród nich nie ma, więc to rozszerza zakres już po przeglądach. Dopisać w tym pull requeście, zrobić z tego zadanie czy przepuścić?

### Przyjmujesz, scalając

Scalając, przyjmujesz te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Gdy agent, który szukał, nie znajduje nic do wydzielenia, praca staje na Tobie bez wcześniejszej próby mocniejszym modelem; ponowienie następuje nadal, jeśli ten agent przy okazji zepsuł któreś sprawdzenie. Druga droga, ponawianie zawsze, mogłaby znaleźć część do wydzielenia, ale kosztuje kolejny przebieg, a zadanie każe się zatrzymać.
3. Takie zatrzymanie otwiera pull request z napisem, żeby go nie scalać, bo powstałego kodu nikt nie przejrzał, a Twoja odpowiedź wraca do agenta, który pytał. Formy dla pytania zadanego przed powstaniem kodu nie użyto, bo mówiłaby Ci, jak scalić nieprzejrzany kod.
4. Część przenosi się zawczasu tylko tam, gdzie zapisano szacunek dopisania. Agent poprawiający ustalenie z przeglądu albo robiący kawałek planu bez szacunku dopisuje bez przenosin zawczasu, a przekroczenie wyłapie automatyczne sprawdzenie. Nie przyjęto, żeby każdy agent szacował sam: nic o to nie prosi.
5. Wytyczne kodu procesu powtarzają teraz decyzję prawie słowo w słowo, bo tego chciało zadanie. Ceną jest to, że późniejsza zmiana reguły ma kilka miejsc do utrzymania w zgodzie.
6. Przepisana decyzja nie była Ci dotąd pokazana w ostatecznym brzmieniu. Mówi, kiedy wydziela się część, czym ta część musi być i kiedy stanąć i zapytać. Piszący dodał też dwie listy przykładów, co spełnia regułę i co ją łamie, oraz trzy drogi podawane Ci przy zatrzymaniu: cięcie po części najpierw zaprojektowanej, wyjątek albo wyższy limit. Przykłady są zacytowane niżej po angielsku.

## Koszt

Około 40 minut pracy prowadzącego i jego agentów do tego opisu, z czego około 17 minut czekania na narzędzia. Około 28,7 miliona tokenów, z czego 27,8 miliona odczytanych z pamięci podręcznej i 0,17 miliona wygenerowanych: mniej więcej połowa na `claude-sonnet-5-5` (prowadzący i autor), połowa na `claude-opus-5-5` (przeglądy). Jedna runda poprawek po przeglądzie i jeden dalszy przegląd zakończony bez poprawek. Link do tabeli etapów pojawi się po zapisaniu przebiegu cyklu.

## Jak scalić

Commitem merge, który zachowuje commity, bo tylko wtedy działa link do zapisu cyklu.

</details>

## Technical changes

The rule, and the foundation entry (`5dfcb451`): WAY-365 rewritten and its heading widened to an addition that would take a function or a file over the threshold; `task-cycle/plan/SKILL.md` and `task-cycle/change/SKILL.md` cut by it, for every agent that moves code for the threshold; *Good* and *Bad* of "Size of a function and a file" in `guidelines/coding.md` brought to it.

The route of the stop (`5dfcb451`, `0eb75c95`): the planner gains the status `blocked`; `task-cycle/skill/SKILL.md`, `correction.md` and `request_template.md` name the question of a move among the stops.

Fix of the review's findings (`0c962f28`): a variant of its own in `request_template.md` for the blocked request of a move question; a written estimate required of every move ahead; `planning.md` and `product-guidelines/coding/settle.md` brought up; *Decision* of the guidelines rule names WAY-385 and WAY-365; the reason for no retry corrected.

Return step (`03df47cb`): the retry of a slice brought to WAY-229, and `correction.md` says whom to dispatch with the answer to a move question.

## Checks

- Final gate: the CI run on the last head, its result added here once it ends.
- Base `87f1e647`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #171, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs, exit 0 each: the authors ran single test modules in `agent-instructions`, `task-cycle`, `product-guidelines`, `gate`, `elements/common` and `installation`; the reviewers ran the whole directories `task-cycle` (642 tests, 2 skipped), `agent-instructions`, `product-guidelines` and `installation` on `0c962f28`. No agent ran the whole gate.
- `python -B elements/common/foundation_check.py` on `03df47cb`: exit 0, 0 errors, no listed line.
- `python -B instruction-files/check_instructions.py`: exit 0, 0 errors, 0 warnings.
- Own-work check of the author: the four cut conditions read side by side in the four places that state them; the search of the review method found none there (Findings outside the task's scope, 1).
- No agent tried the changed instructions on a real cut. No walk through a running product and no screenshot: the change alters instructions to agents only.
- Review count of merges: 45 of 60, no reminder.
- Form check and check of private paths of this description: exit 0.
- No check ran longer than 15 minutes.

## Foundation entries

**WAY-365** — `the cycle's` (rows 1-4, with an added pair of examples and the ways of the stop question): a function or a file that is over its size threshold, or that the estimated addition would take over it, first has a part that can change on its own moved out under conditions a review can check, whoever makes the move, and the work stops for the human only where no part can be split off.

The pair, as the entry holds it:

- complies: a task whose change adds a branch to a function that stands over its threshold gets a plan whose first slice moves a part of that function into a function of its own, with the tests that cover it as its checks, and whose second slice adds the branch, the move written in the table of choices; the one author of the same task makes the move its first commit of code, names it among its choices, and adds the branch in the commit after it; a file a few lines under its threshold that the change takes over it, by an estimate written beside the move, has a part moved out before the addition; an executor or a fix that meets the threshold moves out a step of a long function together with the data only that step reads; two files that a move leaves needing the same types take them from a third one;
- violates: a plan whose slice adds to a function over its threshold with no slice that moves a part of it out; a spec written for such an addition; an author who adds in place and moves in the same commit or after it; a move that changes what the function does; a function cut at whatever line brings it under its threshold; a move out of a file under its threshold with no estimate written; a cycle that stops for the human although a part can be split off; the cut of the program editor of loop2 made for the size of its files, which left operations that change together in two files, had the editor re-export functions moved out of it, and left the editor and a file cut out of it using each other's types.

Row 5 of the settlements went to `guidelines/coding.md`, "Size of a function and a file", with no entry.

## Minor findings

1. The coding guidelines are a further copy of the cut conditions, kept because the task asks for it. Reviewer's words: "the rule now repeats the three paragraphs of WAY-365 almost word for word, a fourth copy of the cut conditions beside WAY-365 … today the four copies agree (checked side by side), and each later change of WAY-365 has four places to keep in step." `guidelines/coding.md:94-102`. The pointer to WAY-365 the finding also asked for was added.
2. A sentence on the correction of a move question leaves two things to be inferred. Reviewer's words: "\"The same way\" leans on the sentence before it …, so a reader has to carry over by inference that the stages not run on the resulting code … are run after the answer. The fresh agent's class of model is also left to the reader". `task-cycle/skill/correction.md:62-64`.

## Findings outside the task's scope

1. A reviewer in a product is not told the conditions of a good cut; graded Important by its effect, not blocking. Reviewer's words: "In a product the reviewer reads the product's foundation and guidelines, and neither the product's rule of size … nor `whole_change.md` \"The structure of the code the change leaves\" says anything of a move or of its four conditions; the source case of the task, the cut of the program editor in loop2, is a product's cut that passed its review." `task-cycle/review/whole_change.md:41-66` and `task-cycle/review/SKILL.md` section 2.
2. Named by the report of the fix under defects left uncorrected, and corrected afterwards by the return step (`03df47cb`): "`task-cycle/skill/correction.md`, the sentence on a blocked request of a question about a test or of a move: \"resume the author with it\". A move question may come from a planner, which left no author, or from a slice's executor, which is not \"the author\"".

## Course of the cycle

- **Task and sources:** a file or function near the size limit is divided by the part that changes on its own; an independent task, its document accepted on 2026-12-16 with five settlements.
- **Process pin:** the-way's own repository at `87f1e647`; no move.
- **Spec:** none; every choice was settled by the task document.
- **Route:** one author without a plan: one rule, restated in a few places.
- **Plan:** none.
- **Choices:** 7 choices of the cycle, rows C1-C7 of the questions table of the record.
- **Blocking findings left:** none.
- **Record:** linked once committed.
