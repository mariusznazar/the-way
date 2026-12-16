**State: ready** — the change is reviewed and no finding blocks it; two items under "Fix or let through" wait for your answer.

## What you will see

The way gets three new expectations of the agents that work with it.

- **Comments.** The coding template now requires a rule of what a comment says: why, not what; no history of changes; a decision number never in place of the reason; a function's description only where its name and types do not give its contract. A product with coding guidelines is offered the rule at their next refresh, and the task that adopts it cleans the product's example files too. The way follows the rule itself: its six example scripts and the description of the script that lists decisions are shorter.
- **Repeated code.** An agent that adds code taken over from existing code merges it with its source and with every other repeat it finds, in the same change. "That would change files outside the task" no longer excuses it.
- **Data that a refusal would destroy.** Where a product refuses data and nobody outside the product holds another copy, a decision of the product now has to say whether the data is kept or lost, and data that only today's rules make impossible is not refused without one.

### Underneath

Two new decisions and two widened ones carry the rules; the code of the scripts is unchanged, only their comments and descriptions differ.

## For you to decide

### Needed from you

none

### Fix or let through

1. A product that has already adopted the comment rule and later names a new example file for a kind of code may not clean that file's comments, so agents would copy the old style from it until a change touches them.
   - Add one sentence in this request: a short round with its review, undoing it costs nothing.
   - Make a task of it: a later cycle, nothing changes meanwhile.
   - Let it through: the gap stays; it shows only when a product names a new example file.

   I recommend making a task of it, since the case is narrow; its weak point is that the next coding task of a product could hit it first. Do it here, make a task, or let it through? (Minor findings, 1)
2. Two of the way's own example scripts hold the same small function, so a fix to it has to be made twice, and a new script copying either one adds a third copy.
   - Merge it in this request: a short round with its review and some code change, undoing it costs one revert.
   - Make a task of it: a later cycle, the two copies stay meanwhile.
   - Let it through: the copies stay until a change takes one over.

   I recommend making a task of it, since this task changed only their comments; its weak point is that the way then breaks the spirit of its own new rule for a while. Do it here, make a task, or let it through? (Findings outside the task's scope, 1)

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

3. A product takes the comment rule under its one decision that adopts the whole coding template, not under a separate decision as for the size limit, because the rule has no threshold to set.
4. A product that adopts the comment rule brings its example files to it in the same task, with no list of files that may stay as they are; the other way would contradict the rule that example files meet it.
5. The review method was left unchanged, so a reviewer of a fix has no sentence that tells them an unmerged repeat is a finding; what a reviewer looks for belongs to a separate task.
6. The way treats its own register of running test runs as data of the new kind, already settled by an earlier decision, so nothing about it changes.
7. A new decision: the coding template requires the comment rule, example files meet it, and a product with guidelines gets it by an ordinary extension. I added a pair of examples that agents will compare later changes with.
8. A new decision: existing comments of the way's code are brought to the rule when a change touches them; example files and the one script description agents are told to read meet it now. It carries an added pair of examples.
9. A widened decision: repeated code taken over by a change is merged in that change, the same way out-of-date statements are already repaired. It carries an added pair of examples.
10. A widened decision: where a refusal would destroy the only copy of data, a product decision says what happens to it. It carries an added pair of examples.
11. One example of the decision on size limits now places the comment rule after the size rule; its meaning is unchanged.

## Cost

About 1 hour 10 minutes of working time; 38.8 million tokens in all, 37.4 million of them read from cache (the cheaper model 21.5 million, the strongest 17.2 million). One round of fixes with its review, and two further reviews that found nothing blocking. The table of stages is in the record linked under Course of the cycle.

## How to merge

Merge with a merge commit, so that the commits stay and the link to the record keeps working.

<details>
<summary>Po polsku</summary>

**Stan: ready** — zmiana jest zrecenzowana i żadna uwaga jej nie blokuje; na twoją odpowiedź czekają dwie pozycje w „Poprawić albo przepuścić".

## Co zobaczysz

The way dostaje trzy nowe wymagania wobec agentów, którzy z nim pracują.

- **Komentarze.** Szablon wytycznych kodowania wymaga reguły o treści komentarza: dlaczego, nie co; bez historii zmian; numer decyzji nigdy zamiast wyjaśnienia; opis funkcji tylko tam, gdzie jej kontraktu nie widać z nazwy i typów. Produkt, który ma już wytyczne, dostaje propozycję reguły przy odświeżeniu, a zadanie, które ją przyjmuje, czyści też pliki wzorcowe produktu. The way sam stosuje regułę: sześć jego skryptów wzorcowych i opis skryptu z listą decyzji są krótsze.
- **Powtórzony kod.** Agent, który dodaje kod przejęty z istniejącego, scala go w tej samej zmianie ze źródłem i z każdym innym znalezionym powtórzeniem. „To zmienia pliki poza zadaniem" już go nie zwalnia.
- **Dane, które odmowa by zniszczyła.** Gdy produkt odrzuca dane, a poza nim nie ma innej kopii, decyzja produktu musi mówić, czy zostają, czy przepadają; dane niemożliwe tylko według dzisiejszych reguł nie są odrzucane bez takiej decyzji.

### Pod spodem

Reguły niosą dwie nowe i dwie poszerzone decyzje; kod skryptów się nie zmienił, różnią się tylko komentarze i opisy.

## Do twojej decyzji

### Potrzebne od ciebie

none

### Poprawić albo przepuścić

1. Produkt, który przyjął już regułę komentarzy i później wyznaczy nowy plik wzorcowy, może nie wyczyścić jego komentarzy, więc agenci będą kopiować z niego stary styl, dopóki jakaś zmiana ich nie ruszy.
   - Dopisać jedno zdanie w tym PR: krótka runda z recenzją, cofnięcie nic nie kosztuje.
   - Zrobić z tego zadanie: późniejszy cykl, do tego czasu nic się nie zmienia.
   - Przepuścić: luka zostaje; widać ją dopiero, gdy produkt wyznaczy nowy wzorzec.

   Polecam zadanie, bo przypadek jest wąski; słaby punkt: następne zadanie kodowe w produkcie może trafić na to wcześniej. Zrobić tu, założyć zadanie czy przepuścić? (Minor findings, 1)
2. Dwa skrypty wzorcowe the way mają tę samą małą funkcję, więc poprawkę trzeba nanieść dwa razy, a nowy skrypt kopiujący któryś z nich doda trzecią kopię.
   - Scalić w tym PR: krótka runda z recenzją i mała zmiana kodu, cofnięcie to jeden revert.
   - Zrobić z tego zadanie: późniejszy cykl, kopie do tego czasu zostają.
   - Przepuścić: kopie zostają, aż któraś zmiana przejmie ten kod.

   Polecam zadanie, bo to zadanie ruszało tylko komentarze; słaby punkt: the way przez pewien czas łamie ducha własnej nowej reguły. Zrobić tu, założyć zadanie czy przepuścić? (Findings outside the task's scope, 1)

### Akceptujesz przez scalenie

Scalenie akceptuje te pozycje; jeśli któraś ci nie pasuje, powiedz która.

3. Produkt przyjmuje regułę komentarzy w ramach swojej jednej decyzji o całym szablonie kodowania, a nie osobną decyzją jak przy limicie rozmiaru, bo reguła nie ma progu do ustawienia.
4. Produkt przyjmujący regułę doprowadza do niej swoje pliki wzorcowe w tym samym zadaniu, bez listy wyjątków; inna droga przeczyłaby temu, że wzorce spełniają regułę.
5. Metody recenzji nie zmieniono, więc recenzent poprawki nie ma zdania, że niescalone powtórzenie jest uwagą; to, czego szuka recenzent, należy do osobnego zadania.
6. The way traktuje swój rejestr uruchomionych testów jako dane nowego rodzaju, rozstrzygnięte już wcześniejszą decyzją, więc nic się w nim nie zmienia.
7. Nowa decyzja: szablon kodowania wymaga reguły komentarzy, pliki wzorcowe ją spełniają, a produkt z wytycznymi dostaje ją zwykłym rozszerzeniem. Dodałem parę przykładów, z którymi agenci będą porównywać późniejsze zmiany.
8. Nowa decyzja: istniejące komentarze kodu the way doprowadza się do reguły przy dotknięciu; wzorce i opis skryptu, który agent ma czytać, spełniają ją od razu. Ma dodaną parę przykładów.
9. Poszerzona decyzja: powtórzony kod przejęty przez zmianę scala się w tej zmianie, tą samą drogą, którą naprawia się nieaktualne zdania. Ma dodaną parę przykładów.
10. Poszerzona decyzja: gdy odmowa zniszczyłaby jedyną kopię danych, decyzja produktu mówi, co się z nimi dzieje. Ma dodaną parę przykładów.
11. Jeden przykład w decyzji o limitach rozmiaru wskazuje teraz, że reguła komentarzy stoi po regule rozmiaru; sens bez zmian.

## Koszt

Około 1 godziny 10 minut pracy; 38,8 mln tokenów, z czego 37,4 mln z pamięci podręcznej (tańszy model 21,5 mln, najmocniejszy 17,2 mln). Jedna runda poprawek z recenzją i dwie dalsze recenzje bez uwag blokujących. Tabela etapów jest w zapisie cyklu, pod „Course of the cycle".

## Jak scalić

Scal commitem scalającym, żeby commity zostały, a odnośnik do zapisu cyklu dalej działał.

</details>

## Technical changes

- **The trim of the comments** (`8cdc7e34`): the six exemplars of the-way's kinds of code and the description at the head of `elements/common/decision_index.py`; docstrings and comments only, checked by comparing the syntax trees without docstrings.
- **The rules** (`2abea855`, `27cb527f`): `### Comments` in the coding template, its skill files and `guidelines/coding.md`; the merge of repeated code in `task-cycle/change/SKILL.md`, `change/fix.md`, `skill/planning.md` and `skill/SKILL.md`; the two sentences on refused data in the testing template, `settle.md`, `audit.md` and `guidelines/testing.md`; the decision log.
- **The fix of the review's findings** (`0267145c`): restores two contracts the trim had dropped from the descriptions of `gate_times.py` and `remove_merged_worktrees.py`, and has a product adopting the comment rule clean its exemplars; the four Minor findings of that review among them.
- **The return step** (`a774f2bf`): the wording of one binding sentence and of two rationales.

## Checks

The full tests have not run yet on this request; CI starts when it opens, and its result replaces this line.

- Final gate: the CI run on the request's last head; pending.
- Base `58f27efd`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #170, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs, exit 0 each: the author ran the test directories `agent-instructions`, `task-cycle`, `project-level`, `process-audit`, `product-guidelines`, `elements/common`, `elements/part-map`, `relation-model`, `instruction-files` and `installation`; the reviewer re-ran `agent-instructions`, `product-guidelines`, `relation-model`, `elements/common` and `task-cycle`. `installation` ran before the last wording edits of Markdown files. The first author run of `agent-instructions` failed on the formatter and passed after reformatting.
- Foundation check, instruction-files check and `git diff --check`: exit 0 each.
- Own-work check of the author: the exemplars meet the new rule; one docstring repeating its name was found and removed. The review found that the check did not compare the descriptions with the code, which is how two contracts were dropped; the fix restored them.
- Walk: `--help` of the two scripts whose help text changed shows a whole first paragraph.
- No screen changes, so there is no screenshot. No check ran longer than 15 minutes.
- Form check and check of private paths of this description: exit 0.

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

No invariant test, surface or *Violated* mark changes, and no topical section of the decision log is opened.

## Minor findings

1. A product that already adopted the comment rule and designates a new exemplar may not clean it. Reviewer of the fix: "The clause "an exemplar the task designates under that rule is brought to it too" stands inside the item "where the task settles the rule of comments". On the route of one kind, a task takes from these items only "what concerns that kind" …, so it may not take the clause; `kinds.md`, which leads that designation, has no word on comments." `product-guidelines/coding/task_document.md:27-28`.
2. Two rationales say what was measured but not how; no reader is misled. Reviewer of the return step: "`elements/decisions/template.md:62-66` asks that the prose give "what was measured and under which conditions". Both corrections name what was measured and whose measurement it is, but not how." `foundations/decisions.md`, WAY-420 *Rejected* and WAY-423 *Rationale*.

## Findings outside the task's scope

1. Two exemplars hold the same function. Reviewer of the whole change: "`task-cycle/cycle_measures.py` `cell` and `task-cycle/gate_times.py` `cell` … The two exemplars hold the same function body (control characters to spaces, whitespace joined, `|` to `/`); this change edited both docstrings side by side. … WAY-420 reaches only code a change takes over, so this change owes nothing here."

## Course of the cycle

- **Task and sources:** the three weaknesses the audit of one product's code quality showed: comments, repeated code and the fate of refused data; an independent task, accepted on 2026-12-16, on base `58f27efd`.
- **Process pin:** the-way itself at `58f27efd`; no pin moved.
- **Spec:** none; the task settles every open design choice.
- **Route:** one author without a plan, since the change is one family of rules and its reading fits one agent.
- **Plan:** none.
- **Choices:** 4 choices beyond the task's content, with the questions table in the record.
- **Blocking findings left:** none.
- **Record:** added after the request opens.
