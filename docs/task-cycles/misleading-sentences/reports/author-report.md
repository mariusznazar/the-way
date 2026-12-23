# Author report - misleading-sentences

**Status:** done. The concern of the first run, WAY-123 against a choice with no recommendation,
is settled: see "Precedence over WAY-123" at the end, which prevails over what stands above it on
WAY-113.

## Commits

- `3695fe83` Fix instructions that contradict themselves or cannot be followed
- `79c943e3` Bring the decisions and the return step invariant in line with the fixed instructions

## Files (added / removed lines)

- `agent-instructions/README.md` 4/3
- `elements/common/skill/task_variant.md` 10/3
- `elements/common/way_of_working.md` 4/2
- `elements/decisions/template.md` 4/4
- `elements/part-map/template.md` 2/1
- `foundations/decisions.md` 191/129
- `foundations/invariants.md` 1/1
- `guidelines/testing.md` 1/1
- `product-guidelines/coding/SKILL.md` 10/8
- `product-guidelines/coding/new_tools.md`, `styleguide/new_tools.md`, `testing/new_tools.md` 5/4 each
- `product-guidelines/reading.md` 7/7
- `project-level/definition_template.md` 3/1
- `project-level/task/skill/find_settlements.md` 5/1
- `project-level/task/template.md` 18/19
- `project-level/technology/settle.md` 29/20
- `task-cycle/review/SKILL.md` 3/2
- `task-cycle/review/whole_change.md` 12/10
- `task-cycle/skill/SKILL.md` 14/10
- `task-cycle/skill/long_checks.md` 1/1
- `task-cycle/skill/request_template.md` 11/4

## Foundation entries

| Entry | Mark | Meaning | Znaczenie |
|---|---|---|---|
| WAY-361 | row 1 | The reviewer runs the size test on the state after the change, on the state before it only where that run names something, and not at all where no covered file changed, naming the changed files or their kind. | Recenzent uruchamia test rozmiaru na stanie po zmianie, na stanie sprzed zmiany tylko wtedy, gdy ten coś wymienił, a gdy żaden plik objęty regułą się nie zmienił, nie uruchamia go i wymienia zmienione pliki albo ich rodzaj. |
| WAY-113 | row 2 | In a task's cycle the question of the goal stands in the request, under *Fix or let through*, where a merge with no answer keeps the goal, and blocks a draft only where the code cannot proceed without the change. | W cyklu pytanie o cel stoi w prośbie, w grupie „Fix or let through", gdzie scalenie bez odpowiedzi zostawia cel, a blokuje szkic tylko wtedy, gdy kod nie może powstać bez zmiany celu. |
| WAY-300 | row 3 | The cycle adds no line to the backlog and changes only its own task's line. | Cykl nie dodaje linii do backlogu i zmienia tylko linię własnego zadania. |
| return-step-record | row 5 | The record of the return step is required only of a change that a task's cycle carries out. | Zapisu kroku powrotu wymaga się tylko od zmiany prowadzonej cyklem zadania. |
| WAY-174 | row 6 | The coding-guidelines skill asks for no single rules of a linter's set, and may ask about other rules. | Skill wytycznych kodu nie pyta o pojedyncze reguły z zestawu lintera, a o inne może. |
| WAY-138 | row 7 | For a choice with no recommendation, no option is tested before the human answers, "you choose" does not settle it, and the option the human names is tested only if the human accepts the offer, before the choice is written. | Przy wyborze bez rekomendacji ryzyk nie sprawdza się przed odpowiedzią, „wybierz Ty" nie rozstrzyga, a wskazaną opcję sprawdza się za zgodą człowieka przed zapisem wyboru. |
| WAY-30 | row 8 | Removing the description of tests or naming a part unchecked needs no approval before the code, unless a part loses its only check or a pair of examples is added or removed. | Usunięcie opisu testów i nazwanie części niesprawdzonej nie wymagają zgody przed kodem, chyba że część traci jedyne sprawdzenie albo przybywa lub ubywa para przykładów. |
| WAY-114 | the cycle's | An entry no row or projected entry carries, altered only in naming an unchecked part or dropping the test description, takes no item among the human's decisions. | Wpis spoza wierszy i wpisów projektowanych, zmieniony tylko przez nazwanie części niesprawdzonej albo usunięcie opisu testów, nie trafia do pozycji przyjmowanych przez człowieka. |
| WAY-134 | the cycle's | Words only: "the parts of the practice the decision leaves out"; meaning unchanged. | Zmiana samych słów: „części praktyki, które decyzja pomija"; znaczenie bez zmian. |
| WAY-100 | the cycle's | Same words as WAY-134, and *Scope* names every part. | Te same słowa co w WAY-134 i pełne pole *Scope*. |
| WAY-27 | the cycle's | *Scope* names every part. | Pole *Scope* wymienia wszystkie części. |
| WAY-102 | the cycle's | *Scope* names every part. | Pole *Scope* wymienia wszystkie części. |
| WAY-403 | the cycle's | *Rationale* only: a reader of an old number starts at the first conversion row added after the number was written. | Tylko *Rationale*: czytelnik starego numeru zaczyna od pierwszego wiersza dodanego po jego zapisaniu. |
| WAY-251 | the cycle's | The human's preferred tool remains the proposal only where it reaches the goal. | Narzędzie, które woli człowiek, zostaje propozycją tylko wtedy, gdy osiąga cel. |

Notes on the entries:
- No pair of examples was added. Existing pairs were reworded in WAY-361, WAY-300, WAY-134 and
  WAY-138 to agree with the new sentences.
- WAY-30, 100, 113, 114, 134, 138, 174, 251 and 361 now state in *Verification* that no invariant
  and no test checks any part (no line `decision:` names them).
- WAY-300 lost the clause `tests:`. I compared it with `task-cycle/test_review_reminder.py`: the
  count, the tags, the merges left out and the threshold are held by the lines `decision:`. The
  unchecked part now reads: what a request's description says of the review, and how the cycle reads
  and writes the backlog. The tests are unchanged.
- *Rejected* gained `unknown` for the sentences whose source keeps no way: WAY-300, WAY-174,
  WAY-114.
- Precedence: WAY-114's new sentence limits its own first sentence; no new collision between
  decisions that I saw beyond the concern above.
- To do 6 changes no decision's meaning; row 4 went to `find_settlements.md` and `task_variant.md`,
  rows 9 and 10 to their skill files.

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, `0 errors`, after both commits.
- `python -B gate/run_tests.py agent-instructions` - exit 0 (53 tests)
- `python -B gate/run_tests.py elements/common` - exit 0 (329)
- `python -B gate/run_tests.py elements/part-map` - exit 0 (40)
- `python -B gate/run_tests.py product-guidelines` - exit 0 (14)
- `python -B gate/run_tests.py project-level` - exit 0
- `python -B gate/run_tests.py task-cycle` - exit 0 (649, 2 skipped as POSIX-only)
- Not run: the whole gate (the handoff excludes it). No test was written: the change is prose.
- The dash command of the prose guidelines: the added lines holding a dash are old sentences wrapped
  anew, or items of long *Rejected* lists that keep the list's existing form. New items I wrote use
  a hyphen.
- No check ran longer than 15 minutes.

## Own-work check

Requirement judged weakest: item 6 and the context's warning that WAY-134 had 596 of 600 binding
words after which the words are replaced. Check: word count of the binding sentences and the
foundation check. WAY-134 holds 599 words, paragraphs of 237, 254 and 108; the check reports 0
errors. A second check searched the old phrases ("the parts the practice leaves out", "changes no
line of", "for single rules", "follows the rows one") with any whitespace: the only hits left are
the new sentences on the conversion rows.

## Walk

the-way has no walk through a running product (WAY-437). The change alters no script.

## Reaches beyond the dispatch

- `task-cycle/skill/correction.md`, passage on answers to *Fix or let through*: whether a new kind
  of item needs a line there (it does not; the general rule covers it).
- WAY-251: found by the search for "preferred tool"; read whole and changed.
- WAY-420, WAY-428, WAY-437, WAY-213, WAY-267: read their binding sentences by search, for the
  search rule, the *Rejected* of a changed entry, the walk and the other places that state reading
  of guidelines.
- `task-cycle/test_review_reminder.py`: to compare the removed `tests:` clause of WAY-300.
- `elements/decisions/skill/read.md`, `decide_entry.md`, `elements/invariants/skill/write.md`: the
  files the element skills name. `record-invariant`'s `draft.md` was not read (see below).

## Working copies

My directory `.runs/author/` held extracts of entries, the edit script and the test log. No worktree
or clone. I removed the directory.

## Other places that state what changed

Searched with any whitespace between words over the tracked files.

- "two runs", "before the change and", "base and ... head" (size test): changed WAY-361 (binding,
  pair, *Rationale*) and `task-cycle/review/whole_change.md`. `task-cycle/plan/SKILL.md` runs the
  test on the base for another purpose and stays; `guidelines/coding.md` and the coding template
  name no run of the reviewer.
- "not worth its cost", "blocked draft" with the goal: changed WAY-113,
  `elements/common/way_of_working.md`, `task-cycle/skill/request_template.md` (kind 19 and, outside
  the places of To do 2, kind 2, which lists what a blocked request may ask).
- "line of the backlog", "only reads": changed WAY-300 (binding, pair, *Rationale*),
  `task-cycle/skill/SKILL.md` step 13, `task-cycle/skill/long_checks.md`.
- "leaves out", "left-out part": changed WAY-100, WAY-134, `elements/decisions/template.md`,
  `elements/common/skill/task_variant.md`, `project-level/task/template.md` (two places).
- "rows one after the other": changed `task-cycle/skill/SKILL.md` and WAY-403.
- "you choose", "devil's advocate", "option recommended": changed `settle.md`, WAY-138 and, outside
  the places of To do 15, `project-level/definition_template.md`. WAY-123 named only (concern above).
- "single rules": changed WAY-174 and `product-guidelines/coding/SKILL.md`.
- "preferred tool", preference with proposal or recommendation: changed the three `new_tools.md` and,
  outside the places of To do 13, WAY-251.
- "needs no approval": only WAY-30.
- "change of code with", "user interface, code or tests": changed `task-cycle/review/SKILL.md` and
  `product-guidelines/reading.md`.
- "Nothing here binds": `guidelines/testing.md` "Tests without value" and `guidelines/coding.md`
  stay, as To do 11 gives.
- `elements/invariants/examples.md`, the description of `return-step-record`: still agrees, left.
- WAY-34 *Scope* left as it is.

No code was taken over.

## Choices (way rejected; cost if wrong)

- WAY-113 carries the group of the request in a new paragraph of one sentence, since its last
  paragraph already holds three. Rejected: a new decision. Cost: a reword.
- The new kind of item is number 19, under *Fix or let through*; the blocked case is named in kind 2.
  Rejected: a new row in the table of variants - the task asks only for the kind of item. Cost: an
  orchestrator blocked on the goal finds no variant for it, as on the base.
- The sentence of To do 2 is taken word for word, though "or, in its cycle, in the request, through a
  blocked draft request" reads awkwardly.
- WAY-251 and `definition_template.md` changed (search above). Rejected: naming them only; the one
  author changes every place. Cost: one more entry at the merge.
- WAY-30's exemption is written as three sentences, the last one excluding the loss of the only check
  and an added or removed pair. No new pair.
- The clarification on size and comments rules (To do 12) stands in the skill and the *Rationale* of
  WAY-174, not in its binding sentences, which take the words of the task.
- One sentence of To do 8 stands in `task-cycle/skill/SKILL.md` before the paragraph on the
  strongest class.
- No changed invariant test.

## Unread material

- `elements/common/critique`, `record-invariant`'s `draft.md` and `record-decision`'s `projected.md`
  are not in the dispatch. Of the dispatch's binding-sentence entries I read the binding sentences.
  `elements/decisions/template.md` was read by the passages on *Rejected*, *Verification*, binding
  sentences and changing a decision, not whole. `task-cycle/skill/SKILL.md` was read by the passages
  I changed and searched, not whole; likewise `project-level/task/template.md`,
  `elements/common/skill/task_variant.md` (whole), `elements/part-map/template.md` (section
  "Assigning files"), `guidelines/testing.md` (section "Examples"), `product-guidelines/coding/SKILL.md`
  (by passages). `guidelines/coding.md` and `guidelines/testing.md` were not read whole: the change
  alters no test and no script.

## Searches not found or unclear

- The handoff says to read an entry's binding sentences for WAY-11 to WAY-434 and whole entries for
  others; the foundation step points to the element skills, whose files select further reading that
  the handoff does not list.
- WAY-123 against a question with no recommendation: see the concern.

## Precedence over WAY-123 (second run)

Commit `d4f8ec41` Record that a technology choice with no way to the goal carries no recommendation.

**Which decision prevails:** WAY-113. It holds the rule ("where no way reaches the goal, the
question recommends none"), and the case is a narrower area of what WAY-123 covers. Rejected: the
record in WAY-138, which is about testing risks and only relies on the rule; in WAY-123 nothing is
changed. Cost if wrong: moving one paragraph and one relation.

**Change:** WAY-113 gains a paragraph, "A technology choice with no way that reaches the goal
reaches the human with no recommendation and no weak point of one. In this area this decision
prevails over WAY-123.", and *Relations* `narrows WAY-123`; its *Rationale* gives why, and
*Rejected* `unknown` for that sentence. WAY-123 already reads `derives from WAY-113`; the foundation
check accepts both lines.

**Mark:** WAY-113 is now `the cycle's`, not `row 2`, since it holds a sentence row 2 does not give.
Meaning: in a task's cycle the question of the goal stands in the request and blocks only where the
code cannot proceed; a technology choice with no way to the goal carries no recommendation, and
WAY-113 prevails over WAY-123 there. Znaczenie: w cyklu pytanie o cel stoi w prośbie i blokuje
tylko wtedy, gdy kod nie może powstać; wybór technologii bez drogi do celu nie ma rekomendacji i w
tym zakresie WAY-113 ma pierwszeństwo przed WAY-123.

**Passages of the accepted task that give the outcome** (WAY-25), word for word:

- *Settlements to record*, row 7: "Gdy pytanie o technologię nie ma rekomendacji, ryzyka sprawdza
  się dopiero dla opcji wskazanej przez człowieka, za jego zgodą, zanim wybór zostanie zapisany;
  »wybierz Ty« nie rozstrzyga takiego pytania."
- *To do* 13: "Przewodniki wyboru nowych narzędzi nie każą dawać rekomendacji, gdy żadna opcja nie
  osiąga celu. Pytanie mówi wtedy, że nie rekomenduje żadnej (WAY-113)."
- *To do* 15: "Gdy pytanie o technologię nie ma rekomendacji, agent od razu mówi, że odpowiedź
  „wybierz Ty” albo „nie wiem” tu nie wystarcza: człowiek wskazuje opcję albo zmienia cel."
- *Questions to settle*, first: "Co robi krok wyboru technologii, gdy nie ma rekomendacji, a
  człowiek odpowiada „wybierz Ty”?"

**Other places:** searched for "each choice with its recommendation" and "recommendation of each
choice" with any whitespace. Changed `project-level/technology/settle.md` step 5 and
`project-level/definition_template.md`, the bullet that cites WAY-123. WAY-123 keeps its sentence,
which WAY-113 now narrows. No other place found.

**Checks:** `python -B elements/common/foundation_check.py` - exit 0, `0 errors`.
`python -B gate/run_tests.py project-level` - exit 0, 331 tests. No other directory with tests was
touched by this run.

**Working copy:** `.runs/author/` held the edit script and the test log; removed.
