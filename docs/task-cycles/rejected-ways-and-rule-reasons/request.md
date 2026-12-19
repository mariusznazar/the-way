**State: draft** — the final gate (CI) has not finished on the last head yet; one item below waits for your answer.

## What you will see

Agents of the process now know what to write in the field of rejected options of a decision when only a part of it changes. A decision changed in one sentence keeps the rejected options of the sentences that were not touched. A sentence written from a row of the task's settlements adds the options that row's source kept. A sentence the cycle writes on its own gets one line saying that nobody knows what was weighed for it. Only an entry the cycle writes whole on its own is marked unknown as a whole. A sentence that a change rewrites keeps its old rejected options, except the one the new wording takes. Until now each stage of a cycle decided this differently, which is what produced blocking remarks and questions to you in earlier requests.

A rule in a product's guidelines that is not backed by any decision no longer gets a reason invented by an agent. When no source gives the reason (the old text of the guidelines, a decision, the description of the commit or request that introduced the rule, or you), the reason reads "reason unknown". The reason the agent would give goes to you as a question in the description of the request, marked as a guess, and you may answer it or leave it; a rule left unanswered keeps "reason unknown". An agent writes a reason of its own only for a rule it set itself. The list of rules of a finished screen follows the same rule, and a screen whose rules all stand in decisions and general rules writes that list as "none".

### Underneath

Three templates (of decisions, of guidelines and of the styleguide), two sentences of earlier decisions and one new decision carry the rules; the template of this description gets one sentence so that the questions about reasons have a place that blocks nothing.

## For you to decide

### Needed from you

none

### Fix or let through

1. The new decision about rejected options was put in the middle of its section of the decision log, right after the decision it narrows, and not at the end of that section as the log's own rule for new entries asks. Nobody working with the process feels it: entries are found by number and through the index, and no check reads the order. If it is left, the log departs from its own rule in one place, and a later reader who relies on that rule looks for new entries at the end and misses this one. Moving it in this request costs one more fix by the author and one review of that fix, and undoing it later costs nothing. Making a task of it leaves the departure standing until the task is done, and undoing it costs nothing. Letting it through accepts the departure; undoing it later costs one move. I recommend letting it through, since only the position of one entry is wrong and no check or reader depends on it. The weak point: the log's own rule is binding, so a stricter reading would call this a defect to fix now. Fix it in this request, make a task of it, or let it through? (Minor findings, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The rule of rejected options for a changed or mixed entry stands in a new decision, and the earlier decision about tasks only points to it. The cycle took this way because the earlier decision had room for about two more words and the rule needs about twenty-four; the other way, trimming that decision's other sentences, would have rewritten sentences that are not part of this task. The price is one more entry in the log; undoing it later means withdrawing that entry.
3. The template of this description gets one sentence in the group "You accept by merging": for each rule whose reason is "reason unknown", the reason the agent would give stands there as a marked guess you may answer or leave. The task named the description as the place for these questions but the template had no place that blocks nothing; the other way, putting them in "Needed from you", would block every request for a question you may leave unanswered.

## Cost

The cycle ran about 24 minutes of working time, 15.5 million tokens (9.7 million on the cheaper model, 5.8 million on the strongest), with two rounds of review: one that failed with five blocking findings and a fix, and one review of that fix that passed. The table of stages is in the committed record: `docs/task-cycles/rejected-ways-and-rule-reasons/stages.md` at the commit named in *Record*.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>W Twoim języku</summary>

**Stan: szkic** — końcowa bramka (CI) nie skończyła jeszcze na ostatnim commicie; jedna pozycja poniżej czeka na Twoją odpowiedź.

## Co zobaczysz

Agenci procesu wiedzą teraz, co wpisać w polu odrzuconych dróg decyzji, gdy zmienia się tylko jej część. Decyzja zmieniona w jednym zdaniu zachowuje odrzucone drogi zdań, których zmiana nie dotknęła. Zdanie napisane z wiersza ustaleń zadania dokłada drogi, które zachowało źródło tego wiersza. Zdanie, które cykl pisze sam, dostaje jedną linię, że nie wiadomo, co przy nim rozważano. Tylko wpis pisany w całości przez sam cykl dostaje „nie wiadomo" dla całego pola. Zdanie, które zmiana przepisuje, zachowuje swoje stare odrzucone drogi poza tą, którą przyjmuje nowe brzmienie. Dotąd każdy etap cyklu rozstrzygał to inaczej, stąd uwagi blokujące i pytania do Ciebie we wcześniejszych PR-ach.

Reguła w wytycznych produktu, której nie stoi za nią żadna decyzja, nie dostaje już powodu wymyślonego przez agenta. Gdy żadne źródło powodu nie podaje (stary tekst wytycznych, decyzja, opis commita albo PR-a, który regułę wprowadził, albo Ty), powód brzmi „reason unknown". Powód, który agent by podał, idzie do Ciebie jako pytanie w opisie PR-a, oznaczone jako zgadywanie; możesz odpowiedzieć albo zostawić; reguła bez odpowiedzi zostaje z „reason unknown". Agent pisze własny powód tylko reguły, którą sam ustalił. Lista reguł gotowego ekranu idzie tą samą zasadą, a ekran, którego wszystkie reguły stoją w decyzjach i regułach ogólnych, zapisuje tę listę jako „none".

### Pod spodem

Regułę niosą trzy szablony (decyzji, wytycznych i przewodnika stylu), dwa zdania wcześniejszych decyzji i jedna nowa decyzja; szablon tego opisu dostaje jedno zdanie, żeby pytania o powody miały miejsce, które niczego nie blokuje.

## Do rozstrzygnięcia przez Ciebie

### Potrzebne od Ciebie

none

### Napraw albo przepuść

1. Nowa decyzja o odrzuconych drogach stoi w środku swojej sekcji dziennika decyzji, zaraz po decyzji, którą zawęża, a nie na końcu sekcji, jak każe reguła dziennika dla nowych wpisów. Nikt pracujący z procesem tego nie odczuje: wpisy znajduje się po numerze i przez indeks, a żadna kontrola nie czyta kolejności. Jeśli zostanie, dziennik w jednym miejscu odstępuje od własnej reguły, a późniejszy czytelnik, który na niej polega, szuka nowych wpisów na końcu i tego nie znajdzie. Przeniesienie w tym PR-ze kosztuje jedną poprawkę autora i jeden przegląd poprawki, a cofnięcie później nic. Zrobienie z tego zadania zostawia odstępstwo, aż zadanie zostanie wykonane; cofnięcie nic nie kosztuje. Przepuszczenie przyjmuje odstępstwo; cofnięcie później kosztuje jedno przesunięcie. Polecam przepuścić, bo zła jest tylko pozycja jednego wpisu i nic od niej nie zależy. Słaby punkt: reguła dziennika jest wiążąca, więc ostrzejsze czytanie nazwie to wadą do naprawy od razu. Naprawić w tym PR-ze, zrobić z tego zadanie czy przepuścić? (Minor findings, 1)

### Akceptujesz przez scalenie

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie odpowiada, powiedz która.

2. Reguła odrzuconych dróg dla wpisu zmienionego albo złożonego z kilku źródeł stoi w nowej decyzji, a wcześniejsza decyzja o zadaniach tylko do niej odsyła. Cykl wybrał tę drogę, bo wcześniejsza decyzja miała miejsce na jakieś dwa słowa więcej, a reguła potrzebuje około dwudziestu czterech; druga droga, przycięcie pozostałych zdań tej decyzji, przepisałaby zdania, które nie należą do tego zadania. Koszt: jeden wpis więcej w dzienniku; cofnięcie później to wycofanie tego wpisu.
3. Szablon tego opisu dostaje jedno zdanie w grupie „Akceptujesz przez scalenie": przy każdej regule z „reason unknown" powód, który agent by podał, stoi tam jako oznaczone zgadywanie, na które możesz odpowiedzieć albo je zostawić. Zadanie wskazało opis jako miejsce tych pytań, ale szablon nie miał miejsca, które niczego nie blokuje; druga droga, umieszczenie ich w „Potrzebne od Ciebie", blokowałaby każdy PR pytaniem, na które możesz nie odpowiadać.

## Koszt

Cykl pracował około 24 minut, zużył 15,5 mln tokenów (9,7 mln na tańszym modelu, 5,8 mln na najsilniejszym), z dwiema rundami przeglądu: jedna oblana z pięcioma uwagami blokującymi wraz z poprawką i jeden przegląd tej poprawki, który przeszedł. Tabela etapów jest w zatwierdzonym zapisie cyklu: `docs/task-cycles/rejected-ways-and-rule-reasons/stages.md` przy commicie podanym w *Record*.

## Jak scalić

Scal commitem scalającym, który zachowuje commity, bo link do zapisu przeżywa tylko wtedy.

</details>

## Technical changes

- `4e88c184`: the template of decisions (`elements/decisions/template.md`), the template of guidelines (`product-guidelines/template.md`), the template of the styleguide (`product-guidelines/styleguide/template.md`) and three entries of the decision log (WAY-134, WAY-07, WAY-168) say how *Rejected* follows the source of each sentence and how a rule without a source reads `reason unknown`.
- `150e9592`: the fix for the review of the whole change — the rule of the *Rejected* split off into the new decision WAY-428 and WAY-134 reduced to a pointer to it; the violating example of WAY-07 widened; the styleguide template reference shortened to the rule alone; one sentence in item 6 of `task-cycle/skill/request_template.md`; wording of WAY-168 narrowed to "only where the agent set the rule itself".

## Checks

- Final gate: the CI run on the request's last head; the cycle has no local time of it. Its result is filled in below once the run ends.
- Base: the list of failing tests before the change is empty, taken from the final gate (CI, success on head `aabc938f`) of the merged request #176 of the cycle `resume-reads-conversation-ranges`, whose copy of the record is `docs/task-cycles/resume-reads-conversation-ranges/cycle.md` (added in `8c44cd1f`); base `0a0ec260` is a merge commit whose tree equals that of its second parent, so no gate was run on it.
- Own-work checks: `python -B elements/common/foundation_check.py` exit 0, 0 errors (no `listed:` line); `python -B gate/run_tests.py elements/common` exit 0 (329 OK), `task-cycle` exit 0 (642 OK, 2 skipped), `product-guidelines` exit 0 (14 OK), run by the author on `150e9592`; the reviewer ran `task-cycle/test_request_check.py` (74 OK), `instruction-files/check_instructions.py` (0 warnings).
- Not run: the whole gate on the cycle's own system (CI is the final gate).
- Checks of the record's copy and of this description: filled in with the edit that adds the link to the record.
- Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

- WAY-134 (row 1, as a pointer): the entry points to WAY-428 for the *Rejected* of a decision changed in a sentence or with several sources.
- WAY-428 (`the cycle's`, row 1 written as a decision split off because the rule did not fit WAY-134 within its limits): the *Rejected* of a decision follows the source of each sentence, not the mark of its entry.
- WAY-07 (row 2): a sentence a change rewrites keeps the ways not chosen that its *Rejected* holds, except the one the new wording takes.
- WAY-168 (rows 3, 4, 5): a rule with *Decision* `none` gets a reason written by the change only where the agent set the rule itself; otherwise with no source the reason reads `reason unknown`, and the reason the agent would give goes to the human as a question.

No pair of examples was added to WAY-428 beyond those it holds in *Verification* (the *complies* and *violates* sentences, not a pair kept only until a test holds the sentence).

## Minor findings

1. N1 of the review of the fix: "`foundations/decisions.md:5903`: WAY-428 stands right after WAY-134, in the middle of the section "Task refinement and readiness" (WAY-140 through WAY-427 follow it, up to the next section at line 6440). WAY-18 says: "in a log so divided a new entry stands at the end of the section of its topic". It belongs at the end of that section, after WAY-427. Or, since its question is about a field of a decision, at the end of "Decision entries and the decision log". The request then names the section. Minor: no check reads the order, and readers find entries by number and through the index. But it is a departure from a binding decision, and costs one move to fix."
2. N2 of the review of the fix: "`foundations/decisions.md:5780-5781` (WAY-134, a line of 170 characters after the inserted pointer), `:5905` (WAY-428's binding paragraph on one line of 885 characters), `:552` and the WAY-428 heading and *Rejected* lines (101-103 characters). The log otherwise wraps at 100. Polish only: no check reads line length."
3. N3 of the review of the fix: "`product-guidelines/template.md:96`: "The question stands in item 6 of the description of the request" names the item by number alone. It does not name the file `task-cycle/skill/request_template.md`."

(Findings M1–M3 of the review of the whole change were fixed in `150e9592`.)

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** an independent task (rejected options when part of a decision changes, and reasons of screen rules nobody wrote down); the task document of 2026-12-19; sources: cases AIR-891 and AIR-885 of the review of the AI layer.
- **Process pin:** this repository is the-way itself, with no pin.
- **Spec:** none: every part of the task was settled by its rows and answers.
- **Route:** one author without a plan, class `same` as the orchestrator's, since the change is binding wording that must agree across five files.
- **Plan:** none.
- **Choices:** 2 other choices of the cycle, in the questions table of the committed record (`docs/task-cycles/rejected-ways-and-rule-reasons/cycle.md`): the split of the rule into WAY-428 and the sentence in item 6 of the description template.
- **Blocking findings left:** none.
- **Record:** `docs/task-cycles/rejected-ways-and-rule-reasons/cycle.md` at the commit that adds it (SHA to be filled in).
