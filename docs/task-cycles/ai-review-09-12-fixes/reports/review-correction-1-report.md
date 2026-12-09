PASS d741a1d65148bf9d78d66d1434519b3049323978

# Review of correction 1 — ai-review-09-12-fixes (request #168)

Range: `50e254ce..d741a1d6` (`git rev-parse HEAD` gave `d741a1d65148bf9d78d66d1434519b3049323978`, the
head of the handoff). One commit, `d741a1d6` "State who does not repeat the author's search of the
foundation and that a reviewer's repeat of a search for other places checks the author's claim".
Three files: `foundations/decisions.md` (+3 −1), `elements/common/way_of_working.md` (+3 −2) and
`agent-instructions/README.md` (+3 −2). The remarks take the place of a findings file
(`task-cycle/review/fix.md`).

## The remarks

**1. "Fix it in this request" (WAY-33's "is not repeated before the merge") — made.**
- `foundations/decisions.md:1512-1514` now reads: "The author does not repeat the search before the
  merge, and it leaves no record; a reviewer who repeats a search for other places that state what
  the change altered checks the author's claim and makes no second search of the foundation." The
  remark asked for three things, and the sentence does each:
  - It says who does not repeat the search: the author, before the merge.
  - It says the reviewer's repeat is "a check of the author's claim".
  - It says that repeat is "not a second search of the foundation".
- WAY-33's meaning is otherwise kept. Its first sentence, *Scope*, *Based on*, *Relations*,
  *Verification*, *Rationale* and *Rejected* are untouched; the diff holds only that sentence. They
  still describe the decision as it now stands (WAY-07):
  - *Rationale* says "Its author knows what the change settles and makes it once".
  - *Rejected* refuses "a second search against the main branch before the merge, with the record of
    both". That is a second search by the process itself, which the new sentence still rules out for
    the author.
- The remark asked to treat the other places that state the same rule the same way. The correction
  reworded two:
  - `elements/common/way_of_working.md:168-170` repeats WAY-33's new words and ends with "(WAY-33)".
  - `agent-instructions/README.md:47-49` reads "The author makes no second search before the merge;
    a reviewer's repeat of a search for other places checks the author's claim and is no such
    search." This is a shorter summary of the same rule.
  - The three places agree with each other and with the new sentences of `task-cycle/review/SKILL.md`
    and `task-cycle/change/SKILL.md`. The conflict I recorded as O1 in my review of the whole change
    (`reports/review-whole-report.md`) is gone.

**2. "You accept by merging" — accepted; no change asked, none made.**

## The author's search, repeated

I searched the files git lists (`git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n -i …`) by the
rule's distinctive words, in English and in Polish, and read the hits:
- The words: `not\s+repeated`, `no\s+second\s+search`, `second\s+search`, `leaves\s+no\s+record`,
  `repeat(s|ed)?\s+(the|a|its)?\s*search`, `search(ed)?\s+(again|twice)`, `search\s+is\s+not`,
  `powtarz`, `ponown`.
- "Once" near a search, "before the merge" near a search, and `no\s+record`.
- The old wordings exactly: `The\s+search\s+is\s+not\s+repeated` and `There\s+is\s+no\s+second\s+search`.

The results:
- The old wordings are found nowhere.
- The words of the rule appear only at the three reworded places, at WAY-33's *Rejected*
  (`foundations/decisions.md:1538`, a record of a refused option, which stays as WAY-420 says) and at
  `task-cycle/review/SKILL.md:44`, which agrees.
- The other hits concern other matters:
  - Places that say a search is made "once" do not say whether it may be repeated:
    `elements/common/way_of_working.md:80,150`, `agent-instructions/README.md:40-41`,
    `foundations/decisions.md:1509,3863,5736`, `elements/common/projected_mode.md:12`,
    `elements/common/skill/definition_variant.md:31-32` and `project-level/skill/readiness_approval.md:18`.
  - "The second search" in `task-cycle/test_remarks_check.py:194-207` is test data.
  - The Polish hits are in tests' fixtures.
- No test cites WAY-33 by a line `decision:` or quotes the reworded sentences.

The author's claim holds: the three places changed are all there are.

## The correction diff

No new Critical or Important finding.

- **Decisions.** The change agrees with WAY-07 (the entry is edited in place) and WAY-420 (the other
  places are changed and records are left). It agrees with the task's *Settlements to record* row 2
  (the reviewer repeats the author's search), which WAY-33 now allows in so many words. The task's
  *Out of scope* kept the decisions as they were; the remarks lift that bound for this one sentence,
  and the correction goes no further.
- **Human acceptance.** The binding sentence of an accepted decision changed. Its new meaning comes
  from the remarks and not from a row of *Settlements to record*, so the human accepts it by merging
  (WAY-14, WAY-114). The request is to put WAY-33's change before the human. This is the orchestrator's
  task, not a finding.
- **Invariants.**
  - `own-foundation-check-report`: the foundation check reports no error (see *Checks*).
  - `foundation-file-kinds`, `repository-file-location`, `tracked-file-private-paths`,
    `instruction-file-imports`, `skill-rule-source` and `foundation-change-merge-route`: none is
    reached in a way that breaks it.
  - `foundation-change-merge-route` binds the merge onto the target branch, which is still to come.
- **Verification (WAY-419).** WAY-33's *Verification* gave the old "not repeated" part no example,
  so leaving the new clause without a pair of examples is no departure.

### Minor (does not block)

**N1 — `foundations/decisions.md:1512-1513` and `elements/common/way_of_working.md:168-169`: "The
author does not repeat the search before the merge, and it leaves no record" — "it" now follows "The
author".** The old sentence had "the search" as its subject, so "leaves no record" belonged to the
search. Now the nearest subject is the author, and "it" can be read as the author. Both readings
lead to the same practice, since no record of the search is kept, so no agent acts wrongly. A
wording that keeps the subject: "The author does not repeat the search before the merge, and the
search leaves no record; …". This is polish, it lies within the correction, and it does not block
(`task-cycle/review/fix.md`).

### Out of scope (notes outside the diff, process)

**P1 — `.runs/author/fc.txt`: the correction's author kept its working copy outside `reports/` and
did not remove it.** The file holds the output of the foundation check ("0 errors"). The rule for
working copies (WAY-373, the handoff's paragraph) has the agent remove its copy and keep in
`reports/` what its report needs. The author's report names the file and says it was kept on
purpose. The file is ignored and is not in the commits, so it changes nothing the request carries.

**P2 — the author's report, *Problems observed*: a `git stash` and `git stash pop` ran in the task's
worktree during the correction.** The author checked `git status` before the commit, and I found
`git stash list` empty and the tree clean. A stash in the reviewed worktree is a step that can lose
work where the pop fails, so I name it for the record of the cycle.

## Declined to judge

- `.runs/fc.txt` (dated 17:15, before the correction began at about 17:34) — not the correction's,
  and I did not judge whose file it is.

## Checks

- `python -B elements/common/foundation_check.py` in the reviewed worktree at the head — exit 0,
  "0 errors".
- `python -B instruction-files/check_instructions.py .` in the reviewed worktree at the head — exit 0,
  "0 error, 0 warn, 5 info".
- The searches by the rule's distinctive words above (`git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n -i …`)
  — the printed matches were read.
- `git ls-files -z '*.py' | xargs -0 rg -n "WAY-33\b"` — no test cites WAY-33.
- `git status --short` and `git stash list` in the worktree — clean and empty.
- Manual: WAY-33 read whole in the head; the part-map entries of `decisions`, `elements-common`,
  `agent-instructions` and `task-cycle` read whole; the invariants above read whole; "Changing a
  decision" of `elements/decisions/template.md:206-228` read.
- Not run: the product's gate and the full suite, which the orchestrator or CI runs.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `elements/decisions/template.md`, the section "Changing a decision" — to judge the edit in place
  of an accepted decision and its acceptance by merging.

## Working copies

None made. `.runs/review-whole/` was not recreated.

## Unread material

- `elements/common/way_of_working.md` was read at lines 77-170, not whole; the correction changes
  lines 168-170.
- The decisions WAY-33 bears on: of those that name it, I read only the passages the searches found,
  at `foundations/decisions.md:1509-1514, 1538, 3863, 5736`. The correction's author reports that no
  decision's meaning depends on the reworded sentence. I checked that claim through the searches
  above and not by opening each of those decisions whole.

## Searches not found or unclear

none
