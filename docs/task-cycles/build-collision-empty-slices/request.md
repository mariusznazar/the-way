**State: ready** — the change is reviewed and nothing below waits for your answer.

## What you will see

The agent that leads a task is now told not to let anything build in the task's working directory while something else builds or runs tests there. It waits for the first agent to return, or the new agent builds in a copy of its own. This should stop tests from failing on good code because a build replaced their files.

In a task without a plan, the record of the run now keeps the empty table of slices with its header. The script that checks for unread material stops with an error when that table is missing.

### Underneath

Two short pieces of text in the instructions of the task cycle. No script and no test changed.

## For you to decide

none

## Cost

About 8 minutes of work. The strongest model reviewed the change, a smaller one wrote it and a middle one led the run. About 7.3 million tokens in all, most of them read from the cache. One review round with no fix. The table of stages is linked once the record is added.

## How to merge

Merge with a merge commit, so that the link to the record of this run keeps working.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — zmiana przeszła recenzję i nic poniżej nie czeka na Twoją odpowiedź.

## Co zobaczysz

Agent prowadzący zadanie ma teraz zapisane, żeby nie pozwalać na budowanie w katalogu roboczym zadania, gdy ktoś inny tam buduje albo uruchamia testy. Czeka wtedy na powrót pierwszego agenta albo nowy agent buduje we własnej kopii. Dzięki temu testy nie powinny padać przy dobrym kodzie tylko dlatego, że budowanie podmieniło im pliki.

W zadaniu bez planu zapis przebiegu zachowuje teraz pustą tabelę kawałków razem z nagłówkiem. Skrypt sprawdzający nieprzeczytane materiały kończy się błędem, gdy tej tabeli brakuje.

### Pod spodem

Dwa krótkie teksty w instrukcjach cyklu zadania. Żaden skrypt ani test się nie zmienił.

## Do Twojej decyzji

none

## Koszt

Około 8 minut pracy. Recenzję zrobił najmocniejszy model, zmianę napisał mniejszy, a przebieg prowadził pośredni. Łącznie około 7,3 mln tokenów, w większości odczytanych z pamięci podręcznej. Jedna runda recenzji bez poprawek. Link do tabeli etapów pojawi się po dodaniu zapisu.

## Jak scalić

Scal zwykłym commitem scalającym, żeby link do zapisu przebiegu działał dalej.

</details>

## Technical changes

The build rule is a paragraph of its own in `task-cycle/skill/SKILL.md`, under *Working copies*, after the first paragraph. The first paragraph is unchanged, since every handoff copies it word for word. The sentence about the empty table stands in the *Slices* section of `task-cycle/record_template.md`. Both texts are the ones the task gives, in commit `7d695928`.

## Checks

- The final gate is the CI run on the last head of this request. Its result is added here once the run ends.
- The tests of the task cycle ran on the change on the author's system: `python -B gate/run_tests.py --jobs 2 task-cycle`, exit 0, 682 tests, 2 skipped.
- The review checked the template's new sentence against the script with a probe: exit 0 with the header alone, exit 2 without the section.
- The instruction file check of the review: `python -B instruction-files/check_instructions.py`, exit 0.
- Own-work check of the author: both texts stand word for word in the places the task names, and the first paragraph of *Working copies* is unchanged.
- Form check of this description and check of private paths on it: both exit 0.
- Checks of the record and of its copy: added with the link to the record.

## Foundation entries

none

## Minor findings

none

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** two small fixes of the task cycle, an independent task. Its texts were accepted on 2027-01-02, and the places were checked on `foundations` at `bbcd3b94`.
- **Process pin:** `bbcd3b94`, not moved.
- **Spec:** none, since the task gives both texts and leaves no open design choice.
- **Route:** one author without a plan, since the change is two short texts in two files.
- **Plan:** none.
- **Choices:** none beyond the task.
- **Blocking findings left:** none.
- **Record:** added after the request opens.
