FAIL 4e88c18430d301bfc9e5cf44d837c355593f9d7d

# Review of the whole change — rejected-ways-and-rule-reasons

Range: `0a0ec260aa37f28f1bb379df6ab8ecebaf06c116..4e88c18430d301bfc9e5cf44d837c355593f9d7d` (one commit,
`git rev-parse HEAD` confirmed). Variant: the whole change of one author, no plan, no spec, no slices.
Each blocking finding comes from the one commit `4e88c184`; there are no slices.

Counts: 5 blocking (Important, within the task), 3 Minor within the task, 0 out of scope.

## Important

### I1 — WAY-134's "only" forbids what WAY-07 and the template now require for a sentence a row rewrites

Place: `foundations/decisions.md:5778-5781` (WAY-134, second paragraph) against
`foundations/decisions.md:538-539` (WAY-07) and `elements/decisions/template.md:114-116`.

WAY-134 now reads: "gives a decision written from a row, or each sentence a row writes, as its
rejected options only the ways not chosen that the row's source keeps, `none considered` where the
human said so, or `unknown`, and a sentence of its own the line `unknown`". A sentence a row
*rewrites* is a sentence a row writes, so WAY-134 gives it **only** the row's ways. WAY-07's new
sentence, written in the same change for row 2, says the opposite: "A sentence a change rewrites keeps
the ways not chosen that the entry's *Rejected* holds for it, except the one the new wording takes."
The template agrees with WAY-07: "A sentence the change rewrites keeps its old ways, except the one the
new wording takes, ... and gains the ways of its row". Before the change, "only" contrasted the row's
ways with ways the writer derives; extended to "each sentence a row writes", it now also excludes the
old ways of a rewritten sentence. The two entries carry no precedence. A cycle that keeps the old ways
of a sentence it rewrites from a row breaks WAY-134 read word for word, and one that drops them breaks
WAY-07. That is the same dispute between stages the task sets out to end (task, *Need*). WAY-134
stands at 598 of 600 words (counted by me, see Checks), so removing or narrowing "only" fits. But
"only" also carries the old meaning that derived ways never enter, and that meaning has to stay.
Evidence: the quoted sentences; template line 93-101, "A way the writer derives ... never enters it
(WAY-134)", is where the old meaning of "only" also lives. Graded Important by WAY-263: the change's
own files restate the rule two ways.

Contradiction: yes — WAY-07 (its new sentence, row 2, the answer to question 1) against the wording of
WAY-134 the change writes for row 1.

### I2 — WAY-07's violating example lets through the way the human rejected

Place: `foundations/decisions.md:552-553` (WAY-07, *Verification*, violates).

The new violating example reads: "a rewritten sentence loses the ways its *Rejected* held, and no
row's ways or line `unknown` takes their place." Read as written, losing the old ways is a breach only
when nothing takes their place. So a change that replaces the old ways with the row's ways, or with
the line `unknown`, matches no violating example. That replacement is exactly the way the answer to
question 1 turned down ("stare drogi znikają razem ze starym brzmieniem, a ich miejsce zajmują drogi z
wiersza albo linia „nie wiadomo”") and that WAY-07's own new *Rejected* refuses: "the old ways of a
rewritten sentence going with its old wording, those of its row or a line `unknown` taking their
place". No test holds this sentence, so the pair is its only check (WAY-12). A review that compares a
change with the pair would pass the refused way. One possible fix: "a rewritten sentence loses the
ways its *Rejected* held, whether or not its row's ways or a line `unknown` take their place". Graded
Important: the entry's own check restates the entry more narrowly (WAY-263), and the part of the
sentence it should hold is in practice unheld (the reasoning of WAY-419).

Contradiction: yes — WAY-07's new binding sentence and *Rejected*; the answer to question 1 and row 2
of *Settlements to record*.

### I3 — Part of row 1 was moved out of WAY-134's binding sentences to fit the word limit, against WAY-05

Place: `foundations/decisions.md:5776-5790` (WAY-134 binding), `:5825-5828` and `:5843-5845`
(*Verification*), `elements/decisions/template.md:110-118`.

Row 1 goes to "sentence of WAY-134". Its meaning includes "a `unknown` dla całego pola dostaje tylko
wpis pisany w całości przez cykl". That clause is what tells a changed or mixed entry to keep the ways
of the parts the change leaves, rather than take `unknown` for the whole field. The author's report
says the clause was placed "in the template and in WAY-134's Verification, not in WAY-134's binding
sentences, to stay under 600 words". The binding sentence now says what each sentence a row writes
gets and what a sentence of the cycle's own gets. It says nothing of the whole field, and nothing of
the ways of the parts the change leaves. Those meanings stand only in the template bullet and in the
pair of examples ("a decision changed in one sentence keeps the ways its *Rejected* holds for the parts
the change leaves ..."; violates "takes `unknown` for the whole field, and drops the ways of the parts
the change leaves"). WAY-05, third paragraph, forbids exactly this. Where a sentence does not fit, the
writer "neither drops a meaning of the other sentences nor moves a binding sentence into
*Verification*, *Rationale*, a pair of examples or a file of guidelines", and "A kept row ... that the
decision its column names cannot hold within these limits is written as such a new decision". Its
violating example: "puts binding sentences into *Verification* or a guidelines file".

How I judged it (the handoff asks): the per-sentence frame of the new wording implies the clause in
part — a mixed entry gets a mix. But it does not state that the ways of untouched parts stay. The
author's report itself counts the clause as a part of row 1 that did not fit. So row 1 is not carried
whole by the entry its column names. The fix of I1 rewrites this sentence anyway. Within the budget,
the per-sentence rule and the whole-field clause could be stated together. Otherwise WAY-05 asks for a
split: the rule of the rejected options of what a cycle writes becomes a new decision, marked
`the cycle's`.

Contradiction: yes — WAY-05 (third paragraph and its violating example) and row 1 of *Settlements to
record*.

### I4 — The styleguide template restates the WAY-168 rule more narrowly, dropping the case of a human's settlement

Place: `product-guidelines/styleguide/template.md:168-172`.

The new text reads: "The reason of a rule of the list follows the rule of
`product-guidelines/template.md` for a rule with *Decision* `none`: a reason no source gives for a rule
the change did not set reads `reason unknown`, and the reason the agent would give goes to the human as
a question (WAY-168)." After the colon it gives the content of that rule, but only its first case. It
leaves out that "the change writes the reason only of a rule the agent set itself: a rule that comes
from a human's settlement with no reason given goes the same way as a rule with no source"
(`product-guidelines/template.md:94-96`, WAY-168's second paragraph, row 5, answer 4). Take a screen
task whose refinement settled a rule of the screen. An agent that reads only the styleguide template's
summary can hold that "the change set" the rule, and write a reason for it. That is the fault answer 4
turns down ("powód wymyślony dla reguły człowieka, wpisany jak fakt"), and it lands in the very
template the loop2 screen rebuild reads. Fix: give the reference alone, or add the case. Graded
Important by WAY-263: a changed file repeats an entry the change writes without its qualification.

Contradiction: yes — WAY-168's second paragraph (rows 4 and 5, answers 3 and 4).

### I5 — The new rule sends questions to the request's description, but the request template has no place for them and its *Questions* item excludes them

Place: `product-guidelines/template.md:92-94` ("goes to the human as a question in the description of
the request ... the human answers those they know, and the rest stay `reason unknown`") and
`foundations/decisions.md:10099-10102` (WAY-168), against `task-cycle/skill/request_template.md:228-231`
and `:322-338`.

To do 3 and answer 3 put the reason the agent would give before the human as a question in the
request's description. The cycle builds that description by `task-cycle/skill/request_template.md`.
Its item 2, *Questions*, admits "only those the foundation step allows, ... a reserved choice, a
question about a test that no source settles (WAY-410), and the question of a move ...". A question
put there also makes the request a blocked draft (the state table, line 602). Item 6 takes only "a
guidelines rule with no decision that the cycle found itself". A rule turned from a screen's
description, or taken from a human's settlement with no reason, is neither. So the orchestrator of the
next cycle that writes `reason unknown` has two choices. It can drop the questions, and no reason is
recovered from the human, which answer 3 was chosen to avoid. Or it can put them under item 2 against
that item's "only", and the request is blocked for questions the human may leave unanswered. Neither
gives "the human answers those they know, and the rest stay `reason unknown`". The search of other
places (WAY-420; `task-cycle/change/SKILL.md` section 1) should have reached the template of the
request that is meant to carry the new questions. The author's search looked at `request_template.md`
only for "reasons of departures". Graded Important: wrong or fragile behaviour of the rule the task
requires.

Contradiction: no.

## Minor (within the task)

- **M1** — `elements/decisions/template.md:113-114` and `foundations/decisions.md:5780-5781`: the
  per-sentence rule gives a sentence the cycle writes on its own "a line saying that what was weighed
  for that sentence is `unknown`" unconditionally. The bullet for a whole entry of the cycle keeps two
  exceptions: ways that move with a part from another entry, and "a statement of the human names the
  ways weighed — then those ways, or `none considered`". The per-sentence rule drops both. Suppose a
  human names the ways weighed for a sentence the cycle writes into a changed or mixed entry. The
  per-sentence rule then says `unknown`, while the whole-entry bullet would keep the human's ways. A
  sentence moved with a part, and so not really written by the cycle, is covered by the template's
  rule at line 165-167. But "a sentence of its own" leaves it open whether that rule applies. Minor:
  rare, and the human's statement still stands in the task document.
- **M2** — `foundations/decisions.md:10099-10100` (WAY-168) and `product-guidelines/template.md:94-95`:
  "The reason of a rule that reads `none` in *Decision* is written by a change only for a rule the agent
  set itself." Taken word for word, this also forbids a change to write down a reason that a source
  gives — the earlier text of the guidelines, or a human's settlement that gives its reason. The next
  sentence covers only rules "for which no source gives the reason". The intent, and the wording of
  row 5, is "composes". "Writes its own reason only for ..." or "the agent's own reason stands only at
  a rule the agent set itself" would read right. Minor: the sense follows from the second sentence, and
  the wording mirrors the row.
- **M3** — `foundations/decisions.md:10119-10120`: the violating example of WAY-168 joins the new
  clause with the old one into a line of 145 characters ("settlement with no reason, stands in the rule
  as a fact; a rule of a styleguide repeats ..."). `foundations/decisions.md:5779` leaves a short line
  after the insertion. Polish only: the log has other long lines (985 before the change), and no check
  reads line length.

## Declined to judge

- Bringing the rule of part 2 into loop2's styleguide (`guidelines/styleguide-browser-view.md`), and the
  reasons accepted in loop2 PR #217: outside the task (task, *Out of scope*).
- Asking for the reason of a rule already at the settlement row in refinement: outside the task (task,
  *Out of scope*).
- `task-cycle/skill/foundation_step.md:43-46` ("an entry marked `the cycle's` takes it as that template
  gives for such an entry"): I considered it and set it aside. It still points to the template, which
  now holds the rule, so it is no stale statement.
- `product-guidelines/template.md:9` (the opening summary, "stands alone with its reason in one
  sentence"): set aside. It states the general case, and the bullet at line 88-96 refines it in the same
  file.

## Checks

- `git rev-parse HEAD` → `4e88c18430d301bfc9e5cf44d837c355593f9d7d`, the head given. `git diff` and `git log`
  of the range read whole (one commit).
- `python -B elements/common/foundation_check.py` (reviewed worktree) — exit 0, "0 errors"; no line
  of its output names WAY-07, WAY-134 or WAY-168.
- `python -B instruction-files/check_instructions.py` (reviewed worktree, per `installation/README.md`)
  — exit 0, "0 error, 0 warn, 5 info".
- `python -B task-cycle/change_file_sizes.py 0a0ec260aa37f28f1bb379df6ab8ecebaf06c116 4e88c184` — exit 0:
  `elements/decisions/template.md` 375→385, `foundations/decisions.md` 12885→12924,
  `product-guidelines/styleguide/template.md` 219→223, `product-guidelines/template.md` 152→159. No code
  changed, so the test of the size invariant (`function-and-file-size`, WAY-385) has nothing to measure,
  and I did not run it.
- `python -B elements/common/decision_index.py --sections` and the index of my selection (five sections,
  nine parts, seven decisions by ID) — exit 0 both.
- Word count of the binding paragraphs (a read-only Python script, splitting on spaces) — WAY-134:
  237 + 256 + 105 = 598 words; WAY-07: 66; WAY-168: 153 + 73 = 226.
- Manual: a search of every git-tracked file outside the log for "rejected options/ways", "ways not
  chosen", "*Rejected*", "unknown"/"the cycle's" in the skills of decisions and the task cycle, "its
  (short) reason", "reason unknown", "in one sentence", "list of rules", "finished screen", and "WAY-29"
  in `task-cycle/` and `product-guidelines/`. It showed the places above: I5's request template, the
  foundation step's pointer (declined), and the styleguide skills (decisions, not rules).
- Not run: the tests. The change alters no code and no test, the author ran `gate/run_tests.py` on
  `elements/common` and `product-guidelines`, and the full gate is the cycle's own run.
- No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `task-cycle/skill/request_template.md`, items 2, 5, 6 and the state table: to see where a question
  about a rule's reason can stand (I5).
- `task-cycle/skill/foundation_step.md` lines 20-60: the mark `the cycle's` and its pointer to the
  template.
- `task-cycle/change/SKILL.md` section 1: the method of the search for other places, so that I could
  repeat it.
- `installation/README.md` lines 76-86: the command of the instruction-files check.
- `product-guidelines/reading.md` (the beginning, to "Select and read"): to select guidelines.
- `foundations/invariants.md`: the entries whose *Part* names `decisions`, `product-guidelines` or
  `every` (25 headings). I read whole `skill-rule-source`, `outbound-link-reach`, `map-reference-target`,
  `guidelines-file-place`, `own-foundation-check-report` and `foundation-file-kinds`. None is touched.
- `foundations/glossary.md`: the headings, plus *binding part*, *binding sentence* and *guidelines*.
- `foundations/part_map.md`: the entries `decisions` and `product-guidelines`.

## Working copies

`.runs/review-whole/` in the reviewed worktree held the section list, the decision index, extracts of
WAY-05, -29, -100, -114, -263, -419 and -422, and a list of invariant headings. I removed it whole
before writing this report. No worktree was made.

## Unread material

I read 8 of the 45 decisions listed in full in my index whole: WAY-07, WAY-134, WAY-168, WAY-29,
WAY-422, WAY-263, WAY-419 and WAY-05. I read the other 37 by their binding sentences and *Scope* in
the index (WAY-114 among them), and the 189 decisions outside my sections by their questions alone.
Of those I opened none whole. WAY-100 bears on the change only through WAY-134's unchanged third
paragraph, so it stayed at its heading. No decision that bears on the change stayed unread.

My selection of guidelines is empty. The change writes no code and no test, only Markdown templates
and foundation text. So by `product-guidelines/reading.md` no file of the-way's `guidelines/` applies,
and `guidelines/coding.md` and `guidelines/testing.md` were not read. `elements/common/rules.md` and
`elements/decisions/examples.md` were not read: I wrote no entry.

## Searches not found or unclear

- I found no item of `task-cycle/skill/request_template.md` that holds a question about the reason of a
  guidelines rule (I5).
- Unclear: whether "a sentence of its own" in WAY-134 and the template covers a sentence the cycle moves
  from another entry (M1).
