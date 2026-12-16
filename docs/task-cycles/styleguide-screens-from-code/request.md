**State: ready** — corrected for your remarks; nothing below waits for your answer.

## What you will see

A product's styleguide stops growing with every screen. A screen that is not built yet is described as before: what the user sees, what it is built from, its states and messages. The change that finishes the screen replaces that description with a short section: the decisions the screen carries out, the screen's file with what to look for in it, and the few rules of that screen that nothing else states, each with its reason. A rule that a second screen needs moves to the general rules. The code is a pattern to compare with, not a specification.

A decision that answers a question for the whole product no longer collects a sentence for each screen that applies it; only a departure is written, as a decision of its own.

When a sentence does not fit a decision within its length limits, the agent moves a part that can change on its own into a new decision, instead of cutting the meaning of other sentences or moving binding sentences where they do not bind. It asks you only when nothing can be split off, and you see the new decision at the merge.

A product gets these rules when it moves to this version of the-way. Its existing styleguide changes only when it is written or refreshed again from the new form.

### Underneath

One new decision and two extended ones, the forms of the styleguide and of a decision, and the steps of the task cycle that write decisions and describe a request. Only texts that agents read change; no code.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. The rule about a built screen's section is a required rule of every product's styleguide, so the agent who finishes a screen reads it in the product's own file. The review found that without it the rule reached only the agents who write styleguides. The other way, a line in each screen's description, would disappear together with the description when the screen is finished.
2. When a part of a decision is moved into a new one, its reasons and rejected options move with it. Otherwise they would stay behind in the old entry and the new one would read that nobody knows what was weighed.
3. New decision: a screen's section of a styleguide describes the screen until the code holds it whole, and the finishing change turns it into a pointer to the code with the screen's own rules. The cycle added an example that follows it and one that breaks it, which agents will compare later changes with (Foundation entries, 1).
4. Added to an existing decision: a decision for the whole product or a whole part of it does not say how one place applies it; a departure is a decision of its own. The cycle added a pair of examples here too (Foundation entries, 2).
5. Added to an existing decision: what an agent does when a sentence does not fit. The cycle added a pair of examples here too (Foundation entries, 3).
6. A row of a task's table of settlements that does not fit its decision is written as a new decision without stopping the cycle, and you see it at the merge although you accepted the row with the task. This takes precedence over two earlier rules: the one that stops the cycle for such a row, and the one that treats a row as accepted with the task. What you accepted gives this outcome: „tak — cykl zapisuje taki wiersz jako nową decyzję wydzieloną […], a człowiek widzi ją przy scaleniu”.
7. This correction answered your remark, and the cycle judged that the task or the foundation required what the remark asked to change: the form of a decision no longer says that such a row needs no acceptance at the merge. The same exception was added to one more place that repeated the old rule.

## Cost

About 37 minutes of agents' work, 24 of them beyond waiting for commands. The orchestrator and the author worked on Claude Sonnet 5.5, the reviewers on Claude Opus 5.5. About 31 million tokens in all, 30 million of them read from cache. One round of fixes after the review of the whole change, one review of the closing step, and one correction for your remarks with its review. The table of stages is [in the cycle record](https://github.com/mariusznazar/the-way/blob/795083a0/docs/task-cycles/styleguide-screens-from-code/stages.md).

## How to merge

Merge with a merge commit, which keeps the commits, so that the link to the record of the cycle survives.

<details>
<summary>Po polsku</summary>

**Stan: gotowe do przeglądu** — poprawione po Twoich uwagach; nic poniżej nie czeka na odpowiedź.

## Co zobaczysz

Przewodnik stylu produktu przestaje rosnąć z każdym ekranem. Ekran, którego jeszcze nie zbudowano, jest opisany jak dotąd: co widzi użytkownik, z czego ekran się składa, jakie ma stany i komunikaty. Zmiana, która kończy ekran, zastępuje ten opis krótką sekcją: decyzje, które ekran realizuje, plik ekranu z tym, czego w nim szukać, i kilka reguł tego ekranu, których nie mówi nic innego, każda z powodem. Reguła potrzebna drugiemu ekranowi przechodzi do reguł ogólnych. Kod jest wzorcem do porównania, a nie specyfikacją.

Decyzja odpowiadająca na pytanie całego produktu nie zbiera już zdania o każdym ekranie, który ją stosuje; zapisuje się tylko odstępstwo, jako osobną decyzję.

Gdy zdanie nie mieści się w decyzji w limitach długości, agent przenosi część, która może się zmieniać sama, do nowej decyzji, zamiast ścinać sens innych zdań albo przenosić zdania wiążące tam, gdzie nie wiążą. Pyta Cię tylko wtedy, gdy nie ma czego wydzielić, a nową decyzję widzisz przy scaleniu.

Produkt dostaje te zasady, gdy przejdzie na tę wersję the way. Jego obecny przewodnik zmieni się dopiero, gdy zostanie napisany albo odświeżony według nowej postaci.

### Pod spodem

Jedna nowa decyzja i dwie rozszerzone, postać przewodnika stylu i postać decyzji oraz te kroki cyklu zadania, w których agent pisze decyzje i opis pull requesta. Zmieniają się tylko teksty czytane przez agentów, kodu nie ma.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

none

### Przyjmujesz przez scalenie

Scalenie oznacza przyjęcie tych pozycji; jeśli któraś Ci nie pasuje, napisz która.

1. Reguła o sekcji zbudowanego ekranu jest wymaganą regułą każdego przewodnika stylu, więc agent kończący ekran czyta ją w pliku samego produktu. Przegląd wykazał, że bez tego docierała tylko do agentów piszących przewodnik. Druga droga, linijka w opisie każdego ekranu, znikałaby razem z opisem po zbudowaniu ekranu.
2. Gdy część decyzji przechodzi do nowej, przechodzą z nią jej uzasadnienie i odrzucone warianty. Inaczej zostałyby w starym wpisie, a nowy mówiłby, że nie wiadomo, co rozważano.
3. Nowa decyzja: sekcja ekranu w przewodniku opisuje ekran, dopóki kod nie ma go w całości, a zmiana, która go kończy, zamienia ją na odesłanie do kodu z regułami własnymi ekranu. Cykl dopisał przykład zgodny i przykład łamiący, z którymi agenci będą porównywać późniejsze zmiany (Foundation entries, 1).
4. Dopisek do istniejącej decyzji: decyzja dla całego produktu albo całej jego części nie mówi, jak stosuje ją jedno miejsce; odstępstwo to osobna decyzja. Tu też cykl dodał parę przykładów (Foundation entries, 2).
5. Dopisek do istniejącej decyzji: co robi agent, gdy zdanie się nie mieści. Tu też cykl dodał parę przykładów (Foundation entries, 3).
6. Wiersz tabeli ustaleń zadania, który nie mieści się w swojej decyzji, jest zapisywany jako nowa decyzja bez zatrzymywania cyklu, a Ty widzisz ją przy scaleniu, choć wiersz był przyjęty razem z zadaniem. Ma to pierwszeństwo przed dwiema wcześniejszymi zasadami: tą, która przy takim wierszu zatrzymuje cykl, i tą, która uznaje wiersz za przyjęty z zadaniem. Ten wynik daje Twoje zatwierdzone zdanie: „tak — cykl zapisuje taki wiersz jako nową decyzję wydzieloną […], a człowiek widzi ją przy scaleniu”.
7. Ta poprawka odpowiada na Twoją uwagę, a cykl ocenił, że zadanie albo fundament wymagały tego, o co prosiłeś: postać decyzji nie mówi już, że taki wiersz nie wymaga przyjęcia przy scaleniu. Ten sam wyjątek dostało jeszcze jedno miejsce, które powtarzało starą zasadę.

## Koszt

Około 37 minut pracy agentów, z tego 24 poza czekaniem na polecenia. Agent prowadzący i autor pracowali na Claude Sonnet 5.5, recenzenci na Claude Opus 5.5. Łącznie około 31 milionów tokenów, z tego 30 milionów odczytane z cache. Jedna runda poprawek po przeglądzie całej zmiany jeden przegląd kroku domykającego oraz jedna poprawka po Twoich uwagach z jej przeglądem. Tabela etapów jest [w zapisie cyklu](https://github.com/mariusznazar/the-way/blob/795083a0/docs/task-cycles/styleguide-screens-from-code/stages.md).

## Jak scalić

Zwykłym commitem scalającym, który zachowuje commity, żeby link do zapisu cyklu nie przestał działać.

</details>

## Technical changes

- **`ca72e7ad`, the change.** `product-guidelines/styleguide/starting_rules.md` limits a screen's description to a screen the code does not yet hold whole; the styleguide template gives the two forms of a screen's section; the decisions template and `task-cycle/skill/foundation_step.md` give the rule on general decisions and on a sentence that does not fit; WAY-422 is added and WAY-19 and WAY-05 are extended.
- **`2efea09d`, the fix after the review of the whole change.** The required rule *Sections of screens* in the styleguide form; `foundation_step.md` restates the split faithfully; `task-cycle/skill/request_template.md` lists a split-off decision among the entries put before the human; reasons and rejected ways move with a split part; two *Rejected* options state their source correctly.
- **`71980912`, the return step.** WAY-05 records that it prevails over WAY-114 for a row written as a split-off decision; the decisions template gives the reason for moving reasons with a part.
- **`1d845781`, correction 1.** `elements/decisions/template.md` gives its restatement of WAY-114 the exception WAY-05 carries, and `elements/common/way_of_working.md` step 4.2 the same.

## Checks

The final gate is the CI run on the last head of this request; its result is added here when it ends.

- Base `1bc75435`: no run of the cycle's own. The base is a merge commit whose tree equals the tree of its second parent, so the list of tests failing before the change was taken from request #169, whose final CI run was green on Linux and Windows. The list is empty.
- Focused runs of the author on Windows, exit 0 each: `product-guidelines` 14 tests, the styleguide installation test 2, `task-cycle` 642 (2 skipped, POSIX only).
- Correction 1 on `1d845781`, exit 0 each: `elements/common` 317 tests, foundation check, `git diff --check`.
- Foundation check `python -B elements/common/foundation_check.py` on `71980912`: exit 0, 0 errors, no listed line.
- Own-work check of the author: the word counts of the new and altered binding sentences stay within the limits of a decision.
- Checks on the copy of the record, one run each, exit 0: `task-cycle/private_paths_check.py` (18 files, 0 listed), `task-cycle/image_files_check.py` (0 listed), `task-cycle/remarks_check.py` (6 reports, nothing missing; also exit 0 on the original), `task-cycle/record_form_check.py` (0 reasons; also exit 0 on the original).
- Form check of the description and check of private paths: exit 0 on the published text.
- No screen changes, so there is no screenshot; no walk through a running product, since only texts that agents read change.

## Foundation entries

1. **WAY-422** (new, `the cycle's`, row 1): a screen's section of a styleguide describes the screen until the code holds it whole, and the finishing change turns it into its decision numbers, its file and its own rules with reasons, the code being a pattern and not a specification. Pair added by the cycle:

```
  - complies: the change that builds the last part of a screen replaces its description with the
    numbers of its decisions, the screen's file with its layout to look for, and one rule that a
    column is at least 12em so that the narrowest area holds two; a change that gives a second
    screen a number joined to its unit moves the rule of a number so joined to the general rules;
  - violates: a finished screen keeps the description of its states beside its code; a change that
    builds a first part of a screen turns its whole section; one rule stands in the sections of two
    screens; a reviewer holds a change to what the code of a screen happens to do as if it bound.
```

2. **WAY-19** (second paragraph, `the cycle's`, row 2): a decision for the whole product or a whole part of it does not say how one place applies its answer; a departure is a decision of its own that names it `narrows`. Pair added by the cycle:

```
  - complies: a decision on what a colour's role means gives the meaning and names no screen, a
    screen that uses the role in that meaning adds no sentence to it, and a screen that uses it
    otherwise has a decision that names it as `narrows`;
  - violates: that decision gains a sentence on how one screen shows the role; a screen's decision
    departs from it and names no `narrows`.
```

3. **WAY-05** (third paragraph, `the cycle's`, row 3; `narrows WAY-134` and `narrows WAY-114`): a sentence that does not fit is met by moving a part that can change on its own into a new decision, without cutting meaning or hiding binding sentences, asking only where nothing can be split off; a task's row so written is shown at the merge. Pair added by the cycle:

```
  - complies: a cycle's writer finds that a new sentence would take a decision past its limit of
    words, moves the part of the decision that can change on its own into a new decision marked `the
    cycle's` with every meaning kept, and does the same for a row of a task whose named decision
    cannot hold it, the request putting that decision before the human;
  - violates: the writer rewords the other sentences so that a condition or a list falls away; puts
    binding sentences into *Verification* or a guidelines file; stops the cycle with a question
    although a part could be split off.
```

The precedence of WAY-05 over WAY-114 rests on the task, *Questions to settle*, "Czy ta odpowiedź obejmuje też wiersz tabeli ustaleń…": "tak — cykl zapisuje taki wiersz jako nową decyzję wydzieloną według WAY-19, oznaczoną `the cycle's`, a człowiek widzi ją przy scaleniu; WAY-134 dostaje ten wyjątek od zatrzymania cyklu pytaniem."

No invariant, surface or *Violated* mark changes.

## Minor findings

Neither was fixed.

1. Wording only, let through by your remarks. The reviewer: "The *Rationale* of WAY-05 now says twice that the human sees the new decision at the merge." `foundations/decisions.md:761` and `:763-764`.
2. A sentence the correction added is hard to read, though its meaning is right and it points to the decision that explains it. The reviewer of the correction: "Two things make it hard to read for the writer of an entry [...]: the inverted "a decision included that such a row is written as because …" has to be read twice, and neither "its column" [...] nor "the limits" [...] is named in this file". `elements/common/way_of_working.md:198-200`.

## Findings outside the task's scope

none

## Course of the cycle

- **Task and sources:** independent task "the way: przewodnik stylu trzyma reguły ogólne, a ekran już zbudowany wskazuje swój kod jako wzorzec", approved 2026-12-13; base `1bc75435`.
- **Process pin:** the-way itself at `1bc75435`.
- **Spec:** none; the task's answers and settlement rows left no open design choice.
- **Route:** one author without a plan; the change spans three parts and fits one agent.
- **Plan:** none.
- **Choices:** 8 other choices, in the [questions table of the record](https://github.com/mariusznazar/the-way/blob/795083a0/docs/task-cycles/styleguide-screens-from-code/cycle.md).
- **Blocking findings left:** none.
- **Correction 1:** for your remarks of 2026-12-16; reset base none, the branch continued from `27d8c7f5`; the remarks are in `reports/correction-1-remarks.md` of the record.
- **Record:** [the record of the cycle](https://github.com/mariusznazar/the-way/blob/795083a0/docs/task-cycles/styleguide-screens-from-code/cycle.md).
