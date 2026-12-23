# The project definition

A project definition says what a project is to achieve and what it rests on, before the project
is broken into tasks. The skills in `skill/` and `technology/` beside this file write it with a
human, and `readiness_check.py` checks what a script can decide at the readiness approval. The
decisions that set the rules below are cited beside them.

## What a definition is not

- It changes nothing in the foundation. It reads the foundation and projects changes to it; each
  enters the foundation with the first task whose code makes it true, or, where no code does,
  with the task the plan assigns (WAY-01; WAY-106; WAY-126).
- It holds no plan: phases, the order of work, the tasks and which task carries which decision
  stand in the plan of the project, whose form `plan/template.md` gives (WAY-36; WAY-106;
  WAY-142).

## Where it stands, and in what language

- The definition stands where the product keeps its projects. The product names that place in a
  `## Backlog` section of its root `AGENTS.md`, outside the block the-way's installer writes
  between `<!-- the-way:begin -->` and `<!-- the-way:end -->`:

  ```markdown
  ## Backlog

  - Projects: <a path from the root of the repository, a tool, or the key of the locations file>
  - Tasks: <a path from the root of the repository, a tool, or the key of the locations file>
  ```

  A place on the user's disk outside every repository stands in the section as a key of the
  locations file, never as a path; `backlog_place.md` beside this file says how it is read
  (WAY-101; WAY-107; WAY-320.)
- The text of the definition, its title included, is in the language the human opened the
  conversation in. The headings, the status line, the markers below and the projected entries
  are in English, whatever that language. The person deciding the project reads its content in the
  language of the conversation, and fixed structural words let later work resume and check the
  document.

## The form

```markdown
# <project name>

Status: definition — open: <the sections still open>

## Goal

## Background

## In scope

## Out of scope

## Inputs and constraints

## Deliverables

## Success

## Risks

## Open questions

## Touched parts and decisions

## Technology

## Projected foundation changes

## Approval record
```

The headings stand once each, in this order, and no other second-level heading stands in the
definition; a third-level heading may stand inside a section. A YAML front matter may stand above
the title where the place of the definition asks for one.

## The status line

| Status | When |
|---|---|
| `definition — open: <sections>` | some section above the approval record still holds `TODO`, or the step that settles the technology has not ended |
| `awaiting approval` | `readiness_check.py --before-approval` reports nothing: no section above the approval record holds a `TODO` it counts as a gap, no projected decision runs past the limits of its binding sentences, and no heading under which the check cannot read a decision stands in the section |
| `approved YYYY-MM-DD` | the approval record is written |

## Every section, and the words `none` and `TODO`

Every section holds text, `none` or `TODO`: `none` states that nothing is there, `TODO` that
something is known to be missing, as `elements/common/rules.md` gives them for an entry (WAY-71).
A section is never left empty.

| Section | What it holds |
|---|---|
| Goal | one sentence: what the project is to achieve and why that matters |
| Background | what the people the project serves do today without it and where that hurts; for a revised definition, which premise broke |
| In scope | what the project delivers, as a list whose top-level items the plan numbers in order and breaks the project into tasks from (WAY-146); the step that finds foundation entries takes the rules its lines carry |
| Out of scope | only exclusions that end with the project; an exclusion for good is a candidate projected decision (WAY-26) |
| Inputs and constraints | what the project starts from — documents, code, systems, decisions — and what its surroundings impose on it; a constraint that outlives the project is a candidate projected decision or environment fact |
| Deliverables | the concrete results |
| Success | the signals read after the fact and those read during the work; each carries its falsification condition |
| Risks | the risks, and the assumptions whose failure would change the result |
| Open questions | only questions for later, each with its place of resolution |
| Touched parts and decisions | what the foundation says of the project: the parts it touches, the decisions whose *Scope* names them, the invariants it may break |
| Technology | the technology choices the project needs, each with the entry that settles it; the skill `settle-technology` writes it, and it reads `TODO` until that step begins |
| Projected foundation changes | what the definition settles about the product, as projected entries of the foundation, each with one sentence of its meaning, below the line that records the step finding them |
| Approval record | who approved the definition and when, and the fingerprint |

- **Background, Success and Risks** hold what the human answered. The agent asks for them; what it
  finds in the material enters a question as its anchor, never the section. A fluent draft would
  make an agent's inference look like the human's decision.
- **A frame of success** — each signal or criterion under "Success" — carries one sentence saying
  what would show it false, marked `**OBALENIE:**` in a Polish definition and `**FALSIFIED IF:**`
  in an English one. A condition that could disprove success gives later work a way to judge it.
- **A deadline** appears under "Inputs and constraints" only when the human names one imposed from
  outside, in the human's own words, with how firmly it binds. The agent never asks for a
  deadline, never derives one from the material, and never argues scope or cost from it. A date
  imposed by the surroundings can constrain the work, while a date invented for planning makes the
  constraint appear to come from the human.

## What is not yet known

What is not yet known stands in one of three places:

1. something missing from the definition itself — its goal, scope or success — is `TODO` in its
   section;
2. an entry not yet worded is a projected entry whose binding sentence or definition reads `TODO`;
3. a question for later is an item under "Open questions".

## Open questions

Each question is an item of a list ending with its place of resolution — the breakdown of the
project, or one task of it, named:

```markdown
- Which records may a contractor view? — resolved in: breakdown
- How does the exporter handle a failed transfer? — resolved in: task: export records
```

A section without questions reads `none`.

The place a question names is its first assignment: once the definition has passed its readiness
approval, the project plan decides where each question is resolved, and moving a question to another
task changes the plan, not the definition (WAY-145).

## Technology

The section lists the technology and architecture choices the project needs — a language, a
framework, a library, a store of data, a way of logging in, a place to run — each with the entry
that settles it (WAY-121). The skill `settle-technology` writes it before the readiness approval
(WAY-121), after the step that finds the definition's foundation entries; until then it reads
`TODO`.

```markdown
## Technology

- Język i miejsce działania aplikacji — held by: DOC-02
- Magazyn dokumentów i ich właścicieli — projected: Where are documents and their owners stored?
```

- A choice belongs on the list when settling it later could change how the work is cut into
  tasks, or when it adds something the product has to run, pay for or back up; a choice one task
  can make and change alone stays with that task
  (WAY-121).
- As an exception to that rule, where the project brings behaviour a user sees in the running
  product, four matters of an agent's way to the running product — its logs, its interface, its
  development data and the place of its screenshots — are looked at, and each matter that no
  decision of the foundation settles for that behaviour stands on the list as a choice of its own,
  even where its answer adds nothing to run, pay for or back up, and even where the product has none
  of what the matter names, whose answer then says what an agent uses in its place; a matter a
  decision of the foundation already settles for that behaviour is not listed, and a decision of the
  foundation or a projected decision that leaves part of what the matter asks unanswered does not
  settle it. No definition has to hold these matters; a matter listed is an ordinary choice of the
  list, with its marker as the table below gives it (WAY-121, WAY-165).
- The logs ask where the record of what the running product does goes, how long that record lives,
  between deployments too, and how an agent reads it; the interface asks how an agent operates the
  product as its user does — through a screen in a browser, a call to its API or a command in a
  terminal — and how it sees what the product answers;
  the development data asks where the data comes from on which an agent checks the product's
  behaviour outside production, and how an agent brings that data to the state a check needs. Data
  set up from scratch and a dedicated test environment that persists are examples of options of
  that choice, none of them ruled out; the place of the screenshots asks where the files of the screenshots that an agent takes
  to show the human lie, outside the product's repository, and how the description of a request
  shows each as an image
  (WAY-165, WAY-316).
- A further choice stands apart from those four matters: how a human learns of a failure of the
  running product. It stands on the list as a choice of its own where the project runs the product
  outside the machine on which it is made, which holds unless the definition, or a decision of the
  foundation, keeps the product on that machine, and no decision of the foundation settles it, even
  where its answer adds nothing to run, pay for or back up. No definition has to hold it, the
  readiness approval does not check it, and an approved definition does not
  come back to the step for
  it. It is no matter of an agent's way to the running product, so whether an agent can read an
  option is a consequence like any other. A deliberate absence always enters its comparison, though
  it has no page of documentation, and the comparison anchors its consequences in the definition and
  in the pages of the other options; here this bullet prevails over the bullet below on the
  research of options, which would leave out an option with no documentation
  (WAY-270).
- Each item names one choice in the language of the definition, by what the product needs it
  for, and ends with one marker in English
  (WAY-121):

  | Marker | When |
  |---|---|
  | `— held by: <PREFIX>-<NN>` | a decision of the product's foundation settles the choice |
  | `— projected: <question>` | a projected decision of this definition settles it; the question reads as in that decision's heading |
  | `— open` | the step is still settling it; it blocks the readiness approval |

- An item may hold nested items under it, such as the human's preference for the choice, or the
  entry that a choice standing open over a silent entry, or over a decision the step opened for a
  reason to change it, changes, as `Changes: <PREFIX>-<NN>` or
  `Changes: <the question of a projected decision>`; they are no choices of the list.
- A decision of the foundation that holds a choice is material for the step, not a limit: where the
  step sees a reason to change it, the item stands `— open` over it instead of `— held by`, the
  decision's present answer is one option of the comparison, and the human's choice among the
  options is the consent to the change (WAY-313, WAY-314).
- The section never reads `none`: it records the decision that holds each choice, and a project
  whose choices the foundation already holds lists each of them `held by`
  (WAY-121).
- A choice the section settles no longer stands under "Open questions"; a question that asks
  several choices narrows to what it still asks.
- The options of each open choice come from research of that choice against the definition,
  never from a fixed list of stacks; the research of every choice that depends on no unsettled
  choice starts once the list is confirmed, each in a report of its own. An option the project's
  code is written in or against — a language, a framework, a library, a store of data — is weighed
  by whether its documentation shows that it uses explicit types, follows conventions of layout
  and naming and has current, versioned documentation, and whether a public record of its use,
  such as a package registry or a survey, shows it widely used within its language family; for a
  store of data, its types are those it declares for what it stores, and its family is that of its
  query language. An option lacking one of these properties is offered with what each lack means
  for the product, which the decision records if the human chooses it; an option with no
  documentation or with a project no longer maintained is left out with that reason, unless the
  human named it or the definition holds it as a constraint, and then it is offered with that
  reason as such a lack; every option is offered only after a critique that refutes every claimed
  difference no source supports
  (WAY-122).
- The human sees the options through their consequences for the product — what each costs, where
  it runs, what keeping it running takes and what changing it later costs — and chooses between
  them; where no difference with a consequence remains, the step recommends the simplest and
  cheapest option. The choices whose research started together reach the human together, in one
  message, one choice after another and in plain text, once every one of their comparisons has
  passed the critique and a fresh agent has checked that message, each choice with its
  recommendation and the weak point of the option recommended, save a choice with no option that
  reaches the goal, which has neither (WAY-123, WAY-113).
- In a choice of an agent's way to the running product, whether an agent can use an option is a
  consequence for the product: an option an agent cannot use stays in the comparison with that lack
  said as "an agent does not check the running product this way", and the recommendation passes
  over it. Where no option can be used by an agent, the recommendation goes by the other
  consequences and says in one sentence that no option lets an agent check the running product
  this way, so the check stays with the human
  (WAY-166).
- Where the options of a place to run differ in no consequence for the product and more than one
  of them is the simplest and cheapest, the step recommends, of those, the one an agent works with
  best: operated from a terminal, deployed by a script and documented in pages an agent can read.
  For a place to run, how well an agent works with an option decides nothing else: it leaves no
  option out of the comparison and is weighed against no consequence for the product
  (WAY-137).
- The option recommended for each choice the step settles, one a constraint of the definition
  settles included, is tested with a devil's advocate, a pre-mortem and a search for unknown
  unknowns; no choice a decision of the foundation holds is tested, and no decision already
  written is tested afterwards. The risks these tests give are hypotheses with no source, not
  differences claimed between options, so the critique of the comparison does not strike them,
  and they stand in the message beside the option recommended before the human chooses. The human
  who chooses that option takes its risks, and each risk taken reaches the decision of that choice
  in its *Rationale*, beside the lacks of the option chosen, marked as a hypothesis. Where the
  question of a choice recommends none, no option of it is tested before the human answers, and the
  step offers to test the one the human names (WAY-138). `settle-technology` leads both the tests
  and the offer.

## Projected foundation changes

The section holds what the definition settles about the product before the breakdown, as entries
of the foundation, projected: decisions, invariants, glossary terms, environment facts only where a
projected decision or invariant rests on them, and the changes to the part map whose every field is
known before the code. Restricting facts to what a projected rule rests on prevents a speculative
inventory of the surrounding world. The skill `find-foundation-entries` finds them with the human
and hands each to the skill of its element in projected mode, which writes it here. The section
reads `TODO` until that step begins.

While the step runs, the section holds its working table, so that a fresh agent resumes it from
the file. The headings of the columns stay in English; the rows are in the language of the
definition:

```markdown
### Candidates in progress

| # | Settlement | Kind | Source | What the next reader would guess | State |
|---|---|---|---|---|---|
| 1 | Dokument należy do dokładnie jednego obszaru roboczego | decision | material: opis produktu §5 | the document's ownership and access rules | accepted |
```

A row's state is `waiting`, `accepted`, `rejected` or `written`. Once every row is `rejected` or
`written`, the table goes and the section begins with the line that records the step:

```markdown
## Projected foundation changes

Candidates: 3 shown, 2 accepted — 2026-01-01

### Decisions

#### (new) — Who owns a document?

<the entry>

> **Meaning (pl):** <one sentence of the entry's meaning in the definition's language>

#### (new) — Where are documents and their owners stored?

<the entry>

> **Meaning (pl):** <one sentence of the entry's meaning in the definition's language>

### Invariants

#### one-workspace-per-document

<the entry>

> **Meaning (pl):** <one sentence of the entry's meaning in the definition's language>
```

- The line `Candidates: <rows shown> shown, <rows accepted> accepted — YYYY-MM-DD` stands first;
  with no row accepted, `none` follows it. Rejected rows are not kept.
- A decision `settle-technology` projects stands under `### Decisions` among the others and
  leaves the line as it is: it is no row of the step that finds entries.
- A subsection stands for each kind that has entries, in this order: `### Decisions`,
  `### Invariants`, `### Glossary`, `### Environment facts`, `### Part map`. Each entry is in the
  form of its element's template, its heading two levels lower:

  | Kind | Heading |
  |---|---|
  | decision | `#### (new) — <question>`; for a change of a current decision, `#### <PREFIX>-<NN> — <question>` |
  | invariant | `#### <identifier>`; for a change of a current invariant, its identifier |
  | glossary term | `#### <term>` |
  | environment fact | `#### <identifier>`; for a change of a current fact, its identifier |
  | part map | `#### <identifier> (changed)` with the whole entry as it will read |

- A projected change of an existing entry keeps its identifier in the heading, with no version:
  the task that writes it edits the entry in place (WAY-07).
- A new projected decision needs no number and no prefix: the task that writes it into the
  foundation gives them. Other projected headings keep the identifier their element requires.
- Below each entry stands one sentence of its meaning in the language of the definition, a line
  beginning with `>`; the human approves the meaning at the readiness approval,
  not the wording. No entry
  carries a field of approval: the approval record approves them all.
- At the readiness approval a projected entry holds whole what only the human gives
  at the project level: its
  binding sentence or definition and, for a decision, its *Rationale* and *Rejected*
  (`none considered` being the human's statement). A field that waits for the code or the world —
  a source, a verification, the parts, the links, each a line `- **<Field>:** …` with the indented
  lines that continue it — may read `TODO`, as may a meaning sentence; the task that writes the
  entry into the foundation completes those fields, and `elements/common/foundation_check.py`
  checks the rest of the entry there. `TODO` anywhere else in the section is a gap
  (WAY-118).
- The binding sentences of a projected decision keep the limits of a decision of the log, which
  `readiness_check.py` counts as `foundation_check.py` does (WAY-05): a paragraph of at most three
  sentences and 300 words, all its paragraphs together at most 600 words. A decision over a limit
  stops the readiness approval; the part that can change on its own moves into a projected
  decision of its own. A `###` heading that is none of the subsections above, and any other line
  under `### Decisions` that begins with `#` and is no decision heading of the table, are findings
  too, since a decision under them would pass unmeasured.

A section with no projected entry reads the line and `none`.

## Approval record

Until the readiness approval the section reads `none`. It is written once the human gives the
readiness approval, in this form and order:

```markdown
- Approved by: <who>, YYYY-MM-DD
- Definition fingerprint: <the fingerprint readiness_check.py --fingerprint prints>
```

The fingerprint is that of the definition's text from `## Goal` up to `## Approval record`, as
`relation-model/fingerprint.py` computes it. A definition whose text no longer gives its recorded
fingerprint changed after its approval, and goes through the readiness approval again
(WAY-118).
