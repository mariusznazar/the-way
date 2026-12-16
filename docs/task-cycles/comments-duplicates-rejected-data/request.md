**State: ready** — corrected for your answer to two items of this request; one question under "Fix or let through" waits for your answer.

## What you will see

The way gets three new expectations of the agents that work with it.

- **Comments.** The coding template now requires a rule of what a comment says: why, not what; no history of changes; a decision number never in place of the reason; a function's description only where its name and types do not give its contract. A product with coding guidelines is offered the rule at their next refresh, and the task that adopts it cleans the product's example files too; a later task that names a new example file cleans that one. The way follows the rule itself: its six example scripts and the description of the script that lists decisions are shorter.
- **Repeated code.** An agent that adds code taken over from existing code merges it with its source and with every other repeat it finds, in the same change. "That would change files outside the task" no longer excuses it.
- **Data that a refusal would destroy.** Where a product refuses data and nobody outside the product holds another copy, a decision of the product now has to say whether the data is kept or lost, and data that only today's rules make impossible is not refused without one.

### Underneath

Two new decisions and two widened ones carry the rules. In the code, one small function that two example scripts both held now stands in one place; otherwise only comments and descriptions differ.

## For you to decide

### Needed from you

none

### Fix or let through

1. The correction's search found more repeated code that this change did not add: a small function that shortens a list of problems stands in five scripts, and two example scripts each hold the same few lines for reporting a wrong command. Whoever fixes one has to fix the others. Make a task of it? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

2. A product takes the comment rule under its one decision that adopts the whole coding template, not under a separate decision as for the size limit, because the rule has no threshold to set.
3. A product that adopts the comment rule brings its example files to it in the same task, with no list of files that may stay as they are; the other way would contradict the rule that example files meet it.
4. The review method was left unchanged, so a reviewer of a fix has no sentence that tells them an unmerged repeat is a finding; what a reviewer looks for belongs to a separate task.
5. The way treats its own register of running test runs as data of the new kind, already settled by an earlier decision, so nothing about it changes.
6. The shared function got a small file of its own, not a place in one of the two scripts, and is checked for hostile input like them. Two tests that forbade those scripts to use any other file of the way now allow that one file.
7. A new decision: the coding template requires the comment rule, example files meet it, and a product with guidelines gets it by an ordinary extension. I added a pair of examples that agents will compare later changes with.
8. A new decision: existing comments of the way's code are brought to the rule when a change touches them; example files and the one script description agents are told to read meet it now. It carries an added pair of examples.
9. A widened decision: repeated code taken over by a change is merged in that change, the same way out-of-date statements are already repaired. It carries an added pair of examples.
10. A widened decision: where a refusal would destroy the only copy of data, a product decision says what happens to it. It carries an added pair of examples.
11. One example of the decision on size limits now places the comment rule after the size rule; its meaning is unchanged.
12. The map of the way's parts now lists the new small file among the places that take in outside text.
13. This correction answered your answer to two items, and the cycle judged that the task required what one of them asked to change (the sentence on a newly named example file) and did not require the other (merging the repeated function).

## Cost

About 1 hour 25 minutes of working time; 62.7 million tokens in all, 60.7 million of them read from cache (the cheaper model 36.9 million, the strongest 25.8 million). One round of fixes and one correction, each with its review, and two further reviews that found nothing blocking. The table of stages is in the record linked under Course of the cycle.

## How to merge

Merge with a merge commit, so that the commits stay and the link to the record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: ready** — poprawione po twojej odpowiedzi na dwie pozycje tego PR; na odpowiedź czeka jedno pytanie w „Poprawić albo przepuścić".

## Co zobaczysz

The way dostaje trzy nowe wymagania wobec agentów, którzy z nim pracują.

- **Komentarze.** Szablon wytycznych kodowania wymaga reguły o treści komentarza: dlaczego, nie co; bez historii zmian; numer decyzji nigdy zamiast wyjaśnienia; opis funkcji tylko tam, gdzie jej kontraktu nie widać z nazwy i typów. Produkt, który ma już wytyczne, dostaje propozycję reguły przy odświeżeniu, a zadanie, które ją przyjmuje, czyści też pliki wzorcowe; późniejsze zadanie, które wyznacza nowy wzorzec, czyści także jego. The way sam stosuje regułę: sześć jego skryptów wzorcowych i opis skryptu z listą decyzji są krótsze.
- **Powtórzony kod.** Agent, który dodaje kod przejęty z istniejącego, scala go w tej samej zmianie ze źródłem i z każdym innym znalezionym powtórzeniem. „To zmienia pliki poza zadaniem" już go nie zwalnia.
- **Dane, które odmowa by zniszczyła.** Gdy produkt odrzuca dane, a poza nim nie ma innej kopii, decyzja produktu musi mówić, czy zostają, czy przepadają; dane niemożliwe tylko według dzisiejszych reguł nie są odrzucane bez takiej decyzji.

### Pod spodem

Reguły niosą dwie nowe i dwie poszerzone decyzje. W kodzie jedna mała funkcja, którą miały dwa skrypty wzorcowe, stoi teraz w jednym miejscu; poza tym różnią się tylko komentarze i opisy.

## Do twojej decyzji

### Potrzebne od ciebie

none

### Poprawić albo przepuścić

1. Wyszukiwanie przy korekcie znalazło więcej powtórzonego kodu, którego ta zmiana nie dodała: mała funkcja skracająca listę problemów stoi w pięciu skryptach, a dwa skrypty wzorcowe mają te same kilka linii zgłaszających błędne polecenie. Kto poprawia jedną kopię, musi poprawić pozostałe. Założyć z tego zadanie? (Findings outside the task's scope, 1)

### Akceptujesz przez scalenie

Scalenie akceptuje te pozycje; jeśli któraś ci nie pasuje, powiedz która.

2. Produkt przyjmuje regułę komentarzy w ramach swojej jednej decyzji o całym szablonie kodowania, a nie osobną decyzją jak przy limicie rozmiaru, bo reguła nie ma progu do ustawienia.
3. Produkt przyjmujący regułę doprowadza do niej swoje pliki wzorcowe w tym samym zadaniu, bez listy wyjątków; inna droga przeczyłaby temu, że wzorce spełniają regułę.
4. Metody recenzji nie zmieniono, więc recenzent poprawki nie ma zdania, że niescalone powtórzenie jest uwagą; to, czego szuka recenzent, należy do osobnego zadania.
5. The way traktuje swój rejestr uruchomionych testów jako dane nowego rodzaju, rozstrzygnięte już wcześniejszą decyzją, więc nic się w nim nie zmienia.
6. Wspólna funkcja dostała własny mały plik, a nie miejsce w jednym z dwóch skryptów, i jest sprawdzana na złośliwe dane tak jak one. Dwa testy, które zabraniały tym skryptom używać innych plików the way, dopuszczają teraz ten jeden.
7. Nowa decyzja: szablon kodowania wymaga reguły komentarzy, pliki wzorcowe ją spełniają, a produkt z wytycznymi dostaje ją zwykłym rozszerzeniem. Dodałem parę przykładów, z którymi agenci będą porównywać późniejsze zmiany.
8. Nowa decyzja: istniejące komentarze kodu the way doprowadza się do reguły przy dotknięciu; wzorce i opis skryptu, który agent ma czytać, spełniają ją od razu. Ma dodaną parę przykładów.
9. Poszerzona decyzja: powtórzony kod przejęty przez zmianę scala się w tej zmianie, tą samą drogą, którą naprawia się nieaktualne zdania. Ma dodaną parę przykładów.
10. Poszerzona decyzja: gdy odmowa zniszczyłaby jedyną kopię danych, decyzja produktu mówi, co się z nimi dzieje. Ma dodaną parę przykładów.
11. Jeden przykład w decyzji o limitach rozmiaru wskazuje teraz, że reguła komentarzy stoi po regule rozmiaru; sens bez zmian.
12. Mapa części the way wymienia teraz nowy mały plik wśród miejsc, które przyjmują tekst z zewnątrz.
13. Ta korekta odpowiadała na twoją odpowiedź na dwie pozycje; cykl ocenił, że jednej z nich zadanie wymagało (zdanie o nowym wzorcu), a drugiej nie (scalenie powtórzonej funkcji).

## Koszt

Około 1 godziny 25 minut pracy; 62,7 mln tokenów, z czego 60,7 mln z pamięci podręcznej (tańszy model 36,9 mln, najmocniejszy 25,8 mln). Jedna runda poprawek i jedna korekta, obie z recenzją, oraz dwie dalsze recenzje bez uwag blokujących. Tabela etapów jest w zapisie cyklu, pod „Course of the cycle".

## Jak scalić

Scal commitem scalającym, żeby commity zostały, a odnośnik do zapisu cyklu dalej działał.

</details>

## Technical changes

- **The trim of the comments** (`8cdc7e34`): the six exemplars of the-way's kinds of code and the description at the head of `elements/common/decision_index.py`; docstrings and comments only, checked by comparing the syntax trees without docstrings.
- **The rules** (`2abea855`, `27cb527f`): `### Comments` in the coding template, its skill files and `guidelines/coding.md`; the merge of repeated code in `task-cycle/change/SKILL.md`, `change/fix.md`, `skill/planning.md` and `skill/SKILL.md`; the two sentences on refused data in the testing template, `settle.md`, `audit.md` and `guidelines/testing.md`; the decision log.
- **The fix of the review's findings** (`0267145c`): restores two contracts the trim had dropped from the descriptions of `gate_times.py` and `remove_merged_worktrees.py`, and has a product adopting the comment rule clean its exemplars; the four Minor findings of that review among them.
- **The return step** (`a774f2bf`): the wording of one binding sentence and of two rationales.
- **Correction 1** (`b54aa5eb`, `3c6da583`): the function `cell` moved word for word from `cycle_measures.py` and `gate_times.py` into the new `task-cycle/markdown_cell.py`, added to the trust boundary of `task-cycle` in the part map; two import tests of those scripts now allow that one module; `product-guidelines/coding/kinds.md` brings a newly designated exemplar to the comment rule. The return step after it changed nothing.

## Checks

The full tests have not run yet on the corrected head; CI starts when it is pushed, and its result replaces this line.

- Final gate: the CI run on the request's last head; pending.
- Base `58f27efd`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #170, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs, exit 0 each: the author ran the test directories `agent-instructions`, `task-cycle`, `project-level`, `process-audit`, `product-guidelines`, `elements/common`, `elements/part-map`, `relation-model`, `instruction-files` and `installation`; the reviewer re-ran `agent-instructions`, `product-guidelines`, `relation-model`, `elements/common` and `task-cycle`. `installation` ran before the last wording edits of Markdown files. The first author run of `agent-instructions` failed on the formatter and passed after reformatting.
- Foundation check, instruction-files check and `git diff --check`: exit 0 each.
- Correction 1 on `3c6da583`, exit 0 each: `task-cycle` (642, 2 skipped), `agent-instructions`, `elements/part-map`, `product-guidelines`, `instruction-files`, linter, formatter, foundation and instruction-files checks. The review made `cell` return its input and saw one test of each script fail, and fed `gate_times.py` a hostile line from outside the repository. `process-audit`, `project-level`, `elements/common`, `installation` and `relation-model` were not run for the correction: no file they test changed.
- Own-work check of the author: the exemplars meet the new rule; one docstring repeating its name was found and removed. The review found that the check did not compare the descriptions with the code, which is how two contracts were dropped; the fix restored them.
- Under `python -I` or `-P` the two scripts now fail to import the new module; nothing in the way runs them so.
- Walk: `--help` of the two scripts whose help text changed shows a whole first paragraph.
- No screen changes, so there is no screenshot. No check ran longer than 15 minutes.
- Checks on the copy of the record before the correction, exit 0: `task-cycle/private_paths_check.py` (20 files, 0 listed), `task-cycle/image_files_check.py` (0 listed), `task-cycle/remarks_check.py` (7 reports, nothing missing; also exit 0 on the original), `task-cycle/record_form_check.py` (0 reasons; also exit 0 on the original).
- Form check of this description and check of private paths: exit 0.

## Foundation entries

**WAY-423** (row 1, `the cycle's` for its added pair): The coding template requires a rule `### Comments` that the exemplar of a kind meets; a product adopts it or departs by a decision, and one with guidelines gets it by an ordinary extension.

```
  - complies: the required form of the general file holds `### Comments`; a product adopts it under
    its decision adopting the template; a product that goes without it reads `none —` with the
    decision that gives its reason; a refresh that finds the heading missing proposes the rule, and
    the human's yes makes the task an extension; the exemplar of a kind carries no comment that the
    rule rules out;
  - violates: the template offers the rule as a further rule a product may take up; a product leaves
    the heading out with no decision; a refresh passes over the missing heading in silence.
```

**WAY-424** (row 2, `the cycle's` for its added pair): Existing comments of the-way's code are brought to the rule when a change touches them; the exemplars and the description of the decision index meet it now.

```
  - complies: a change that alters one function of a long script brings the docstring and comments of
    that function to the rule and leaves the others; a change that adds a switch rewrites the
    description at the head of the script to the rule; a new exemplar holds no comment the rule
    rules out;
  - violates: a change leaves in a function it altered a comment that says again what the code says;
    a change of one function rewrites every comment of its file; an exemplar keeps such a comment
    until a change meets it.
```

**WAY-420** (row 3, `the cycle's` for its added pair): Code a change takes over from existing code is merged in the same change with its source and every other repeat found, along the route of stale statements; scope is no excuse and deliberately different code stays apart.

```
  - complies: the one author of a change that adds a command built like two others, each holding the
    same helper for a path, moves the helper into one place and has all three call it, although the
    older commands lie outside the task; the executor of a slice whose new file repeats a function of
    a file outside its *Change* names it, and the orchestrator adds the merge to a later slice; a fix
    merges the helper it repeated; a new check of a kind takes the shape of its exemplar and calls
    the shared helpers;
  - violates: an author keeps a repeated helper because a shared one would change files outside the
    task; merges two readers that differ on purpose; merges two repeats that had drifted without
    naming the difference; passes a repeated helper as part of the shape of a kind whose guidelines
    do not list it.
```

**WAY-235** (rows 4 and 5, `the cycle's` for its added pair): Where a refusal loses the only copy of data, a product decision says whether it is kept or lost, and at such a boundary data impossible by today's rules is not refused without one.

```
  - complies: a game whose loader refuses a saved game that its server alone holds points to a
    decision that the refused save is kept, which covers the screen that would start a new game over
    it; a save that today's rules of the game make impossible is not refused until a decision says
    what becomes of it; an ordinary request over the network gets no sentence on the fate of its data;
  - violates: the server that holds the save is taken for its sender; the refused save is overwritten
    by a new one with no decision; a loader refuses as crafted a save that only the rules of today
    make impossible; the product writes, at each boundary, that the refused data is lost.
```

**WAY-360** (`the cycle's`): one clause of its *Verification* says that `### Comments` and the product's further rules follow the rule of size.

**Part map**, entry `task-cycle` (`the cycle's`): *Trust boundary* gains `task-cycle/markdown_cell.py`.

No invariant test, surface or *Violated* mark changes, and no topical section of the decision log is opened. The two changed import tests cite no invariant.

## Minor findings

1. Two rationales say what was measured but not how; you let it through. Reviewer of the return step: "Both corrections name what was measured and whose measurement it is, but not how." `foundations/decisions.md`, WAY-420 *Rejected* and WAY-423 *Rationale*.
2. The description of the new module names the two scripts that import it, a list that goes out of date. Reviewer of the correction: "The list of callers is a state of the code that goes stale with the next script that imports the module". `task-cycle/markdown_cell.py:4`.
3. A test that promises its script starts no other program does not read the new module; the module starts none today. Reviewer of the correction: "it reads only the AST of `gate_times.py`; code that now runs inside the script from `markdown_cell.py` is not read". `task-cycle/test_gate_times.py:1042-1052`.

## Findings outside the task's scope

1. Repeated code the correction met and did not merge, from its report: "`display`, the same function in `task-cycle/image_files_check.py`, `private_paths_check.py`, `remarks_check.py`, `request_check.py` and in `project-level/plan_state.py`." and "The exemplars `task-cycle/gate_times.py` and `remove_merged_worktrees.py` each hold a `class Parser(argparse.ArgumentParser)` that raises the script's own error."
2. A function of the same purpose and a different behaviour, from the same report: "`task-cycle/cycle_stages.py`, `cell`: the same purpose and a different behaviour (…), so merging it would change what the script writes."

## Course of the cycle

- **Task and sources:** the three weaknesses the audit of one product's code quality showed: comments, repeated code and the fate of refused data; an independent task, accepted on 2026-12-16, on base `58f27efd`.
- **Process pin:** the-way itself at `58f27efd`; no pin moved.
- **Spec:** none; the task settles every open design choice.
- **Route:** one author without a plan, since the change is one family of rules and its reading fits one agent.
- **Plan:** none.
- **Choices:** 5 choices beyond the task's content, with the questions table in the record.
- **Blocking findings left:** none.
- **Corrections:** correction 1, on your [remarks](https://github.com/mariusznazar/the-way/pull/171#issuecomment-7786253024); no reset.
- **Record:** added after the request opens.
