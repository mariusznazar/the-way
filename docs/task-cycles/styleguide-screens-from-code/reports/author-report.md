# Author report: styleguide-screens-from-code

**Status:** done with concerns

## Commits and files

Commit `ca72e7ad` on `task/styleguide-screens-from-code`, base `1bc75435`. Not pushed.

| File | + | - |
|---|---|---|
| `elements/decisions/template.md` | 14 | 0 |
| `foundations/decisions.md` | 105 | 6 |
| `product-guidelines/styleguide/starting_rules.md` | 5 | 3 |
| `product-guidelines/styleguide/template.md` | 22 | 0 |
| `task-cycle/skill/foundation_step.md` | 7 | 2 |

*To do* 1 is in `starting_rules.md`, 2 in the styleguide `template.md`, 3 and 4 in the decisions `template.md`, 4 also in `foundation_step.md`.

## Concerns

- The rule "the change that finishes a screen turns its section" stands in WAY-422 and the-way's styleguide template. An author of a product's change reads the product's guidelines, not that template, so in a product the rule reaches that author only once the product adopts the template by its decision (WAY-173) and its styleguide is brought to it. The task asks for no more; observed, not tested.
- WAY-134 is not edited (583 of 600 words). Its exception stands in WAY-05, which now reads `narrows WAY-134`, so a reader of WAY-134 alone does not see it (WAY-25).
- The loop2 measurement in the Rationale and *Rejected* of WAY-05 (32 cycles, 15, 10, at least 11, 5, three rows) is taken from the task document; I did not recount it. It is written as the product's own, with its record not open, and the product is not named.

## Foundation entries

All three are marked `the cycle's`, because each gained a pair of examples that its row does not give. They also carry rows 1, 2 and 3.

### WAY-422 (new, row 1), section "Product guidelines and their rules"

- EN: A screen's section of a styleguide describes the screen until the code holds it whole, and the finishing change turns it into its decision numbers, its file and a short list of its own rules with reasons, the code being a pattern and not a specification.
- PL: Sekcja ekranu w przewodniku stylu opisuje ekran, dopóki kod nie ma go w całości, a zmiana, która go kończy, zamienia ją na numery decyzji, plik ekranu i krótką listę jego własnych reguł z powodami; kod jest wzorcem, nie specyfikacją.
- Added pair, word for word:

```
  - complies: the change that builds the last part of a screen replaces its description with the
    numbers of its decisions, the screen's file with its layout to look for, and one rule that a
    column is at least 12em so that the narrowest area holds two; a change that gives a second
    screen a number joined to its unit moves that rule to the general rules;
  - violates: a finished screen keeps the description of its states beside its code; a change that
    builds a first part of a screen turns its whole section; one rule stands in the sections of two
    screens; a reviewer holds a change to what the code of a screen happens to do as if it bound.
```

### WAY-19 (second paragraph, row 2)

- EN: A decision for the whole product or a whole part of it does not say how one place applies its answer; a use that keeps it needs no sentence, and a departure is a decision of its own that names it `narrows`.
- PL: Decyzja dla całego produktu albo całej jego części nie mówi, jak stosuje ją jedno miejsce; użycie zgodne nie dostaje zdania, a odstępstwo to osobna decyzja, która nazywa ją `narrows`.
- Added pair, word for word:

```
  For a decision on a whole product or a whole part of it, an agent compares the change with the
  decision:
  - complies: a decision on what a colour's role means gives the meaning and names no screen, a
    screen that uses the role in that meaning adds no sentence to it, and a screen that uses it
    otherwise has a decision that names it as `narrows`;
  - violates: that decision gains a sentence on how one screen shows the role; a screen's decision
    departs from it and names no `narrows`.
```

### WAY-05 (third paragraph, row 3; `narrows WAY-134`, *Scope* now `decisions, task-cycle`)

- EN: A sentence that does not fit a decision within its limits is met by moving a part that can change on its own into a new decision, without cutting meaning or hiding binding sentences, asking only where nothing can be split off, a task's row included.
- PL: Gdy zdanie nie mieści się w decyzji w limitach, agent wydziela część, która zmienia się sama, do nowej decyzji, nie ścina sensu i nie chowa zdań wiążących, a pyta tylko, gdy nie ma czego wydzielić; dotyczy to też wiersza zadania.
- Added pair, word for word:

```
  For a sentence that does not fit, an agent compares the change with the decision:
  - complies: a cycle's writer finds that a new sentence would take a decision past its limit of
    words, moves the part of the decision that can change on its own into a new decision marked `the
    cycle's` with every meaning kept, and does the same for a row of a task whose named decision
    cannot hold it;
  - violates: the writer rewords the other sentences so that a condition or a list falls away; puts
    binding sentences into *Verification* or a guidelines file; stops the cycle with a question
    although a part could be split off.
```

Binding words after the change (per paragraph): WAY-05 229, 72, 132 (433); WAY-19 118, 95 (213); WAY-422 147.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` (before and after the commit) | 0 | 0 errors |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests OK |
| `python -B -m unittest discover -s installation -p test_styleguide_installation.py` | 0 | 2 tests OK |
| `python -B task-cycle/private_paths_check.py <file>`, once for each of the 5 changed files | 0 each | 0 listed |
| `git diff --check 1bc75435 HEAD` | 0 | no whitespace errors |

- Not run: the whole gate (the handoff excludes it). No test was written or changed; the change is text for agents, so no invariant test and no coding or testing guideline was reached.

**Own-work check.** Requirement most at risk: the new and altered binding sentences stay within the limits of WAY-05, since row 3 is about exactly that and WAY-19 and WAY-05 both grow. Check: word count of each paragraph and total (above) and the foundation check. Both within limits.

**Walk:** the change alters no behaviour a user sees in a running product; it changes only texts that agents read.

## Choices

- **Screen section as a `###` rule under `## Rules` with the fields of a rule**, the decision numbers in *Decision*; added `### <one section for each screen>` to the fenced required form. Rejected: a separate `## Screens` section, which the shared form of guidelines does not give and which would need its own fields. Cost if wrong: loop2's preparatory task moves its sections.
- **The description before building takes the same rule form.** Rejected: leaving its place unsaid. Cost if wrong: a few field lines on each unbuilt screen.
- **Starting rules say "does not yet hold whole"**, not "does not hold", so a screen built across several changes keeps its description, as the answer on "Kiedy ekran jest zbudowany" says.
- **WAY-134 exception in WAY-05's new paragraph.** Rejected: a new decision that narrows WAY-134 (one more entry for what row 3 places in WAY-05).
- **Row 2 as a second paragraph of WAY-19** (its first already has three sentences).
- **WAY-422 *Based on* `none`.** Rejected: citing the research of the task's Context; the choice rests on the human's answers, and I did not read those sources. Cost if wrong: the sources are added to the field.
- **No separate sentence in `elements/decisions/skill/`:** every writer of an entry reads the template whole.

## Reaches beyond the dispatch

- `product-guidelines/template.md`, `product-guidelines/reading.md`, `product-guidelines/styleguide/SKILL.md`: whether the screen section fits the shared form and who reads it.
- `elements/decisions/skill/` (`SKILL.md`, `read.md`, `decide_entry.md`) and `elements/common/way_of_working.md`: writing the entries.
- Decision index of "Product guidelines and their rules" and "Writing and approving guidelines"; WAY-30, WAY-33, WAY-35, WAY-60, WAY-135, WAY-225, WAY-227 (without their *Verification* and prose): relations of the new entry and places that collide.
- `project-level/task/template.md` lines 222-243: whether it states the altered behaviour.

## Working copies

`.runs/author/` held scratch files (decision index, extracts of entries and invariants, check and test output). Removed. `.runs/orchestrator/` is not mine and was left.

## Other places that state what changed

Searched: the limits (`600 words`, `300 words`, `over a limit`), `cannot hold`, `another entry`, `question for the human arises`, `does not fit`, `blocked draft`, `Goes to`, `row whole`, `describe each screen`, `screen the product announces`, `screen`/`styleguide` in `README.md` and the styleguide skill's files. A second sweep, `git ls-files -z | xargs -0 rg -nU`, took the words `overflow`, `split off`, `fit`, `every/each/per screen`, `ekran` and `describe ... screen` (the repository is written in English; `ekran` found nothing) and showed no further place.

- Changed: the places in the file list above.
- Named, not changed, still true: `project-level/task/template.md:232-234` and `project-level/task/skill/find_settlements.md:13-14` (a row "whose meaning cannot hold" goes back to the human; a row that does not fit is a different case).
- Unchanged by design: WAY-134's own text (see Concerns); `README.md` and `agent-instructions/README.md` state the limits, which did not change.

## Unread material

none

## Searches not found or unclear

none
