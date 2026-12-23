# The way of working the skills share

This file holds, once, the steps every element's skill takes to write an entry (WAY-35). Each rule
of an entry stands in its element's template or in `rules.md` beside this file; a skill holds only
the way of working particular to its element, and adds it to the steps below at the places it
names (WAY-35). A fix to a rule goes to the template or to `rules.md`.

Paths under `elements/` below are those of the-way at the commit the product pins (WAY-34); in
the-way itself, those of the checkout or worktree the session works in.

## Critique before collective review

When an agent has finished a set of proposals that the human will review together, one fresh
agent critiques the complete set before it is shown. This includes entries added as consequences
of earlier proposals. The agent follows `elements/common/critique/SKILL.md` for the critique and for
an independently requested critique (WAY-120). Foundation entries a change writes are no such set:
the review of the change reads them, and the human accepts them at the
readiness approval, with the task
document or at the merge (WAY-10, WAY-114).

## How a skill asks

Every skill of the-way that asks the human asks this way
(WAY-113):

- A question stands as plain text in the conversation, never in a tool that opens a separate panel
  for a question or its options.
- A question of decision — a choice that settles something in a file — gives the ways open, what
  each costs, the cost of undoing it later included and written as one word where it is nil, and a
  recommendation with its weak point: the strongest argument against the way recommended, anchored
  in the material where the material gives one. Where that way is a shortcut and another would be
  right were cost no matter, the weak point names the other way and says why it is not
  recommended. The way recommended gives no less than the goal the material sets to the work — a
  task's goal in a plan, the need in a task document, the goal and the measure of success of a
  project definition — and where the goal compares the result with a model, no less than the model
  gives, feature by feature. A way that gives less stands among the ways, with what it lacks of the
  goal on its own line, and is never recommended; where no way reaches the goal, the question
  recommends none and says so. An agent that holds the goal not worth its cost asks that as a
  question of decision of its own — whether to change the goal, also where no way reaches it —
  settled where the goal stands: a plan with its owner, a project definition by the approval of its
  readiness (WAY-118), the goal of an independent task with the human in the same refinement, or, in
  its cycle, in the request, through a blocked draft request where the code cannot proceed without
  the change (WAY-227). Where the code can proceed without it, the question stands under *Fix or let
  through* of the request's description, and a merge with no answer keeps the goal.
- Once the human has chosen, and the choice enters the binding part of an entry, ask one question
  against the answer given: its anchor quoted from a sentence of the human or of the material the
  work starts from, asking whether the choice still holds against it. A choice that ends with the
  work passes without one, and so does a way the human took as offered when the question of
  decision named its weak point, anchored in the material; an answer in the human's own words, or
  one that adds a condition to the way, still gets the question.
- While a project definition or a task document is refined, the technology step included, the
  question against the answer is asked only where the answer contradicts a sentence the human said
  earlier, quoted in the question; an answer that changes a decision, or follows a loose remark, is
  written as given. That holds as well for the entries written during that refinement, such as the
  projected entries of a definition. In a task's cycle and where an entry is written outside such a
  refinement, the question stands as the bullet above gives it; the looser rule holds only before
  the cycle starts (WAY-113, WAY-315).
- In the whole refinement of a project definition, its rounds and its step of projected foundation
  changes, a question may also follow an answer where it takes the move of implication — "you wrote
  X; from X follows Y — does Y hold?" — anchored in a sentence of the human, or asks the reason of a
  decision that is costly to reverse, where neither the human's words nor the material give it. The
  refinement of a task keeps the bullet above (WAY-113).
- A question of assessment — what something is worth, what may go wrong, what is done today — is
  open, with no ways offered.

## 1. Read

- Read in full the element's `template.md`, `elements/common/rules.md` and this file.
- Read the element's examples: its `examples.md` where it has one. Where `examples.md` names
  entries by identifier or number, read each of them in the-way's `foundations/`, at the commit the
  product pins; where it holds entries itself, read them there. An element with no `examples.md`
  names in its template the entries of the-way that serve as its examples, and those are read
  (WAY-09, WAY-34).
- Select and read the product's foundation as "Reading the foundation" below gives it; the
  element's skill adds the entries its operation needs (WAY-150).
- Outside projected mode, where the product has no file of the element's entries, read
  `missing_element_file.md` beside this file before continuing.

## Reading the foundation

Use this method for the current foundation of the repository being worked on (WAY-150). It
selects what the work reads and is no search of the whole foundation, which step 2 makes once the
entry is settled (WAY-33).

Who selects (WAY-150): outside the task cycle — refining a task, defining, planning or leading a
project — the agent doing the work selects for itself. In the task cycle, the orchestrator of
`implement-task` selects by this method for its own judgments and for what each handoff names; the
reviewer of the whole change selects for its own review; and an agent writing a foundation entry
through an element's skill, in the cycle's foundation step or return step included, selects as the
skill's step 1 gives. Every other agent of the cycle reads what its handoff names, as its method
gives.

1. Name the parts the work touches by the part map's rules for assigning files: the parts of the
   files the work changes or is to change, and, for a file collecting entries about several parts,
   the parts the entries it writes or changes name (WAY-44). Where the work names no file yet — an
   idea, a project's scope — name the parts whose responsibility it changes, and a new part as a
   prospective one. Where a part is uncertain, read each candidate.
2. Select the decisions, have the script write the index of the selection and read it
   (WAY-150, WAY-21). The script is `elements/common/decision_index.py` of the-way, run as
   `python -B <the-way>/elements/common/decision_index.py --output PATH [switches] [ROOT]`; its
   docstring gives its switches and what it writes. `PATH` is a file in your own working
   directory that no commit takes in — in a task cycle, in the directory your handoff names for
   working copies. The index gives each selected decision its number, its question, its binding
   sentences and its *Scope*; the script's search by parts, `--part ID`, takes the place of a search
   of the `- **Scope:**` lines by hand, and *Scope* names parts by identifier alone, as
   `elements/common/foundation_check.py` holds it to.
   - A log divided into topical sections — one with a `## ` heading other than its list of
     withdrawn numbers: run the script with `--sections` and choose from the list it writes, by each
     section's heading and sentence, the sections of the work's topics. Run it again with
     `--section HEADING` for each of them and `--part ID` for each touched part: it lists in full the
     decisions of those sections and, by heading alone, the decisions outside them whose *Scope*
     names a touched part (WAY-150). Run through those headings, which hold the questions alone, and
     open whole each whose question points to a bearing on the work.
   - A log without topical sections: select by the parts the work touches, `--part ID` for each, and
     the index stands in for reading the decisions found whole.
   - Add with `--decision ID` the decisions the task's *Decisions in play* or the work's source
     names, and each decision whose sentence a test the work alters holds by a line `decision:`
     (WAY-02, WAY-150), as step 3 adds the invariants such a test cites. The ID is found by the
     value of its number, so `7`, `WAY-7` and `D-07` name one decision, and an ID the log has
     withdrawn lists its successors in full under a line that says why it was withdrawn, or that
     it has no successor, instead of ending in an error.
   - Read the index. Of its decisions, open whole only those the work changes, goes against or
     proposes another answer to, those the task or the work's source names, those whose sentence a
     test the work alters holds by a line `decision:` and those whose binding sentences leave open
     what the work has to do; of a decision the work goes against or proposes another answer to, the
     *Rejected* is read as well. An entry read whole is the range of lines from its heading to the
     next heading of any level, with its rationale and *Rejected*, since a section heading can
     follow an entry in the decision log, and `##` ends an entry in the other foundation files. An
     index line or a search hit locates a decision and states what binds; it never replaces the
     entry for a decision the work changes, goes against or answers otherwise. The log beyond the
     index, the entries opened and the decisions step 3 reaches by a link is not read.
   - The reviewer of the whole change, selecting for its own review in a task cycle, writes and
     reads the index of its whole selection, and states in its report how many decisions it read
     whole (WAY-150). It reads no decision of its selection by title: the run through the
     questions of the decisions outside the work's sections, above, is the one run through headings
     the method keeps.
3. Read the touched parts' entries of the part map; the invariants the work reaches (WAY-62) —
   those whose *Part* names a touched part or `every`, found by the same search of *Part*, and
   those a test the work alters cites by its line `invariant: <identifier>`; and the entries these
   and the decisions of step 2 link to — *Relations*, *Based on*, *Verification*, *Derives from*,
   *Rests on* — as far as the work needs them, each whole.
4. Read the glossary entries of the terms the work uses: of the product's glossary and, in a
   product other than the-way, of the-way's glossary at the pinned commit.

The selection is not recorded, nor compared with every *Scope* of the log (WAY-150). Where
relevance is uncertain, read more entries; read a file whole only where it is short, such as the
part map or the glossary. The templates, rules and examples of step 1 are read whole whatever the
selection.

## 2. Search the foundation

Once the skill has settled what the entry is, search the whole foundation once for the entries it
touches: those that name it or that it names, and those no written link joins to it — not only
those a link, a shared *Scope* or a shared *Part* leads to (WAY-33). Read each entry the search
finds whole (WAY-150): a decision's *Rejected* holds an option already weighed and refused, and
nowhere else says so. The search also asks:

- whether the entry uses a glossary term in another meaning than its entry gives, or a word in a
  meaning a reader who knows the product's field would not give it, for which WAY-95 gives the word
  an entry and which the glossary does not yet hold: such a word goes through
  `record-glossary-term` (WAY-95, WAY-99);
- whether the change brings what entries of the foundation wait for — an element's template, the
  part map, a script; each such entry is fixed in the same change, because an entry that says what
  holds until something exists turns false when it arrives, nothing leads from the arrival to what
  waits for it, and the authors of the waiting entries may be gone, so a fix left for later goes
  missing.

Each finding becomes a link the element's template gives, a change to one of the entries, or a
question in step 4, before the entry is accepted (WAY-33). The skill names what else the search
looks for in its element. The author does not repeat the search before the merge, and it leaves no
record; a reviewer who repeats a search for other places that state what the change altered checks
the author's claim and makes no second search of the foundation (WAY-33).

## 3. Draft

- Fill every field as the element's template and `rules.md` give it.
- Take every value from its source — the conversation, a document the human names, the product's
  files, the output of a command run for it — never from memory. A value the source does not give
  is a question in step 4 that proposes where to look for it, never the value itself, and the draft
  takes it only as read there (for the source of a fact, the environment-facts template, section
  'Source'; for a citation, the decisions template).
- A field its source is silent on is a question in step 4, never a `none` the agent writes
  (WAY-71); it is asked about before anything is written in it. What stays open after step 4 is
  written as `rules.md` gives it (WAY-71).
- A value that a closed list of the template does not hold is a question in step 4, never the
  nearest value on the list with a reason why it will do (WAY-54); the list grows as the template
  says.

## 4. Ask, show, write

1. Ask in one round about everything still open: a value the source does not give, with where to
   look for it and never the value itself; a choice, as »How a skill asks« gives a question of
   decision (WAY-113); a question of assessment, open, as that section gives it.
2. Show the whole entry with what the skill adds beside it, and one sentence of its meaning in the
   human's language. Write it on your recommendation; ask before writing only where you have no
   recommendation or the entry would change the meaning of an approved decision beyond what the
   approved task document or plan carries (WAY-30). The human accepts the meaning at the readiness
   approval for a projected entry, with the task document for an entry
   written whole from an accepted
   row of its *Settlements to record*, and at the merge for any other entry (WAY-114), a decision
   included that such a row is written as because the decision its column names cannot hold it
   within the limits (WAY-05).
3. Write the entry in its place in the file and run `elements/common/foundation_check.py` with
   `python -B` from the product's repository root, passing the switch `--skip-test-citations`: an
   invariant written here may read `test` while a later slice of the same change writes its test,
   and the switch skips the report of an invariant that reads `test` and which no test cites
   (WAY-321). Fix what the entry broke and run it again; an error the entry did not cause goes to
   the human.
4. What follows from the entry goes through these steps one at a time, each through the skill of
   its element: every entry that names this one, when its binding part changes (WAY-02, WAY-33);
   every link the entry names that the foundation does not hold yet (WAY-17); and each finding of
   step 2. The skill names what follows in its element.

## Projected mode

When writing an entry projected into a project definition, read `projected_mode.md` beside
this file for the differences from the steps above.
