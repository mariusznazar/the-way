**State: draft** — the form check reports an error the cycle holds wrong

## What you will see

Two gaps in the rules of the task cycle are closed.

- A plan of a large change sometimes does not announce a test that must fail for a while. When a piece of the plan leaves such a test failing only because it did what its goal asked, the good work is no longer redone on a stronger model and the cycle no longer stops. The agent that leads the cycle corrects the plan, records the choice and goes on.
- When a reviewer says that it left some material unread, the leading agent now has it read before it orders a fix, so that what the late reading finds goes into that same one fix.

### Underneath

The same exception is written into the two recorded decisions that said otherwise and into the instructions of the agents that plan, make and lead a change. No program code changed.

## For you to decide

### Needed from you

none

### Fix or let through

1. When the **last** piece of a plan leaves such a test failing, the step that tells the leading agent to correct the plan speaks only of "before the next piece", and there is no next piece. The recorded decision does count going on to the review of the whole change without that correction as a breach. So an agent that reads the step alone may go on without correcting the plan, and you would not learn that the plan missed a test. Ways: add a few words about the last piece in this request (one more short round of fix and review; undoing it, nothing); make a task of it (a later session; undoing it, nothing); let it through (nothing now; the gap may show at the last piece of a plan). I recommend fixing it here, because it is a few words and it makes the step and the decision say the same. The weak point: you accepted that passage word for word, and this changes it. Fix it in this request, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which. Items 2 to 7 are texts that the day's advisor accepted in your name, and that you have not confirmed.

2. The agent that makes a piece is told that such a test is not a failed check of its piece. Without it the agent would report a failure that the decision says does not exist.
3. The check the leading agent makes after each piece names the new case too. Without it such a test could be passed to the reviewer as an ordinary remark.
4. The instructions for planning a change name the new case too, so that they agree with the other two places.
5. The decision on when a change needs a plan now says that such a test is a gap of the plan, not a failed piece. The other way, keeping it a failed check and only dropping the redo, would leave that decision calling a breach what the new rule asks for.
6. The decision on which model makes a piece now says that such a test does not lead to a redo on a stronger model. It was not left to the first decision alone, since the two would then say different things.
7. Unread material may not be handed to the agent of the fix or to the reviewer of that fix instead of being read first. Without this sentence the rule could be met to the letter and still need a second fix. Handing it to a later reviewer stays allowed.
8. The cycle added to the two decisions the ways you did not choose, with the reason for each, including a count: a stricter proof would have been missing in two of four pieces looked at in one game product. The form of a decision asks for them.
9. The task asked that a test failing through the piece's own fault still leads to a redo. The decision says it as a breach: taking such a test for a gap of the plan. Saying "it gets no redo" would have clashed with cases that rightly get none.
10. The script that checks the form of this description says the task is written in English, so the Polish copy below should not be here. The cycle holds this wrong: the task is in Polish, and the script counted the English rule texts the task quotes in indented blocks. Without them almost none of its words are English. The Polish copy stays, so the request opens as a draft; the change itself is finished.

## Cost

About 35 minutes of work so far, of which about 25 waiting for tools; about 12.5 million tokens, mostly read from cache, on Sonnet 5.6 for the leading agent and the author and Opus 5.6 for the reviews. One round of fix and review, for one small remark, and one review of the last correction that passed with no fix. [Table of stages](https://github.com/mariusznazar/the-way/blob/aff7b5791f33e18f940c4bc253c6d996b58c60c6/docs/task-cycles/unannounced-test-unread-material/stages.md).

## How to merge

Merge with a merge commit, so that the link to the record of the cycle keeps working.

<details>
<summary>Po polsku</summary>

**Stan: szkic** — sprawdzenie formy zgłasza błąd, który cykl uznaje za mylny; zmiana jest zrobiona i przejrzana, a na Twoją odpowiedź czeka jeden punkt w „Naprawić czy przepuścić”.

## Co zobaczysz

Dwie luki w regułach cyklu zadania są zamknięte.

- Plan dużej zmiany czasem nie zapowiada testu, który musi przez chwilę padać. Gdy kawałek planu zostawia taki test tylko dlatego, że zrobił to, co kazał mu cel, dobrej roboty nie powtarza się już mocniejszym modelem i cykl się nie zatrzymuje. Agent prowadzący poprawia plan, zapisuje wybór i idzie dalej.
- Gdy recenzent pisze, że czegoś nie doczytał, prowadzący najpierw to domyka, a dopiero potem zleca poprawkę, więc znaleziska z doczytania trafiają do tej samej jednej poprawki.

### Pod spodem

Ten sam wyjątek jest wpisany w dwie zapisane decyzje, które mówiły co innego, i w instrukcje agentów, którzy planują, robią i prowadzą zmianę. Kod programów się nie zmienił.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

1. Gdy taki test zostawia **ostatni** kawałek planu, krok, który każe prowadzącemu poprawić plan, mówi tylko o „przed następnym kawałkiem”, a następnego nie ma. Zapisana decyzja uznaje jednak przejście do przeglądu całej zmiany bez tej poprawki za naruszenie. Agent czytający sam krok może więc pójść dalej bez poprawienia planu i nie dowiesz się, że plan pominął test. Drogi: dopisać w tej prośbie kilka słów o ostatnim kawałku (jeszcze jedna krótka runda poprawki i przeglądu; cofnięcie: nic); zrobić z tego zadanie (późniejsza sesja; cofnięcie: nic); przepuścić (dziś nic; luka może wyjść przy ostatnim kawałku planu). Polecam naprawić tutaj, bo to kilka słów, po których krok i decyzja mówią to samo. Słaby punkt: ten fragment przyjąłeś słowo w słowo, a to go zmienia. Naprawić w tej prośbie, zrobić zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Przyjmujesz scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie pasuje, napisz który. Punkty od 2 do 7 to teksty, które w Twoim imieniu przyjął doradca dnia i których nie potwierdziłeś.

2. Agent robiący kawałek dostaje zdanie, że taki test nie jest nieudanym sprawdzeniem jego kawałka. Bez tego zgłaszałby porażkę, której według decyzji nie ma.
3. Sprawdzenie, które prowadzący robi po każdym kawałku, też wymienia nowy przypadek. Bez tego taki test mógłby trafić do recenzenta jako zwykła uwaga.
4. Instrukcja planowania zmiany też wymienia nowy przypadek, żeby zgadzała się z pozostałymi dwoma miejscami.
5. Decyzja o tym, kiedy zmiana wymaga planu, mówi teraz, że taki test to luka planu, a nie nieudany kawałek. Druga droga, czyli zostawić go nieudanym sprawdzeniem i tylko znieść powtórkę, sprawiłaby, że decyzja nazywa naruszeniem to, co każe nowa reguła.
6. Decyzja o tym, jaki model robi kawałek, mówi teraz, że taki test nie prowadzi do powtórki mocniejszym modelem. Nie zostawiono tego samej pierwszej decyzji, bo obie mówiłyby co innego.
7. Nieprzeczytanego materiału nie wolno przekazać agentowi poprawki ani recenzentowi tej poprawki zamiast doczytać go wcześniej. Bez tego zdania regułę dałoby się spełnić co do litery i nadal potrzebować drugiej poprawki. Przekazanie późniejszemu recenzentowi zostaje dozwolone.
8. Cykl dopisał do obu decyzji drogi, których nie wybrałeś, z powodem przy każdej, w tym liczbę: ostrzejszego dowodu zabrakłoby w dwóch z czterech sprawdzonych kawałków z jednej gry. Forma decyzji tego wymaga.
9. Zadanie prosiło, żeby test padający z winy kawałka nadal uruchamiał powtórkę. Decyzja mówi to jako naruszenie: wzięcie takiego testu za lukę planu. Zapis „nie dostaje powtórki” kłóciłby się z przypadkami, które słusznie jej nie dostają.
10. Skrypt sprawdzający formę tego opisu twierdzi, że zadanie jest po angielsku, więc tej polskiej kopii nie powinno być. Cykl uznaje to za błąd: zadanie jest po polsku, a skrypt policzył angielskie teksty reguł, które zadanie cytuje w wciętych blokach. Bez nich prawie żadne słowo nie jest angielskie. Polska kopia zostaje, dlatego prośba otwiera się jako szkic; sama zmiana jest skończona.

## Koszt

Dotąd około 35 minut pracy, z czego około 25 to czekanie na narzędzia; około 12,5 miliona tokenów, w większości czytanych z pamięci podręcznej, na Sonnet 5.6 (prowadzący i autor) i Opus 5.6 (przeglądy). Jedna runda poprawki i przeglądu dla jednej drobnej uwagi oraz jeden przegląd ostatniej korekty, który przeszedł bez poprawek. [Tabela etapów](https://github.com/mariusznazar/the-way/blob/aff7b5791f33e18f940c4bc253c6d996b58c60c6/docs/task-cycles/unannounced-test-unread-material/stages.md).

## Jak scalić

Scal commitem scalającym, żeby link do zapisu cyklu dalej działał.

</details>

## Technical changes

The rules of the cycle and two decisions now treat an unannounced test that fails because a slice did what its goal asks as a gap of the plan, and settle unread material before a fix.

- `ca3d5b37`: the accepted blocks, word for word, in `task-cycle/skill/SKILL.md` (steps 9.3 and 9.4, "The end of a code review"), `task-cycle/skill/planning.md`, `task-cycle/change/slice.md`, `task-cycle/plan/SKILL.md`, and in WAY-136 and WAY-229 with their *Verification* and *Rejected*.
- `7379dc44`: the fix of the one Minor finding, which names what the measurement in *Rejected* counted.
- `ea37213a`: the return step; *Verification* of both decisions now says that no invariant and no test checks any part of them.

## Checks

What was not checked: nothing automatic checks that an agent follows the new rules (WAY-401), and the whole gate runs in CI, not in the cycle.

- Final gate: the CI run on the request's last head; the cycle ran no full gate of its own.
- Form check of this description, `python -B task-cycle/request_check.py`: exit 1, held wrong (item 10): `line 46: the task document is in English; the block reads `none``. Its measure leaves out fenced blocks indented at most three spaces; the task's blocks are indented further. English share of the measured text: 0.236 as measured, 0.003 without those blocks.
- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- Test directories run by the author: `task-cycle`, `elements/common`, `agent-instructions`, each exit 0.
- Checks on the record: `private_paths_check.py` on the copy, exit 0; `image_files_check.py` on the copy, exit 0; `remarks_check.py --apply` on the original, exit 0, and `remarks_check.py` on the copy, exit 0; one run each.
- Own-work checks: every accepted block stands once in the file the task names; each new binding sentence is named as checked by no test.

## Foundation entries

Two decisions change, both from rows of the task.

- WAY-136 (`row 1`): a test that passes on the slice's base and fails because the slice did what its *Goal* asks, with the cause shown in the code or by a probe, is no failing check of the slice but a gap of the plan, which the orchestrator closes by editing the plan before the next slice.
- WAY-229 (`row 2`): such a test does not give the slice a retry on a higher class.

## Minor findings

none

## Findings outside the task's scope

1. The step that handles the new case speaks only of the next slice. Step 9.4 of `task-cycle/skill/SKILL.md` says "Before the next slice is dispatched, edit the plan" and does not name the case after the last slice, which *Verification* of WAY-136 counts as a breach. The reviewer of the return step: "The step's text is outside this range, and the task gives both wordings; they do not contradict each other. Out of scope."

## Course of the cycle

- **Task and sources:** close two gaps in the rules of the cycle; an independent task, accepted 2026-12-29; sources are the task and the decisions it names.
- **Process pin:** the-way itself at `bc3ad67e`.
- **Spec:** none; the task gives each text and its place.
- **Route:** one author without a plan; the change fits one agent.
- **Plan:** none
- **Choices:** 2 other choices, in the questions table of the record.
- **Blocking findings left:** none
- **Record:** [the record of the cycle](https://github.com/mariusznazar/the-way/tree/aff7b5791f33e18f940c4bc253c6d996b58c60c6/docs/task-cycles/unannounced-test-unread-material).
