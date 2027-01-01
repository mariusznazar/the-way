**State: ready** — one question under *Fix or let through* waits for your answer.

## What you will see

When a fact changes while a large task is being made, such as a version number or a command, the session that leads the task now corrects the text of the unfinished piece of the plan before it hands that piece to an agent. It no longer leaves the old words and adds a note beside them that they no longer hold. Tasks without a plan work as before.

### Underneath

One new paragraph in the instructions that the leading session follows when a task has a plan.

## For you to decide

### Needed from you

none

### Fix or let through

1. An agent gets, beside its piece of the plan, passages copied from the task document or from the design document written before the plan. When a fact changes, these passages can still state the old value, and the new rule does not cover them, so the agent that makes or reviews that piece may have to guess which value holds. You, or anyone working with the process, would meet this in a long task whose facts change. The ways: widen the rule to those passages in this request, which costs one correction with its review and needs a wording for documents that the session does not edit today, and undoing it later costs one small change; make a task of it, which costs a later refinement, and undoing it costs nothing; or let it through, which costs nothing now and may show up as a contradiction in a later long task, and undoing it costs nothing. I recommend letting it through, since both known cases concerned the plan itself. The weak point: the same kind of contradiction stays possible through another source. Widen it in this request, make a task of it, or let it through? (Findings outside the task's scope, 2)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. The words "and its *Goal*" were added to the wording you accepted; the day's advisor, an agent that answered in your name, accepted them. Without them, a session reading "never what the slice makes" strictly could leave an old number in the sentence that says what a piece of the plan is to achieve.
3. A last sentence that gives the reason of the rule was added the same way, by the day's advisor in your name: "The slice's agent does not open the plan, and two accounts of one fact in its handoff leave it to guess which holds." Without it, the cycle would have had to write its own reason.

## Cost

About 6 minutes of work of the agents and the leading session, and about 7.3 million tokens, of which 6.9 million were read from a cache. The change was written by a small model, reviewed once by the strongest one, and needed no fix.

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record of the cycle stays valid.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — jedno pytanie w części „Napraw albo przepuść” czeka na Twoją odpowiedź.

## Co zobaczysz

Gdy w trakcie dużego zadania zmieni się jakiś fakt, np. numer wersji albo komenda, sesja prowadząca poprawia teraz tekst niezrobionego jeszcze kawałka planu, zanim przekaże go agentowi. Nie zostawia już starych słów z dopiskiem obok, że nie obowiązują. Zadania bez planu działają jak dotąd.

### Pod spodem

Jeden nowy akapit w instrukcji, według której sesja prowadząca pracuje nad zadaniem z planem.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Napraw albo przepuść

1. Agent dostaje obok swojego kawałka planu fragmenty skopiowane z opisu zadania albo z dokumentu projektowego napisanego przed planem. Gdy zmieni się fakt, te fragmenty mogą dalej podawać starą wartość, a nowa reguła ich nie obejmuje, więc agent piszący albo recenzujący kawałek może musieć zgadywać, która wartość obowiązuje. Odczujesz to Ty albo inna osoba pracująca z procesem w długim zadaniu, w którym zmieniają się ustalenia. Drogi: rozszerzyć regułę na te fragmenty w tym pull requeście, co kosztuje jedną poprawkę z recenzją i wymaga brzmienia dla dokumentów, których sesja dziś nie edytuje, a cofnięcie to jedna mała zmiana; założyć z tego zadanie, co kosztuje późniejsze doprecyzowanie, a cofnięcie nic; przepuścić, co dziś nie kosztuje nic i może wyjść jako sprzeczność w którymś długim zadaniu, a cofnięcie nic. Rekomenduję przepuścić, bo oba znane przypadki dotyczyły samego planu. Słaby punkt: ten sam rodzaj sprzeczności nadal może przyjść z innego źródła. Rozszerzyć teraz, założyć zadanie czy przepuścić?

### Akceptujesz scaleniem

Scalając, akceptujesz te punkty; jeśli któryś Ci nie pasuje, napisz który.

2. Do przyjętego przez Ciebie brzmienia doszły słowa „and its *Goal*” (czyli poprawiany jest też cel kawałka); przyjął je w Twoim imieniu doradca dnia, czyli agent odpowiadający za Ciebie. Bez nich sesja czytająca dosłownie „nigdy tego, co kawałek ma zrobić” mogłaby zostawić stary numer w zdaniu o celu kawałka.
3. Tak samo doszło ostatnie zdanie z powodem reguły, przyjęte przez doradcę dnia w Twoim imieniu: „The slice's agent does not open the plan, and two accounts of one fact in its handoff leave it to guess which holds.” (agent kawałka nie otwiera planu, więc przy dwóch wersjach jednego faktu może tylko zgadywać). Bez niego cykl musiałby dopisać własne uzasadnienie.

## Koszt

Około 6 minut pracy agentów i sesji prowadzącej oraz około 7,3 mln tokenów, z czego 6,9 mln odczytanych z pamięci podręcznej. Zmianę napisał mały model, raz zrecenzował najmocniejszy, poprawek nie było.

## Jak scalić

Scal zwykłym merge commitem, który zachowuje commity, żeby link do zapisu cyklu pozostał ważny.

</details>

## Technical changes

The session that leads a task with a plan now corrects the plan before it copies a changed fact into a handoff. Commit `af1664d3` adds one paragraph, 7 lines of text, to `task-cycle/skill/planning.md`, section "A slice's handoff". The review asked for no fix.

## Checks

- **Final gate:** the CI run on the last head of this request. The cycle ran no full gate of its own.
- **Checks of the reviewer**, each exit 0: `python -B instruction-files/check_instructions.py .`, `python -B task-cycle/tracked_private_paths_check.py tracked-file-private-paths`, `python -B task-cycle/change_file_sizes.py a9321276 af1664d3`, `git diff --check a9321276..af1664d3`. A comparison of the paragraph with the task's wording gave one match.
- **Own-work check of the author:** the wording matches, and a search found no place that states the opposite. No test file names the changed file, so no focused test ran.
- No walk through a running product is due in the-way, and no script changed.

## Foundation entries

none

## Minor findings

none

## Findings outside the task's scope

1. The new paragraph packs several thoughts into single sentences, against the rule of the-way's prose guidelines that gives each thought a sentence of its own. The reviewer found no reading that would make a session act wrongly. The task fixes the wording word for word. Reviewer's words: "The first sentence of the new paragraph holds a condition and two actions (correct the section before the handoff; record the change in *Events*), and the last sentence joins two thoughts with \"and\"." Place: `task-cycle/skill/planning.md:88-90` and `:92-94`. Grade: Minor.
2. A changed fact can also stand in a passage that the handoff copies beside the piece of the plan, and the new rule does not reach it. Reviewer's words, under what the review declined to judge: "A fact that changed may also stand in a passage of the frozen task or the spec that the handoff copies beside the slice's section; the new rule covers the section of the plan alone." The reviewer names no place in the code.
3. A task without a plan gets no such rule. The task excludes it. Reviewer's words: "The same need in a change without a plan. The task's *Out of scope* excludes it." No place in the code.

## Po co to

- **How it is today:** a large task has a plan split into pieces, and each agent gets a copy of its piece. When a fact changes during the work, the leading session sometimes leaves the old sentence in the plan and writes beside it that it no longer holds.
- **Who feels it:** the agents that write and review code in long tasks, who have to guess which version holds.
- **If nothing changes:** contradictions come back, mostly when several tasks run at once.

## Course of the cycle

- **Task and sources:** the session that leads a cycle corrects the plan when a settled fact changes; an independent task, approved 2027-01-01, made on `foundations` at `a9321276`.
- **Process pin:** none, the change is to the-way itself.
- **Spec:** none, the task gives the accepted wording and its place.
- **Route:** one author without a plan, for one paragraph in one file.
- **Plan:** none.
- **Choices:** 1, the fast-forward of a checkout that held an untracked file.
- **Blocking findings left:** none.
- **Record:** added after the request opens.
