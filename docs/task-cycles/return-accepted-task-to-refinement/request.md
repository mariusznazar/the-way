**State: ready** — the change passed its reviews; one item under *Fix or let through* waits for your answer.

## What you will see

A task of a project plan that you already accepted, but whose description now rests on something that changed, can go back to refinement by an ordinary route of the plan, as long as its work has not started. It takes your word, not a named exception to the plan's form and not a closed request.

You can give the word at once, or in advance with a condition, such as "once task 8 is merged, task 4 comes back". The agent that leads the project writes it down in the plan when you say it, and moves the task when the condition is met, without asking again. Where that agent sees the change on its own, it asks you and shows what changed and which part of the task's description it touches.

The same move returns the task's description and its line in your task list to refinement, the line for tasks outside a project too. When it checks progress, the leading agent also shows you any task marked ready whose description is not.

### Underneath

A new recorded decision, one sentence added to the decision on how the plan's states are established, and the same rule written into the plan's form, the instructions of the leading agent and the rules on a task's line. No script changes.

## For you to decide

### Needed from you

none

### Fix or let through

1. On the older route, where a blocked request that you closed sends a task back, the task's line now returns to refinement before the plan does, but the description still says it is ready until the agent that refines it takes its next turn. You would feel it only if work on that task were started in between: it would start on the old description. Fixing it in this request costs a short round with its review; undoing it, nothing. Making a task of it costs a later session, and the gap stays until then; undoing it, nothing. Letting it through costs nothing today, and the gap is older than this change; undoing it, a later task. I recommend making a task of it, since that older route was not part of what you asked for. Its weak point: the repair is the same order of writes this change already uses, so it may cost more as a separate task than now. Fix it here, make a task of it, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A word with a condition can come due when the task can no longer move, because its work has started or it is not marked ready. The agent then moves nothing, tells you and notes in the plan that the word was not carried out and why. Keeping the word open was not taken: it would come up at every progress check for good. A task whose start the progress check only proposes already counts as started.
3. On the older route through a closed request, the leading agent now also returns the task's line to refinement. Leaving that route alone was not taken: no one would have moved the line.
4. The new decision, which you have not read in its final words: an accepted task whose description rests on a changed source goes back before its work starts, on your word, given at once or in advance with a condition, and an agent that sees the change itself asks you. The writer added one example that complies and one that breaks the rule, quoted in the lower part. (Foundation entries)
5. A sentence added to the decision on plan states: the script that proposes state changes does not read whether a task's description is ready; the leading agent reads it and shows you a mismatch. The writer extended that decision's examples to match, quoted in the lower part. (Foundation entries)

## Cost

About 46 minutes of work of the orchestrator and its agents, of which about 32 minutes waiting for tools. About 21 million tokens, 20 million of them read from a cache and 0.11 million written: 13 million on `claude-sonnet-5-5` (orchestrator and author) and 8 million on `claude-opus-5-5` (reviews). One round of fixing after a review and one review that passed with no fix. The table of stages is in the record of the cycle.

## How to merge

With a merge commit that keeps the commits, since the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — zmiana przeszła przeglądy; jeden punkt z „Popraw albo przepuść” czeka na Twoją odpowiedź.

## Co zobaczysz

Zadanie z planu projektu, które już przyjąłeś, a którego opis stoi teraz na czymś, co się zmieniło, może wrócić do doprecyzowania zwykłą drogą planu, dopóki praca nad nim nie ruszyła. Potrzeba na to Twojego słowa, a nie nazwanego wyjątku od formy planu ani zamkniętego pull requestu.

Słowo możesz dać od razu albo z góry z warunkiem, na przykład „po scaleniu zadania 8 zadanie 4 wraca”. Agent prowadzący projekt zapisuje je w planie w chwili, gdy je mówisz, i przenosi zadanie, gdy warunek się spełni, bez ponownego pytania. Gdy sam zauważy zmianę, pyta Cię i pokazuje, co się zmieniło i którego miejsca opisu zadania to dotyka.

Ten sam ruch cofa do doprecyzowania opis zadania i jego linię na Twojej liście zadań — linię także dla zadań spoza projektu. Sprawdzając postęp, agent prowadzący pokaże Ci też każde zadanie oznaczone jako gotowe, którego opis gotowy nie jest.

### Pod spodem

Nowa zapisana decyzja, jedno zdanie dopisane do decyzji o tym, jak ustala się stany w planie, i ta sama reguła wpisana w formę planu, instrukcje agenta prowadzącego i zasady o linii zadania. Żaden skrypt się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Popraw albo przepuść

1. Na starszej drodze, gdy zadanie wraca po zamknięciu przez Ciebie zablokowanego pull requestu, linia zadania wraca teraz do doprecyzowania przed planem, ale opis nadal mówi, że jest gotowy, dopóki agent doprecyzowujący nie wykona następnej tury. Odczułbyś to tylko wtedy, gdyby w tym czasie ruszyła praca nad zadaniem: ruszyłaby na starym opisie. Poprawka w tym pull requeście to krótka runda z przeglądem; cofnięcie — nic. Osobne zadanie to późniejsza sesja, a luka zostaje do tego czasu; cofnięcie — nic. Przepuszczenie nie kosztuje dziś nic, a luka jest starsza niż ta zmiana; cofnięciem jest późniejsze zadanie. Rekomenduję zrobić z tego zadanie, bo ta starsza droga nie była częścią Twojej prośby. Słaby punkt: naprawa to ta sama kolejność zapisów, której ta zmiana już używa, więc jako osobne zadanie może kosztować więcej niż teraz. Poprawić tutaj, zrobić zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Przyjmujesz, scalając

Scalając, przyjmujesz te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Słowo z warunkiem może dojrzeć, gdy zadania nie da się już przenieść, bo praca nad nim ruszyła albo nie jest oznaczone jako gotowe. Agent wtedy niczego nie przenosi, mówi Ci o tym i zapisuje w planie, że słowa nie wykonano i dlaczego. Zostawienia słowa otwartego nie wybrano: wracałoby przy każdym sprawdzaniu postępu bez końca. Zadanie, którego start sprawdzanie postępu dopiero proponuje, liczy się już jako rozpoczęte.
3. Na starszej drodze przez zamknięty pull request agent prowadzący teraz także cofa linię zadania do doprecyzowania. Zostawienia tej drogi bez zmian nie wybrano: linii nikt by nie przestawił.
4. Nowa decyzja, której nie czytałeś w ostatecznym brzmieniu: przyjęte zadanie, którego opis stoi na zmienionym źródle, wraca przed rozpoczęciem pracy na Twoje słowo, dane od razu albo z góry z warunkiem, a agent, który sam zauważy zmianę, pyta Cię. Autor dodał przykład zgodny z regułą i przykład ją łamiący; są zacytowane w dolnej części. (Foundation entries)
5. Zdanie dopisane do decyzji o stanach w planie: skrypt proponujący zmiany stanów nie czyta, czy opis zadania jest gotowy; czyta to agent prowadzący i pokazuje Ci rozjazd. Autor rozszerzył do tego przykłady tej decyzji; są zacytowane w dolnej części. (Foundation entries)

## Koszt

Około 46 minut pracy orkiestratora i jego agentów, z czego około 32 minuty czekania na narzędzia. Około 21 milionów tokenów, z czego 20 milionów czytanych z pamięci podręcznej i 0,11 miliona wytworzonych: 13 milionów na `claude-sonnet-5-5` (orkiestrator i autor) i 8 milionów na `claude-opus-5-5` (przeglądy). Jedna runda poprawek po przeglądzie i jeden przegląd zaliczony bez poprawek. Tabela etapów jest w zapisie cyklu.

## Jak scalić

Commitem scalającym, który zachowuje commity, bo tylko wtedy przetrwa odnośnik do zapisu cyklu.

</details>

## Technical changes

- `9cb6310d`, `8315a4a5` — the change: the second way a row returns to `to refine`, with the fixed keyword `return on condition`, in `project-level/plan/template.md`; the supported transition, the word with a condition and the `Status:` check in step 1 of `project-level/lead/skill/SKILL.md`; the section "Back to refinement" in `project-level/task_line.md`, pointed to from `project-level/task/skill/draft.md`; the line on the closed-request return in `project-level/lead/skill/task_return.md`; `foundations/decisions.md` and `foundations/part_map.md`.
- `8c797a67` — the fix of the three Minor findings of the review of the whole change that lay within the task.
- `e39cb55d` — the return step: one sentence of reason for each of two rules.

## Checks

- Final gate: the CI run on the last head; its result is added here when it ends.
- Base `cfe0e8e6`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #172, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs, exit 0 each: `python -B gate/run_tests.py project-level` (302 tests) on `e39cb55d`; `elements/common` (317) and `agent-instructions` (53) on `e39cb55d`; `task-cycle` (642, 2 skipped) and `gate` (37) on `9cb6310d` only; `product-guidelines` (14) on `8c797a67`. No agent ran the whole gate.
- `python -B elements/common/foundation_check.py` on `e39cb55d`: exit 0, 0 errors, no listed line.
- `python -B instruction-files/check_instructions.py` on `8c797a67`: exit 0, 0 errors, 0 warnings.
- Own-work check of the author: whether the return of the line reaches a task outside a plan; nothing sent the refining agent there, so a pointer was added.
- No walk through a running product and no screenshot: the change alters instructions to agents and recorded decisions only. No agent tried the new route on a real plan.
- Review count of merges: 46 of 60, no reminder.
- Form check and check of private paths of this description: exit 0.
- No check ran longer than 15 minutes.

## Foundation entries

**WAY-425** — `the cycle's` (row 1, with an added pair of examples): an accepted `ready for cycle` task of a project plan whose document stands on a changed source returns to `to refine` before its cycle starts, on the human's word, given at the change or beforehand with a condition; an orchestrator that sees the change itself asks, with the evidence.

The pair, as the entry holds it:

- complies: task 4 reads ready for cycle, the human says that it returns once task 8 is merged, and after that merge the project orchestrator moves its row to `to refine` with no further question; an orchestrator that sees a merge change what a passage of a ready document stands on asks the human, naming the change and the passage, and leaves the row until the word;
- violates: the project orchestrator moves a ready row back on its own once it has shown that the source changed; it asks the human to close a request that does not exist before it moves the row; it moves back by this way a task whose cycle has started.

**WAY-153** — `the cycle's` (row 2, a sentence added, with an extended pair of examples): the plan-state reader reads no task document's `Status:`; the project orchestrator reads it for each `ready for cycle` row when it reconciles and shows the human a document that is not ready.

The parts added to the pair, as the entry holds them:

- complies: it finds a row reading `ready for cycle` whose task document reads `refining`, shows the human both and does not treat the task as ready;
- violates: the plan-state reader reads the `Status:` lines of task documents; the project orchestrator treats a `ready for cycle` row as ready without reading its document's `Status:`.

## Minor findings

none

## Findings outside the task's scope

1. On the closed-request return the document's status lags behind the line and the row until a refiner's turn. Reviewer's words: "on that route the document's `Status:` stays `ready for cycle` until a refiner's turn sets it to `refining` … For that interval the row reads `to refine`, the line reads \"in refinement\" and the document still reads `ready for cycle`; the new check of step 1 (`SKILL.md:94-96`) reads only rows that read `ready for cycle`, so it does not see this mismatch, and the start of a cycle checks only the document's `Status:`". `project-level/lead/skill/task_return.md:8-10`.

## Course of the cycle

- **Task and sources:** an accepted task whose sources changed returns to refinement by the ordinary route of the plan; an independent task, its document accepted on 2026-12-16 with two settlements.
- **Process pin:** the-way's own repository at `cfe0e8e6`; no move.
- **Spec:** none; every choice was settled by the task document.
- **Route:** one author without a plan: one rule written into a few places.
- **Plan:** none.
- **Choices:** 6 choices of the cycle, rows C1-C6 of the questions table of the record of the cycle.
- **Blocking findings left:** none.
- **Record:** linked after the record is committed.
