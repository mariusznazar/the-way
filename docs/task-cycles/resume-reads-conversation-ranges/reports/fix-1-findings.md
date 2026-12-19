# Findings of the review of the whole change (head 9ce3c007) — for the fix

Blocking findings, in the reviewer's words, then the Minor findings within the task.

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
