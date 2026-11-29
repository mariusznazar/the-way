# Report — the agent of the plan's Foundation entries

**Status:** `done with concerns`

The concerns are three of my own choices, which the orchestrator may want to name in the request:
the cuts in WAY-339's existing text (choice 3), how I marked WAY-404 (choice 5), and the WAY-337
rationale I left unchanged (see *Searches not found or unclear*).

## Files and commits

- `foundations/decisions.md`: +146 −19, in commit `c6066e61` ("Write the foundation entries of
  the ai-review-28-11-fixes task"), on `task/ai-review-28-11-fixes`, committed by path. Nothing in
  `.runs/` was committed.

## Entries

| Entry | Mark | Identifier | Where |
|---|---|---|---|
| WAY-148, a paragraph added, with *Rationale* and *Rejected* extended | `row 1` | WAY-148 | section "The course of a task cycle", the new second paragraph |
| a new decision that narrows WAY-364 | `the cycle's` (a pair of examples I added and kept; it is the only thing that holds the decision) | **WAY-419** | section "Review of a change", after WAY-409 |
| WAY-404, a paragraph added, with *Rationale* and *Rejected* extended | `the cycle's` (see choice 5) | WAY-404 | section "Process audit", the new second paragraph |
| WAY-295, a paragraph added, *Rationale* extended | `row 4` | WAY-295 | section "The request and the human", the new second paragraph |
| WAY-287, the kind of item "a listing ... held wrong" now also names the check of the record's item *Review rounds* | `the cycle's` (a correction that the WAY-33 search made, handoff point (a)) | WAY-287 | its first paragraph |
| WAY-339, a paragraph added, *Rationale* and *Rejected* extended, two cuts in existing sentences (choice 3) | `row 5` | WAY-339 | section "Process audit", the new third paragraph |
| WAY-120, a paragraph added, `process-audit` added to *Scope*, *Rationale* and *Rejected* extended | `row 6` | WAY-120 | section "How skills write and read the foundation", the new second paragraph |
| WAY-136, a sentence added to its third paragraph, *Rationale* extended | `row 7` | WAY-136 | section "The course of a task cycle" |

### Meaning of each entry

- **WAY-148 (`row 1`).**
  EN: Where the section of the plan that a slice's handoff carries names a row of the task's
  *Settlements to record* by its number, the handoff carries under that section a block with one
  line per number, giving that row's words and, where the entry stands, its identifier. Before
  sending the handoff, the orchestrator runs a script of the-way on it. The script ends with an
  error for a number that has no line, prints the missing lines and, with `--fix`, writes them
  itself. It does not check the identifier.
  PL: Gdy skopiowana sekcja planu w zleceniu kawałka nazywa wiersz *Settlements to record*
  numerem, zlecenie niesie pod nią blok z linią na każdy numer: słowa wiersza z zadania, a gdzie
  wpis już stoi, także jego identyfikator. Prowadzący przed wysłaniem puszcza na zleceniu skrypt
  the way. Skrypt kończy się błędem, gdy przy numerze brak linii, wypisuje brakujące linie, a z
  `--fix` sam je dopisuje. Identyfikatora nie sprawdza.
- **WAY-419 (`the cycle's`).**
  EN: A reviewer grades as Important a finding that a change leaves a part of a binding sentence
  with neither a test nor a pair of examples, where the base or the foundation step gave that part
  one of them, whatever the form of the entry. In this area it prevails over WAY-364.
  PL: Recenzent ocenia jako Important uwagę, że zmiana zostawia część zdania wiążącego bez testu i
  bez pary przykładów, gdy baza albo krok fundamentu dawały tej części jedno z nich, bez względu
  na formę wpisu. W tym zakresie decyzja ma pierwszeństwo przed WAY-364.
- **WAY-404 (`the cycle's`).**
  EN: A spec review round (the fix of a spec whose review failed, and the review of that fix)
  stands in *Review rounds* as a sub-item that opens with the word `spec` and names that review's
  findings file. It carries no mark of a contradiction. For Q1, the audit reads only the rounds
  held after the code, so the spec round stays out of that answer.
  PL: Runda przeglądu specu (poprawka specu po nieudanym przeglądzie i przegląd tej poprawki)
  stoi w *Review rounds* jako podpunkt, który zaczyna się słowem `spec` i nazywa plik uwag tego
  przeglądu. Nie niesie znaku sprzeczności z ustaleniami. Do odpowiedzi Q1 audyt bierze tylko
  rundy po kodzie, więc runda specu zostaje poza nią.
- **WAY-295 (`row 4`).**
  EN: The listing of `task-cycle/record_form_check.py`, where the orchestrator holds it to be an
  error of that script with evidence it can name, has the same way out as the remarks check. The
  record is archived all the same and the script is not changed in that cycle. The case goes into
  the process remarks and into the request's section for the human's decisions.
  PL: Listę skryptu `task-cycle/record_form_check.py`, którą prowadzący uważa za błąd skryptu i
  umie to wskazać, obejmuje ta sama furtka co sprawdzenie uwag procesu. Zapis idzie do archiwum
  mimo to, a skryptu w tym cyklu się nie zmienia. Przypadek trafia do uwag procesu i do sekcji
  decyzji człowieka w zleceniu.
- **WAY-287 (`the cycle's`).**
  EN: The section of a request for the human's decisions also holds a listing of the check of the
  record's item *Review rounds* that the cycle holds wrong, beside the listing of the remarks
  check.
  PL: Sekcja decyzji człowieka w opisie zlecenia mieści obok listy sprawdzenia uwag procesu także
  listę sprawdzenia punktu *Review rounds*, którą cykl uważa za błąd.
- **WAY-339 (`row 5`).**
  EN: Only the cost and the total time of a run of the gate stand apart for each repository,
  wherever the audit shows them, so no median joins two products' cycles. Every other measure
  stays common.
  PL: Tylko koszt i łączny czas przebiegu bramki stoją osobno dla każdego repozytorium, wszędzie
  tam, gdzie audyt je pokazuje, tak że żadna mediana nie łączy cykli dwóch produktów. Pozostałe
  miary zostają wspólne.
- **WAY-120 (`row 6`).**
  EN: The recommendations that the audit of the process puts before the human are a completed
  set for collective review, though shown one at a time. Once every matter that will carry a
  recommendation is prepared, one critic reads them all before the first is shown.
  `process-audit` is now in WAY-120's *Scope*.
  PL: Rekomendacje audytu procesu są kompletem do wspólnego przeglądu, choć człowiek widzi je po
  jednej. Gdy każda sprawa z rekomendacją jest gotowa, jeden krytyk czyta je wszystkie przed
  pokazaniem pierwszej. `process-audit` wchodzi do *Scope* WAY-120.
- **WAY-136 (`row 7`).**
  EN: An error of the check of the foundation that the check also reports on the slice's base is,
  like a failing test, no failing check of the slice.
  PL: Błąd sprawdzenia fundamentu, który sprawdzenie pokazuje także na bazie kawałka, nie jest,
  tak jak padający test, nieudanym sprawdzeniem kawałka.

### The pair of examples added to WAY-419, word for word

```markdown
- **Verification:** an agent compares a review finding with the decision:
  - complies: a reviewer of the return step finds that the step removed the whole pair of examples
    of a decision while no test holds one part of the sentence that the pair held, and grades the
    finding Important; a reviewer finds that a change deleted the test that held a part of a
    sentence and put neither a test nor a pair in its place, and grades it Important too; a pair
    whose part a test of the change now holds by a line `decision:` is removed and the reviewer
    reports nothing; a part that neither the base nor the foundation step held by a test or a pair
    gives no such finding;
  - violates: a reviewer grades as Minor a finding that a pair was removed with no test in its
    place, because a pair of examples is optional or because the finding is about the form of the
    entry; a reviewer grades such a finding Important only where it also cites a sentence a reader
    would read wrongly.
```

No test and no invariant can hold this decision, because grading is a reviewer's judgment, so the
pair stays for good and does not come off at the return step. It is also the only thing that holds
the decision, which the check of the foundation requires for a new decision (WAY-12). The decision's
*Rejected* takes the ways the row's source keeps under its question. Its *Scope* is `task-cycle`, its
*Relations* `narrows WAY-364`.

## Checks

- `python -B elements/common/foundation_check.py --skip-test-citations` → exit 0, "0 errors"
  (after the edits; I ran it again with the same result after reflowing long lines).
- `python -B elements/common/foundation_check.py` (without the switch) → exit 0, "0 errors".
- The paragraph and total limits of the changed decisions (WAY-05), counted with
  `foundation_text.binding` and `begins_sentence` by a script in `.runs/foundation/` (since
  removed). Results as sentences/words per paragraph: WAY-120 3/92 1/49 (141); WAY-136 2/148 1/211
  3/188 (547); WAY-148 2/192 2/123 1/112 (427); WAY-419 2/88 (88); WAY-287 1/228 3/185 1/27 (440);
  WAY-295 2/91 1/76 (167); WAY-339 2/160 3/226 1/31 2/180 (597); WAY-404 3/151 2/100 (251). Every
  run exited 0.
- Not run: no test. This stage writes no code and no test (handoff boundary). The full suite is
  the cycle's run.

## Commands run

- `mkdir -p .runs/foundation` → 0
- `python -B elements/common/decision_index.py --output .runs/foundation/sections.md --sections`
  → 0
- `python -B elements/common/decision_index.py --output .runs/foundation/index.md --section "Review of a change" --section "Process audit" --section "The request and the human" --section "How skills write and read the foundation" --part task-cycle --part process-audit --decision WAY-148 --decision WAY-364 --decision WAY-404 --decision WAY-295 --decision WAY-339 --decision WAY-120 --decision WAY-136 --decision WAY-263 --decision WAY-12 --decision WAY-114 --decision WAY-287 --decision WAY-417 --decision WAY-337`
  → 0 (33 listed in full, 98 by heading)
- `python -B .runs/foundation/count.py <numbers>` → 0 (four runs)
- `python -B elements/common/foundation_check.py --skip-test-citations` → 0 (twice), and without
  the switch → 0
- `git grep` and `grep` searches of the foundation and of the tests' lines `decision:` → 0
- `git commit` → 0 (`c6066e61`)

## Own-work check

- Requirement my work most likely misses: rows 3, 4 and 5 rest on sentences whose test lines in
  `process-audit/` quote WAY-339 and WAY-404 (handoff point (c)). Editing those decisions could
  break a quotation.
- Check: `git grep -n 'decision: WAY-\(404\|339\) "'` lists every quotation. WAY-404 has one
  ("The cycle writes the mark into the sub-item of the round in the record's item") and WAY-339 has
  six. I changed no sentence start, and the foundation check, which checks lines `decision:` in
  every run, passed with 0 errors. No test line needed a change.
- Second requirement: the next free number. The highest entry was WAY-418 and the highest withdrawn
  number WAY-371, so the new decision is WAY-419.

The change alters no behaviour a user sees in the running product: it writes foundation entries
only.

## Reaches beyond the handoff

- WAY-03 (the decisions element's example in `elements/decisions/examples.md`), read whole as
  step 1 of `way_of_working.md` requires.
- WAY-134 and WAY-135, read whole: their headings in the index bear on rows and on the spec.
- WAY-378 and WAY-377 (critique in task refinement), WAY-229 (retry on a stronger class), WAY-416
  (a file of a changed tool not read), WAY-294, WAY-405 and WAY-350, read whole for the WAY-33
  search.
- `process-audit/SKILL.md:64-74` and `process-audit/audit_count.py:260-270`, read to see whether
  they restate the WAY-339 text I cut.
- `elements/common/foundation_check.py` (docstring, `excess`, `check_held`), read to learn how
  held decisions and limits are counted.

## Choices

1. **No temporary pairs on WAY-148, WAY-295, WAY-339, WAY-404, WAY-120 or WAY-136.** Section 3 of
   `elements/decisions/skill/SKILL.md` asks for a temporary pair, kept until the test stands, where
   a later slice's test will hold a sentence. Its stated reason is that the check would report an
   altered decision that nothing holds. Each of these decisions is already held, by a pair or by a
   test line, so that report cannot come. Way rejected: add complies/violates clauses that the
   return step removes again. Cost if wrong: an agent comparing a later slice with the new sentence
   has no example until the slice's test stands.
2. **New paragraphs instead of sentences in existing ones** (WAY-148, WAY-404, WAY-295, WAY-339,
   WAY-120). The target paragraph already had 3 sentences, or the added sentence is a part that
   stands apart (WAY-05). WAY-136's sentence fits its third paragraph. Way rejected: lengthening an
   existing sentence with a semicolon. Cost if wrong: none to the meaning; the paragraphs can be
   joined later.
3. **WAY-339 had exactly 600 words of binding sentences (the limit), so to make room I cut 32
   words from its existing sentences.** I left the meaning in place, but this is a change to text
   the human approved that no row carries. The cuts are:
   (a) the parenthesis "(the file of that tool is not read for that cycle, so no field of it is
   missing and no line `Error:` is given for it)". WAY-416 states the same in its own binding
   sentence ("a file of a tool that the cycle's own change changed is not read for that cycle
   (WAY-339), so none of its fields is missing and it gives no line `Error:`").
   (b) ", whose output gives the time of each directory" after "the test runner of the process".
   This describes the runner and holds no rule; the *Rationale* keeps it ("its output is what
   those times are read from").
   The new sentence is 31 words, so the total is now 597. To fit, the sentence says "wherever the
   audit shows them" in place of listing the image, the comparison and the rows of the versions.
   Ways rejected: blocking with a question; moving WAY-339's paragraph on the measures of context
   and cache use into a decision of its own (a larger change that no row carries); putting the row
   into WAY-417 (the row names WAY-339). Cost if wrong: a reviewer finds that the cuts drop
   meaning, and the fix restores the words and shortens elsewhere.
   `process-audit/SKILL.md:71` still says "the test runner whose output gives the time of each
   directory (WAY-339)". That stays true, and the citation is for the whole rule of series.
4. **WAY-339's binding sentence says "Only the cost and the total time of a run of the gate"**,
   which carries the row's "the series of the count of remarks and the mechanism measures stay
   common" in one word. The directories of the gate stay one row each, as the plan's *Choices*
   give. Way rejected: naming each common series, which would cost about 15 words WAY-339 does not
   have.
5. **WAY-404 marked `the cycle's`.** The row gives "a round of the kind `spec`", and the task
   carried the first word of the sub-item to the cycle ("`spec` or `findings` with a mark of the
   kind"). The sentence takes the plan's choice, "opens with the word `spec`". That is a part the
   row does not give. Way rejected: marking it `row 3`, which would keep the first word away from
   the human's section. Cost if wrong: one more item in *You accept by merging*.
6. **WAY-419's *Rejected* excludes the two placements the row's *Source* names** ("a sentence added
   to WAY-364", "a sentence added to WAY-263"). Both are about where the answer is recorded, which
   the decisions template keeps out of *Rejected* ("a way that is itself a way of the process ...
   such as how or when an answer is recorded, is the one way kept by the source that stays out").
   Way rejected: listing them. Cost if wrong: a finding; the fix adds two clauses.
7. **Which of the task's *Not chosen* ways entered *Rejected*.** WAY-404 takes the three ways of
   the record question that concern the spec round. WAY-148 takes the six ways of the two
   row-number questions. WAY-339 takes the two ways of the cost question. WAY-120 takes the two
   ways of the critique question. WAY-295 and WAY-136 gain no rejected way: their sources (*To do*
   5 and *To do* 1) keep none for the part they add, and the ways kept under the related questions
   answer another part of them. Way rejected: `unknown` added to an existing *Rejected*. Cost if
   wrong: a finding that a kept way is missing.
8. **The script of row 1 is named "a script of the-way" in WAY-148, without its path**, as WAY-294
   names its script. The plan's *Choices* give the path as one the plan can still rename. Way
   rejected: the path in the binding sentence. Cost if wrong: one phrase.
9. **WAY-120 says "the audit of the process" without "weekly"**, so the binding sentence fixes no
   frequency, which the foundation does not settle. Way rejected: "the weekly audit". Cost if
   wrong: one word.

## Working copies

- `.runs/foundation/` held the decision index,
  the section list, the counting script, the check outputs and a copy of the diff. I removed it
  with `rm -rf` on its full path (exit 0). Nothing was kept in `reports/`, since no probe shows a
  finding.

## Unread material

none. The handoff named `elements/common/way_of_working.md`, `template.md`, `rules.md`,
`read.md`, `decide_entry.md`, `examples.md` and the task, and I read each whole, along with every
decision the handoff names (WAY-148, WAY-364, WAY-404, WAY-295, WAY-339, WAY-120, WAY-136,
WAY-263, WAY-12, WAY-114, WAY-287, WAY-417 and WAY-337). `elements/common/reaching_another_skill.md`
is read only at a hand-over to another skill, and no hand-over came: no invariant and no glossary
term followed from the entries.

## Searches not found or unclear

- WAY-337's *Rationale* still reads "the one form of a fix round stays exact" and "The price: the
  item holds two forms". The `spec` sub-item of WAY-404 is a fix round in a third form, so these
  phrases go stale once slices 4 to 6 land. The task names WAY-337 "Bez zmiany" (unchanged), so I
  left it. My recommendation: the return step rewords those two phrases of the *Rationale* only,
  which changes no binding sentence.
- WAY-404's *Verification* tests clause says "no sub-item in neither form", which counts two
  forms. Once slice 5's tests read the `spec` form, it should say "in none of its forms". The slice
  that writes those tests, or the return step, updates it; the clause describes tests that do not
  exist yet.
- Whether section 3 of `elements/decisions/skill/SKILL.md` ("carry a pair of examples for that
  part for now") binds where the decision is already held: unclear. I read it as bound to the
  check's report (choice 1).
- WAY-287 also lists "an error of the form check that the cycle holds wrong". That is the form
  check of the request, not the new `record_form_check.py`. I named the new listing "the check of
  the record's item *Review rounds*" in WAY-287 and WAY-295 so the two do not read as one.
