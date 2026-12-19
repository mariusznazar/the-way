**State: draft** — corrected for your answer to an item; the final gate (CI) has not finished on the new last head yet, and one item below waits for your answer.

## What you will see

Agents of the process now know what to write in the field of rejected options of a decision when only a part of it changes. A decision changed in one sentence keeps the rejected options of the sentences that were not touched. A sentence written from a row of the task's settlements adds the options that row's source kept. A sentence the cycle writes on its own gets one line saying that nobody knows what was weighed for it. Only an entry the cycle writes whole on its own is marked unknown as a whole. A sentence that a change rewrites keeps its old rejected options, except the one the new wording takes. Until now each stage of a cycle decided this differently, which is what produced blocking remarks and questions to you in earlier requests.

A rule in a product's guidelines that is not backed by any decision no longer gets a reason invented by an agent. When no source gives the reason (the old text of the guidelines, a decision, the description of the commit or request that introduced the rule, or you), the reason reads "reason unknown". The reason the agent would give goes to you as a question in the description of the request, marked as a guess, and you may answer it or leave it; a rule left unanswered keeps "reason unknown". An agent writes a reason of its own only for a rule it set itself. The list of rules of a finished screen follows the same rule, and a screen whose rules all stand in decisions and general rules writes that list as "none".

### Underneath

Three templates (of decisions, of guidelines and of the styleguide), two sentences of earlier decisions and one new decision carry the rules; the template of this description gets one sentence so that the questions about reasons have a place that blocks nothing.

## For you to decide

### Needed from you

none

### Fix or let through

1. You asked to move the new decision about rejected options to the end of its section of the decision log and to wrap its lines to 100 characters, and that is done, except one line: the pointer line in the earlier decision about tasks, which sends the reader to the new decision, still runs to 170 characters, because the author took it for already wrapped and the review of the correction found otherwise. Nobody working with the process feels it; it is only a long line in the log, and no check reads line length. Wrapping it in this request costs a second round of one fix and one review, and undoing it costs nothing. Making a task of it leaves the line long until the task is done, and undoing it costs nothing. Letting it through accepts one long line; undoing it later costs one rewrap. I recommend letting it through, since only the layout of one line is wrong and no word changes. The weak point: you asked for this wrapping explicitly, so letting it through leaves one part of your remark undone. Make a task of it? (Minor findings, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The rule of rejected options for a changed or mixed entry stands in a new decision, and the earlier decision about tasks only points to it. The cycle took this way because the earlier decision had room for about two more words and the rule needs about twenty-four; the other way, trimming that decision's other sentences, would have rewritten sentences that are not part of this task. The price is one more entry in the log; undoing it later means withdrawing that entry.
3. The template of this description gets one sentence in the group "You accept by merging": for each rule whose reason is "reason unknown", the reason the agent would give stands there as a marked guess you may answer or leave. The task named the description as the place for these questions but the template had no place that blocks nothing; the other way, putting them in "Needed from you", would block every request for a question you may leave unanswered.
4. This correction answered your answer to an item of this request, and the cycle judged that the foundation required what you asked to change, since the log's own rule puts a new entry at the end of the section of its topic. The new decision now stands at the end of the section on decision entries and the decision log.

## Cost

The cycle ran about 42 minutes of working time, 23.6 million tokens (16.5 million on the cheaper model, 7.1 million on the strongest), with three rounds of review: one that failed with five blocking findings and a fix, one review of that fix that passed, and one review of the correction for your answer that passed. The table of stages is in the committed record: `docs/task-cycles/rejected-ways-and-rule-reasons/stages.md` at commit `COMMITSHA`.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>W Twoim języku</summary>

**Stan: szkic** — poprawiony po Twojej odpowiedzi na pozycję; końcowa bramka (CI) nie skończyła jeszcze na nowym ostatnim commicie, a jedna pozycja poniżej czeka na Twoją odpowiedź.

## Co zobaczysz

Agenci procesu wiedzą teraz, co wpisać w polu odrzuconych dróg decyzji, gdy zmienia się tylko jej część. Decyzja zmieniona w jednym zdaniu zachowuje odrzucone drogi zdań, których zmiana nie dotknęła. Zdanie napisane z wiersza ustaleń zadania dokłada drogi, które zachowało źródło tego wiersza. Zdanie, które cykl pisze sam, dostaje jedną linię, że nie wiadomo, co przy nim rozważano. Tylko wpis pisany w całości przez sam cykl dostaje „nie wiadomo" dla całego pola. Zdanie, które zmiana przepisuje, zachowuje swoje stare odrzucone drogi poza tą, którą przyjmuje nowe brzmienie. Dotąd każdy etap cyklu rozstrzygał to inaczej, stąd uwagi blokujące i pytania do Ciebie we wcześniejszych PR-ach.

Reguła w wytycznych produktu, której nie stoi za nią żadna decyzja, nie dostaje już powodu wymyślonego przez agenta. Gdy żadne źródło powodu nie podaje (stary tekst wytycznych, decyzja, opis commita albo PR-a, który regułę wprowadził, albo Ty), powód brzmi „reason unknown". Powód, który agent by podał, idzie do Ciebie jako pytanie w opisie PR-a, oznaczone jako zgadywanie; możesz odpowiedzieć albo zostawić; reguła bez odpowiedzi zostaje z „reason unknown". Agent pisze własny powód tylko reguły, którą sam ustalił. Lista reguł gotowego ekranu idzie tą samą zasadą, a ekran, którego wszystkie reguły stoją w decyzjach i regułach ogólnych, zapisuje tę listę jako „none".

### Pod spodem

Regułę niosą trzy szablony (decyzji, wytycznych i przewodnika stylu), dwa zdania wcześniejszych decyzji i jedna nowa decyzja; szablon tego opisu dostaje jedno zdanie, żeby pytania o powody miały miejsce, które niczego nie blokuje.

## Do rozstrzygnięcia przez Ciebie

### Potrzebne od Ciebie

none

### Napraw albo przepuść

1. Prosiłeś o przeniesienie nowej decyzji o odrzuconych drogach na koniec jej sekcji dziennika decyzji i o zawinięcie jej linii do 100 znaków; zrobione, z jednym wyjątkiem: linia odsyłacza we wcześniejszej decyzji o zadaniach, która odsyła do nowej decyzji, nadal ma 170 znaków, bo autor uznał ją za zawiniętą, a przegląd poprawki stwierdził inaczej. Nikt pracujący z procesem tego nie odczuje; to tylko długa linia w dzienniku, a żadna kontrola nie czyta długości linii. Zawinięcie jej w tym PR-ze kosztuje drugą rundę jednej poprawki i jednego przeglądu, a cofnięcie nic. Zrobienie z tego zadania zostawia długą linię, aż zadanie zostanie wykonane; cofnięcie nic nie kosztuje. Przepuszczenie przyjmuje jedną długą linię; cofnięcie później kosztuje jedno ponowne zawinięcie. Polecam przepuścić, bo zła jest tylko forma jednej linii i żadne słowo się nie zmienia. Słaby punkt: prosiłeś o to zawinięcie wprost, więc przepuszczenie zostawia jedną część Twojej uwagi niewykonaną. Zrobić z tego zadanie? (Minor findings, 1)

### Akceptujesz przez scalenie

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie odpowiada, powiedz która.

2. Reguła odrzuconych dróg dla wpisu zmienionego albo złożonego z kilku źródeł stoi w nowej decyzji, a wcześniejsza decyzja o zadaniach tylko do niej odsyła. Cykl wybrał tę drogę, bo wcześniejsza decyzja miała miejsce na jakieś dwa słowa więcej, a reguła potrzebuje około dwudziestu czterech; druga droga, przycięcie pozostałych zdań tej decyzji, przepisałaby zdania, które nie należą do tego zadania. Koszt: jeden wpis więcej w dzienniku; cofnięcie później to wycofanie tego wpisu.
3. Szablon tego opisu dostaje jedno zdanie w grupie „Akceptujesz przez scalenie": przy każdej regule z „reason unknown" powód, który agent by podał, stoi tam jako oznaczone zgadywanie, na które możesz odpowiedzieć albo je zostawić. Zadanie wskazało opis jako miejsce tych pytań, ale szablon nie miał miejsca, które niczego nie blokuje; druga droga, umieszczenie ich w „Potrzebne od Ciebie", blokowałaby każdy PR pytaniem, na które możesz nie odpowiadać.

## Koszt

Cykl pracował około 42 minut, zużył 23,6 mln tokenów (16,5 mln na tańszym modelu, 7,1 mln na najsilniejszym), z trzema rundami przeglądu: jedna oblana z pięcioma uwagami blokującymi wraz z poprawką, jeden przegląd tej poprawki, który przeszedł, i jeden przegląd poprawki po Twojej odpowiedzi, który przeszedł. Tabela etapów jest w zatwierdzonym zapisie cyklu: `docs/task-cycles/rejected-ways-and-rule-reasons/stages.md` przy commicie `COMMITSHA`.

## Jak scalić

Scal commitem scalającym, który zachowuje commity, bo link do zapisu przeżywa tylko wtedy.

</details>

## Technical changes

- `4e88c184`: the template of decisions (`elements/decisions/template.md`), the template of guidelines (`product-guidelines/template.md`), the template of the styleguide (`product-guidelines/styleguide/template.md`) and three entries of the decision log (WAY-134, WAY-07, WAY-168) say how *Rejected* follows the source of each sentence and how a rule without a source reads `reason unknown`.
- `150e9592`: the fix for the review of the whole change — the rule of the *Rejected* split off into the new decision WAY-428 and WAY-134 reduced to a pointer to it; the violating example of WAY-07 widened; the styleguide template reference shortened to the rule alone; one sentence in item 6 of `task-cycle/skill/request_template.md`; wording of WAY-168 narrowed to "only where the agent set the rule itself".
- `0e60b637`: correction for your answer — WAY-428 moved whole to the end of the section "Decision entries and the decision log" of the decision log (WAY-18 and the decision index point there), its lines wrapped to 100 characters apart from its heading; no word changed.

## Checks

- Final gate: the CI run on the request's last head; the cycle has no local time of it. The run on the head before the correction, `f061d701` ([run](https://github.com/mariusznazar/the-way/actions/runs/50520887461)), was green. The result of the run on the new last head is filled in below once it ends.
- Base: the list of failing tests before the change is empty, taken from the final gate (CI, success on head `aabc938f`) of the merged request #176 of the cycle `resume-reads-conversation-ranges`, whose copy of the record is `docs/task-cycles/resume-reads-conversation-ranges/cycle.md` (added in `8c44cd1f`); base `0a0ec260` is a merge commit whose tree equals that of its second parent, so no gate was run on it.
- Own-work checks: `python -B elements/common/foundation_check.py` exit 0, 0 errors (no `listed:` line); `python -B gate/run_tests.py elements/common` exit 0 (329 OK), `task-cycle` exit 0 (642 OK, 2 skipped), `product-guidelines` exit 0 (14 OK), run by the author on `150e9592`; the reviewer ran `task-cycle/test_request_check.py` (74 OK), `instruction-files/check_instructions.py` (0 warnings).
- Not run: the whole gate on the cycle's own system (CI is the final gate).
- Remarks check and check of the form of the rounds, on the original: `python -B task-cycle/remarks_check.py .runs/task-cycles/rejected-ways-and-rule-reasons` exit 0 (2 runs; the first listed 2 items of reports that were appended to the process remarks), `python -B task-cycle/record_form_check.py .runs/task-cycles/rejected-ways-and-rule-reasons` exit 0 (2 runs); on the copy (`docs/task-cycles/rejected-ways-and-rule-reasons`, commit `3b855519`) the same two commands exit 0 (1 run each); `python -B task-cycle/private_paths_check.py` on the copy exit 0 after one cleaning pass (2 runs; the first listed absolute paths and a note link, which were replaced), and on this description exit 0; `python -B task-cycle/image_files_check.py` on the copy exit 0 (1 run); the form check `python -B task-cycle/request_check.py` on this description exit 0.
- Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

- WAY-134 (row 1, as a pointer): the entry points to WAY-428 for the *Rejected* of a decision changed in a sentence or with several sources.
- WAY-428 (`the cycle's`, row 1 written as a decision split off because the rule did not fit WAY-134 within its limits): the *Rejected* of a decision follows the source of each sentence, not the mark of its entry.
- WAY-07 (row 2): a sentence a change rewrites keeps the ways not chosen that its *Rejected* holds, except the one the new wording takes.
- WAY-168 (rows 3, 4, 5): a rule with *Decision* `none` gets a reason written by the change only where the agent set the rule itself; otherwise with no source the reason reads `reason unknown`, and the reason the agent would give goes to the human as a question.

No pair of examples was added to WAY-428 beyond those it holds in *Verification* (the *complies* and *violates* sentences, not a pair kept only until a test holds the sentence).

## Minor findings

1. N2 of the review of the fix, partly: the lines of WAY-428 were wrapped by the correction, but "`foundations/decisions.md:5780-5781` (WAY-134, a line of 170 characters after the inserted pointer)" stays: the review of the correction says "the pointer line in WAY-134 that the remark also asked to wrap is untouched. `foundations/decisions.md:5817` still runs to 170 characters". Polish only: no check reads line length.
2. N3 of the review of the fix: "`product-guidelines/template.md:96`: "The question stands in item 6 of the description of the request" names the item by number alone. It does not name the file `task-cycle/skill/request_template.md`."

(Findings M1–M3 of the review of the whole change were fixed in `150e9592`; N1 of the review of the fix, the place of the new decision, in `0e60b637`.)

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task (rejected options when part of a decision changes, and reasons of screen rules nobody wrote down); the task document of 2026-12-19; sources: cases AIR-891 and AIR-885 of the review of the AI layer.
- **Process pin:** this repository is the-way itself, with no pin.
- **Spec:** none: every part of the task was settled by its rows and answers.
- **Corrections:** correction 1, remarks `reports/correction-1-remarks.md` in the record, answer to an item of this request, reset base: none (the branch was not reset).
- **Route:** one author without a plan, class `same` as the orchestrator's, since the change is binding wording that must agree across five files.
- **Plan:** none.
- **Choices:** 2 other choices of the cycle, in the questions table of the committed record (`docs/task-cycles/rejected-ways-and-rule-reasons/cycle.md`): the split of the rule into WAY-428 and the sentence in item 6 of the description template.
- **Blocking findings left:** none.
- **Record:** `docs/task-cycles/rejected-ways-and-rule-reasons/cycle.md` at commit `COMMITSHA`.
