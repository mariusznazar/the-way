# Author report: the whole change of `prose-guidelines`

**Status:** done with concerns

Commit: `9c648a1b` on `task/prose-guidelines`, base `ac0cfe55`. Not pushed.

## Files changed (added / removed)

- `guidelines/prose.md` (new): 118 / 0
- `foundations/decisions.md`: 143 / 6 (WAY-09 edited; new section `## The-way's own prose` with WAY-430 to WAY-434, at the end of the log before the withdrawn numbers; the request names this section)
- `foundations/part_map.md`: 2 / 1 (entry `agent-instructions`, one added sentence)
- `README.md`: 2 / 2 (bullet `guidelines/`, its dash now a hyphen)
- `AGENTS.md`: 2 / 0 (third line of `## Guidelines`)

## Foundation entries

All are marked `the cycle's`: each new decision carries a pair of examples that its row does not give (with no test and no invariant, the pair is what holds the entry), and no row carries the edit of WAY-09 whole.

### WAY-430 (row 1) — `the cycle's`

- EN: The rules of writing the-way's text stand in `guidelines/prose.md` and bind the-way alone, no product.
- PL: Zasady pisania tekstu the way są w `guidelines/prose.md` i wiążą tylko the way, żadnego produktu.

Added pair, word for word:

```
  - complies: a change adds a rule of writing to `guidelines/prose.md`, and nothing that a product
    takes from the-way names that file;
  - violates: a template or a skill that a product takes tells the agents of the product to follow
    these rules.
```

Also the cycle's: the link `derives from WAY-167` (a link, which alone would not mark it).

### WAY-431 (row 2) — `the cycle's`

- EN: The rules reach every text an agent writes into the repository, comments and script messages included, plus the request's description and title and the commit messages, but no quotation, cycle record or form a script reads or a template imposes.
- PL: Zasady dotyczą każdego tekstu, który agent pisze do repozytorium, z komentarzami i komunikatami skryptów, oraz opisu prośby z tytułem i wiadomości commitów, a nie dotyczą cytatów, zapisów cyklu ani form czytanych przez skrypt albo narzuconych szablonem.

Added pair, word for word:

```
  - complies: a new decision keeps the dash that its template puts in the heading, while the commit
    message of the change follows the rules;
  - violates: a new comment of a script breaks a rule of writing, or a change rewrites a quotation
    to fit the rules.
```

### WAY-432 (row 3) — `the cycle's`

- EN: The rules bind each sentence a change writes or alters; the rest of the paragraph and untouched text stay.
- PL: Zasady obowiązują zdanie, które zmiana pisze albo zmienia; reszta akapitu i teksty nietknięte zostają.

Added pair, word for word:

```
  - complies: a change alters one sentence of a long paragraph and brings that sentence alone to the
    rules;
  - violates: the change rewrites the whole paragraph, or replaces the dashes of a file to which it
    only adds a line.
```

### WAY-433 (row 4) — `the cycle's`

- EN: The-way's text follows seven rules (concrete names, a given name is no description, verbs, no rhetorical effect, hyphen for dash, one thought per sentence, identifier once), and the sentence limits of foundation entries prevail over the one-thought rule.
- PL: Tekst the way trzyma się siedmiu zasad (konkret, nadana nazwa nie służy za opis, czasownik, bez efektów retorycznych, dywiz zamiast pauzy, jedna myśl w zdaniu, identyfikator raz), a limity zdań wpisów fundamentu mają pierwszeństwo przed zasadą jednej myśli.

Added pair, word for word:

```
  - complies: a new sentence of a skill names the file that a step writes; a binding sentence of a
    decision keeps two thoughts where a split would pass the limit of sentences;
  - violates: a new paragraph puts the same identifier behind each of its clauses.
```

### WAY-434 (row 5) — `the cycle's`

- EN: The review of each change keeps the rules; the author first lists the added lines with an em or en dash by a ready command and judges each; no test and no script.
- PL: Zasad pilnuje przegląd zmiany; autor przed oddaniem wypisuje gotowym poleceniem dodane linie z pauzą albo półpauzą i ocenia każdą; bez testu i skryptu.

Added pair, word for word:

```
  - complies: the author runs the command, keeps the dash of a decision heading and replaces a dash
    in a new comment;
  - violates: a change adds a test that fails on a dash, or a script with a list of allowed dashes.
```

### WAY-09 (edit, task point 8) — `the cycle's`

- EN: The directory `guidelines/` also holds the guidelines of the-way's own prose.
- PL: Katalog `guidelines/` trzyma także wytyczne pisania tekstu the way.

The binding sentence and the `complies` example in *Verification* say "code, tests and prose". The mid-sentence "(WAY-44)" after "`repository` part" is removed (see Choices).

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, `0 errors`
- `python -B instruction-files/check_instructions.py` — exit 0, `0 error, 0 warn, 6 info`
- `python -B gate/run_tests.py elements/common` — exit 0, 329 tests
- `python -B gate/run_tests.py agent-instructions` — exit 0, 53 tests (run again after the commit, exit 0)
- `python -B gate/run_tests.py instruction-files` — exit 0, 122 tests, 5 skipped
- `python -B gate/run_tests.py product-guidelines` — exit 0, 14 tests
- The four directory runs and `check_instructions.py` came before a last rewrap of one line in `foundations/decisions.md` and one in `guidelines/prose.md`; after it only the foundation check and `agent-instructions` were run again.
- Not run: the full gate (the handoff forbids it); Ruff apart from the gate (no code changed).
- No new test: the task rules out a test or script, and the change is prose.

## Own-work check

Requirement most likely unmet: acceptance criterion 2, the command of point 5 prints only lines where the dash belongs to a form, a quotation, an unchanged sentence or the command. Run on the committed branch, it printed: the five new decision headings (form), the H1 of `guidelines/prose.md` (form of the template), its *Bad* line of the dash rule (quotation of a faulty use) and the command itself. No other line.

Criterion 1 (new sentences keep the seven rules) has no command. I read the added sentences myself. The weak places are under Concerns.

## Concerns

- The first binding sentence of WAY-09 and the `complies` sentence of its *Verification* are altered sentences that stay long and carry several thoughts. The binding one cannot be split (the paragraph already has three sentences; the rule on limits prevails). The example is a list in one sentence; splitting it would rewrite text the task does not ask to change.
- `guidelines/prose.md` has an empty `## Examples` section: the template's form holds the heading and I had no non-binding example to put there.
- `git diff` of the command shows neither commit messages nor the request's description; the review and the author's reading cover those.

## Walk

The change alters no behaviour a user sees in a running product: it changes prose, one instruction line and foundation entries.

## Reaches beyond the dispatch

- `instruction-files/check_instructions.py` run, and tests of `instruction-files` and `product-guidelines`: a new file that `AGENTS.md` names is read by the first.
- `agent-instructions/README.md`: the route `AGENTS.md` gives for changes to the-way.
- `elements/decisions/examples.md` and its WAY-03, and the element's `read.md`, `decide_entry.md`, `template.md`, `elements/common/rules.md`, `way_of_working.md`: the decision skill's reading.
- `task-cycle/remarks_check.py`, its docstring: the form of this report.

## Working copies

`.runs/author/` under the worktree held only my extracts of entries, a script that wrote the change and test logs. It is removed.

## Other places that state what changed

Searched across the repository, with any whitespace between words: "code and tests", "coding and testing", "code and of its tests", "guidelines of the-way", and `guidelines` in `README.md`, the part map, invariants, glossary, `AGENTS.md`.

- Changed: WAY-09 (binding sentence and *Verification*), part map entry `agent-instructions`, `README.md` bullet, `AGENTS.md` `## Guidelines`.
- Left as they are: the old sentence of the part map entry (the task keeps it); the *Rationale* of WAY-09 ("code and tests"); the section `## The-way's own coding and testing guidelines` and WAY-379, `guidelines/coding.md` and `guidelines/testing.md`, which speak of coding and testing alone and stay true; `product-guidelines/audit_end.md` and WAY-247, which concern a product.
- Search of the foundation for entries the new decisions touch (commit messages, identifiers beside text, plain words, dash, language of a text): WAY-05, WAY-113, WAY-288, WAY-308 read or matched; no entry states a rule of rows 1-5 and none collides. WAY-05's sentence limits are written into WAY-433 as its exception, so WAY-05 is unchanged.

No code was taken over.

## Choices (rejected way; cost if wrong)

- Five new decisions, one per row, instead of one or two entries: each question can change on its own. Cost: five entries for the human to read at the merge.
- A new topical section of the log instead of widening "The-way's own coding and testing guidelines". Cost: a heading to move.
- Numbers WAY-430 to WAY-434. A parallel cycle may take the same numbers; then these are renumbered at the merge.
- *Scope* of the five decisions names all 17 parts of the map, and so does *Applies to*. Cost: every selection by part lists them.
- Removed the first "(WAY-44)" of the altered sentence of WAY-09 so the identifier stands once, rather than leaving both. Cost: the clause on the `repository` part loses its pointer.
- The exception for sentence limits sits in WAY-433, rather than `narrows` added to WAY-05. Cost: a move of one sentence.
- The exceptions "titles and headings may be nouns", "quote statuses and fields word for word" and "a sentence only rewrapped is not altered" stand in `guidelines/prose.md` alone, as task points 3 and 4 give them; rows 3 and 4 do not carry them into the decisions. Cost: the decision's sentence on verbs reads stricter than the guideline.
- The *Good*/*Bad* example of the identifier rule writes `WAY-NN`, so that the foundation check reads no reference in it.
- `## Where in code` lists `AGENTS.md` and `foundations/`.

## Unread material

none

## Searches not found or unclear

none
