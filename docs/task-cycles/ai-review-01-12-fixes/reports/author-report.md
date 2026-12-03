# Report — the one author of the change (task cycle `ai-review-01-12-fixes`)

**Status:** done with concerns

## Commits and files

Base `45802dc2`, head `6ccbb12e`, branch `task/ai-review-01-12-fixes`.

- `71cb150b` — the whole change: both foundation entries and the instructions.
- `267d4008` — wording fixes from reading the instructions against the binding sentences, and three parts added to the pair of examples of WAY-420.
- `6ccbb12e` — reflow of one line of those examples.

| File | Added | Removed |
|---|---|---|
| `foundations/decisions.md` | 128 | 23 |
| `task-cycle/change/SKILL.md` | 27 | 5 |
| `task-cycle/change/fix.md` | 3 | 1 |
| `task-cycle/change/walkthrough.md` | 6 | 1 |
| `task-cycle/plan/SKILL.md` | 12 | 0 |
| `task-cycle/skill/SKILL.md` | 6 | 3 |
| `task-cycle/skill/planning.md` | 20 | 3 |

*To do*: 1 and 3 in `plan/SKILL.md`; 2 and 4 in the review sentence of `skill/planning.md`; 5 in `change/walkthrough.md`; 6 in WAY-406; 7 and 10 in `change/SKILL.md` (sections 1 and 6); 8 in `change/fix.md`; 9 in `skill/planning.md` and in step 9 of `skill/SKILL.md`.

## Foundation entries

*Settlements to record*: row 1 is the changed WAY-406; row 2 is the new WAY-420; row 3 stands in `task-cycle/plan/SKILL.md` (the bullet on a slice's *Goal*) and row 4 in `task-cycle/change/SKILL.md` (section 6), each with its reason in one sentence, with no entry.

WAY-420 stands at the end of the section "The work of a cycle's agents", which the request names; the sentence of that section gained "which other places it changes with what it alters".

Both entries are marked `the cycle's`, since I added examples that their rows do not give. The binding sentences of WAY-406 are row 1's. Those of WAY-420 are row 2's, save its last paragraph (the precedence over WAY-229).

### WAY-406 — `the cycle's` (binding sentences: row 1)

- English: a slice of a plan hands the walk through the running product to a later slice only where the product does not show its change before then; its *Goal* names that slice and the requirements, the executor of that slice draws the cases and walks them with its own, and a slice whose change already shows walks it itself.
- Polish: kawałek planu oddaje przejście przez działający produkt późniejszemu kawałkowi tylko wtedy, gdy produkt nie pokaże wcześniej jego zmiany; jego *Goal* nazywa ten kawałek i wymagania, a jego wykonawca układa z nich przypadki i przechodzi je razem ze swoimi; kawałek, którego zmianę produkt już pokazuje, przechodzi ją sam.

Added or rewritten in its pair, word for word:

- complies: "the executor of a slice that alters a screen the running product shows walks through its slice; the executor of a slice that adds data which only the screen of a later slice shows leaves the walk of the requirements about that data to that slice, which its *Goal* names with them, and reports them as left to it; the executor of that later slice draws cases from those requirements and walks through them with the cases of its own slice"
- violates (in place of "the executor of a slice leaves the walk to the executor of the last slice"): "the executor of a slice whose change the running product already shows leaves its walk to the executor of a later slice; a slice leaves a walk to a later slice while its *Goal* does not name that slice and the requirements left; the executor of the slice that takes a walk over walks through its own slice alone; a plan writes into the *Goal* or the *Checks* of a slice the ready cases of a walk left to a later slice"

Its *Rationale* and *Rejected* speak of the leaving too; *Rejected* gained the two ways not chosen of question 1.

### WAY-420 — new, `the cycle's` (row 2, with a precedence and a pair added)

- English: whoever alters what a file states searches the whole repository for the other places that state it as holding today; the one author changes each, a fix or a correction those of what it altered itself, and the executor of a slice those in its *Change*, naming the rest, which the orchestrator routes by the plan: back to the same executor, into a later slice's *Goal*, or into a slice added at the end.
- Polish: kto zmienia to, co plik podaje, szuka w całym repozytorium innych miejsc, które podają to jako obowiązujące; jedyny autor zmienia każde, poprawka kopie tego, co sama zmieniła, a wykonawca kawałka te w swoim *Change*, resztę nazywa, a prowadzący według planu odsyła tego samego wykonawcę, dopisuje miejsce do *Goal* późniejszego kawałka albo dopisuje kawałek na końcu planu.

The added pair, word for word:

- complies: "the one author of a change that adds a fourth check to a list of three changes the count in the two other files that state it, one of them an example in the *Verification* of a decision, and leaves as they are the record of an earlier cycle, a quotation of the old text and the *Rejected* of a decision that name three; a fix that renames a script changes every place that names it, in files that no finding names too, and only names in its report a wrong sentence on another matter that its search met; the executor of a slice changes the places in the files of its *Change* and names a place outside them; the orchestrator sends the same executor back to change a place whose file no slice's *Change* holds, and that executor names the file in its report as changed outside its *Change*; the orchestrator adds a place whose file the *Change* of a later slice holds to the *Goal* of that slice, and, for a place whose file only the *Change* of a slice already made holds, adds a slice at the end of the plan and sets its class;"
- violates: "an author changes a count only where the task points and leaves its other statements; a fix leaves the old name in a file it did not otherwise touch and lists it for the human; a fix corrects another defect that its search met; the executor of a slice changes a file outside its *Change* before the orchestrator sends it back to it; the orchestrator dispatches the next slice with a named place not yet settled, or hands such a place to the fix after a review; an agent rewrites the record of an earlier cycle or the *Rejected* of an earlier decision to the new count."

**Precedence recorded (WAY-25), for the request to name.** WAY-420 `narrows` WAY-229, whose sentence "The planner sets each slice's class in the plan" meets a slice the orchestrator adds. Passages of the accepted task:

- row 2 of *Settlements to record*: "a prowadzący odsyła go do zmiany pliku spoza *Change* każdego kawałka, dopisuje miejsce do *Goal* późniejszego kawałka, który ten plik zmienia, albo dopisuje kawałek na końcu planu."
- question 3, *Answer*: "plik stoi tylko w *Change* wcześniejszego, zrobionego kawałka: prowadzący dopisuje kawałek na końcu planu"
- question 3, *Source*: "plik jest tylko w *Change* wcześniejszego, już zrobionego kawałka → prowadzący dopisuje kawałek na końcu planu"

The passages give that the orchestrator adds the slice; that it also sets the slice's class is my reading of adding a slice, whose form has the field *Model*.

## Checks

| Command | Exit | Where it ran and what it showed |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors; run after the first staging, after each later edit and on the head |
| `python -B gate/run_tests.py task-cycle` | 0 | 620 tests, 2 skipped as Windows cannot run them; once before `71cb150b`, once on `267d4008` |
| `python -B gate/run_tests.py elements/common` | 0 | 317 tests; once on the staged change before `71cb150b`, once on the head |
| `python -B gate/run_tests.py product-guidelines` | 0 | 14 tests before `71cb150b`; run again on the head, exit 0 |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests before `71cb150b`; run again on the head, exit 0 |
| `python -B task-cycle/private_paths_check.py foundations` | 0 | 5 files, 0 listed |

- One call of mine on the head, `python -B gate/run_tests.py agent-instructions product-guidelines`, ran no test: the runner takes one directory and printed a usage error. Its exit code was not captured (the output was piped). The two directories were then run one by one, above.
- The head differs from `267d4008`, on which `task-cycle` last ran, by one reflowed line of the log.
- After writing this report, `python -B task-cycle/remarks_check.py .runs/task-cycles/ai-review-01-12-fixes`: exit 1. It listed the two items of the last section below, each under `reports/author-report.md`, and ended "checked: 1 reports, 2 items other than none, 2 not in the process remarks", as expected before the record's process remarks hold them. Its output went with no pipe into a file in `.runs/author/`, of which I read the lines naming `author-report` and that last line; the directory was removed.
- Not run: the full gate (the cycle's own, or CI's) and the directories of tests whose files the change does not touch.
- No test written first and no invariant's test written or changed: the change is the text of decisions and skills, and what an agent does with a skill is not tested on purpose (WAY-401). No test quotes a sentence of WAY-406.

## Own-work check

- **Requirement most likely missed:** the change itself leaves a place of the-way stating the old thing — the walk that every slice makes of itself, or the list of what a report of `make-change` holds — since the task names only some of the places.
- **Check:** searches over the tracked files outside `docs/` and `.runs/`, across line breaks, for statements that an executor of a slice walks, for the lists of report sections and for "outside ... *Change*" and "mismatch with".
- **Showed:** places the task does not name stated the old thing and were changed: the sentence of `change/SKILL.md` section 3 that says when `walkthrough.md` is read, the list of the walk in its section 6, the list at the end of `walkthrough.md`, and the sentence of the log's section. The searches after the edits showed no further such place.
- **Second check, on To do 10 and row 4** (a successful search stays out of the process remarks): a prepared record in `.runs/author/probe/`, `cycle.md` holding "- Process remarks on the-way: none", `reports/01-author-report.md` holding the item "**Other places that state what changed:** ..." with a search that found places, then **Unread material:** none and **Searches not found or unclear:** none. `python -B task-cycle/remarks_check.py <that directory>`: exit 0, 0 items; with the new item after the **Searches** label's `none`: exit 0, 0 items; control, the same words under **Searches not found or unclear:**: exit 1, the item listed.
- A further reading of the instructions against the binding sentences (after `71cb150b`) found three departures, fixed in `267d4008`: the new paragraph of `change/SKILL.md` section 1 reached agents that WAY-420 does not name; the line for a fix said "and nothing else", which could be read as forbidding the fix of its findings; the pair of WAY-420 did not hold the report of a place changed outside *Change*, the settling before the next dispatch or the quotation left as it is.

## Walk through the running product

The change alters no behaviour a user sees in a running product: it changes only the decision log and the texts agents read, with no screen, answer, command output or data changed.

## Other places that state what changed

Searched: who walks through the running product and when its method is read; what a report of `make-change` holds and what the orchestrator checks in it; the sentence of the log's section that gained an entry; statements about files changed outside a slice's *Change*.

- Changed: `task-cycle/change/SKILL.md` sections 3 and 6, `task-cycle/change/walkthrough.md` (its last paragraph), `task-cycle/skill/SKILL.md` step 9, the pair, *Rationale* and *Rejected* of WAY-406, the sentence of the section "The work of a cycle's agents".
- Left, as stating no changed rule: `task-cycle/review/SKILL.md` lines 98-101 (what a reviewer asks of a walk), item 4 of `task-cycle/skill/request_template.md` (a walk not performed or a case left unchecked), the paragraph of `task-cycle/skill/SKILL.md` on what every stage's report holds (the new item belongs to `make-change` alone).
- Records of earlier cycles left as they are.

## Choices

| Choice | Way rejected | Cost if wrong |
|---|---|---|
| WAY-420 narrows WAY-229 for the class of a slice the orchestrator adds | no word of the class — a collision settled silently (WAY-25); the planner sets it — against the answer of question 3 | one paragraph the human strikes at the merge |
| WAY-420 and the paragraph of `change/SKILL.md` name the four roles of the question 2 only | "every agent whose change alters" — wider than row 2, with no scope given for the others | the agent of a plan's *Foundation entries* and of a planned return step leave stale copies |
| The item **Other places that state what changed** joins the sections the mechanical check of a slice requires, so a report without it returns for repair | only the sentence on how a named place is handled — the orchestrator could pass over a place in a report that lacks the item | a report returned for a missing `none` |
| What the executor sent back does stands in the orchestrator's step (`planning.md`, so in its message) and in the report item of section 6 | a further sentence in `change/slice.md` | the executor learns it only from the message and the report list |
| The added slice's *Model* is set by the orchestrator; the rest of the slice follows the form of `plan/SKILL.md`; no run of the size script is asked | a new rule of review for the added slice — not in the task | an added slice larger than its agent can hold shows only at its dispatch |
| A search that found no other place counts as successful and stands in the new item | such a search under **Searches not found or unclear** | remarks that miss a search worth a look |
| The review sentence of `planning.md` and the plan bullet name WAY-406; `walkthrough.md` names the left requirements in its last list too | only the paragraph the task places | none of weight |
| *Rejected* of WAY-406 takes the ways of question 1 only; the reasons of the task's *Context* (no leaving without a condition, no ban on leaving) stand in *Rationale* | those two in *Rejected* — they are not in the source row 1 names (WAY-134) | a later agent proposes one again and finds it only in *Rationale* |
| *Rejected* of WAY-420 takes the ways of questions 2, 3 and 4, with the one of the *Source* of question 3 (search in the files of *Read*) | the *Not chosen* lines alone | none of weight |

No adaptation of a plan (there is none). No invariant test changed. No change to a function or file over a threshold of size (no code changed).

## Concerns

- A defect that a fix or a correction only names in its report has no further way stated to the request; the task asks for the naming alone.
- The review of the whole change gets the reports of the slices that had no review of their own; nothing in `review-change` asks whether the requirements a slice left were walked by the slice that took them over. The task asks for the check in the review of the plan only.
- The paragraph of `change/SKILL.md` section 1 binds this cycle's fix too, once read from the worktree.

## Reach beyond the dispatch

- `elements/decisions/skill/SKILL.md`, `read.md`, `decide_entry.md`, `elements/decisions/template.md`, `examples.md` with WAY-03, `elements/common/way_of_working.md` and `rules.md`: what the element asks of the writer of an entry.
- `elements/common/decision_index.py`: the list of sections, then the index for the sections "The course of a task cycle", "The work of a cycle's agents", "Review of a change" and "Decision entries and the decision log" and the parts `task-cycle` and `decisions` (40 listed in full, the other headings run through): the selection for WAY-420 and the search of the foundation. This ran after `71cb150b` and changed no entry's meaning.
- Read whole in `foundations/decisions.md`: WAY-25, WAY-61, WAY-289 (collisions, the rule of two slices on one file, unfixed things), and WAY-255, WAY-261, WAY-365, WAY-375, WAY-376 (the rest of the section the new entry goes into).
- Searches of `foundations/decisions.md`, the glossary (the word "fact"), the invariants and the part map for passages on walks, slices, fixes and *Change*.
- `task-cycle/change/slice.md` (whole, the executor's rules on *Change*), `task-cycle/skill/correction.md` (whole, how a correction is dispatched), `task-cycle/review/fix.md` (whole, what bounds the review of a fix), passages of `task-cycle/review/SKILL.md` and `task-cycle/skill/request_template.md` (statements about the walk), the head of `task-cycle/remarks_check.py` and searches of its test (how the report's sections are read).
- `agent-instructions/README.md`, which the repository's `AGENTS.md` names; read after the commits.
- The user's own rules for scripts and for git, which a hook of the session delivered.

## Working copies

`.runs/author/` of the worktree held extracts of the log, the index of decisions, short scripts that applied wording edits, logs of test runs and the prepared record of the probe. The whole directory was removed; no worktree or clone was made.

## Unread material

none. Read later than the method asks: `task-cycle/skill/SKILL.md` outside lines 255-600, and WAY-255, WAY-261, WAY-365, WAY-375 and WAY-376 of the section that took the new entry, were read after `71cb150b`, not before the change.

## Searches not found or unclear

- `task-cycle/change/SKILL.md` is read also by the agent of a plan's *Foundation entries* and by the agent of a planned change's return step, which take none of the rows of its table; the task gives the search for other places a scope for four roles only, so what these two search and change is not settled.
- `task-cycle/skill/foundation_step.md` marks an entry `the cycle's` where the writer adds a pair of examples its row does not give; whether a change of an existing pair that the task's *To do* commands counts as such an addition is unclear, and I took the stricter reading for WAY-406.
