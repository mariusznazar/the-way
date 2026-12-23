**State: ready** — the change is made and reviewed, and no item below waits for your answer before the merge.

## What you will see

Four rules of the process change.

- A correction made after your remarks now tries the part it changed in the running product, when it changes what a user sees there. A correction of the look alone is checked by looking at the changed elements and a screenshot, as before.
- When resolving a conflict with the target branch changes what a user sees, the request says that no one has seen it running and where to look. It asks you nothing. This also holds in an ordinary cycle, which the day adviser added in your name.
- In the-way itself there is no trial in a running product and no trial of scripts by hand. A script that reads records of cycles or sessions is run once on a real record.
- In a refinement round with one task, no separate agent searches the documents for answers. The agent that refines the task writes each question in full and says where it looked. The session that leads the project checks that nothing is missing. The separate agent runs from the moment a round has a second task.
- A product may take a newer version of the-way for one single change, when you want it.

### Underneath

The instructions of the agents and five decisions of the-way change, one of them new. No script and no test changes.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. In a round with one task, a contradiction between two documents that bears on a question is written into the question itself, with both passages, so you see it. The task only said that the agent records contradictions. Hiding them was the other way, and then you could choose against one of your documents without knowing it.
2. The decision on the answering agent now also says who does its work in a round with one task: the refining agent writes and checks the questions, the critic verifies them, and the leading session only checks that they are complete.
3. The decision on trials in the running product now holds the trial in a correction after your remarks, and the notice about a conflict that no one has seen running. The sentence about moving the trial to a separate agent after an audit finding is now part of the reasoning and binds nothing.
4. A new decision says what checks a change to the-way in place of a trial in a running product. It carries an added pair of examples, which stands under the decision in the list of foundation entries below.

## Cost

About 19 minutes of agents' work: the change and its fix on Sonnet 5.6, the review on Opus 5.6, and about 17 million tokens, most of them read from the cache. One round of review found one blocking and two minor faults, all fixed and reviewed again.

## How to merge

Merge with a merge commit, so that the link to the record of the cycle keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — zmiana jest zrobiona i przejrzana, a żadna pozycja poniżej nie czeka na Twoją odpowiedź przed scaleniem.

## Co zobaczysz

Zmieniają się cztery reguły procesu.

- Poprawka po Twoich uwagach przechodzi teraz przez działający produkt w tej części, którą zmieniła, gdy zmienia to, co widzi użytkownik. Poprawkę samego wyglądu sprawdza się jak dotąd, oglądając zmienione elementy i zrzut ekranu.
- Gdy rozwiązanie konfliktu z gałęzią docelową zmienia to, co widzi użytkownik, prośba o scalenie mówi, że nikt tego nie obejrzał w działającym produkcie, i gdzie spojrzeć. O nic nie pyta. Dotyczy to też zwykłego cyklu, co dodał doradca dnia w Twoim imieniu.
- W samym the way nie ma przejścia przez działający produkt ani ręcznych prób skryptów. Skrypt, który czyta zapisy cykli albo sesji, uruchamia się raz na prawdziwym zapisie.
- W rundzie doprecyzowania z jednym zadaniem nie biegnie osobny agent szukający odpowiedzi w dokumentach. Agent, który doprecyzowuje zadanie, pisze każde pytanie w pełnej postaci i podaje, gdzie szukał. Sesja prowadząca projekt sprawdza, czy niczego nie brakuje. Osobny agent rusza od chwili, gdy runda ma drugie zadanie.
- Produkt może wziąć nowszą wersję the way dla jednej zmiany, gdy tego chcesz.

### Pod spodem

Zmieniają się instrukcje agentów i pięć decyzji the way, w tym jedna nowa. Żaden skrypt i żaden test się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić czy przepuścić

none

### Przyjmujesz przez scalenie

Scalenie przyjmuje te pozycje; jeśli któraś Ci nie pasuje, powiedz która.

1. W rundzie z jednym zadaniem sprzeczność między dwoma dokumentami, która dotyczy pytania, stoi w samym pytaniu z oboma fragmentami, więc ją widzisz. Zadanie mówiło tylko, że agent zapisuje sprzeczności. Drugą drogą było ich ukrycie, a wtedy można wybrać wbrew jednemu ze swoich dokumentów i o tym nie wiedzieć.
2. Decyzja o agencie szukającym odpowiedzi mówi teraz też, kto robi jego pracę w rundzie z jednym zadaniem: agent doprecyzowujący pisze i sprawdza pytania, krytyk je weryfikuje, a sesja prowadząca sprawdza tylko, czy są kompletne.
3. Decyzja o przejściu przez działający produkt obejmuje teraz przejście w poprawce po Twoich uwagach oraz informację o konflikcie, którego nikt nie obejrzał. Zdanie o przeniesieniu przejścia do osobnego agenta po błędzie z audytu jest teraz częścią uzasadnienia i nic nie wiąże.
4. Nowa decyzja mówi, co sprawdza zmianę w the way zamiast przejścia przez działający produkt. Ma dopisaną parę przykładów, która stoi pod tą decyzją na liście wpisów fundamentu niżej.

## Koszt

Około 19 minut pracy agentów: zmiana i jej poprawka na Sonnet 5.6, przegląd na Opus 5.6, i około 17 milionów tokenów, w większości czytanych z pamięci podręcznej. Jedna runda przeglądu znalazła jeden błąd blokujący i dwa drobne, wszystkie poprawione i przejrzane ponownie.

## Jak scalić

Scal commitem scalającym, żeby działał odnośnik do zapisu cyklu.

</details>

## Technical changes

The change stands in two commits, a fix and no commit of the return step.

- `64b60807` and `e964a999`: the walk of a correction and the notice on a resolved conflict (`task-cycle/change/`, `task-cycle/skill/correction.md`, `request_template.md`, `task-cycle/review/SKILL.md`); no walk in the-way (the same files, `task-cycle/plan/SKILL.md`, `task-cycle/skill/planning.md`); the round of one task (`project-level/lead/`, `project-level/task/skill/orchestrated_mode.md`); the move of the pin for one change (`installation/README.md`, `README.md`); the decisions.
- `4d3b1c69`: a contradiction between sources now stands in the question to the human and not in the field that is hidden from them; two Minor findings of the review fixed.

## Checks

- Final gate: the CI run on the last head of this request; its result is added here when it ends.
- The author's focused tests of `elements/common`, `instruction-files`, the request check, the skill entry points and the private paths passed (538 passed, 5 skipped). The review ran a wider set (573 passed, 5 skipped). The reason for the skips was not read.
- `python -B elements/common/foundation_check.py`: exit 0, no errors. `python -B instruction-files/check_instructions.py`: exit 0.
- Own-work check of the author: the requirement most likely unmet was that no instruction still frees a correction after your remarks from the walk or starts the answering agent in a round of one task. A search of the tracked files found no such sentence.

## Foundation entries

- WAY-34, `row 5`: A product may also move its pin in a step of its own for one change of the-way, when the human wants it.
- WAY-154, `row 3`: The answering agent takes part in the conversation turns only where the round runs one.
- WAY-155, `the cycle's`: The answering agent runs only from the moment a round has more than one task; in a round of one task the refiner writes and checks the questions, the critic verifies them and the orchestrator checks completeness.
- WAY-406, `the cycle's`: A correction for the human's remarks that changes visible behaviour walks through the changed part; a merge of the target branch asks for no walk and the request says what nobody saw.
- WAY-437 (new), `the cycle's`, with an added pair of examples: the-way has no walk; a script that reads records is run once on a real record.
  - *complies:* the author of a change to what a script prints when it counts the records of cycles runs it once on a real record, reports the result and one sentence that the-way has no walk, and the request names no walk;
  - *violates:* the author of a change to a script of the-way draws up a table of cases, marks a trial of a command by hand as unchecked or puts a question about it before the human.

## Minor findings

none

## Findings outside the task's scope

- Two entries on the cases of the walk still name only "the author or the executor" and not the agent of a correction. The review of the whole change set this aside: "the task lists both as touched and not changed, and WAY-406 brings the agent of a correction under the author's method" (WAY-407 and WAY-408 in `foundations/decisions.md`). Nothing behaves differently because of it.

## Course of the cycle

- **Task and sources:** change four rules after the review of the foundation; an independent task, its document with status ready for cycle, compared before the start with the merged state at 829b05d3.
- **Process pin:** 829b05d3 (the-way itself).
- **Spec:** none; the task settles each rule it changes.
- **Route:** one author without a plan, since one agent can hold the change.
- **Plan:** none
- **Choices:** the other choices are of the form of a skill or a template and stand in the reports of the author.
- **Blocking findings left:** none
- **Record:** linked once committed.
