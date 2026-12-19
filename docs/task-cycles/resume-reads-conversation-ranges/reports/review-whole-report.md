FAIL 9ce3c007c65f6f5061729a387ddc9e219fcf0105

# Review of the whole change — resume-reads-conversation-ranges

Range `33adedc8..9ce3c007` (one commit, `9ce3c007`); `git rev-parse HEAD` in the worktree is
`9ce3c007c65f6f5061729a387ddc9e219fcf0105`, the head given. One author, no plan, no spec, so no
slice reviews and no walk handed over between slices.

Counts: blocking 2, Minor 4, out of scope 0.

## Findings

### Critical

none

### Important

**I1 — `project-level/plan/skill/delegated_mode.md:5`: the reference to the reading rule points to no paragraph.**
The line now reads: "read that file and `project-level/lead/conversation_template.md` first. Verify
its product, plan and process pin, read it as that paragraph gives, with the requested change".
No paragraph is named anywhere before "that paragraph" in this file: the only antecedents are "that
file" (the conversation) and the template. The other three places say "the paragraph on resumption
of `conversation_template.md`" (`project-level/lead/skill/SKILL.md:56`,
`project-level/task/skill/orchestrated_mode.md:6`, `project-level/lead/answering.md:4-5`); this one
lost the name. Why it matters: item 6 of *To do* asks this place to refer to the reading rule in
place of "all turns"; a plan agent dispatched with a long conversation gets a reference it cannot
resolve and either guesses or falls back to reading the whole file — the 150–190 thousand tokens
the task removes. Evidence: the line itself; `git grep -n "that paragraph gives"` finds only this
line. Fix: "read it as the paragraph on resumption of that template gives".
Contradiction: no

**I2 — `project-level/lead/conversation_template.md:181-184` and `project-level/lead/skill/SKILL.md:215-217` read before deletion what WAY-426 (`foundations/decisions.md:6327-6335`) forbids, and WAY-426 does not carry the exception.**
WAY-426, which this change writes, binds "An agent that takes up work on a project refinement
conversation" to read the header, the turns from the last refiner's turn, every `### Human answers`,
the newest versions with the `### Answers` after them, "and an earlier part only where the text
read points to it by turn number, question ID or line". The template's cleanup paragraph, as item 7
of *To do* asks, has the project orchestrator — the agent working on the file at acceptance — read
"more than a resumption reads … every section `### Answers`", including `### Answers` sections that
stand before a question's newest version and that no text read points to. Item 7 is right in
substance (the deletion is irreversible, and an old conversation may hold an answer only there); the
defect is that the decision states the reading without this foreseen exception. The decisions
template (`elements/decisions/template.md:176-177`) gives: "An exception foreseen in advance is
written into the binding sentences … acting on it is then not a contradiction (WAY-30)". As written,
the change's files do what the entry it writes forbids, so a later reviewer comparing the cleanup
step with WAY-426 finds a contradiction, or an agent obeying WAY-426 reads too little before an
irreversible deletion (WAY-263). Fix: add to WAY-426's binding sentences that before the
conversation is removed the agent reads the newest version of every question, every `### Answers`
and every `### Human answers` section (the part not carried by row 1, marked `the cycle's` as the
`Actor:` addition is), or narrow its question to resumption and give cleanup its own clause; and
add the case to its *Verification* pair.
Contradiction: yes — WAY-426

### Minor

**M1 — `foundations/decisions.md:6342-6344` (WAY-426, *Verification*, `complies`), within the task.**
The example says a complying agent reads, "for a question the last refiner's turn names in one line,
the turn that holds its newest version". Reading that whole turn reads the replaced versions of the
other questions it holds (in `samouczek.md`, Turn 5 holds Q10's newest version and Q1's version that
Turn 14 replaced), which the binding sentence ("it reads no older version that a newer one
replaced") and the `violates` example forbid. Write "its newest version" in place of "the turn that
holds its newest version".

**M2 — `project-level/lead/conversation_template.md:108-122` (the `### Questions` part of the fillable file), within the task.**
The skeleton shows only the full block `#### Q<stable number>` with all fields, and no form of the
one-line mention WAY-427 asks for every other question (`Q10 — unchanged, newest version in Turn 5`).
A refiner that fills the skeleton gets no slot for it, and the skeleton is what invites rewriting
every question. A placeholder line under `### Questions` for the one-line mention would make the
form match the paragraph at line 48.

**M3 — `project-level/lead/skill/SKILL.md:147-148`, within the task (another place that states what changed).**
Step 3.2 still says the answering agent "reads all round questions and alone writes their answer
sections during that turn". After this change `project-level/lead/answering.md:14-15` tells it to
write answers into the fields of each question's newest version "and write no answer in a section of
your own turn". "Answer sections" reads naturally as the `### Answers` section of its own turn,
which is the habit the task's *Context* reports from `samouczek.md`. The author's search for other
places ("Edit only answer", "all turns", …) did not reach this wording. Say "their answer fields".

**M4 — `project-level/lead/answering.md:58`, within the task.**
The package paragraph says "found as the paragraph on resumption gives" without naming the file;
the reader has to carry "that file's paragraph on resumption" from the first paragraph, 50 lines
above. Name `conversation_template.md`, as `project-level/lead/skill/SKILL.md:155` does.

## Against the task

- Item 1: the resumption paragraph (`conversation_template.md:55-82`) lists header; whole turns from
  the last refiner's turn, or the whole file; every `### Human answers`; newest version and later
  `### Answers` for each question not written in full; an earlier part only where pointed to; no
  older replaced version. It keeps the three guarantee sentences word for word and says where each
  shows (last turn; newest version's *Answer review* and `### Human answers`; *Source* field).
  Carried.
- Item 2: listing of heading lines (and `Actor:` lines) with line numbers, reading chosen ranges, no
  content search, newest version = last heading, no script, no list of turns. Carried; the `Actor:`
  addition is needed (every turn of the skeleton and of `samouczek.md` has the same `## Turn N`
  heading and the same `###` sections for every actor, so the last refiner's turn cannot be told
  from headings alone) and is the cycle's, to be named in the request.
- Item 3: `conversation_template.md:48-53` and the bullet at `orchestrated_mode.md:19-21`, which
  refers to the template. Carried. The rule stands as its own paragraph right after the "Append
  numbered turns" paragraph rather than inside it; no consequence.
- Item 4: `answering.md:13-15` says "in the newest version of each question …, wherever that version
  stands". Carried; see M3 for the place in `SKILL.md` that still speaks of answer sections.
- Item 5: `SKILL.md:153-155` and `answering.md:56-59` say the package carries each open question
  with its full material, a question not written in full taken from its newest version. Carried.
- Item 6: `SKILL.md:56-57`, `answering.md:4-5`, `orchestrated_mode.md:6` refer to the paragraph;
  `delegated_mode.md:5` does not resolve — I1. `git grep -i "all turns"` finds no remaining copy.
- Item 7: `SKILL.md:215-217` and `conversation_template.md:181-184` read the newest version of every
  question, every `### Answers` and every `### Human answers`. Carried; its relation to WAY-426 is I2.
- *Settlements to record* row 1 → WAY-426, row 2 → WAY-427, both decisions, placed at the end of
  "Task refinement and readiness", next free numbers (425 was the last). Meanings kept. *Rejected*
  of WAY-426 holds the three ways of Questions 1 and 2 with the costs the source keeps; WAY-427
  holds "zostawić" with its cost and leaves out the separate task by `/park`, a way of the process
  (WAY-134). The cost given for "as before" adds "the file keeps growing with each round" to the
  source's "koszt pisania tur zostaje"; it follows from the answer to Question 3 and changes no
  meaning — not raised.
- Acceptance criterion 1: checked on `samouczek.md` (below): from the listing alone each question's
  last `#### Q<n>` heading and every `### Answers` heading after it are visible (Q10 at line 518 in
  Turn 5, Q18 at line 2027 "(restated; replaces the text of Turn 20)", Q21 at line 2214 in Turn 24;
  `### Answers` at lines 282, 671, 1079, 1411). Holds.
- Acceptance criterion 2: the same listing reads `samouczek.md` without rewriting it; every turn has
  its `Actor:` line two lines under its heading; the last refiner's turn is Turn 26 (line 2379),
  which writes no question heading, so every question is read from its newest version. Holds.
- Guarantees: none weakened by the text; the package still carries full material of each open
  question (item 5).

## Declined to judge

- `### Changes to human-question material` and `### Round package` sections of old answering turns
  (`samouczek.md` lines 690, 1100, 1431, …) fall outside the range item 1 sets; whether an old
  answering agent changed human-question material only there and not in the question's fields is
  a matter of old conversations whose range the human settled in Question 1 — outside what this
  change may alter.
- Whether an answering agent's interrupted in-place edit of a field in an older turn shows as an
  unfinished write: the same held before the change (edits in the last refiner's turn), and item 1
  fixes "the last turn" as the place; no behaviour this change alters.

## Structure of the code the change leaves

No script, test or other code changed; the rule `### Size of a function and a file` of
`guidelines/coding.md` covers scripts, so the size test was not run. Sizes from
`task-cycle/change_file_sizes.py`: `foundations/decisions.md` 12805 → 12879, `answering.md`
68 → 71, `conversation_template.md` 156 → 188, `lead/skill/SKILL.md` 225 → 230,
`plan/skill/delegated_mode.md` 29 → 29, `task/skill/orchestrated_mode.md` 89 → 92. No finding.

## Author's own-work check and walk

The own-work check names acceptance criterion 1, the right weak point; the author did not run the
listing on a real conversation. I ran it on `samouczek.md` (below): it holds. No running product is
touched; no walk applies.

## Checks run

- `git rev-parse HEAD` — `9ce3c007c65f…`, matches.
- `python -B elements/common/decision_index.py --output .runs/review-whole/sections.md --sections` — exit 0.
- `python -B elements/common/decision_index.py --output .runs/review-whole/index.md --section "Task refinement and readiness" --part project-level --part decisions --decision WAY-154 --decision WAY-155 --decision WAY-426 --decision WAY-427 --decision WAY-134 --decision WAY-150` — exit 0; 13 in full, 121 by heading.
- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B instruction-files/check_instructions.py` (command of `installation/README.md`, run in the reviewed worktree) — exit 0, "0 error, 0 warn, 5 info". No warning.
- `python -B task-cycle/change_file_sizes.py 33adedc8 9ce3c007` — exit 0.
- `python -B task-cycle/private_paths_check.py <file>` for each of the six changed files — exit 0 each; `git diff` grep for drive paths, home paths and note links — no hit.
- `python -B -m pytest installation/test_lead_installation.py -q` (reads `project-level/lead/skill/SKILL.md`) — exit 0, 4 passed, 28 s.
- `python -B -m pytest agent-instructions/test_skill_entry_points.py -q` — exit 0, 17 passed, 3 s.
- `git grep` for "all turns", "every turn", "whole conversation", "header and all", "On resumption", "paragraph on resumption", "that paragraph gives", "project-refinement", "conversation_template", "refinement conversation", "answer sections" — results used in I1, M3, M4 and item 6.
- Manual: `rg -n '^(#{1,4} |Actor: )' samouczek.md` in `loop2/.runs/project-refinement/` (read-only; 243 lines), plus lines 671-677, 690-695, 1079-1088, 1100-1105 cut at 300 characters — what it showed is under acceptance criteria 1 and 2.
- Not run: the size invariant test (no script changed); the full suite (the cycle's own run).
- No command ran longer than 15 minutes.

## Reaches beyond the dispatch

- `loop2/.runs/project-refinement/samouczek.md` (a product's ignored file, outside this repository), the heading listing and four short line ranges, read-only — to check acceptance criteria 1 and 2 on the conversation the task names.
- `elements/decisions/template.md`, whole — the form of the two decisions the change writes (I2, M1).
- `installation/README.md:76-90` — the command of the instruction-file check.
- `project-level/plan/skill/SKILL.md:24-30`, `project-level/skill/delegated_mode.md:1-14`, `project-level/lead/skill/technology_run.md:1-20` — other places that send agents to a conversation, for the search of item 6.

## Selection

Parts touched: `project-level` (the five instruction files) and `decisions` (`foundations/decisions.md`;
both new entries name `project-level`). Sections chosen: "Task refinement and readiness". Read: the
part-map entries `decisions` and `project-level`; the invariants whose *Part* names `every`,
`decisions` or `project-level` by their headings, and those that bear on Markdown text whole
(`foundations/invariants.md:1-115`, among them `tracked-file-private-paths`, checked above);
glossary entries "binding part", "binding sentence", "project orchestrator". Guidelines: none
selected — the change writes no code, test or user interface (`product-guidelines/reading.md`,
"Name the affected work").

## Working copies

`.runs/review-whole/` in the reviewed worktree (`sections.md`, `index.md`) — removed before return.

## Unread material

Decisions of the index read whole: 5 (WAY-134, WAY-154, WAY-155, WAY-426, WAY-427). WAY-150 read in
its binding sentences in the index only; the 121 decisions listed by heading were run through by
their questions and none opened (WAY-05, WAY-19, WAY-30 are relied on through
`elements/decisions/template.md`, read whole, not through their entries). Guideline files: none
selected; `guidelines/coding.md` and `guidelines/testing.md` not read, since no code or test changed.

## Searches not found or unclear

- Where the marks `row 1` / `row 2` / `the cycle's` of WAY-426 and WAY-427 are recorded: not in the
  entries and not in the commit message; presumably the request carries them — the `Actor:`
  addition to WAY-426 has to be named there.
- Whether old answering agents of `samouczek.md` changed human-question material in the question's
  fields or only in their own `### Changes to human-question material` sections: unclear from the
  300-character cuts read (Turn 6 says its answer stands "in its Answer field"; the changes section
  does not say).
