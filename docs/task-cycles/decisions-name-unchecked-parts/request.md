**State: ready** — two questions about small gaps wait for your answer; the rest you accept by merging.

## What you will see

A decision no longer describes what its tests check. It names, in a few words, only the part of its rule that neither a test nor an invariant checks, and a test is found by the note that points from it to the decision. A pair of examples (a change that keeps the rule and one that breaks it) stands only for such a part, where its boundary is unclear or where nothing at all checks the decision.

When a change writes or rewords a rule, the last comparison of the change with the foundation now lists, for each part of it, the test that checks it or says that nothing does, and the reviewer opens the test. A part with no test, no invariant and no mention blocks the change.

Old descriptions stay until a change touches the rule, the field or the test. Only three decisions move to the new form now.

### Underneath

Rules of the decision template, the skill that writes a decision, the review and three decisions change; ten tests gain a comment line that names the decision they hold. No script changes.

## For you to decide

### Needed from you

none

### Fix or let through

1. The automatic check of the foundation accepts a decision that names a rule which was derived from another decision. Whoever later changes that decision would trust a check that does not belong to it. The decision on how decisions are checked now says openly that nothing checks this. Fixing it in this request means new code and tests in the check, then a review; undoing it means removing them. Making a task of it costs a later session; undoing it costs nothing. Letting it through costs nothing today; undoing it costs nothing. I recommend letting it through, since the gap is named where an agent reads it. Its weak point: nobody has counted how often such a wrong link occurs. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 2)
2. Two rules of the process now disagree in their words. One says that you accept every other written entry among the items for your decision. The new one says that an entry which changes only by naming an unchecked part gets no mark, so it is not put there, because its meaning does not change. An agent reading only the first could put such entries before you again. Fixing it in this request means one sentence in the decision on what you accept, then a review; undoing it means removing the sentence. Making a task of it costs a later session; undoing it costs nothing. Letting it through costs nothing today; undoing it costs nothing. I recommend fixing it here, since it is one sentence about what you see. Its weak point: it changes a decision the task did not name. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 4)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. An entry that changes only by naming what is unchecked gets no mark, so you do not find it among the entries put before you. Here that is the decision on who may change a test of a rule. The task said such a change should not be put before you, but left open how to mark it; marking it as written by the cycle would have put it before you.
4. Two details stand in the template of a decision and not in the decision on how decisions are checked: a test with no note pointing to the decision leaves its part unchecked, and an existing pair of examples is not removed only because the boundary is clear. They are rules of form, so they stand where forms are described.
5. The decision on how a reviewer grades a lost check now also covers a written or reworded part with no test, no invariant and no mention: the reviewer treats it as blocking. It also says that an invariant which takes a part over is enough. The task asked for this; the wording is the cycle's.
6. Ten tests of the foundation check gained a comment line naming the decision whose sentence they hold. What they assert did not change.

## Cost

About 1 hour of agents' work by the time of this description. Sonnet 5.6 led and wrote (about 12 million tokens), Opus 5.6 reviewed (about 4.2 million); most of it was read from the cache. One round of fixes after the review of the whole change, then one review of the closing comparison. The table of stages is in the record (Course of the cycle).

## How to merge

Merge with a merge commit, which keeps the commits; the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — na Twoją odpowiedź czekają dwa pytania o drobne luki; resztę przyjmujesz scaleniem.

## Co zobaczysz

Decyzja nie opisuje już, co sprawdzają jej testy. Krótko nazywa tylko tę część swojej reguły, której nie sprawdza żaden test ani niezmiennik, a test znajduje się po notce, która z niego wskazuje decyzję. Para przykładów (zmiana, która trzyma regułę, i zmiana, która ją łamie) stoi tylko przy takiej części, gdy jej granica jest niejasna albo gdy decyzji nic nie sprawdza.

Gdy zmiana pisze albo przeredagowuje regułę, końcowe porównanie zmiany z fundamentem wymienia przy każdej jej części test, który ją sprawdza, albo mówi, że nic jej nie sprawdza, a recenzent ten test otwiera. Część bez testu, niezmiennika i wzmianki blokuje zmianę.

Stare opisy zostają, dopóki zmiana nie dotknie reguły, tego pola albo testu. Teraz na nową formę przechodzą tylko trzy decyzje.

### Pod spodem

Zmieniają się reguły szablonu decyzji, skill, który ją pisze, przegląd i trzy decyzje; dziesięć testów dostaje linię komentarza z nazwą decyzji, którą trzymają. Żaden skrypt się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić czy przepuścić

1. Automatyczne sprawdzenie fundamentu przyjmuje decyzję, która wymienia regułę wyprowadzoną z innej decyzji. Kto później zmieni tę decyzję, zaufa sprawdzeniu, które do niej nie należy. Decyzja o tym, jak sprawdza się decyzje, mówi teraz otwarcie, że nic tego nie pilnuje. Poprawka w tej prośbie to nowy kod i testy w sprawdzeniu oraz przegląd; cofnięcie to ich usunięcie. Zadanie na później kosztuje osobną sesję; cofnięcie nic. Przepuszczenie nie kosztuje dziś nic; cofnięcie też nic. Polecam przepuścić, bo luka jest nazwana tam, gdzie agent ją przeczyta. Słaby punkt: nikt nie policzył, jak często takie błędne powiązanie się zdarza. Poprawić teraz, zrobić z tego zadanie czy przepuścić?
2. Dwie reguły procesu mówią teraz co innego. Jedna mówi, że każdy pozostały zapisany wpis przyjmujesz wśród spraw do Twojej decyzji. Nowa mówi, że wpis, który zmienia się tylko przez nazwanie niesprawdzonej części, nie dostaje oznaczenia, więc tam nie trafia, bo jego znaczenie się nie zmienia. Agent, który przeczyta tylko pierwszą, może znów stawiać takie wpisy przed Tobą. Poprawka w tej prośbie to jedno zdanie w decyzji o tym, co przyjmujesz, i przegląd; cofnięcie to usunięcie zdania. Zadanie na później kosztuje osobną sesję; cofnięcie nic. Przepuszczenie nie kosztuje dziś nic; cofnięcie też nic. Polecam poprawić teraz, bo to jedno zdanie o tym, co widzisz. Słaby punkt: zmienia decyzję, której zadanie nie wymieniało. Poprawić teraz, zrobić z tego zadanie czy przepuścić?

### Przyjmujesz scaleniem

Scalenie przyjmuje te punkty; jeśli któryś Ci nie pasuje, napisz który.

3. Wpis, który zmienia się tylko przez nazwanie tego, co niesprawdzone, nie dostaje oznaczenia, więc nie znajdziesz go wśród wpisów postawionych przed Tobą. Tutaj to decyzja o tym, kto może zmienić test reguły. Zadanie mówiło, że taka zmiana nie ma trafiać do Ciebie, ale nie mówiło, jak ją oznaczyć; oznaczenie „napisane przez cykl” postawiłoby ją przed Tobą.
4. Dwa szczegóły stoją w szablonie decyzji, a nie w decyzji o sprawdzaniu decyzji: test bez notki wskazującej decyzję zostawia swoją część niesprawdzoną, a istniejącej pary przykładów nie usuwa się tylko dlatego, że granica jest jasna. To reguły formy, więc stoją tam, gdzie opisana jest forma.
5. Decyzja o tym, jak recenzent ocenia utratę sprawdzenia, obejmuje teraz także napisaną albo przeredagowaną część bez testu, niezmiennika i wzmianki: recenzent uznaje to za blokujące. Mówi też, że wystarcza niezmiennik, który przejął część. Zadanie o to prosiło; brzmienie jest od cyklu.
6. Dziesięć testów sprawdzenia fundamentu dostało linię komentarza z nazwą decyzji, której zdanie trzymają. To, co sprawdzają, się nie zmieniło.

## Koszt

Około godziny pracy agentów do chwili tego opisu. Sonnet 5.6 prowadził i pisał (około 12 milionów tokenów), Opus 5.6 recenzował (około 4,2 miliona); większość z pamięci podręcznej. Jedna runda poprawek po przeglądzie całej zmiany, potem jeden przegląd końcowego porównania. Tabela etapów jest w zapisie cyklu.

## Jak scalić

Scal commitem scalającym, który zachowuje commity; tylko wtedy odnośnik do zapisu cyklu działa.

</details>

## Technical changes

- `ab9938b7` — the new form of *Verification* in the decision template and `record-decision`; the list of parts in the return step and the whole-change review; the grade of an unnamed part in the review method and WAY-419; WAY-12, WAY-419 and WAY-03 rewritten to it.
- `7416b83f` — an entry that changes only in naming what is unchecked takes no mark.
- `ad28275e` — fix of the whole-change review: seven tests that refuse a wrong line `decision:` carry such a line for WAY-12; WAY-12 names as unchecked that a named invariant derives from the decision; the three Minor findings fixed.
- `2511da81` — return step: three more tests carry a line `decision:` for WAY-12; its *Verification* and pair corrected to match.

## Checks

- Final gate: the CI run on the request's last head; its result is added here once it ends.
- Own-work check of the author: a search of the tracked files for the clause `tests:` in its forms found one place, which says when to remove it; the review repeated it. It does not catch a part wrongly taken for held, which the review found twice and the fix closed.
- `python -B elements/common/foundation_check.py`: exit 0, `0 errors`, on `2511da81`; no listed invariant.
- `python -B gate/run_tests.py elements/common` on `2511da81`: exit 0, 329 tests.
- No user interface; no walk through a running product, since no behaviour changes.
- The checks of this description and of the record's copy are added with the link to the record.

## Foundation entries

- WAY-12 (rows 1 and 2): a decision names its invariants and, in a few words, the part that nothing checks, and does not describe its tests; a pair of examples stands only for such a part.
- WAY-419 (the cycle's): a reviewer grades as Important a written or altered part with no invariant, test or mention that it is unchecked, and a part that lost its test or pair with nothing taking over.
- WAY-03 (no mark): only its *Verification* moves to the new form.

Tests that gained a line `decision: WAY-12` in `elements/common/test_foundation_check.py`, comment lines only (WAY-03):

- `test_decision_line_quoting_no_sentence_fails`
- `test_decision_line_quoting_only_rationale_fails`
- `test_decision_line_quoting_inside_a_sentence_fails`
- `test_a_full_stop_inside_a_quoted_string_ends_no_sentence`
- `test_decision_line_without_quotation_fails`
- `test_decision_line_naming_no_decision_fails`
- `test_decision_line_without_number_fails`
- `test_invariant_added_that_its_decision_does_not_name_is_an_error`
- `test_new_decision_held_by_a_line_decision_passes`
- `test_new_decision_that_nothing_holds_is_an_error`

## Minor findings

- The wording of what is unchecked in WAY-12 is a little wider than the facts; a reader can still tell. Review of the return step, `foundations/decisions.md`, *Verification* of WAY-12: "the words »No invariant and no test checks what *Verification* holds beside the invariants« are wider than what is unchecked. A pair of examples also stands in *Verification* beside the invariants. This commit gives `test_new_decision_that_nothing_holds_is_an_error` the line for »The decision carries one where the boundary ...«, so a test now checks that a decision that nothing holds carries a pair."

## Findings outside the task's scope

1. Other decisions still describe their tests; they move when a change touches them, as the task asks. Review of the whole change, no place in the code: "The other decisions that still hold the clause `tests:` (WAY-05 among them): the task leaves them until a change touches them."
2. A decision can name an invariant that does not derive from it and the check passes. Review of the whole change, `elements/common/foundation_check.py`: "That the foundation check could itself report an invariant named by a decision it does not derive from: new behaviour of a script, which the task does not ask for."
3. A sentence no change touches may stay silent about an unchecked part. Review of the whole change, no place in the code: "WAY-419's price, that a sentence no change touches stays silent about an unchecked part: the task accepts it in *Context*."
4. The words of the decision on what the human accepts and the new rule on marks differ. Review of the return step, `task-cycle/skill/foundation_step.md`: "WAY-114 has the meaning of »every other entry« accepted through the section for the human's decisions, while `task-cycle/skill/foundation_step.md` gives no mark to an entry that changes only in what it names as unchecked. Out of scope: row 7 of the task commands that rule and its place, the text gives its reason, and the range does not touch it."

## Course of the cycle

- **Task and sources:** a decision records only what tests do not check; an independent task, accepted 2026-12-22.
- **Process pin:** the-way itself at `6f52d5af`.
- **Spec:** none; the task's answers and settlements left no open design choice.
- **Route:** one author without a plan, one set of coupled texts.
- **Plan:** none.
- **Choices:** 2 more, in the questions table of the record.
- **Blocking findings left:** none.
- **Record:** added after the request opens.
