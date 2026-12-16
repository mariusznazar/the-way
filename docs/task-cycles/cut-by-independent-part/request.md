**State: ready** — corrected for your answer to an item and for your remark; one item under *Fix or let through* waits for your answer.

## What you will see

When a change meets the size limit of a function or a file, the agent no longer cuts wherever the count allows. It takes out a part that can change on its own, and a review can check this: each moved function goes with what it changes with; when code leaves its file, neither of the two files passes the other's content on, the imports and tests are repointed in the same step, and the two files do not use each other's definitions.

The rule covers every agent that moves code because of the limit. The move now also comes before an addition that would take a function or a file over the limit, with the estimate written down. Only where nothing can be split off does the work stop and ask you.

After your remarks, the reviewer of a change in a product is told to read the rule, and the instructions for a correction say what runs after you answer such a stop.

### Underneath

One recorded decision is rewritten, the instructions of the planner and of the author of a change say the same, the coding guidelines of the process take the new examples, and the process learns how to open and answer the new kind of stop.

## For you to decide

### Needed from you

none

### Fix or let through

1. After you answer the stop where nothing can be split off, the instructions for the correction are still not complete. It hits the person working with the process, and only on this rare path: a fix of a partial review may be reviewed later than it should; an answer that asks for a design first does not say whether the code already made is kept; the review of a correction is not listed among the steps to run; and the list of steps shown to you at the stop is shorter than what then runs. A task costs a later cycle, and undoing it, nothing. Letting it through costs nothing now; if the path is ever taken, the agent has to work these out, and undoing it is a later task. I recommend letting it through, since the stop itself is expected to be rare and the final review still reads all the code. Its weak point: the unclear sentence about the code already made can lead two agents to different branches. Make a task of it? (Minor findings, 2-5)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. When the agent that looked finds nothing to split off, the work stops for you without first trying a stronger model; a retry still happens if that agent also broke a check. The other way, always retrying, might find a part but costs another run, and the task asks for a stop.
3. Such a stop opens a request that says not to merge, because the code made so far has not been reviewed, and your answer goes back to the agent that asked, save where your answer asks for a design first. The form used for a question asked before any code was not used, since it would have told you how to merge unreviewed code.
4. A part is moved ahead of the limit only where an estimate of the addition is written down. An agent fixing a review finding, or working on a part of a plan that wrote no estimate, adds without moving ahead, and the automatic check catches an excess. Letting every agent estimate on its own was not taken: nothing asks for it.
5. The coding guidelines of the process now repeat the decision nearly word for word, because the task asked for that. The price is that a later change of the rule has several places to keep in step.
6. The review instructions tell the reviewer to read the rewritten decision itself and do not repeat its conditions, as you asked. How serious a bad cut is graded stays as before, so a reviewer may still mark one as minor; a minor finding of the change is fixed before the request opens.
7. The rewritten decision is one you have not read in its final words. It says when a part is moved out, what the part must be, and when to stop and ask. The writer also added two lists of examples, what complies and what breaks the rule, and the three ways offered to you at a stop: cut along a part designed first, make an exception, or raise the limit. The examples are quoted in the lower part. (Foundation entries)
8. This correction answered your answer to an item of this request and your remark, and the cycle judged that neither the task nor the foundation required what they changed, so that you see that judgment here.

## Cost

About 46 minutes of work of the orchestrator and its agents, the correction included, of which about 19 minutes waiting for tools. About 37.5 million tokens, 36.4 million of them read from a cache and 0.22 million written: 21.7 million on `claude-sonnet-5-5` (orchestrator and author) and 15.9 million on `claude-opus-5-5` (reviews). One round of fixing after a review, one review that passed with no fix, and one correction after your remarks with its review. [The table of stages](STAGES).

## How to merge

With a merge commit that keeps the commits, since the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — poprawione po Twojej odpowiedzi do punktu i po Twojej uwadze; jeden punkt z „Popraw albo przepuść” czeka na odpowiedź.

## Co zobaczysz

Gdy zmiana dochodzi do limitu długości funkcji albo pliku, agent nie tnie już tam, gdzie pozwala liczba linii. Wydziela część, która może zmieniać się sama, i da się to sprawdzić w przeglądzie: każda przeniesiona funkcja trafia do tego, z czym zmienia się razem; gdy kod opuszcza plik, żaden z dwóch plików nie przekazuje dalej zawartości drugiego, importy i testy są przepięte w tym samym kroku, a oba pliki nie korzystają nawzajem ze swoich definicji.

Reguła obejmuje każdego agenta, który przenosi kod z powodu limitu. Przenosiny następują teraz także przed dopisaniem, które przekroczyłoby limit, z zapisanym szacunkiem. Praca staje i pyta Cię tylko wtedy, gdy nic nie da się wydzielić.

Po Twoich uwagach recenzent zmiany w produkcie dostaje polecenie przeczytania reguły, a instrukcje korekty mówią, co dzieje się po Twojej odpowiedzi na takie zatrzymanie.

### Pod spodem

Przepisana jest jedna zapisana decyzja, instrukcje planisty i autora zmiany mówią to samo, wytyczne kodu procesu mają nowe przykłady, a proces wie, jak otworzyć i obsłużyć nowy rodzaj zatrzymania.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Popraw albo przepuść

1. Instrukcje korekty po Twojej odpowiedzi na zatrzymanie, przy którym nic nie da się wydzielić, nadal nie są pełne. Dotyka to osoby pracującej z procesem i tylko na tej rzadkiej ścieżce: przegląd poprawki częściowego przeglądu może nastąpić później, niż powinien; odpowiedź, która każe najpierw coś zaprojektować, nie mówi, czy powstały już kod zostaje; wśród kroków do wykonania brakuje przeglądu korekty; a lista kroków pokazywana Ci przy zatrzymaniu jest krótsza niż to, co potem się dzieje. Zadanie kosztuje późniejszy cykl, cofnięcie — nic. Przepuszczenie nie kosztuje dziś nic; jeśli ta ścieżka kiedyś wystąpi, agent musi to sam rozstrzygnąć, a cofnięciem jest późniejsze zadanie. Rekomenduję przepuścić, bo samo zatrzymanie powinno być rzadkie, a przegląd końcowy i tak czyta cały kod. Słaby punkt: niejasne zdanie o powstałym już kodzie może poprowadzić dwóch agentów różnymi drogami. Zrobić z tego zadanie?

### Przyjmujesz, scalając

Scalając, przyjmujesz te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Gdy agent, który szukał, nie znajduje nic do wydzielenia, praca staje na Tobie bez wcześniejszej próby mocniejszym modelem; ponowienie następuje nadal, jeśli ten agent przy okazji zepsuł któreś sprawdzenie. Druga droga, ponawianie zawsze, mogłaby znaleźć część do wydzielenia, ale kosztuje kolejny przebieg, a zadanie każe się zatrzymać.
3. Takie zatrzymanie otwiera pull request z napisem, żeby go nie scalać, bo powstałego kodu nikt nie przejrzał, a Twoja odpowiedź wraca do agenta, który pytał, chyba że każe najpierw coś zaprojektować. Formy dla pytania zadanego przed powstaniem kodu nie użyto, bo mówiłaby Ci, jak scalić nieprzejrzany kod.
4. Część przenosi się zawczasu tylko tam, gdzie zapisano szacunek dopisania. Agent poprawiający ustalenie z przeglądu albo robiący kawałek planu bez szacunku dopisuje bez przenosin zawczasu, a przekroczenie wyłapie automatyczne sprawdzenie. Nie przyjęto, żeby każdy agent szacował sam: nic o to nie prosi.
5. Wytyczne kodu procesu powtarzają teraz decyzję prawie słowo w słowo, bo tego chciało zadanie. Ceną jest to, że późniejsza zmiana reguły ma kilka miejsc do utrzymania w zgodzie.
6. Instrukcja przeglądu każe recenzentowi przeczytać samą przepisaną decyzję i nie powtarza jej warunków, zgodnie z Twoją uwagą. Ocena wagi złego cięcia zostaje jak była, więc recenzent nadal może je uznać za drobne; drobne ustalenie dotyczące zmiany i tak jest poprawiane przed otwarciem pull requesta.
7. Przepisana decyzja nie była Ci dotąd pokazana w ostatecznym brzmieniu. Mówi, kiedy wydziela się część, czym ta część musi być i kiedy stanąć i zapytać. Piszący dodał też dwie listy przykładów, co spełnia regułę i co ją łamie, oraz trzy drogi podawane Ci przy zatrzymaniu: cięcie po części najpierw zaprojektowanej, wyjątek albo wyższy limit. Przykłady są zacytowane niżej po angielsku.
8. Ta korekta odpowiadała na Twoją odpowiedź do punktu z tego pull requesta i na Twoją uwagę, a cykl ocenił, że ani zadanie, ani zapisane decyzje nie wymagały tego, co zmieniły; pokazuję to, żeby ta ocena była dla Ciebie widoczna.

## Koszt

Około 46 minut pracy prowadzącego i jego agentów razem z korektą, z czego około 19 minut czekania na narzędzia. Około 37,5 miliona tokenów, z czego 36,4 miliona odczytanych z pamięci podręcznej i 0,22 miliona wygenerowanych: 21,7 miliona na `claude-sonnet-5-5` (prowadzący i autor), 15,9 miliona na `claude-opus-5-5` (przeglądy). Jedna runda poprawek po przeglądzie, jeden przegląd zakończony bez poprawek i jedna korekta po Twoich uwagach z jej przeglądem. [Tabela etapów](STAGES).

## Jak scalić

Commitem merge, który zachowuje commity, bo tylko wtedy działa link do zapisu cyklu.

</details>

## Technical changes

The rule, and the foundation entry (`5dfcb451`): WAY-365 rewritten and its heading widened to an addition that would take a function or a file over the threshold; `task-cycle/plan/SKILL.md` and `task-cycle/change/SKILL.md` cut by it, for every agent that moves code for the threshold; *Good* and *Bad* of "Size of a function and a file" in `guidelines/coding.md` brought to it.

The route of the stop (`5dfcb451`, `0eb75c95`): the planner gains the status `blocked`; `task-cycle/skill/SKILL.md`, `correction.md` and `request_template.md` name the question of a move among the stops.

Fix of the review's findings (`0c962f28`): a variant of its own in `request_template.md` for the blocked request of a move question; a written estimate required of every move ahead; `planning.md` and `product-guidelines/coding/settle.md` brought up; *Decision* of the guidelines rule names WAY-385 and WAY-365; the reason for no retry corrected.

Return step (`03df47cb`): the retry of a slice brought to WAY-229, and `correction.md` says whom to dispatch with the answer to a move question.

Correction 1 (`b0de4eee`): `task-cycle/review/whole_change.md` tells the reviewer to read WAY-365 where a change moves code for the threshold; `correction.md` names the class of the fresh agent and the stages run after the answer to a move question.

## Checks

- Final gate: the CI run on the last head, its result added here once it ends.
- Base `87f1e647`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #171, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs, exit 0 each: the authors ran single test modules in `agent-instructions`, `task-cycle`, `product-guidelines`, `gate`, `elements/common` and `installation`; the reviewers ran the whole directories `task-cycle` (642 tests, 2 skipped), `agent-instructions`, `product-guidelines` and `installation` on `0c962f28`. No agent ran the whole gate.
- `python -B elements/common/foundation_check.py` on `03df47cb`: exit 0, 0 errors, no listed line.
- `python -B instruction-files/check_instructions.py`: exit 0, 0 errors, 0 warnings.
- Correction 1 on `b0de4eee`, exit 0 each: the foundation check, the instruction check, and the test modules of `gate`, `product-guidelines` and `agent-instructions` the reviewer ran; the author also ran modules of `task-cycle` and `elements/common`. The product path of the new passage was not tried in a product checkout.
- Own-work check of the author: the four cut conditions read side by side in the four places that state them; the search of the review method found none there, which correction 1 then added.
- No agent tried the changed instructions on a real cut. No walk through a running product and no screenshot: the change alters instructions to agents only.
- Review count of merges: 45 of 60, no reminder.
- Form check and check of private paths of this description: exit 0.
- No check ran longer than 15 minutes.
COPYCHECKS

## Foundation entries

**WAY-365** — `the cycle's` (rows 1-4, with an added pair of examples and the ways of the stop question): a function or a file that is over its size threshold, or that the estimated addition would take over it, first has a part that can change on its own moved out under conditions a review can check, whoever makes the move, and the work stops for the human only where no part can be split off.

The pair, as the entry holds it:

- complies: a task whose change adds a branch to a function that stands over its threshold gets a plan whose first slice moves a part of that function into a function of its own, with the tests that cover it as its checks, and whose second slice adds the branch, the move written in the table of choices; the one author of the same task makes the move its first commit of code, names it among its choices, and adds the branch in the commit after it; a file a few lines under its threshold that the change takes over it, by an estimate written beside the move, has a part moved out before the addition; an executor or a fix that meets the threshold moves out a step of a long function together with the data only that step reads; two files that a move leaves needing the same types take them from a third one;
- violates: a plan whose slice adds to a function over its threshold with no slice that moves a part of it out; a spec written for such an addition; an author who adds in place and moves in the same commit or after it; a move that changes what the function does; a function cut at whatever line brings it under its threshold; a move out of a file under its threshold with no estimate written; a cycle that stops for the human although a part can be split off; the cut of the program editor of loop2 made for the size of its files, which left operations that change together in two files, had the editor re-export functions moved out of it, and left the editor and a file cut out of it using each other's types.

Row 5 of the settlements went to `guidelines/coding.md`, "Size of a function and a file", with no entry.

## Minor findings

1. The coding guidelines are a further copy of the cut conditions, kept because the task asks for it. Reviewer's words: "the rule now repeats the three paragraphs of WAY-365 almost word for word, a fourth copy of the cut conditions beside WAY-365 … today the four copies agree (checked side by side), and each later change of WAY-365 has four places to keep in step." `guidelines/coding.md:94-102`. The pointer to WAY-365 the finding also asked for was added.
2. The order of the stages after a move question asked by the fix of a slice. Reviewer's words: "the order puts \"the review of the fix where a fix asked\" after \"the slices not made, each with its check and review (step 9)\"… the ordinary route reviews that fix before the next slice is made". `task-cycle/skill/correction.md:67-70`.
3. An answer that asks for a spec. Reviewer's words: "the sentence says to run step 6 and step 7 and stops there. It does not say what becomes of the code the stop left on the branch … nor what runs after step 7". `task-cycle/skill/correction.md:63-65`.
4. The review of a correction. Reviewer's words: "the list of what the stop left out names no review of a correction, although the agent of a correction is one of the agents that moves code and can return the move question". `task-cycle/skill/correction.md:67-70`.
5. The row of the request's variant. Reviewer's words: "it lacks the review of the plan, the plan's *Foundation entries* and the review of the fix that the corrected `correction.md:67-70` now runs after the answer". `task-cycle/skill/request_template.md:603`.

## Findings outside the task's scope

1. Named by the report of the fix under defects left uncorrected, and corrected afterwards by the return step (`03df47cb`): "`task-cycle/skill/correction.md`, the sentence on a blocked request of a question about a test or of a move: \"resume the author with it\". A move question may come from a planner, which left no author, or from a slice's executor, which is not \"the author\"".

## Course of the cycle

- **Task and sources:** a file or function near the size limit is divided by the part that changes on its own; an independent task, its document accepted on 2026-12-16 with five settlements.
- **Process pin:** the-way's own repository at `87f1e647`; no move.
- **Spec:** none; every choice was settled by the task document.
- **Route:** one author without a plan: one rule, restated in a few places. Correction 1 followed [the remarks](https://github.com/mariusznazar/the-way/pull/172#issuecomment-7788744580), with no reset of the branch.
- **Plan:** none.
- **Choices:** 8 choices of the cycle, rows C1-C8 of the questions table of [the record of the cycle](https://github.com/mariusznazar/the-way/tree/44416217a04ef2a27cff7a41d68fbaf01d42537e/docs/task-cycles/cut-by-independent-part).
- **Blocking findings left:** none.
- **Record:** [the record of the cycle](https://github.com/mariusznazar/the-way/tree/44416217a04ef2a27cff7a41d68fbaf01d42537e/docs/task-cycles/cut-by-independent-part).
