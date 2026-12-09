# Author correction 1 report — ai-review-09-12-fixes (request #168)

**Status:** done

## Commit

- `d741a1d6` (range `50e254ce..d741a1d6`), by path: `foundations/decisions.md`, `elements/common/way_of_working.md`, `agent-instructions/README.md`.

## The remarks and how each was met

1. "Fix it in this request": the decision that says the author's search "is not repeated before the merge" — done, WAY-33 edited in place (WAY-07), following `foundation_step.md` and `elements/decisions/skill/SKILL.md` (with `read.md`, `decide_entry.md` and "Changing a decision" of the template). The sentence now reads (`foundations/decisions.md:1512-1514`): "The author does not repeat the search before the merge, and it leaves no record; a reviewer who repeats a search for other places that state what the change altered checks the author's claim and makes no second search of the foundation." The paragraph stays at two sentences and far under 300 words; WAY-33's first sentence, *Scope*, *Verification*, *Rationale* and *Rejected* are untouched (the *Rejected* "a second search against the main branch before the merge" is the record of a refused way and stays, as does *Rationale*'s "makes it once").
2. "You accept by merging" — accepted, no change.

Meaning of the entry: the author of a foundation change makes the one search of the foundation and does not repeat it, and a reviewer's repeat of a search for other places is a check of the author's claim, no second foundation search. / W skrócie po polsku: autor zmiany fundamentu szuka raz i nie powtarza przed scaleniem; powtórzenie wyszukiwania innych miejsc przez recenzenta sprawdza twierdzenie autora i nie jest drugim przeszukaniem fundamentu. Mark: the cycle's (a rewording that adds the reviewer's clause; no row of the task carries it); it changes the binding sentences, so the request puts it before the human, who accepts it by merging (WAY-14, WAY-114).

## Places that state the rule (search by distinctive words)

Searched, each word alone, over `git ls-files` outside `.the-way`, `rg -U -i`: "repeated", "not repeated", "second search", "no second", "once", "leaves no record", "no record", "before the merge", "repeat the search", "again/twice/second time" near "search", and every reference to `WAY-33`. Read the hits.

Changed (state the rule as what holds today):

- `foundations/decisions.md:1512-1514` — WAY-33, as above.
- `elements/common/way_of_working.md:168-170` — step 2 "Search the foundation": "The search is not repeated before the merge and leaves no record (WAY-33)." now says the author does not repeat it, and the reviewer's repeat checks the claim and is no second foundation search.
- `agent-instructions/README.md:47-48` — "There is no second search before the merge." now reads "The author makes no second search before the merge; a reviewer's repeat of a search for other places checks the author's claim and is no such search."

Read and left:

- `elements/common/way_of_working.md:80-81` ("step 2 makes once the entry is settled") and `:150` ("search the whole foundation once") — say the author's search is made once; true as they stand.
- `foundations/decisions.md:5734` ("the one search … finds once the cycle has settled the entry (WAY-33)") and `:3881` (a search at the readiness approval, another matter) — not the rule of repetition.
- `foundations/decisions.md:1538` (WAY-33 *Rejected*), `:1529` (*Rationale*) — records of the earlier reasoning, stay (WAY-420).
- `task-cycle/test_remarks_check.py:194-207` "the second search" — test data about a remark list, unrelated.
- The other references to WAY-33 (`elements/*/template.md`, `foundation-review/proposals.md`, `task-cycle/skill/foundation_step.md:25`, `project-level/task/skill/find_settlements.md:12`, `elements/invariants/skill/decide_entry.md:21`, decisions 490, 1777, 1840, 1856, 2233 and others) cite WAY-33 for what is searched, not for repetition.
- `task-cycle/review/SKILL.md:41-46` and `task-cycle/change/SKILL.md:47-51` (my passages): checked, no sentence states the old rule; not changed. They speak of a repeated search for other places (WAY-420), which the corrected WAY-33 now allows in so many words.

No test or check quotes the three reworded sentences (`rg` over the repository).

## Checks

- `python -B elements/common/foundation_check.py` on the corrected tree — exit 0, output `0 errors`, no line listed (no decision's binding sentences over the limits; no listing added by the change).
- `python -B instruction-files/check_instructions.py .` — exit 0, `0 error, 0 warn, 5 info`.
- Search by the words above after the edit: the remaining hits for "not repeated / no second search / repeated before" are the three reworded places only (`agent-instructions/README.md:47-48`, `elements/common/way_of_working.md:170`, `foundations/decisions.md:1514`), all with the new wording; no place states the old rule.
- Gate and full suite not run.

## Foundation entries written

Decisions: WAY-33 changed (binding sentence). Invariants none; environment facts none; glossary terms none; part-map none. Decisions that derive from WAY-33 (`foundations/decisions.md` relations at 1803 and 5679) and invariants naming it: none of their meaning depends on the sentence reworded; none changed.

## Defects left uncorrected

none

## Unread material

none beyond the handoff's own exclusions; `elements/common/way_of_working.md` read at the lines of the hits (76–83, 146–176), not whole; `elements/decisions/template.md` read at "Changing a decision" only.

## Searches not found or unclear

none

## Other places that state what changed

As listed above under "Places that state the rule": three changed, the rest read and left with their reasons.

## Working copies

`.runs/author/fc.txt` — the output of the foundation check, a file in my directory (an empty `.runs/author/` was created by me); kept as the evidence of that run; no worktree or clone made; nothing to remove.

## Choices

- The reworded sentence is the same in WAY-33 and the shared way of working (the same words, no drift); the README sentence is shorter, since it is a summary of that rule. Rejected: leaving `way_of_working.md` and the README with the old wording because only WAY-33 was named: both would say "no second search" while the decision speaks of the reviewer's repeat, so a later agent would read the reviewer's repeat as forbidden; cost if wrong: one more place to reword.
- Used "the author" as the subject, as the decision's first sentence does, instead of "an agent".

## Problems observed

A first attempt to run the check with its output sent to `.runs/author/` failed because the directory did not exist (no effect on the work; I made the directory and reran). A `git stash`/`pop` issued in the same command left the three edits in place (checked by `git status` before the commit).
