**State: ready** — corrected for your remarks; CI result for the new head is written under Checks; nothing waits for your answer.

## What you will see

When you approve a project definition, the readiness check now measures the decisions the definition predicts, the same way the foundation test measures them when a task writes them to the decision log. A predicted decision whose paragraph of binding sentences has more than 3 sentences or more than 300 words, or whose binding sentences together have more than 600 words, stops the approval and the check names the decision's heading, the paragraph and each measure with its value and its limit. A heading the check cannot read as a decision (a hyphen instead of the long dash, `(New)`, a deeper or shortened heading such as `#####` or `####(new)`, a stray line starting with `#` inside an entry, a subsection with another name) is reported the same way, so a decision cannot slip through unmeasured because of a typo. In a definition that is already approved the check only prints such a line and its exit code does not change, so definitions approved earlier (for example the second stage of the game project) do not have to be approved again. When a task is refined and will write such a decision, the printed line goes into the task document as a decision to split. The skill that approves a definition now sends the new finding to the decision-writing skill in its predicted mode, which splits the part that can change on its own into a new predicted decision without losing a meaning.

### Underneath

The counting of sentences and words, the cutting out of binding sentences, the three limits and the one function that turns them into messages now live in a single shared module that both the foundation test and the readiness check call; neither keeps its own copy.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. A definition that is already approved is not stopped by a decision that is too long: the check only prints it. This is the choice you gave in the task. The cycle also kept the plan-state reader unaffected by it, because that reader treats every finding as a failure.
2. The readiness check ignores a fenced example when it looks for decisions (the foundation test does not track fences), so an example of a heading in a code block is not measured as a decision.
3. The sentence of the readiness-check rule, which lists what the check rejects, now also says that it rejects a decision whose binding sentences run past a limit; before approval the check rejects such a definition. The rule's tests were extended with tests for the new reading, and two tests of the decision about the readiness approval now cite it.
4. The decision about the readiness approval, in the paragraph the cycle added, says that approval is also stopped by a predicted decision over the limits and that an approved definition only prints it. Its rejected ways now name the way you turned down (stopping approved definitions too) and the plain warning.
5. The two shared modules that scripts of other parts import (the module of the counting and the module of the command line) now stand in the table of files of the shared-module guideline with the status `copy`, not `exemplar`: both only define things when imported, which is the kind's one rule, and the guideline allows a single exemplar. Another status would be `exemplar`; it was not taken because the guideline names one file as the exemplar.
6. This correction answered your answer to the item on the three small findings and the out-of-scope finding, and the cycle judged that the task required what the first three changed (a, b, c, as the reading of headings and the texts that describe the printed line) and did not require the guideline rows.

## Cost

About 34 minutes of the author's work in four turns (the change, the fix after review, the return step, the correction), about 27 minutes of three reviews, 3 review rounds (the whole change, which failed, its one fix, which passed, and the correction, which passed). The author worked on Sonnet 5.5 and the reviews on Opus 5.5. About 16 million tokens for the author and 20 million for the reviews, almost all of it cached input; the [table of stages](TABLE) is in the committed record.

## How to merge

A merge that keeps the commits, since the link to the record survives only then.

<details>
<summary>W języku zadania</summary>

**Stan: gotowe** — poprawione po Twoich uwagach; wynik CI nowego headu jest pod Checks; nic nie czeka na Twoją odpowiedź.

## Co zobaczysz

Przy zatwierdzaniu definicji projektu sprawdzenie gotowości liczy teraz przewidywane decyzje tak samo, jak test fundamentu liczy je, gdy zadanie zapisuje je do dziennika decyzji. Przewidywana decyzja, której akapit zdań wiążących ma więcej niż 3 zdania albo 300 słów, albo której zdania wiążące mają razem więcej niż 600 słów, zatrzymuje zatwierdzenie, a sprawdzenie podaje nagłówek decyzji, akapit i każdą miarę z wartością i limitem. Nagłówek, którego sprawdzenie nie umie odczytać jako decyzji (łącznik zamiast długiej kreski, `(New)`, głębszy lub skrócony nagłówek jak `#####` albo `####(new)`, zbłąkana linia zaczynająca się od `#` w środku wpisu, podsekcja o innej nazwie), jest zgłaszany tak samo, więc decyzja nie prześliźnie się niezmierzona przez literówkę. W definicji już zatwierdzonej sprawdzenie tylko wypisuje taką linię i nie zmienia kodu wyjścia, więc definicje zatwierdzone wcześniej (np. drugi etap gry) nie wymagają ponownego zatwierdzania. Gdy doprecyzowywane zadanie ma zapisać taką decyzję, wypisana linia trafia do dokumentu zadania jako decyzja do podziału. Skill zatwierdzający definicję kieruje nowe ustalenie do skilla decyzji w trybie przewidywanym, który dzieli część mogącą zmieniać się osobno na nową przewidywaną decyzję, nie gubiąc znaczenia.

### Pod spodem

Liczenie zdań i słów, wycinanie zdań wiążących, trzy limity i jedna funkcja zamieniająca je w komunikaty stoją teraz w jednym wspólnym module, z którego korzystają i test fundamentu, i sprawdzenie gotowości; żaden nie trzyma własnej kopii.

## Do rozstrzygnięcia

### Potrzebne od Ciebie

brak

### Popraw albo przepuść

brak

### Akceptujesz przez scalenie

Scalenie akceptuje te pozycje; jeśli któraś nie pasuje, powiedz która.

1. Definicja już zatwierdzona nie jest zatrzymywana przez za długą decyzję: sprawdzenie tylko ją wypisuje. To wybór, który podałeś w zadaniu. Cykl dopilnował też, żeby czytnik stanu planu nie ucierpiał, bo traktuje każde ustalenie jako błąd.
2. Sprawdzenie gotowości pomija przykład w bloku kodu, szukając decyzji (test fundamentu nie śledzi bloków kodu), więc przykład nagłówka w bloku kodu nie jest mierzony jako decyzja.
3. Zdanie reguły sprawdzenia gotowości, które wylicza, co sprawdzenie odrzuca, mówi teraz także, że odrzuca decyzję, której zdania wiążące przekraczają limit; przed zatwierdzeniem sprawdzenie odrzuca taką definicję. Testy reguły rozszerzono o testy nowego czytania, a dwa testy decyzji o zatwierdzeniu gotowości się do niej odwołują.
4. Decyzja o zatwierdzeniu gotowości w dodanym przez cykl akapicie mówi, że zatwierdzenie zatrzymuje także przewidywana decyzja ponad limitami, a zatwierdzona definicja ją tylko wypisuje. Jej odrzucone drogi nazywają teraz drogę, którą odrzuciłeś (zatrzymywanie także zatwierdzonych definicji), i samo ostrzeżenie.
5. Dwa wspólne moduły, które importują skrypty innych części (moduł liczenia i moduł wiersza poleceń), stoją teraz w tabeli plików wytycznych modułu wspólnego ze statusem `copy`, nie `exemplar`: oba przy imporcie tylko definiują, co jest jedyną regułą tego rodzaju, a wytyczne dopuszczają jeden wzorzec. Inny status to `exemplar`; nie wzięto go, bo wytyczne wskazują jeden plik jako wzorzec.
6. Ta poprawka odpowiedziała na Twoją odpowiedź do pozycji o trzech drobiazgach i o uwadze spoza zakresu, a cykl uznał, że zadanie wymagało tego, co zmieniły pierwsze trzy (a, b, c: czytanie nagłówków i teksty opisujące wypisaną linię), a wierszy w wytycznych nie wymagało.

## Koszt

Ok. 34 minuty pracy autora w czterech turach (zmiana, poprawka po przeglądzie, krok zwrotny, korekta), ok. 27 minut trzech przeglądów, 3 rundy przeglądu (cała zmiana, która nie przeszła, jej jedna poprawka, która przeszła, i korekta, która przeszła). Autor pracował na Sonnet 5.5, przeglądy na Opus 5.5. Ok. 16 mln tokenów autora i 20 mln przeglądów, prawie wszystko to wejście z pamięci podręcznej; [tabela etapów](TABLE) jest w zatwierdzonym zapisie cyklu.

## Jak scalić

Scalenie zachowujące commity, bo link do zapisu cyklu przeżywa tylko wtedy.

</details>

## Technical changes

Three commits on top of the base `389d57f1`. `6b9b100c` moves the three limits and the paragraph count into `elements/common/foundation_text.py` (no change of what `foundation_check.py` reports). `75ecc5c8` adds condition h to `project-level/readiness_check.py` (heading and measure per decision, a finding with `--before-approval`, a `listed:` line without it), its tests, the new paragraph of WAY-118, the change to the invariant `project-readiness-check` and the documents that say what the script checks (`project-level/skill/readiness_approval.md`, `elements/common/projected_mode.md`, `elements/decisions/template.md`, `project-level/definition_template.md`, `project-level/task/skill/read_sources.md`, `project-level/plan/skill/read.md`). `fd0fc7cc` is the one fix after the whole-change review: one `measures` function shared by both scripts (finding I1), the rejected ways of WAY-118 (I2), the finding for headings and subsections the check cannot read (I3, WAY-344), a linear quote scan, meaning lines no longer cutting the body, fences tracked, wrapped lines, two skills said that a `listed:` line is no finding, a stricter test of the printed line. The return step made no commit. No Minor-findings fix was reverted. Correction 1 (`147eb9ac`), for your remarks: every line beginning with `#` under the decisions subsection that is no decision heading is judged (a finding before approval, a `listed:` line after); `quoted_spans` is linear in every case; the two texts that describe the printed line name the unreadable-heading case; the shared-module guideline lists `foundation_text.py` and `command_line.py` with the status `copy`.

## Checks

The final gate is the CI run on the request's last head `919afbed`: [run 50325490674](https://github.com/mariusznazar/the-way/actions/runs/50325490674), success; `tests` (Linux) 1 min 33 s, `tests-windows` 10 min 2 s; that run is on the head before correction 1. CI RESULT OF THE NEW HEAD: PENDING. Base: the list of tests failing before the change is empty, taken from the CI result of the merged cycle `review-reports-copies-and-comments` (copy added in `33b8c396`, head `653be6bb`); the gate was not run on the base because it is a merge commit with the tree of its second parent. Focused runs by the author and the reviewers on `fd0fc7cc`: `project-level` (330 tests), `elements/common` (328), `elements/part-map` (40), `agent-instructions`, all exit 0; `python -B elements/common/foundation_check.py` exit 0, 0 errors, no `listed:` line. New tests failed on the earlier code (13 failures) and pass now. Own-work check of the author: crafted input at the trust boundary (no decisions subsection, odd headings, empty and 40000-sentence paragraphs) read as the task gives; the review found the odd-heading quiet pass, which the fix closed. The review of the fix compared the base and the fix `foundation_check.py` output byte for byte, also with decisions edited past every limit: identical. No check ran longer than 15 minutes, no working copy remained, no directory of an earlier task was kept. Form check on this description: `python -B task-cycle/request_check.py` exit 0; check of private paths on it: `python -B task-cycle/private_paths_check.py` exit 0. On the copy of the record (`3f6098cc`), one run each after one cleaning: `python -B task-cycle/private_paths_check.py docs/task-cycles/readiness-check-length-limits` exit 0; `python -B task-cycle/image_files_check.py` exit 0; `python -B task-cycle/remarks_check.py` exit 0 (also on the original); `python -B task-cycle/record_form_check.py` exit 0 (also on the original).

## Foundation entries

- WAY-118, new second paragraph (`row 1`): the readiness approval is also stopped by a predicted decision over the limits of WAY-05, and in an approved definition it is only printed; *Rationale* and *Rejected* name ways a (stop approved definitions too) and b (only warn).
- `project-readiness-check` (changed sentence, `the cycle's`): before approval the readiness check rejects a definition with a predicted decision over the limits of WAY-05. Tests citing it: three in `project-level/test_readiness_check.py`; two tests cite WAY-118 and one class cites WAY-05 by `decision:` lines (WAY-03).
- No projected entry, no new topical section, no kept row tied to an old entry.

## Minor findings

1. Within the task. The two new speed tests of `quoted_spans` check only the result, not the time: if the function slid back to the slow version they would still pass, taking about a minute each (review of correction 1, Minor 1).
2. Within the task. No test checks the two new rows of the shared-module guideline: the rule that importing a shared module runs nothing is checked by a test only for `relation-model/fingerprint.py`; the reviewer checked `elements/common/foundation_text.py` and `elements/common/command_line.py` by hand (review of correction 1, Minor 2).

## Findings outside the task's scope

1. `QUOTED.sub` in `elements/common/foundation_check.py` (lines 268 and 283) is quadratic on many unclosed `“`; it lies outside this change's reading and is named by the author of correction 1 under **Defects left uncorrected**; no real entry comes near it.

## Course of the cycle

- **Task and sources:** an independent task: the readiness check of a project definition counts the length limits of predicted decisions as the foundation test does; sources: the task document (frozen in the record), WAY-05, WAY-118, WAY-344; the target branch `foundations` at `389d57f1`.
- **Process pin:** none; this repository is the-way itself.
- **Spec:** none; the task settles each choice, and the question about the limits for other entries and about the plan check is answered in the task.
- **Route:** one author without a plan, class same (Sonnet 5.5): one script, one move of counting code within one part, one decision paragraph and the documents that say what the script checks. The whole-change review (Opus 5.5) failed once, the author's one fix passed its review, and correction 1 for your remarks passed its review.
- **Plan:** none on the one-author route.
- **Choices:** 4 choices of the cycle beyond the task's content (items 1, 2 and 5 above, and the shared function); the questions table in the record holds no row, the author's choices stand in its report.
- **Blocking findings left:** none.
- **Record:** [the record of the cycle](https://github.com/mariusznazar/the-way/blob/3f6098ccf982c80120019d929aac6587835b2060/docs/task-cycles/readiness-check-length-limits/cycle.md), added by commit `3f6098cc` and removed by `919afbed`.
