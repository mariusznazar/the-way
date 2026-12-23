# Decision entry template

This file defines how an entry in a product's decision log (`foundations/decisions.md` in the
product's repository) is written. The log says what binds today: one entry for each decision, which
a change edits in place, while git keeps its earlier wordings (WAY-07).

The rules of form the elements share — the language of an entry, the words `none` and `TODO`,
references and identifiers — stand in `elements/common/rules.md`; this template holds what is
particular to a decision (WAY-35).

## Where entries go

- A product keeps all its decisions in one log, `foundations/decisions.md`, whatever they are
  about (WAY-18). The log may have topical sections, each a `## ` heading with one sentence of what
  it covers, its entries keeping their numbers. In a log so divided a new entry goes at the end of
  the section of its topic, or, where no section fits, into a new section, heading and sentence,
  opened at the end of the log before the list of withdrawn numbers; the request that adds the
  entry names that section. A log without topical sections takes a new entry at its end.
- Each decision is one entry under its number, with no version: a change edits the entry in place,
  on the main branch as before it, and the entry holds only its current wording (WAY-07).
- Numbers carry the product's prefix (WAY-19). The forms below use `WAY`, the prefix of this
  repository.

## Decision entry

```markdown
### WAY-NN — <the question this decision answers>

<1–3 binding sentences, at most 300 words, that answer the question>

<1–3 binding sentences, at most 300 words, for a part of another question this entry answers, one
paragraph for each such part; none where there is no such part>

<optionally 1–3 binding sentences, at most 300 words, for a part of the question of the heading that
the entry sets apart, one paragraph for each such part>

(all the binding sentences of the entry, its paragraphs together, at most 600 words)

- **Scope:** <parts from the part map>
- **Based on:** <environment facts by identifier and sources quoted, joined by ` · `> | TODO — <what is missing, with its source> | none
- **Relations:** derives from WAY-x · narrows WAY-y | TODO — <the decision, and where it is expected> | none
- **Verification:** invariants: <identifier> · <identifier>. No invariant and no test checks <the
  part, in a few words>. An agent compares a change with that part:
  - complies: <…>
  - violates: <…>
- **Origin:** <where the full reasoning lives> | recovered from the code at <place> | none

*Rationale:* <…>
*Rejected:* <…> | none considered | unknown | those joined, each for the part of the decision it concerns
```

- The question names a choice someone could answer otherwise; "what do we take from X" or "what
  changed" is no question, and what such a list carries goes to the decisions that carry each rule
  (WAY-19). How a decision that adopts a practice from outside names it stands in WAY-100.
- *Scope* names parts of the part map, never file paths (WAY-21).
- *Based on* names every source outside the product that the decision rests on, joined by ` · `:
  once the environment facts element has entries, an environment fact entry, by its identifier
  alone, for every citation that, once it stopped being true, would call the decision into
  question — a finding about agents or models, the behaviour of a tool the process uses; any other
  source as its address, the place in it, the passage quoted word for word and the date it was read
  (WAY-90).
- A measurement that the product's own people made — its author and its agents — and whose record a
  reader of the product's repository cannot open is no such source and gets no fact entry: its result
  stands in *Rationale*, or in *Rejected* where it weighs a way not chosen, with what was measured and
  under which conditions, and that prose says that the measurement is the product's own and that its
  record is not open to a reader of the repository. A measurement whose report a reader can open at
  an address is a citation, and a fact where the point above asks for one (WAY-90).
- What is not yet known, or the decider's own motive, is no source outside the product.
- Where the decision's source is silent on what it rests on, *Based on* reads
  `TODO — <what is missing, with its source>`, never a bare `TODO` and never `none`; the main branch
  may hold it, and a change that leaves one there puts it before the human (WAY-71).
  `elements/common/foundation_check.py` reports a bare `TODO` there as an error. Where the source is
  silent on only some of what the decision rests on, the known facts and sources stay named and the
  missing one is the last item, `<fact> · TODO — <what is missing, with its source>`; its
  description runs to the end of the value, so a comma or a ` · ` inside it joins nothing
  (WAY-71). *Origin* never reads `TODO`. *Relations* takes it only as
  `TODO — <the decision, and where it is expected>`, for a decision the entry derives from that the
  foundation does not hold yet, whether or not a project definition projects it; it is the last
  item after the known relations, `derives from WAY-x · TODO — <the decision, and where it is
  expected>`, and its description runs to the end of the value as in *Based on*. The script reports
  a bare `TODO` in *Relations*, a `TODO` behind a relation type (`derives from TODO`), and any
  `TODO` in *Origin*, as an error (WAY-71).
- *Relations* and *Verification* follow "Relations and precedence" and "Verification" below;
  *Origin* follows "Origin" and "Recovered decisions".
- *Rationale* and *Rejected* are prose which, where the entry's author writes it rather than
  quotes a source, names no file, script or count — a count being how many files, tests or entries
  of its foundation the product holds; a measurement the choice rests on may stand, with what was
  measured and under which conditions, never as a general bound — nor what the process's own tools
  do or lack today, and does not tell how the decision was reached (WAY-05, WAY-29). What a decision forces on
  later work stands in a binding sentence or a field, never in prose (WAY-05).
- `none considered` in *Rejected* says the human weighed no other way; `unknown` says nobody knows
  what was weighed.
- The *Rejected* of a decision written from a row of a task's *Settlements to record* holds the
  ways not chosen that the row's source keeps — under the answer in *Questions to settle* that the
  row's *Source* names, or in that *Source* itself — each with the cost or the reason kept beside
  it — or, where the source keeps none or keeps only a cost of the process (a gate to reopen, a
  step to repeat), with `no cost to the product known`; a way that is itself a way of the process
  rather than of the product, such as how or when an answer is recorded, is the one way kept by
  the source that stays out; `none considered` where the human said so; or `unknown`, written with
  no question to the human. A way the writer derives — from what the cycle would otherwise guess, from the cost of
  the way chosen, or from the foundation — never enters it (WAY-134). Where the row adopts a
  practice from outside the product, the parts of the practice the decision leaves out are among the
  ways the row's source keeps when the human weighed them, and then stand in *Rejected*; where the
  source keeps none, *Rejected* holds no left-out part, and the decision names what it takes from
  the practice in its binding sentences or *Rationale* (WAY-100, which WAY-134 narrows here).
- The *Rejected* of a decision marked `the cycle's` that the cycle writes whole on its own takes
  `unknown`, unless it takes ways that move to it from another entry with a part of that entry, or a
  statement of the human names the ways weighed — then those ways, or `none considered` where the
  human said so. A decision of which the cycle writes only some sentences follows the next point.
- The *Rejected* follows the source of each part of a decision, not the mark of its entry (WAY-428).
  A change to a current decision keeps the ways its *Rejected* holds for the parts the change
  leaves; a sentence the change writes from a row adds the ways that row's source keeps, as for a
  decision written from a row; a sentence the cycle writes on its own adds a line saying that what
  was weighed for it is `unknown`, unless the ways move to it with a part of another entry or a
  statement of the human names the ways weighed, which then stand. A sentence the change rewrites
  keeps its old ways, except the one the new wording takes, which is no longer rejected, and gains
  the ways of its row or the line `unknown` as a sentence added; the old ways it keeps are no way
  the writer derives (WAY-07). A new entry made of rows and of the cycle's own sentences takes the
  same mix, and only an entry the cycle writes whole on its own takes `unknown` for the whole
  field.
- In the decision of a technology choice a project or a task settles, the lacks of the option chosen
  and the risks the human took with it stand in *Rationale*, each risk marked as a hypothesis, never
  in *Based on* (WAY-138). The writer of a decision from a row whose *Source* names a question a run
  of the step that settles technology settled reads that question: its *Not chosen* gives *Rejected*,
  its *Based on* gives *Based on*, and its *Lacks* and *Risks taken* give *Rationale*. Where the
  choice changes a decision, the writer edits that decision in place (WAY-30), the human's
  acceptance of the task document being its approval.
- Every field of a decision takes `none` and `TODO` as `elements/common/rules.md` gives them
  (WAY-71).

### Fields and their readers

A field stays in the template only while someone or something reads it (WAY-05).

| Field | Who reads it, when |
|---|---|
| number (heading) | references from entries, tests and code (WAY-02); `elements/common/foundation_check.py`, which reports a number the log does not hold |
| question (heading) | the author and the skill: does the log already answer this question (WAY-19); an agent reading the index of a selection of decisions (WAY-150) |
| binding sentences | an agent comparing a change with the decision (WAY-12); an agent reading the index of a selection of decisions (WAY-150); the author's search of the foundation (WAY-33); `foundation_check.py`, which compares them with the quotation of each line `decision:` of a test (WAY-02), with those at the base to find a decision a change alters (WAY-12), and counts the sentences and the words of each of their paragraphs, and the words of all of them together, in every decision, reporting an excess as an error in one a change adds or alters, a different division into paragraphs included, and listing it in any other (WAY-05); `project-level/readiness_check.py`, which counts the same limits, with the same code, in each decision a project definition projects (WAY-05, WAY-118) |
| Scope | finding the decisions for a change (WAY-21); the index of a selection of decisions, which gives it beside each (WAY-150); `foundation_check.py`, which reports a part the map does not hold |
| Based on | the author of a change to a fact or a source, searching for what rests on it (WAY-33); `foundation_check.py`, which reports a fact the foundation does not hold |
| Relations | an agent meeting two decisions that collide (WAY-25); the author's search of the foundation (WAY-33) |
| Verification | its invariants: whoever looks for the checks of the decision, and `foundation_check.py`, which reports an invariant the foundation does not hold, and an invariant whose *Derives from* names the decision while this field does not name it, as an error where a change adds or alters either entry and as a listed line otherwise (WAY-12); its words for the part no invariant and no test checks: an agent comparing a change with the decision, who learns which part no gate run checks, and a reviewer, who looks there for a part that has no check (WAY-419), while the script does not read them (WAY-12); its pair of examples, for such a part: an agent comparing a change with the decision (WAY-12) |
| Origin | whoever wants to change the decision and needs the full reasoning (WAY-29) |
| Rationale | the agent in a borderline case; a human considering a change |
| Rejected | the agent proposing an option already weighed, who says what has changed since; the search of the foundation (WAY-33) |

## Binding sentences

- One to three sentences, in at most 300 words, answer the question of the heading, in the first
  paragraph under it. A part of another question that the entry answers, which cannot change without
  the entry (WAY-19), has its own paragraph after that one, one paragraph for each part. Each part
  of the entry's own question, the question of its heading, that the entry sets apart may also have
  a paragraph of its own after the first. Each such paragraph has one to three sentences and at most
  300 words, no limit stands on the number of paragraphs, and the binding sentences of one decision,
  all their paragraphs together, have at most 600 words (WAY-05).
- `foundation_check.py` counts the limits of a paragraph and the limit of all the binding sentences
  together in each decision that a change adds or whose binding sentences it alters, a different
  division into paragraphs included, and reports an excess as an error; an older entry over a limit
  meets them when a change next alters it, and until then the script only lists it. It counts a
  sentence as the point on the line `decision:` in "Verification" gives the start of one, and a word
  as a run of characters between spaces (WAY-05). The readiness check of a project definition
  (`project-level/readiness_check.py`) counts the same limits, with the same code, in each decision
  a definition projects, and stops the readiness approval at one over a limit (WAY-118).
- Where a sentence does not fit the decision within these limits, the agent writing the entry moves
  a part that can change on its own, a question of its own ("Changing a decision"), into a new
  decision, which a task's cycle marks `the cycle's`, so that the human sees it at the merge. The
  reasons and the rejected ways that the old entry holds for the moved part move with it, since they
  are what tells why that part binds. It
  drops no meaning of the other sentences and moves no binding sentence into *Verification*,
  *Rationale*, a pair of examples or a file of guidelines. It asks the human, in a task's cycle at
  a blocked draft request, only where no part can be split off. A kept row of a task's *Settlements
  to record* that the decision its column *Goes to* names cannot hold within the limits is written
  as such a new decision (WAY-05).
- A decision whose question holds for the whole product or for a whole part of it — what a role
  means, which controls the screens build on — answers it without naming how one screen, one
  endpoint or one other place applies the answer. A use that keeps the answer needs no sentence:
  the review of each change compares the use with it. A use that departs from it is a question of
  its own, answered by a decision — the decision of that place or a new one — that names the first
  as `narrows` (WAY-19, WAY-25).
- Present tense, describing a state that is to be true, concrete enough to check (WAY-05).
- Normative words — *must*, *must not* — appear only here, in lower case.
- The words *should* and *will*, exclamation marks and the keywords of RFC 2119 in capitals (MUST,
  SHALL, SHOULD, MAY, REQUIRED, RECOMMENDED, OPTIONAL) do not appear; other words in capitals, such
  as `CI`, do (WAY-05).
- Say what is, rather than what is not, unless the forbidden thing is concrete and visible in
  a change.
- An exception foreseen in advance is written into the binding sentences ("X is allowed when
  Y"); acting on it is then not a contradiction (WAY-30).
- A binding sentence states what holds today and names no stage of the product, such as "in the
  MVP": a decision holds until a change replaces, narrows or withdraws it (WAY-01, WAY-22,
  WAY-24).

## Decision or invariant

- An **invariant** names its method of checking and says nothing about why, or about what was
  rejected (WAY-22).
- A **decision** is a choice between options, with a rationale. It binds later work until a change
  replaces, narrows or withdraws it, including what cannot be checked on a commit: direction,
  trade-off principles, non-goals (WAY-22).
- **Test:** can you point to a commit on which the sentence is false? Yes — it is an invariant.
  It is about a choice or a direction — it is a decision (WAY-22).
- **Plan test:** does the rule still bind once the change that brings it is merged? No — it
  belongs to the plan of that work, or to the choices of its cycle record where no plan is
  written, not to the log (WAY-36).
- **Where it goes:** a settlement that passed the plan test goes through five questions, in this
  order. The first "yes" names its place; what passes all five is an entry of the log.
  1. "Is it an instruction for how an agent works?" — it goes to a skill or an instruction file,
     except the answer on a matter of an agent's way to the running product — its logs, its
     interface, its development data or the place of its screenshots: that answer is a decision of
     the product though it tells an agent how to work, and a skill of the product may hold the steps
     of operation and cites the decision (WAY-121).
  2. "Is it a rule only for how to write code, tests or the look of the product?" — it goes to the
     guidelines of that discipline, as a rule with its reason in one sentence; a rule that carries a
     choice with a real cost stays a decision and the rule names it.
  3. "Is it a single text, number, list or location?" — it goes to the product's data or code, with
     the test that holds it and, where the reason is not obvious, a comment at the value.
  4. "Is it only the lack of a feature?" — it is not written, unless another entry stands on it
     (WAY-26).
  5. "Does an entry of the log already answer the question it answers, in whole or in part?" — it
     becomes a sentence of that entry ("Changing a decision").

  An entry stands only where someone who does not know the decision would do otherwise and a test
  that stops them would not tell them why.

  In the log of the-way itself, question 1 reads "Is it an instruction for how an agent works and
  does it stand in one skill or template of the-way?": the rule stands there with one sentence of
  its reason, and is an entry only where it carries a choice with a real cost, one for which someone
  could reasonably propose the rejected way, in which case the skill or template names the
  decision. In a product's log question 1 stays as above (WAY-293).
- A test holds a decision's sentence by a line `decision:` ("Verification"); a sentence so held gets
  no invariant derived from the decision, and an invariant stays for a rule with no choice behind it
  and for a rule on which several decisions stand (WAY-22). A decision names in *Verification* the
  invariants derived from it and the part of its sentences that no invariant and no test checks,
  and describes no test (WAY-12).

## Changing a decision

- A number stands for the question a decision answers, carries the product's prefix and is given
  in the order entries are written; a new question gets the next free number, a question
  independent of every existing entry included (WAY-19). A part of another question that an existing
  entry answers, or a part of its own question that it sets apart, is a sentence of that entry where
  it cannot change without changing that entry; the first stands in a paragraph of its own and the
  second may, as "Binding sentences" gives. A part that can change on its own is a question of its
  own with its own number (WAY-19). No entry and no withdrawn number holds the next free number.
- A change to a decision edits its entry in place: the binding sentences, the fields, *Rationale*
  and *Rejected* describe the decision as it then stands, never the change (WAY-07, WAY-19).
- A human accepts the changed meaning by merging the request that carries the change (WAY-14),
  unless the change was written whole from an accepted row of a task's *Settlements to record*,
  whose meaning the human accepted with the task document (WAY-114); a row written as a new
  decision because the decision its column *Goes to* names cannot hold it within the limits is
  accepted at the merge all the same (WAY-05).
- When a new decision answers a question that an older one answered in passing, the sentence moves
  to the new decision, and the older one loses it in the same change (WAY-19).
- A decision no longer needed leaves the log in the change that ends it: its number goes to the
  list of withdrawn numbers, and that change rewrites every reference to it (WAY-02, WAY-18).
- A decision that narrows another — named `narrows` in its *Relations*, or one whose binding
  sentences go against a decision it derives from in a narrower area, which is a `narrows` left
  unrecorded — leaves the log only with the area where it prevails carried into that other decision
  or into the skill or template that takes the rule, or it stays. A decision whose *Rejected*
  refuses the move that would withdraw it stays.

## Withdrawn numbers

- A withdrawn number stays withdrawn: it never names a decision again, and nothing refers to it.
- The log carries its withdrawn numbers in one list after its last entry — in a log divided into
  topical sections, after its last section, under the heading below, which is no section — in this
  form; a log with none leaves the list out:

  ```markdown
  ## Withdrawn identifiers

  | Identifier | Why | Successors |
  ```

- *Why* says why the decision was withdrawn. *Successors* lists the numbers of the decisions that
  took its place, joined by ` · `, each a decision or a withdrawn number of the log, or reads
  `none`.
- `elements/common/foundation_check.py` reports a withdrawn number that stands as an entry or twice
  on the list, a reference to it anywhere outside the list, and a successor the log does not hold.

## Relations and precedence

- *Relations* use a closed list of two types: `derives from` — a higher decision this one serves;
  `narrows` — a decision this one deliberately goes against in a narrower area. The list is closed
  because a relation type each author reads differently tells a reader nothing, so each type is
  defined once. The `TODO` of *Relations* is no third type but the gap where the decision a relation
  would name is not written yet.
- A relation names the other decision by its number alone, as `derives from WAY-01` (WAY-02), and
  is written in the entry that depends on the other (WAY-18).
- Where two decisions both apply and collide, the one that prevails names the other in
  *Relations* as `narrows`, and its binding sentences state the area where it prevails; nothing
  follows along a chain, and two decisions that narrow each other are an error (WAY-25).
- A collision between two decisions with no precedence recorded is never settled silently by the
  agent that meets it. Where what the human accepted gives the outcome and the change may write
  the decision that prevails, the change records the precedence in that decision and its request
  names it with the passages of what the human accepted that give the outcome, for the human to
  accept at the merge; otherwise the work stops and a human records the precedence by an edit
  (WAY-25).

## Verification

- *Verification* names, after `invariants:`, the invariants of the product's invariants file that
  derive from the decision, each by its identifier, and only where such invariants exist; each of
  them names the decision in *Derives from* (WAY-12, WAY-17).
- A test that holds a sentence of the decision carries beside it a line `decision:`: a comment in a
  tracked file whose name does not end in `.md`, in the comment forms of the line `invariant:`, that
  holds `decision:`, one decision number as its heading writes it, and one quotation in straight
  double quotation marks to the end of the line, a closing `*/` or `-->` allowed after it. The
  quotation holds no `"`, begins at the start of a sentence of the entry's binding sentences — the
  start of them, the start of one of their paragraphs, or the first word after a full stop and a
  space, the full stop not standing inside a passage between quotation marks, `"…"`, `“…”` or `„…”`,
  which is no end of a sentence — and holds at least three words; it stands in the binding sentences once every run of
  spaces and line breaks is replaced by a single space. The line stands at the test that holds the
  sentence; each test that holds a part of the sentences carries a line of its own, and a test that
  holds sentences of several decisions carries one line for each (WAY-02).
- *Verification* names in an ordinary sentence, with no label of its own, the part of the binding
  sentences that no invariant and no test checks, in a few words (WAY-12). Where they check no
  part of the decision, one statement says so for the whole of it and lists no parts. A test counts
  only by its line `decision:`: a part whose test has no such line reads as unchecked until the
  author of the line adds it.
- *Verification* says nothing of what a test checks and gives no test's path, name or number: the
  lines `decision:` find the tests (WAY-12, WAY-18).
- An entry may still hold a description of its tests, the clause `tests:` of the earlier form. The
  description is no evidence that a test exists. It stays until a change touches the entry's binding
  sentences, its *Verification*, or a test that holds a sentence of it: what the test checks or its
  line `decision:`. A move or a new name of the test's file is no such touch. An entry that no
  change touches so keeps it, with no term.
- The change that touches the entry removes the description and keeps the rest of the field. Its
  writer first opens the tests of the decision and compares them with the description. A part that
  the description names and no test checks moves to the unchecked part.
- A pair of examples, `complies:` a change that keeps the decision and `violates:` one that breaks
  it, stands only for a part that no invariant and no test checks, for an agent comparing a change
  with that part (WAY-12). The writer adds one where the boundary of such a part is unclear. A
  decision that neither a test nor an invariant holds carries a pair also where its boundary is
  clear. A pair the entry holds is not removed only because the boundary is clear.
- A decision whose sentence a test holds in whole carries no pair; one whose test holds part of it
  carries a pair only for the part no test holds. The violating example is code that goes against
  the decision while its entry stays as it is, never a change that replaces the decision together
  with its code (WAY-12).
- A decision whose sentence a test holds keeps its *Rationale* and *Rejected* whole: a test cannot
  say why, and the pair of examples is all that goes (WAY-12).
- With no invariant to name and no unchecked part, *Verification* is `none`. It means "no
  invariants and no unchecked part", not "nothing holds the decision": tests with their lines
  `decision:` may hold all of it. Each part of the field stands alone:

```markdown
- **Verification:** invariants: <identifier> · <identifier>.
```

```markdown
- **Verification:** No invariant and no test checks <the part, in a few words>.
```

```markdown
- **Verification:** No invariant and no test checks any part of this decision. An agent compares a
  change with it:
  - complies: <…>
  - violates: <…>
```

## Trade-off principles and non-goals

- A trade-off principle is an ordinary decision. Its question is "What do we choose when A
  conflicts with B?", its binding sentence "When A conflicts with B, we choose A.", and its
  *Rationale* names the problem the principle solves (WAY-26).
- Precedence between principles is recorded pair by pair, as between any two decisions: the one
  that prevails names the other as `narrows`. There is no single ranked list (WAY-25).
- A non-goal is an ordinary decision, one per non-goal: "The product does not do X", with the
  reason (WAY-26). What the product does not do only because no work has brought it yet is no
  non-goal: where later work builds on it, a decision states what the product does today (WAY-26).
  Non-goals live only at product level; a task's exclusions live in its plan,
  or in the choices of its cycle record where no plan is written (WAY-36).
  A non-goal that can be checked on a commit gets a derived invariant, or a test that holds its
  sentence by a line `decision:` and no invariant (WAY-22).

## Origin

*Origin* points to where the full reasoning lives: a research document, a design document, a
merge request, a ticket, or a file at a fixed commit — never to anything deleted when its task
closes. When the whole reasoning is in the entry, it is `none`. Documents go in *Origin*;
*Based on* names sources about the world. The task a decision was made in is not recorded, and a
task document is never named in *Origin*, wherever the product keeps its tasks: the place of tasks
is where work is found, never a source an entry points to (WAY-27). What it holds of the reasoning
goes into the entry's *Rationale* and *Rejected*; *Origin* then reads `none`.

## Recovered decisions

A decision recovered from the code of a product (WAY-29):

- *Origin* is the one sentence `recovered from the code at <place>`, naming where in the code the
  decision shows.
- *Rationale* and *Rejected* are `unknown`, quoted from a source with that source, or given by a
  human who knows them. A rationale an agent proposes goes to a human as a question, never into the
  entry.
- The description of the commit, or of the merged request, that brought the shape of the code is a
  source: the agent looks there before it writes `unknown`, and quotes what it finds with the
  identifier of the commit.

## Examples

`examples.md` names, by number, the decisions of this repository's log (`foundations/decisions.md`)
that show the form of an entry; they are read there, in the commit of the-way a product pins,
instead of being copied (WAY-05, WAY-34).
