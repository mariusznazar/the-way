**State: ready** — one item waits for your answer (a list of small findings the cycle did not fix); the rest you accept by merging.

## What you will see

When you approve a project definition, the readiness check now measures the decisions the definition predicts, the same way the foundation test measures them when a task writes them to the decision log. A predicted decision whose paragraph of binding sentences has more than 3 sentences or more than 300 words, or whose binding sentences together have more than 600 words, stops the approval and the check names the decision's heading, the paragraph and each measure with its value and its limit. A heading the check cannot read as a decision (a hyphen instead of the long dash, `(New)`, a subsection with another name) is reported the same way, so a decision cannot slip through unmeasured because of a typo. In a definition that is already approved the check only prints such a line and its exit code does not change, so definitions approved earlier (for example the second stage of the game project) do not have to be approved again. When a task is refined and will write such a decision, the printed line goes into the task document as a decision to split. The skill that approves a definition now sends the new finding to the decision-writing skill in its predicted mode, which splits the part that can change on its own into a new predicted decision without losing a meaning.

### Underneath

The counting of sentences and words, the cutting out of binding sentences, the three limits and the one function that turns them into messages now live in a single shared module that both the foundation test and the readiness check call; neither keeps its own copy.

## For you to decide

### Needed from you

none

### Fix or let through

1. Three small things remain that no fix covered, and you will meet them only in unusual situations. (a) A predicted decision under a heading that is level five (`#####`), has no space after the hashes (`####(new)`), or sits after a level-one line inside the entry is still not measured and gives no finding, so such a slip would pass the approval; the decision skill always writes the normal heading, so this is a rare slip. (b) The measuring slows down sharply on a paragraph with tens of thousands of opening curly quotation marks and a stray closing one before them (200000 of them took about 4 minutes); no real definition comes near this, and the result stays correct. (c) Two texts that describe what the printed line says (the refinement skill and the status table of the definition template) still describe only the length case, not the unreadable-heading case. Fixing all three in this request costs one more round of correction with a review, and undoing it costs nothing. Making a task of them costs a later session, and undoing it costs nothing. Letting them through costs nothing today; the cost is that the first heading slip in a future definition would reach the plan's review or the task's own foundation test before it is caught. I recommend fixing (a) and (c) in this request and letting (b) through: (a) is the one gap that defeats the new check, and (c) is one clause in each text, while (b) needs an input no definition has. The weak point: a fix of (a) adds more reading rules to a script that sits at a trust boundary, and a new round could bring its own finding. Fix them in this request, make a task of them, or let them through?

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A definition that is already approved is not stopped by a decision that is too long: the check only prints it. This is the choice you gave in the task. The cycle also kept the plan-state reader unaffected by it, because that reader treats every finding as a failure.
3. The readiness check ignores a fenced example when it looks for decisions (the foundation test does not track fences), so an example of a heading in a code block is not measured as a decision.
4. The sentence of the readiness-check rule, which lists what the check rejects, now also says that it rejects a decision whose binding sentences run past a limit; before approval the check rejects such a definition. The rule's tests were extended with tests for the new reading, and two tests of the decision about the readiness approval now cite it.
5. The decision about the readiness approval, in the paragraph the cycle added, says that approval is also stopped by a predicted decision over the limits and that an approved definition only prints it. Its rejected ways now name the way you turned down (stopping approved definitions too) and the plain warning.

## Cost

About 28 minutes of the author's work in three turns (the change, the fix after review, the return step), about 19 minutes of two reviews, 2 review rounds (the whole change, which failed, and its one fix, which passed). The author worked on Sonnet 5.5 and the reviews on Opus 5.5. About 12 million tokens for the author and 15 million for the reviews, almost all of it cached input; the table of stages is in the committed record.

## How to merge

A merge that keeps the commits, since the link to the record survives only then.

<details>
<summary>W języku zadania</summary>

**Stan: gotowe** — jedna pozycja czeka na Twoją odpowiedź (lista drobnych uwag, których cykl nie poprawił); resztę akceptujesz przez scalenie.

## Co zobaczysz

Przy zatwierdzaniu definicji projektu sprawdzenie gotowości liczy teraz przewidywane decyzje tak samo, jak test fundamentu liczy je, gdy zadanie zapisuje je do dziennika decyzji. Przewidywana decyzja, której akapit zdań wiążących ma więcej niż 3 zdania albo 300 słów, albo której zdania wiążące mają razem więcej niż 600 słów, zatrzymuje zatwierdzenie, a sprawdzenie podaje nagłówek decyzji, akapit i każdą miarę z wartością i limitem. Nagłówek, którego sprawdzenie nie umie odczytać jako decyzji (łącznik zamiast długiej kreski, `(New)`, podsekcja o innej nazwie), jest zgłaszany tak samo, więc decyzja nie prześliźnie się niezmierzona przez literówkę. W definicji już zatwierdzonej sprawdzenie tylko wypisuje taką linię i nie zmienia kodu wyjścia, więc definicje zatwierdzone wcześniej (np. drugi etap gry) nie wymagają ponownego zatwierdzania. Gdy doprecyzowywane zadanie ma zapisać taką decyzję, wypisana linia trafia do dokumentu zadania jako decyzja do podziału. Skill zatwierdzający definicję kieruje nowe ustalenie do skilla decyzji w trybie przewidywanym, który dzieli część mogącą zmieniać się osobno na nową przewidywaną decyzję, nie gubiąc znaczenia.

### Pod spodem

Liczenie zdań i słów, wycinanie zdań wiążących, trzy limity i jedna funkcja zamieniająca je w komunikaty stoją teraz w jednym wspólnym module, z którego korzystają i test fundamentu, i sprawdzenie gotowości; żaden nie trzyma własnej kopii.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

brak

### Popraw albo przepuść

1. Zostały trzy drobiazgi, których żadna poprawka nie objęła i które zobaczysz tylko w nietypowych sytuacjach. (a) Przewidywana decyzja pod nagłówkiem na poziomie piątym (`#####`), bez spacji po krzyżykach (`####(new)`) albo po linii poziomu pierwszego w środku wpisu nadal nie jest mierzona i nie daje ustalenia, więc taka literówka przeszłaby zatwierdzenie; skill decyzji zawsze pisze zwykły nagłówek, więc to rzadka pomyłka. (b) Liczenie zwalnia gwałtownie na akapicie z dziesiątkami tysięcy otwierających cudzysłowów drukarskich i jednym zamykającym przed nimi (200000 takich trwało ok. 4 minut); żadna prawdziwa definicja nie jest blisko, a wynik pozostaje poprawny. (c) Dwa teksty opisujące, co mówi wypisana linia (skill doprecyzowania i tabela stanów szablonu definicji), nadal opisują tylko przypadek długości, nie przypadek nieczytelnego nagłówka. Poprawa wszystkich trzech w tym requeście kosztuje jeszcze jedną rundę poprawek z przeglądem, cofnięcie nic. Zadanie na nie kosztuje późniejszą sesję, cofnięcie nic. Przepuszczenie nic dziś nie kosztuje; koszt to taki, że pierwsza literówka w nagłówku w przyszłej definicji dotarłaby do przeglądu planu albo do testu fundamentu zadania, zanim ją złapie. Rekomenduję poprawić (a) i (c) w tym requeście, a (b) przepuścić: (a) to jedyna luka, która obchodzi nowe sprawdzenie, (c) to jedno zdanie w każdym tekście, a (b) wymaga wejścia, jakiego żadna definicja nie ma. Słaby punkt: poprawka (a) dokłada reguł czytania do skryptu stojącego na granicy zaufania i nowa runda może przynieść własną uwagę. Poprawić w tym requeście, zrobić z nich zadanie, czy przepuścić?

### Akceptujesz przez scalenie

Scalenie akceptuje te pozycje; jeśli któraś nie pasuje, powiedz która.

2. Definicja już zatwierdzona nie jest zatrzymywana przez za długą decyzję: sprawdzenie tylko ją wypisuje. To wybór, który podałeś w zadaniu. Cykl dopilnował też, żeby czytnik stanu planu nie ucierpiał, bo traktuje każde ustalenie jako błąd.
3. Sprawdzenie gotowości pomija przykład w bloku kodu, szukając decyzji (test fundamentu nie śledzi bloków kodu), więc przykład nagłówka w bloku kodu nie jest mierzony jako decyzja.
4. Zdanie reguły sprawdzenia gotowości, które wylicza, co sprawdzenie odrzuca, mówi teraz także, że odrzuca decyzję, której zdania wiążące przekraczają limit; przed zatwierdzeniem sprawdzenie odrzuca taką definicję. Testy reguły rozszerzono o testy nowego czytania, a dwa testy decyzji o zatwierdzeniu gotowości się do niej odwołują.
5. Decyzja o zatwierdzeniu gotowości w dodanym przez cykl akapicie mówi, że zatwierdzenie zatrzymuje także przewidywana decyzja ponad limitami, a zatwierdzona definicja ją tylko wypisuje. Jej odrzucone drogi nazywają teraz drogę, którą odrzuciłeś (zatrzymywanie także zatwierdzonych definicji), i samo ostrzeżenie.

## Koszt

Ok. 28 minut pracy autora w trzech turach (zmiana, poprawka po przeglądzie, krok zwrotny), ok. 19 minut dwóch przeglądów, 2 rundy przeglądu (cała zmiana, która nie przeszła, i jej jedna poprawka, która przeszła). Autor pracował na Sonnet 5.5, przeglądy na Opus 5.5. Ok. 12 mln tokenów autora i 15 mln przeglądów, prawie wszystko to wejście z pamięci podręcznej; tabela etapów jest w zatwierdzonym zapisie cyklu.

## Jak scalić

Scalenie zachowujące commity, bo link do zapisu cyklu przeżywa tylko wtedy.

</details>

## Technical changes

Three commits on top of the base `389d57f1`. `6b9b100c` moves the three limits and the paragraph count into `elements/common/foundation_text.py` (no change of what `foundation_check.py` reports). `75ecc5c8` adds condition h to `project-level/readiness_check.py` (heading and measure per decision, a finding with `--before-approval`, a `listed:` line without it), its tests, the new paragraph of WAY-118, the change to the invariant `project-readiness-check` and the documents that say what the script checks (`project-level/skill/readiness_approval.md`, `elements/common/projected_mode.md`, `elements/decisions/template.md`, `project-level/definition_template.md`, `project-level/task/skill/read_sources.md`, `project-level/plan/skill/read.md`). `fd0fc7cc` is the one fix after the whole-change review: one `measures` function shared by both scripts (finding I1), the rejected ways of WAY-118 (I2), the finding for headings and subsections the check cannot read (I3, WAY-344), a linear quote scan, meaning lines no longer cutting the body, fences tracked, wrapped lines, two skills said that a `listed:` line is no finding, a stricter test of the printed line. The return step made no commit. No Minor-findings fix was reverted.

## Checks

The final gate is the CI run on the request's last head: result pending, to be written here once the run ends. Base: the list of tests failing before the change is empty, taken from the CI result of the merged cycle `review-reports-copies-and-comments` (copy added in `33b8c396`, head `653be6bb`); the gate was not run on the base because it is a merge commit with the tree of its second parent. Focused runs by the author and the reviewers on `fd0fc7cc`: `project-level` (330 tests), `elements/common` (328), `elements/part-map` (40), `agent-instructions`, all exit 0; `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line. New tests failed on the earlier code (13 failures) and pass now. Own-work check of the author: crafted input at the trust boundary (no decisions subsection, odd headings, empty and 40000-sentence paragraphs) read as the task gives; the review found the odd-heading quiet pass, which the fix closed. The review of the fix compared the base and the fix `foundation_check.py` output byte for byte, also with decisions edited past every limit: identical. No check ran longer than 15 minutes, no working copy remained, no directory of an earlier task was kept. Form check, private-paths check, copy checks: results to be written in the edit that adds the record link.

## Foundation entries

- WAY-118, new second paragraph (`row 1`): the readiness approval is also stopped by a predicted decision over the limits of WAY-05, and in an approved definition it is only printed; *Rationale* and *Rejected* name ways a (stop approved definitions too) and b (only warn).
- `project-readiness-check` (changed sentence, `the cycle's`): before approval the readiness check rejects a definition with a predicted decision over the limits of WAY-05. Tests citing it: three in `project-level/test_readiness_check.py`; two tests cite WAY-118 and one class cites WAY-05 by `decision:` lines (WAY-03).
- No projected entry, no new topical section, no kept row tied to an old entry.

## Minor findings

1. Within the task. `elements/common/foundation_text.py:93-105` (`quoted_spans`): the time grows with the square of the number of unclosed `“` or `„` openers when a stray `”` stands before them and no opener stands before that `”` (200000 openers after one `”` took 262.5 s; the case with no `”` at all takes 0.15 s); the docstring claims otherwise. Counts stay correct (60000 random paragraphs, 0 differences). The reviewer's fix: search the curly alternative only up to the next `”` after each opener (review of the fix, Minor 1).
2. Within the task, new in the fix. `project-level/readiness_check.py:388-398` (`read_decisions`): only a `###` heading and a `####` heading followed by a space are judged; `##### (new) — Q?`, `####(new) — Q?` and a level-one line inside an entry hide a decision with no finding. The test `test_a_deeper_heading_is_no_decision_and_no_finding` holds the level-five case. A fix is to judge every line beginning with `#` under `### Decisions` that is no decision heading (review of the fix, Minor 2).
3. Within the task, new in the fix. `project-level/task/skill/read_sources.md:15-18` and the status row `awaiting approval` of `project-level/definition_template.md:82` describe a `listed:` line only as the length case, not as one naming a heading the check cannot read (review of the fix, Minor 3).

## Findings outside the task's scope

1. `guidelines/coding-shared-module.md:10-14`: `elements/common/foundation_text.py` is now imported by a script of another part (`project-level/readiness_check.py`) and stands in no row of "Files of this kind", nor does `elements/common/command_line.py`, which another part also imports; the gap is older than this change (whole-change review, Minor 7, outside the task's scope).

## Course of the cycle

- **Task and sources:** an independent task: the readiness check of a project definition counts the length limits of predicted decisions as the foundation test does; sources: the task document (frozen in the record), WAY-05, WAY-118, WAY-344; the target branch `foundations` at `389d57f1`.
- **Process pin:** none; this repository is the-way itself.
- **Spec:** none; the task settles each choice, and the question about the limits for other entries and about the plan check is answered in the task.
- **Route:** one author without a plan, class same (Sonnet 5.5): one script, one move of counting code within one part, one decision paragraph and the documents that say what the script checks. The whole-change review (Opus 5.5) failed once, the author's one fix passed its review.
- **Plan:** none on the one-author route.
- **Choices:** 3 choices of the cycle beyond the task's content (items 2 and 3 above, and the shared function); the questions table in the record holds no row, the author's choices stand in its report.
- **Blocking findings left:** none.
- **Record:** pending, to be linked by the SHA of the commit that adds it.
