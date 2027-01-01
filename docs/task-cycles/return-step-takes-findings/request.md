**State: ready** — one question under *Fix or let through* waits for your answer.

## What you will see

A finished and working change no longer stops only because the correction made after its review left a small thing behind, such as a missing test or an out-of-date description. The agent that reviews that correction now says, with one fixed line, that the working code is right and what has to come of the finding. Where every remaining serious finding carries that line, the tidying step that ends each change takes those findings over, and the change goes on to you.

The change still stops as before when one serious finding has no such line, when a finding is still there after the tidying step and its one correction, or when the code turns out to be wrong after all. The agent that makes a correction after a review must now also name, for each part of a binding rule it writes, what checks that part.

The new path is text that agents follow. It has not been tried by running a change through it. This change itself was carried out under the old rules.

### Underneath

The decision on how a review of a change ends gains the new rule, and the instructions of the reviewing, fixing and tidying agents follow it.

## For you to decide

### Needed from you

none

### Fix or let through

1. The instructions for changing the process without a task cycle still send every serious finding left after a correction to you. Whoever changes the process that way will be stopped by a missing test or an old description, as before. Changing it in this request costs one more correction with its review, and undoing it later costs a small edit. Making a task of it costs a later session; undoing it, nothing. Letting it through keeps two different rules for the two ways of working; undoing it, nothing. I recommend letting it through, since the task concerned the task cycle only and that other way has no separate tidying step after its review. Its weak point: the next such stop outside a cycle will again need your ruling. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The reviewer marks a finding that the tidying step may take over with a line that opens "For the return step:", states that the code is right, gives the required outcome and says yes or no to leaving a part unchecked instead of testing it. A second line, "The code is wrong here:", tells the cycle to stop. Fixed words let the leading agent act without judging the finding itself.
3. The stop for wrong code holds whoever finds the error: the tidying step, its reviewer or the agent that corrects it. Limiting it to the tidying step would let a later correction change code that a reviewer had found wrong.
4. The tidying step is now reviewed also when it changed no file but took a finding over, so that an untouched finding cannot pass unseen. It costs one more review in that case.
5. After a stop for wrong code, a later correction hands the other unfinished findings to the tidying step again, save one whose code you choose to keep. Without that they could be left behind.
6. The rule is written into the decision on how a review ends, with new examples of what complies and what violates it that the task did not give. The task's answers on the details, all but the first, were given by the day's adviser on your behalf and you have not confirmed them.

## Cost

About 16 minutes of working time and 11.5 million tokens up to the writing of this description, most of them read from a cache. The agents that made and reviewed the change worked on Claude Opus 5.6, the leading agent on Claude Sonnet 5.6. One round of corrections, for four small findings of the review. Table of stages: in the record (Course of the cycle, Record).

## How to merge

Merge with a merge commit, not a squash or a rebase, so that the link to the record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — jedno pytanie w części *Poprawić albo przepuścić* czeka na Twoją odpowiedź.

## Co zobaczysz

Gotowa i działająca zmiana nie staje już tylko dlatego, że po poprawce z przeglądu został drobiazg, na przykład brakujący test albo nieaktualny opis. Agent, który przegląda tę poprawkę, pisze teraz stałą linię: działający kod jest poprawny, a z uwagi ma wyjść to a to. Gdy każda pozostała poważna uwaga ma tę linię, przejmuje je krok porządków, który kończy każdą zmianę, i zmiana idzie dalej do Ciebie.

Zmiana staje jak dotąd, gdy jedna poważna uwaga nie ma tej linii, gdy uwaga zostaje po kroku porządków i jego jednej poprawce albo gdy kod okaże się jednak błędny. Agent poprawki po przeglądzie musi też teraz wskazać dla każdej części wiążącej reguły, którą pisze, co ją sprawdza.

Nowa ścieżka to tekst, za którym idą agenci. Nikt nie przepuścił przez nią jeszcze żadnej zmiany. Ta zmiana powstała według starych zasad.

### Pod spodem

Decyzja o tym, jak kończy się przegląd zmiany, dostaje nową regułę, a instrukcje agentów przeglądu, poprawki i porządków idą za nią.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

1. Instrukcja zmieniania samego procesu bez cyklu zadania dalej odsyła do Ciebie każdą poważną uwagę, która została po poprawce. Kto zmienia proces tą drogą, stanie na brakującym teście albo starym opisie tak jak dotąd. Zmiana w tym PR to jedna poprawka z przeglądem, a cofnięcie później to mała edycja. Osobne zadanie to kolejna sesja; cofnięcie nic nie kosztuje. Przepuszczenie zostawia dwie różne reguły dla dwóch sposobów pracy; cofnięcie nic nie kosztuje. Polecam przepuścić, bo zadanie dotyczyło tylko cyklu, a tamta droga nie ma osobnego kroku porządków po przeglądzie. Słaby punkt: przy następnym takim postoju poza cyklem znów będziesz rozstrzygać. Poprawić w tym PR, zrobić z tego zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Akceptujesz, scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

2. Recenzent oznacza uwagę do przejęcia linią zaczynającą się od „For the return step:”. Stwierdza w niej, że kod jest poprawny, podaje wymagany wynik i odpowiada tak albo nie na pytanie, czy zamiast testu wolno wpisać „niesprawdzone”. Druga linia, „The code is wrong here:”, każe cyklowi stanąć. Stałe słowa pozwalają prowadzącemu działać bez własnej oceny uwagi.
3. Postój przy błędnym kodzie obowiązuje niezależnie od tego, kto błąd znajdzie: krok porządków, jego recenzent czy agent poprawki. Ograniczenie do kroku porządków pozwoliłoby późniejszej poprawce zmienić kod, który recenzent uznał za błędny.
4. Krok porządków jest teraz przeglądany także wtedy, gdy nie zmienił żadnego pliku, ale przejął uwagę, żeby nietknięta uwaga nie przeszła niezauważona. W takim przypadku to jeden przegląd więcej.
5. Po postoju przy błędnym kodzie późniejsza korekta oddaje krokowi porządków pozostałe niedokończone uwagi, poza tą, której kod zdecydujesz się zostawić. Bez tego mogłyby przepaść.
6. Reguła trafia do decyzji o tym, jak kończy się przegląd, z nowymi przykładami zgodności i naruszenia, których zadanie nie podawało. Odpowiedzi zadania na szczegóły, wszystkie poza pierwszą, dał za Ciebie doradca dnia i nie są przez Ciebie potwierdzone.

## Koszt

Około 16 minut pracy i 11,5 mln tokenów do napisania tego opisu, w większości z pamięci podręcznej. Agenci, którzy robili i przeglądali zmianę, pracowali na Claude Opus 5.6, prowadzący na Claude Sonnet 5.6. Jedna runda poprawek, dla czterech drobnych uwag z przeglądu. Tabela etapów jest w zapisie cyklu (Course of the cycle, Record).

## Jak scalić

Scal commitem scalającym, bez squasha i rebase'u, żeby link do zapisu cyklu dalej działał.

</details>

## Technical changes

- `78ffe05a` — the change. WAY-162 gains the route of a finding to the return step. `task-cycle/review/fix.md` gives the fixed line, `task-cycle/change/fix.md` the duty of a fix agent on each part of a binding sentence, and `task-cycle/skill/` (`SKILL.md`, `return_step.md`, `blocked_stop.md`, `correction.md`, `request_template.md`), `task-cycle/review/SKILL.md`, `task-cycle/change/SKILL.md` and `task-cycle/record_template.md` follow it.
- `281506cd` — the fix of the four Minor findings of the review of the whole change: the limit on naming a part unchecked in the return step's fix, the words for a finding closed by that fix, a stale sentence in `task-cycle/review/whole_change.md`, and the route of the other findings after a stop for wrong code.

## Checks

- The final gate is the CI run on the last head of this request; its result is added here.
- By the author and the reviewers, on the concerned tests only, since other sessions run on the same computer: `python -B elements/common/foundation_check.py` exit 0; the `task-cycle` tests (682, at the first commit), the `product-guidelines` tests, the blocked-request test and the `request_check` tests passed. The whole gate was not run on the cycle's own system.
- Own-work check of the author: the requirement most likely unmet, that each agent recognises the same line and no step still stops the cycle, was checked by search and reading, not by a run.

## Foundation entries

- **WAY-162**, the cycle's (row 1, with added examples): a blocking finding left after the fix of the whole change goes to the return step instead of stopping the cycle when the reviewer marked every such finding as needing no change of the code and gave the required outcome; where the code proves wrong, or a finding stays after the return step's one fix, the request opens blocked.
  - Added *complies*: "the fix of an Important finding adds a sentence to a decision, the reviewer of the fix grades as Important that one part of it has no test, marks the finding with the fixed line and asks for a test of a named case, the return step writes that test, its reviewer says that the finding is gone, and the request opens not blocked; the return step finds that the code breaks the sentence it was to test, leaves the code as it is, and the cycle opens the request marked `blocked` with that error and no round of fixes;"
  - Added *violates*: "the orchestrator sends to the return step a finding that the reviewer left without the fixed line; two blocking findings remain, one without the line, and the cycle goes on with the other; a reviewer marks with the line a finding that changes what a skill has an agent do; the return step names a part as unchecked where the line asks for a test and does not allow that; the return step changes code that proves wrong at a finding it took over; a new Important finding in a fix made for Minor findings alone goes to the return step; a finding for which the return step changed nothing is reported as gone."
  - Unchecked parts, each part the change wrote or altered, with no invariant and no test: the exception from opening blocked where the return step takes a finding over; that the return step takes over what remains or is new where every such finding carries the line; what the line says; when the reviewer may give it, with what counts as a description and what as a change of the code; that one finding without the line stops the cycle; that the return step gets the findings in the reviewer's words and gives each its outcome; that its reviewer says whether each is gone, and an unchanged one remains; that one that remains blocks and gets one fix and one review; that wrong code is not changed, no fix runs and the request opens blocked.

## Minor findings

none

## Findings outside the task's scope

1. The instructions for changes made without a task cycle still send each blocking remark left after the fix to the human. Reviewer's words: "`agent-instructions/README.md`, \"Check the change\", still sends each blocking remark left after the fix to the human: outside the task, since it governs changes made without a task cycle."

## Course of the cycle

- **Task and sources:** independent task of the-way: a trifle left after a fix goes to the return step instead of stopping a finished change; task document of 2027-01-01, code read at `05c7b272`.
- **Process pin:** `05c7b2724b8d246d007518ad38d3e955c977fef8`, not moved.
- **Spec:** none; the task document left no open design choice.
- **Route:** one author without a plan, on the strongest class, since the change words interlocking rules across the review, the fix, the return step and a decision.
- **Plan:** none.
- **Choices:** the choices that bear on the human stand above; the questions table of the record holds one row, on which tests run locally.
- **Blocking findings left:** none.
- **Record:** added after this description is published.
