# Findings of the review of the whole change to fix (Minor, within the task)

No blocking finding. Reviewed head 8315a4a55373e61d8cb6b0ef8a77e67227bc1392; the words below are the reviewer's.

**M1 — within the task.** `project-level/lead/skill/SKILL.md:12` still says, unqualified, "After a
merge, do not recheck ready dependent documents; the task cycle checks and adapts sources at its own
start", while the change adds at `project-level/lead/skill/SKILL.md:83` "Where you see such a change
yourself, ask the human, showing what changed and which passage of the task document it touches",
and WAY-425's complying example (`foundations/decisions.md:5664-5665`) has "an orchestrator that
sees a merge change what a passage of a ready document stands on asks the human". The two read
together (do not look on purpose; ask where you happen to see it), so no sentence contradicts the
other, but an orchestrator that takes the opening sentence literally will rarely "see" such a change
after a merge, which is exactly the moment WAY-425 has in mind. Why it matters: the route where the
orchestrator itself notices the change (Answer to the task's first question: "gdy zmianę widzi tylko
agent, pyta z gotowym dowodem") can go quiet in practice. A clause at `SKILL.md:12`, such as "but
where you see that a merge changed what a ready document stands on, step 1 gives what to do", would
close it. Evidence: the two quoted lines; `git grep "recheck ready"` finds the opening sentence as the
only statement of that rule, so the author's search for other places (which did not include it) left
it untouched.

**M3 — within the task.** Lines the change adds run past the width of the surrounding text, though
the second commit is named as rewrapping *Rejected* of WAY-153: `foundations/decisions.md:5438`
(about 150 characters: "host — it couples observation to a host-specific executable; inferring
completion from a local trace — unfinished or abandoned work looks delivered;"),
`project-level/task_line.md:4` and `:6`, `project-level/task/skill/draft.md:16`; and
`foundations/part_map.md:94-96` leaves a three-word line ("derivation of the"). No rule of the-way
sets a width for Markdown, so this is polish only; a reader loses nothing.

**M4 — within the task.** The fixed keyword `return on condition` stands in
`project-level/plan/template.md:182-184` and `project-level/lead/skill/SKILL.md:89-93` with no
sentence of its reason; WAY-293's second paragraph (`foundations/decisions.md`, "In the log of
the-way, a rule that stands in one skill or template of the-way stands there with one sentence of
its reason") asks for one, and WAY-425, the decision both places name, does not mention the keyword.
The reason is at hand in the source of the task's fourth question: one search finds the words not
yet carried out, with no reading of the growing log. Why it matters: a later editor sees a fixed
English keyword in a Polish log with nothing saying why it may not be reworded. Evidence: the quoted
lines; no sentence with "search" or "once" in the template paragraph.

