# Report — correction 1 for the human's remarks (task cycle `ai-review-01-12-fixes`)

**Status:** done with concerns

## Commits and files

Range from `bdef356f` to `50d3c4bd`, one commit, `50d3c4bd`.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 76 | 42 |
| `task-cycle/change/SKILL.md` | 23 | 18 |
| `task-cycle/review/fix.md` | 4 | 1 |
| `task-cycle/review/whole_change.md` | 9 | 3 |
| `task-cycle/skill/SKILL.md` | 19 | 9 |
| `task-cycle/skill/planning.md` | 7 | 6 |
| `task-cycle/skill/request_template.md` | 5 | 2 |

## Each remark, as made

| Remark | Made | How |
|---|---|---|
| *Fix or let through*, 1, finding 1: a fault a fix or a correction only names has a stated way to the human, carried into the request's *Findings outside the task's scope* | yes | WAY-420: a fix and a correction leave uncorrected any other defect they meet, name it in their reports, and the orchestrator carries it into the findings outside the task's scope. `change/SKILL.md`: section 1 and a new report item **Defects left uncorrected** in section 6. `skill/SKILL.md`: the orchestrator reads that item in every report of a fix or a correction, and "The end of a code review" puts each into the list. `skill/request_template.md`: the section *Findings outside the task's scope* holds them, and item 8 reads them among the unfixed things it judges as felt or not |
| finding 2: the review of the whole change checks that a slice which took a walk over walked the requirements left to it | yes | WAY-406, a sentence of its paragraph on leaving a walk. `review/whole_change.md`: it reads the reports of the executors that took a walk over, also where their slice had a review of its own, and a requirement left to one with neither a case and verdict nor a reason unchecked is a finding. `skill/SKILL.md`: the dispatch of that review gives those reports |
| finding 3: the review of a fix treats a stale copy of what the fix altered, outside its diff, as a finding against WAY-420 that can block | yes | WAY-420, a sentence of its paragraph on a fix. `review/fix.md`: after the sentence on an issue outside the fix diff, such a place is no such issue but a finding in the fix, graded as any other, a new Critical or Important one counting as one that remains |
| finding 5: the agent of a plan's *Foundation entries* and the agent of a planned return step fall under a role of WAY-420 | yes | the agent of the *Foundation entries* takes the role of the executor of a slice, the files it writes the entries in taking the place of a *Change*; the agent of a planned return step changes every place, as the one author does. WAY-420, `change/SKILL.md` section 1, `skill/planning.md` (the settling of named places, before slice 1 for the entries) and `skill/SKILL.md` step 9 (that settling, and no mismatch for a file changed because that agent was sent back) |
| *Findings outside the task's scope*, 4: in a product the search leaves out the pinned process | yes | one sentence in WAY-420 and one in `change/SKILL.md` section 1, naming `.the-way` |
| *Minor findings*, 1: the violating example for the pair of WAY-406 | yes | added word for word: "a slice that adds data leaves its walk to a slice after the one whose screen first shows that data" |
| *You accept by merging*, 2–7: accepted | no change asked | — |

## Foundation entries

Both stay marked `the cycle's`: each has parts and examples that no row of the task gives; this correction's come from the remarks. WAY-420 still `narrows` WAY-229 as before, with the same passages of the task; the words of that paragraph are unchanged by this correction. *Relations* gained links: WAY-406 derives from WAY-136; WAY-420 derives from WAY-161 and WAY-162. *Rejected* of both is unchanged: the remarks name no way of the product weighed and not chosen. *Rationale* of both gained the reasons of the new parts.

### WAY-406 — `the cycle's`

- English: as before, a slice hands its walk to a later slice only where the product does not show its change before that slice; now the review of the whole change also checks that each slice that took a walk over walked the requirements left to it.
- Polish: jak dotąd kawałek oddaje przejście późniejszemu tylko wtedy, gdy produkt nie pokaże wcześniej jego zmiany; teraz przegląd całej zmiany sprawdza też, że każdy kawałek, który przejął przejście, przeszedł zostawione mu wymagania.

Its pair, as the entry holds it.

complies: "the author of a change that alters what an API answers walks through the running product by the way its foundation settles, with cases drawn from the requirements of the task and a last case for what it notices on the way, and reports the verdict of each case; where the foundation settles no way, it reports the walk as not performed for that reason and keeps the cases marked unchecked, and the description holds one item for the walk and the screenshot left unchecked; the executor of a slice that alters a screen the running product shows walks through its slice; the executor of a slice that adds data which only the screen of a later slice shows leaves the walk of the requirements about that data to that slice, which its *Goal* names with them, and reports them as left to it; the executor of that later slice draws cases from those requirements and walks through them with the cases of its own slice; the review of the whole change reads the report of that executor, also where its slice had a review of its own, and finds a requirement left to it that no case walks and no reason leaves unchecked; and the executor of a slice that only moves code reports that its slice alters no behaviour a user sees;"

violates: "the author of a change that alters what a command prints reports only that its tests pass; the executor of a slice whose change the running product already shows leaves its walk to the executor of a later slice; a slice leaves a walk to a later slice while its *Goal* does not name that slice and the requirements left; a slice that adds data leaves its walk to a slice after the one whose screen first shows that data; the executor of the slice that takes a walk over walks through its own slice alone; the review of the whole change passes a change in which a requirement left to a later slice was walked by no one and given no reason; a plan writes into the *Goal* or the *Checks* of a slice the ready cases of a walk left to a later slice; the fix of a review's findings walks through the product again; a cycle stops because the foundation settles no way to the running product; the description shows the screenshot left unchecked and the walk not performed as two items."

### WAY-420 — `the cycle's`

- English: whoever alters what a file states searches the whole repository, in a product without the pinned the-way, for the other places that state it; the one author and the agent of a planned return step change each; a fix or a correction changes those of what it altered, and any other defect it meets goes into the request, while a place it left stale is a finding of its review that can block; a slice's executor and the agent of a plan's foundation entries change those in their own files and name the rest, which the orchestrator routes by the plan.
- Polish: kto zmienia to, co plik podaje, szuka w całym repozytorium (w produkcie bez przypiętego the-way) innych miejsc, które to podają; jedyny autor i agent kroku zwrotnego planu zmieniają każde; poprawka zmienia kopie tego, co sama zmieniła, każdą inną napotkaną usterkę niesie do prośby o scalenie, a zostawiona przez nią stara kopia jest w przeglądzie poprawki uwagą, która może blokować; wykonawca kawałka i agent wpisów fundamentu z planu zmieniają miejsca w swoich plikach, a resztę nazywają i prowadzący rozdziela ją według planu.

Its pair, as the entry holds it.

complies: "the one author of a change that adds a fourth check to a list of three changes the count in the two other files that state it, one of them an example in the *Verification* of a decision, and leaves as they are the record of an earlier cycle, a quotation of the old text and the *Rejected* of a decision that name three; a fix that renames a script changes every place that names it, in files that no finding names too, and only names in its report a wrong sentence on another matter that it met, which the orchestrator lists among the request's findings outside the task's scope; the review of that fix finds a file outside the fix's diff that still names the old script and grades it as a finding in the fix; the executor of a slice changes the places in the files of its *Change* and names a place outside them; the agent of a plan's *Foundation entries* names a place in a file it writes no entry in, which a slice is to change, and the orchestrator adds it to that slice's *Goal*; the orchestrator sends the same executor back to change a place whose file no slice's *Change* holds, and that executor names the file in its report as changed outside its *Change*; the orchestrator adds a place whose file the *Change* of a later slice holds to the *Goal* of that slice, and, for a place whose file only the *Change* of a slice already made holds, adds a slice at the end of the plan and sets its class; the agent of a planned change's return step changes every place its search finds; an agent in a product searches the product's files and leaves out the pinned the-way;"

violates: "an author changes a count only where the task points and leaves its other statements; a fix leaves the old name in a file it did not otherwise touch and lists it for the human; a fix corrects another defect that it met; the orchestrator writes the request with no word of a defect that a correction named; the review of a fix notes a place outside the fix's diff that still states the old name as an issue outside that diff, which cannot block; the executor of a slice changes a file outside its *Change* before the orchestrator sends it back to it; the agent of a plan's *Foundation entries* changes a file it writes no entry in before the orchestrator sends it back to it; the agent of a planned change's return step only names a place it found; the orchestrator dispatches the next slice with a named place not yet settled, or hands such a place to the fix after a review; an agent in a product changes a line of the pinned the-way that states the old name; an agent rewrites the record of an earlier cycle or the *Rejected* of an earlier decision to the new count."

## Checks

| Command | Exit | What it showed |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors; run after the edits of the log, after the reflow of its examples and on `50d3c4bd` |
| `python -B task-cycle/private_paths_check.py foundations` | 0 | 5 files, 0 listed |
| `python -B task-cycle/private_paths_check.py task-cycle/review` | 0 | 3 files, 0 listed |
| `python -B gate/run_tests.py task-cycle` | 0 | 620 tests, 2 skipped as Windows cannot run them |
| `python -B gate/run_tests.py elements/common` | 0 | 317 tests |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests |

All on `50d3c4bd`. Not run: the full gate (the cycle's own, or CI's). No test written or changed: the correction changes the text of two entries and of skills, and what an agent does with a skill is not tested on purpose (WAY-401). No test quotes a sentence of WAY-406 or WAY-420.

## Own-work check

- **Requirement most likely missed:** one of the remarks made in the entry or in one file only, with a link of its way missing — the dispatch that must give a report the review is told to read, or the place where the orchestrator reads a defect a fix names.
- **Check:** a script in `.runs/author/` that collapses the white space of the named files and looks for one sentence for each link of each remark, 13 in all (remark 1: the report item, "The end of a code review", the section of the request; remark 2: the dispatch, the reading and the finding of the review of the whole change; remark 3: `review/fix.md`; remark 5: the two lines of the roles and the settling before slice 1; remark 4: skill and entry; the Minor finding: the added example), run on `bdef356f` through `git show` and on the head.
- **Showed:** exit 0; 13 of 13 missing on `bdef356f`, none missing on the head. It shows that each link has its text, not that an agent follows it.

## Other places that state what changed

Searched, over the tracked files outside `docs/` and `.runs/` and across line breaks: lists of the roles of WAY-420; what the request's *Findings outside the task's scope* holds; what the review of the whole change reads; what the review of a fix does with an issue outside its diff; sentences that have an agent search the whole repository.

- Changed: `change/SKILL.md` sections 1 and 6; `skill/SKILL.md` (what the orchestrator reads in every report, the planned route of step 9 and its mechanical check, the dispatch of the review of the whole change, "The end of a code review"); `skill/planning.md` (the settling of named places); `skill/request_template.md` (item 8 and the section of the lower part); `review/whole_change.md`; `review/fix.md`; the *Verification* of WAY-406 and WAY-420.
- Left, as still holding: WAY-161 (what the request does with findings a reviewer marks outside the scope); the line of `task-cycle/record_template.md` that lists a flaky check beside those findings; the example of WAY-418; `task-cycle/skill/correction.md` on what a correction leaves or finds anew; the sentence of `skill/SKILL.md` that the agents of the *Foundation entries* and of the return step take no row of the table of `make-change`.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| Finding 5: the agent of the *Foundation entries* as the executor of a slice, the agent of a planned return step as the one author | both as the one author — the first would make the slices' work in files they are to change; both as an executor — after the return step no slice is left to take a place | one sentence of WAY-420 and two lines of the skill |
| Finding 1: every defect a fix or a correction meets and leaves, not only one its search shows, goes under a new report item **Defects left uncorrected** | only the defects of the search, in the item on other places — a defect met beside the search would have no named place | one more item in two kinds of reports |
| Finding 1: item 8 of the request template judges these defects as felt or not, as it judges findings outside the scope (WAY-289) | only the list of the lower part | an item more before the human |
| Findings 1 and 3 as sentences of WAY-420, finding 2 as a sentence of WAY-406, each with the skill's lines | the skills alone — a later change could drop them with no decision to compare with | three sentences the human strikes at the merge |
| Finding 3: the rule stands for the review of a fix, as the remark says; the paragraph of `review/fix.md` on a correction is unchanged, since nothing there makes an issue outside the diff a note | naming the review of a correction too | a reviewer of a correction takes such a place for less than a finding |
| A report of a fix or a correction that lacks the new item is not added to the sections whose absence returns a report; WAY-148's repair of an incomplete report stands | adding it there | a fix report without the item passes |
| The added examples cover each new part of the two bindings | the one example the Minor finding gives alone — a part would be held by no example | longer pairs |

No adaptation of a plan; no invariant test changed.

## Concerns

- The mechanical check that `skill/SKILL.md` gives names the report items it requires for a slice; for the agent of the *Foundation entries* the new sentence only has the places its report names settled, and nothing returns its report where the item on other places is missing.

## Defects left uncorrected

none

## Reach beyond the dispatch

- `elements/common/decision_index.py`: the index for the sections "Review of a change", "The work of a cycle's agents", "The course of a task cycle" and "The request and the human" and the parts `task-cycle` and `decisions`, and the entries of the request's section in it: the selection for the two entries and the search of the foundation.
- `task-cycle/review/SKILL.md`, whole: how the two reviews are bounded and graded.
- `task-cycle/skill/request_template.md`, whole, and `task-cycle/record_template.md` and WAY-418 by the lines a search found: what holds the findings outside the scope.

## Working copies

`.runs/author/` of the worktree held extracts of the log, the index of decisions, short scripts that applied the edits, the script of the own-work check and logs of test runs; the directory was removed. No worktree or clone was made.

## Unread material

none

## Searches not found or unclear

- The remark on finding 5 says the two agents "fall under a role of WAY-420" and names no role; I read it as leaving the choice of the role to the correction, and chose as the first row of the choices gives.
