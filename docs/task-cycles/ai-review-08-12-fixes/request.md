**State: ready** — the change is made and reviewed, and no item below waits for your answer.

## What you will see

Two things change in how agents work with the process.

- An agent that changes a count, a name, a list or a path now searches for the old wording of a phrase even where the phrase is broken across two lines. The instruction gives one command for it, the same in the three places that speak of such a search, and says not to use `git grep`, which reads one line at a time. In a product the command does not search the pinned copy of the-way.
- A plan of a large change now points to a row of its table of foundation entries in one way, with the name of the table right before the number, in every field of a slice. A quotation that a slice brings to the new words of an entry takes the entry's own sentence, not the row's summary of it.

### Underneath

Only instruction text changes, in three files. No script and no test changes.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The search command now also says where and how to run it: from the root of the repository, in a POSIX shell such as Git Bash, judging by the matches it prints and not by its exit code. Run from a subfolder it silently misses the rest of the repository, plain Windows PowerShell lacks one of the programs it uses, and its exit code can report a failure while it prints a match. The note of your task said the command also works outside Claude Code's Bash; on your machine it does not in PowerShell. The other way, a second command for PowerShell, was not taken, since one command in all places was what you chose. (Technical changes)

## Cost

About 16 minutes of work of the leading agent and the other agents, without the waits for the full tests. The change was written by Claude Haiku 5.5, reviewed by Claude Opus 5.5 and led by Claude Sonnet 5.5, with 18.3 million tokens, of which 17.7 million were read from a cache. One round of review and fix. The table of stages is in the record of the cycle, linked at the end.

## How to merge

Merge with a merge commit, not a squash and not a rebase: the link to the record of the cycle survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** — zmiana jest zrobiona i sprawdzona przez recenzenta, żaden punkt poniżej nie czeka na Twoją odpowiedź.

## Co zobaczysz

W pracy agentów z procesem zmieniają się dwie rzeczy.

- Agent, który zmienia liczbę, nazwę, listę albo ścieżkę, szuka teraz starego brzmienia frazy także wtedy, gdy fraza jest złamana na dwie linie. Instrukcja podaje do tego jedno polecenie, to samo w trzech miejscach mówiących o takim szukaniu, i każe nie używać `git grep`, który czyta linię po linii. W produkcie polecenie nie przeszukuje przypiętej kopii the-way.
- Plan dużej zmiany odsyła teraz do wiersza swojej tabeli wpisów fundamentu w jeden sposób, z nazwą tabeli tuż przed numerem, w każdym polu kawałka. Cytat, który kawałek dostosowuje do nowych słów wpisu, bierze zdanie samego wpisu, a nie streszczenie z wiersza.

### Pod spodem

Zmienia się wyłącznie tekst instrukcji, w trzech plikach. Żaden skrypt ani test się nie zmienia.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Naprawić czy przepuścić

none

### Akceptujesz przez scalenie

Scalenie akceptuje te punkty; jeśli któryś Ci nie pasuje, napisz który.

1. Polecenie szukania mówi teraz także, gdzie i jak je uruchomić: z korzenia repozytorium, w powłoce POSIX takiej jak Git Bash, a o wyniku decydują wypisane trafienia, nie kod wyjścia. Uruchomione z podkatalogu po cichu pomija resztę repozytorium, w zwykłym Windows PowerShell brakuje jednego z użytych programów, a kod wyjścia potrafi zgłosić porażkę, choć trafienie zostało wypisane. Notatka Twojego zadania mówiła, że polecenie działa też poza Bashem Claude Code; na Twoim komputerze w PowerShellu nie działa. Drugiej drogi, osobnego polecenia dla PowerShella, nie wybrano, bo Twoim wyborem było jedno polecenie we wszystkich miejscach. (Technical changes)

## Koszt

Około 16 minut pracy agenta prowadzącego i pozostałych agentów, bez czekania na pełne testy. Zmianę napisał Claude Haiku 5.5, sprawdził Claude Opus 5.5, prowadził Claude Sonnet 5.5; razem 18,3 mln tokenów, z czego 17,7 mln odczytane z pamięci podręcznej. Jedna runda recenzji i poprawki. Tabela etapów jest w dzienniku cyklu, do którego link stoi na końcu.

## Jak scalić

Scal commitem scalającym, bez squasha i bez rebase'u: tylko wtedy przetrwa link do dziennika cyklu.

</details>

## Technical changes

Agents get a search that finds a phrase wrapped over two lines, and a plan names a row of its table in one form.

- `f4eb26b1`: `task-cycle/change/SKILL.md` (section 1, after the search of WAY-420), `elements/glossary/skill/decide_entry.md` (the list of a word's uses, `git grep -i -w` removed) and `task-cycle/plan/SKILL.md` (*Checks*) give `git ls-files -z -- ':!.the-way' | xargs -0 rg -U`; `task-cycle/plan/SKILL.md` (*Read*) gives the form `Foundation entries, row <n>`, which `task-cycle/handoff_rows_check.py` already reads. The script and its tests are unchanged.
- `2e254178`: the fix of three Minor findings of the review: the three places say to run the command from the repository's root, in a POSIX shell such as Git Bash, and to read the printed matches, not the exit code.

## Checks

The full tests were green before the change; the final run on this request is the one of CI.

- Final gate: the CI run on the last head of this request. Its result is added here when it ends.
- Base `06d828db`: `python -B gate/run_tests.py`, exit 0, 1989 tests in 11 directories, 726 s on the cycle's own system.
- Foundation check `python -B elements/common/foundation_check.py`: exit 0, no listed line.
- Own-work check of the author: a probe product with the-way pinned as `.the-way`; the command found a phrase wrapped over two lines in the product and nothing inside `.the-way`. The reviewer repeated it.
- Own-work check of the fix: from the root the command finds a wrapped phrase; from a subfolder it finds nothing and exits 123.
- Own-work check of the return step: no file of the foundation states the old search rule.
- No user interface changes, so there is no screenshot.
- Working copies left: none. Directories of earlier tasks kept: none.

## Foundation entries

none

## Minor findings

One line of an instruction file became much longer than the rest, which only makes a later diff harder to read.

1. `task-cycle/plan/SKILL.md:191`, found by the review of the fix, in the reviewer's words: "The fix joined two sentences onto one line of 175 characters: "elsewhere. A slice that changes behaviour names the test it starts from. They are the". The file otherwise wraps near 100. This is polish only: no check reads the width and no reader misreads it, but the next diff of that bullet will be harder to read."

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** independent task "the way: poprawki z przeglądu warstwy AI 8.12", accepted 2026-12-08; goal: a search that does not lose a sentence broken over two lines, and one form of reference to a row of the plan's table of foundation entries. Sources: the-way at `06d828db`.
- **Process pin:** `06d828db`, not moved.
- **Spec:** none: the task leaves no open design choice.
- **Route:** one author without a plan, on a class cheaper than the leading agent's: a few sentences in three instruction files.
- **Plan:** none
- **Choices:** one beyond the task's content, item 1 above; the other three answers are in the questions table of the record.
- **Blocking findings left:** none
- **Record:** added after the request opens.
