**State: ready** — no item waits for your answer; what stands below you accept by merging.

## What you will see

The guidance that the-way pastes into a product's instructions for agents now says who runs all the tests before a merge. Where the automatic test run of the hosting service starts on the merge request, that run is the full run, and nobody has to repeat it on your computer. Where it does not start, the agent making the change runs the tests. Where it gives no result within 30 minutes, the agent runs them and says so.

### Underneath

The text the installer writes, its description and its tests changed, and the decision about how checks are run now states the same rule. A product gets it when it next moves to a newer version of the-way.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The new text also names a fourth case of no result, the hosting service not answering, beside the three your task text listed, so that it matches the rule the task cycle already has. Leaving it out would give two different rules.
2. Two sentences differ slightly from your wording: "Then no full run is required ..." and "Where that CI run gives no result ...". As written in the task, the first read as covering a merge made without a request, and the second did not say what "it" was. The advisor of the day agreed on your behalf; you have not confirmed it.
3. One more sentence of the guidance was reworded, from "While it has none" to "While this repository has no CI file", since after the new sentences "it" pointed at the wrong thing.
4. The decision gained one sentence that your task did not ask for: inside a task cycle it is the orchestrator, the agent leading the cycle, that runs the tests when the automatic run does not start or gives no result. It only repeats what the cycle already does; without it the decision could be read as telling the author of a change to run them.
5. The test of the pasted text is now tied to the three sentences of the new rule, so changing one of them without the other fails the tests.

## Cost

About 46 minutes of work and 12.6 million tokens, most of them read from cache, with Sonnet 5.6 and, for the reviews, Opus 5.6. One round of small fixes and its review. The table of stages is in the record.

## How to merge

Merge with a merge commit, which keeps the commits; the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — nic nie czeka na Twoją odpowiedź; to, co niżej, przyjmujesz przez scalenie.

## Co zobaczysz

Instrukcja, którą the-way wkleja produktowi dla agentów, mówi teraz, kto puszcza wszystkie testy przed scaleniem. Gdzie na prośbie o scalenie rusza automatyczny przebieg testów po stronie hostingu, to on jest pełnym przebiegiem i nikt nie musi go powtarzać na Twoim komputerze. Gdzie nie rusza, testy puszcza agent, który robi zmianę. Gdzie przez 30 minut nie daje wyniku, agent puszcza je sam i to mówi.

### Pod spodem

Zmienił się tekst, który wpisuje instalator, jego opis i testy, a decyzja o tym, jak uruchamia się sprawdzenia, mówi to samo. Produkt dostanie zmianę, gdy przejdzie na nowszą wersję the-way.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

none

### Przyjmujesz przez scalenie

Scalenie przyjmuje te punkty; jeśli któryś Ci nie odpowiada, napisz który.

1. Nowy tekst wymienia też czwarty przypadek braku wyniku, gdy hosting nie odpowiada, obok trzech z tekstu Twojego zadania, żeby zgadzał się z regułą, którą cykl zadania już ma. Bez niego byłyby dwie różne reguły.
2. Dwa zdania różnią się trochę od Twojego brzmienia: „Then no full run is required ...” i „Where that CI run gives no result ...”. W brzmieniu z zadania pierwsze czytało się tak, jakby obejmowało też scalenie bez prośby, a drugie nie mówiło, czym jest „it”. Doradca dnia zgodził się w Twoim imieniu; Twojego potwierdzenia nie ma.
3. Jeszcze jedno zdanie instrukcji jest przeredagowane, z „While it has none” na „While this repository has no CI file”, bo po nowych zdaniach „it” wskazywało nie to.
4. Decyzja dostała jedno zdanie, o które zadanie nie prosiło: w cyklu zadania testy, gdy automatyczny przebieg nie rusza albo nie daje wyniku, puszcza orkiestrator, czyli agent prowadzący cykl. To powtórzenie tego, co cykl już robi; bez niego decyzję dało się czytać jako polecenie dla autora zmiany.
5. Test wklejanego tekstu jest teraz powiązany z trzema zdaniami nowej reguły, więc zmiana jednego bez drugiego zapala testy na czerwono.

## Koszt

Około 46 minut pracy i 12,6 mln tokenów, w większości z pamięci podręcznej, na Sonnet 5.6 i, przy przeglądach, na Opus 5.6. Jedna runda drobnych poprawek i jej przegląd. Tabela etapów jest w rekordzie cyklu.

## Jak scalić

Scal commitem scalającym, który zachowuje commity; tylko wtedy przetrwa odnośnik do rekordu.

</details>

## Technical changes

- The installer's text, `installation/install.py` (`product_guidance`), its row in `installation/README.md`, and the expected texts in `installation/test_install.py` and `installation/test_styleguide_installation.py` (commit `b04e0087`).
- WAY-16 gained the rule on the full run before a merge (commit `b04e0087`).
- The fix of the two Minor findings of the review of the whole change: two sentences of the block and one paragraph of WAY-16 (commit `14f71f9a`).

## Checks

- Final gate: the CI run on the last head of this request; its result is added here once it ends. No full run was made on the author's machine, as asked.
- Focused runs at `b04e0087`: the `installation`, `elements/common`, `agent-instructions`, `instruction-files` and `product-guidelines` directories, exit 0. At `14f71f9a`: `installation`, `agent-instructions` and `python -B elements/common/foundation_check.py`, exit 0.
- Reviews: the whole change `PASS b04e0087`, the fix `PASS 14f71f9a`, a further reading of eleven decisions the first review had not read whole `PASS 14f71f9a`.
- Own-work checks: the three texts of the task were searched for in the block (two found word for word, the third differs by the added case); the diff of the fix only adds "Then" and replaces "it"; every binding part of the decision is tied to a test or named as unchecked.
- Checks on the description and the record: added with the link to the record.

## Foundation entries

- WAY-16, marked `the cycle's` (rows 1 and 2 of the task, and one sentence the cycle added): where CI runs on a merge request, its run is the full run before the merge; where it does not run, or gives no result in 30 minutes, whoever makes the change runs the command; in a task cycle the orchestrator does (WAY-160). Unchecked: which agent of a task cycle runs the command.
- The test `test_guidance_names_no_commit_and_covers_the_product_rules` now holds three sentences of WAY-16 by `decision:` lines.

## Minor findings

- One sentence of the installer's description is long: in `installation/README.md`, table "Files in the product", row `AGENTS.md`, the sentence that starts "Where the repository has a CI file" carries a condition and three statements (WAY-433). Found by the further reading after the one fix round; the meaning is clear.

## Findings outside the task's scope

- A test builds its "earlier" block as a mixture of old and new text, which no earlier version wrote: `installation/test_styleguide_installation.py:176`. It was so before the change and the test only needs a block that differs.

## Course of the cycle

- **Task and sources:** an independent task of the backlog, accepted 2026-12-29: the pasted guidance names the CI run as the full run before a merge.
- **Process pin:** the-way itself at `9614d4fd`.
- **Spec:** none; the task left no open design choice.
- **Route:** one author without a plan; the change fits one agent.
- **Plan:** none.
- **Choices:** four, in the questions table of the record.
- **Blocking findings left:** none
- **Record:** added below.
