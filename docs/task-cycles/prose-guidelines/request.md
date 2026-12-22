**State: ready** — no question waits for your answer, and merging accepts the items below.

## What you will see

The-way now has its own rules for writing its text. An agent is told to read them before it writes or changes a text of the-way, a comment, a request's description or a commit message.

The rules are seven. An agent writes the concrete thing instead of a general word. A name given in a text does not serve as an ordinary description. A verb stands where a noun would hide the action. The text has no rhetorical effects. A hyphen replaces the long and the middle dash. One sentence carries one thought. A decision's number appears once, at the end of the passage it carries.

The rules reach only sentences that a change writes or alters, and old text stays as it is. Before handing over, the author runs one ready command. It lists the added lines that still hold a long or a middle dash. No test and no script blocks a merge for them.

### Underneath

Five new decisions record these choices. One older decision now says that the folder of guidelines holds the rules for text too.

## For you to decide

### Needed from you

none

### Fix or let through

none

### You accept by merging

Merging accepts these items; if one does not suit you, say which.

1. Three allowances stand only in the rules file and not in the decisions. Headings may use nouns. Names of statuses and fields are quoted word for word. A sentence that is only wrapped anew does not count as changed. The task asks for them in the file, and the decisions therefore read stricter than the file.
2. New decision: the rules of writing stand in a guidelines file and bind the-way alone, never a product. It carries an added pair of examples.
3. New decision: the rules reach all text an agent writes into the-way, request descriptions and commit messages included, but not quotations, cycle records or fixed forms. It carries an added pair of examples.
4. New decision: the rules bind the sentence that a change writes or alters, and nothing around it. It carries an added pair of examples.
5. New decision: the seven rules themselves, with the limits on the length of an entry taking precedence over one thought per sentence. It carries an added pair of examples.
6. New decision: the review of each change keeps the rules, helped by the author's command, with no test and no script. It carries an added pair of examples.
7. Changed decision: the folder of guidelines now holds the rules for the-way's text beside those for code and tests.

## Cost

About 22 minutes of working time and 12.5 million tokens, 11.8 million of them read from cache. Claude Sonnet 5.6 wrote the change and led the cycle, and Claude Opus 5.6 reviewed it. There was one round of fix and review, for three minor findings.

## How to merge

Merge with a merge commit that keeps the commits, since the link to the record survives only then.

<details>
<summary>Po polsku</summary>

**Stan: gotowe** - żadne pytanie nie czeka na Twoją odpowiedź, a scalenie przyjmuje punkty poniżej.

## Co zobaczysz

the way ma teraz własne zasady pisania swoich tekstów. Agent dostaje polecenie, żeby je przeczytać, zanim napisze albo zmieni tekst the way, komentarz, opis prośby o scalenie albo wiadomość commita.

Zasad jest siedem. Agent pisze konkret zamiast ogólnego słowa. Nazwa nadana w tekście nie służy za zwykły opis. Czasownik stoi tam, gdzie rzeczownik ukryłby czynność. Tekst nie ma efektów retorycznych. Dywiz zastępuje pauzę i półpauzę. Jedno zdanie niesie jedną myśl. Numer decyzji pada raz, na końcu fragmentu, który ta decyzja niesie.

Zasady obejmują tylko zdania, które zmiana pisze albo zmienia, a stary tekst zostaje. Przed oddaniem zmiany autor uruchamia jedno gotowe polecenie. Wypisuje ono dodane linie, w których została pauza albo półpauza. Żaden test ani skrypt nie blokuje z ich powodu scalenia.

### Pod spodem

Te wybory zapisuje pięć nowych decyzji. Jedna starsza decyzja mówi teraz, że katalog wytycznych trzyma także zasady pisania tekstu.

## Do Twojej decyzji

### Potrzebne od Ciebie

none

### Poprawić albo przepuścić

none

### Akceptujesz, scalając

Scalenie przyjmuje te punkty; jeśli któryś Ci nie odpowiada, powiedz który.

1. Trzy dopuszczenia stoją tylko w pliku zasad, a nie w decyzjach. Nagłówki mogą być rzeczownikowe. Nazwy statusów i pól cytuje się dosłownie. Zdanie tylko na nowo przełamane w liniach nie liczy się jako zmienione. Zadanie chce ich w pliku, więc decyzje brzmią ostrzej niż plik.
2. Nowa decyzja: zasady pisania stoją w pliku wytycznych i wiążą tylko the way, nigdy produkt. Ma dodaną parę przykładów.
3. Nowa decyzja: zasady obejmują każdy tekst, który agent pisze do the way, także opisy próśb o scalenie i wiadomości commitów, ale nie cytaty, zapisy cyklu ani sztywne formy. Ma dodaną parę przykładów.
4. Nowa decyzja: zasady wiążą zdanie, które zmiana pisze albo zmienia, i nic wokół niego. Ma dodaną parę przykładów.
5. Nowa decyzja: samych siedem zasad, przy czym limity długości wpisu mają pierwszeństwo przed zasadą jednej myśli w zdaniu. Ma dodaną parę przykładów.
6. Nowa decyzja: zasad pilnuje przegląd każdej zmiany, a autorowi pomaga polecenie, bez testu i skryptu. Ma dodaną parę przykładów.
7. Zmieniona decyzja: katalog wytycznych trzyma teraz zasady pisania tekstu the way obok zasad kodu i testów.

## Koszt

Około 22 minut pracy i 12,5 mln tokenów, w tym 11,8 mln czytanych z pamięci podręcznej. Claude Sonnet 5.6 napisał zmianę i prowadził cykl, a Claude Opus 5.6 ją przejrzał. Była jedna runda poprawki i przeglądu, dla trzech drobnych uwag.

## Jak scalić

Scal commitem scalającym, który zachowuje commity, bo tylko wtedy link do zapisu cyklu przetrwa.

</details>

## Technical changes

The change adds a guidelines file and records its choices, in one commit, `9c648a1b`. The file is `guidelines/prose.md`. The decision log gains a new section with the five decisions, and `WAY-09` now names prose. The part map, `README.md` and `AGENTS.md` follow.

The review's three minor findings are fixed in `7c1de09b` and `64b3f840`. They named a too narrow account of the sources, a missing reason in one decision and two unwrapped lines.

## Checks

The final gate is the CI run on the request's last head. Its result is added here when the run ends.

- Failing before the change: none. The list comes from the final gate of the merged request #179, since the files of the base equal those of that request's head.
- Own-work check: the author ran the command of the dash rule on the branch. It printed only lines of a required form, one quoted faulty example and the command itself. The reviewer got the same.
- `python -B elements/common/foundation_check.py` exit 0, no listed line.
- The tests of the touched directories passed for the author and the reviewer. The full gate was not run on this machine.
- Commit messages and this description are not listed by the dash command. The author and the reviewer read them.

## Foundation entries

A new section of the decision log, "The-way's own prose": how the text of the-way is written, the texts and sentences its rules reach and how they are kept.

- `WAY-430` (row 1, `the cycle's`): the rules of writing stand in `guidelines/prose.md` and bind the-way alone.
  - complies: a change adds a rule of writing to `guidelines/prose.md`, and nothing that a product takes from the-way names that file;
  - violates: a template or a skill that a product takes tells the agents of the product to follow these rules.
- `WAY-431` (row 2, `the cycle's`): the rules reach every text an agent writes into the repository, with the request's description and title and the commit messages, but no quotation, cycle record or form.
  - complies: a new decision keeps the dash that its template puts in the heading, while the commit message of the change follows the rules;
  - violates: a new comment of a script breaks a rule of writing, or a change rewrites a quotation to fit the rules.
- `WAY-432` (row 3, `the cycle's`): the rules bind each sentence a change writes or alters.
  - complies: a change alters one sentence of a long paragraph and brings that sentence alone to the rules;
  - violates: the change rewrites the whole paragraph, or replaces the dashes of a file to which it only adds a line.
- `WAY-433` (row 4, `the cycle's`): the seven rules, with the sentence limits of foundation entries prevailing over one thought per sentence.
  - complies: a new sentence of a skill names the file that a step writes; a binding sentence of a decision keeps two thoughts where a split would pass the limit of sentences;
  - violates: a new paragraph puts the same identifier behind each of its clauses.
- `WAY-434` (row 5, `the cycle's`): the review of each change keeps the rules, the author runs the command first, and no test or script exists.
  - complies: the author runs the command, keeps the dash of a decision heading and replaces a dash in a new comment;
  - violates: a change adds a test that fails on a dash, or a script with a list of allowed dashes.
- `WAY-09` (`the cycle's`): the directory `guidelines/` also holds the guidelines of the-way's own prose.

## Minor findings

none

## Findings outside the task's scope

- The reading of a product's guidelines opens with a narrower condition than its rule of selection, so a change of prose alone may seem to fall outside it. The line in the instruction file still leads an agent to the new rules. The author noticed it in the return step and left it, since the task keeps the skills of the cycle unchanged. The place is the first sentence of `product-guidelines/reading.md`.

## Course of the cycle

- **Task and sources:** the task "the way: zasady pisania prozy", independent, as updated on 2026-12-22.
- **Process pin:** none, this is the-way itself.
- **Spec:** none. The task and its settlements left no open design choice.
- **Route:** one author without a plan, since one agent holds these few text files.
- **Plan:** none
- **Choices:** 0 further choices of the cycle.
- **Blocking findings left:** none
- **Record:** added after the request opens.
