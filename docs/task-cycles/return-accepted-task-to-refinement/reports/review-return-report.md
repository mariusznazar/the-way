PASS e39cb55dc4754a87d30b8324e187f6a6ab57d11c

# Review of the return step: return-accepted-task-to-refinement

- Range: `8c797a677faeca41bfd3c7082ce7361358a62192..e39cb55dc4754a87d30b8324e187f6a6ab57d11c`, one commit,
  "Give the rules on a lapsed word and a returned line their reason". `git rev-parse HEAD` is the
  head given.
- Reviewed against: the task's points 1 and 5 as the handoff quotes them; WAY-293, WAY-425 and
  WAY-107, each read whole; the return step's report.

## What the range does

Two sentences, one in each file:

- `project-level/plan/template.md:194-195` — after the rule that a met condition on a row that can
  no longer move gets a `not moved` closing item: "The closing item is written then too, so that no
  word stays open for good on a row it can no longer move."
- `project-level/task_line.md:85-86` — at the end of "Back to refinement": "The line returns so that
  the view of tasks does not list as ready a task whose document is in refinement and whose cycle
  would refuse to start."

## Findings

### Critical

none

### Important

none

### Minor

none

## Assessment

- WAY-293, second paragraph: a rule that stands in one skill or template of the-way stands there
  with one sentence of its reason. Each of the two rules held only its statement before the range;
  each now has exactly one sentence of reason, and neither sentence adds a duty, a case or a
  qualification, so neither restates the rule differently (WAY-263). No entry was written beside
  either rule, which WAY-293's "violates" forbids for a rule only one template holds.
- The reasons are true of the texts they stand on:
  - "whose cycle would refuse to start": `task-cycle/skill/SKILL.md:31` requires
    `Status: ready for cycle`, and a returned document reads `refining`, so the cycle does refuse.
  - "no word stays open for good": `project-level/lead/skill/SKILL.md:92-94` searches the plan for
    `return on condition` items "that no closing item names"; without the `not moved` closing item a
    word on a row that cannot move would come up at every reach of that step. The reason agrees
    with that reading.
- WAY-425: the sentence in the template leaves the two item forms, the keyword and the condition
  of the move unchanged; WAY-425 says nothing of the case where no move is made, so the template's
  rule and its reason do not contradict it.
- WAY-107: the sentence in `task_line.md` names no status, form or field of a line; the status
  still comes from the rules of the task place, as the section said before.
- Task point 5: the section still does not touch "Move to ready" nor its sentence on later states;
  the opening paragraph still names the return at `refine-task` and `lead-project`. Task point 1:
  the template still gives the fixed keyword, the recording item and the closing item that names the
  first by its date.
- The term "view of tasks" is the one the foundation already uses (`foundations/decisions.md:6000`).
- The author's search for other places was repeated by the distinctive words of the two sentences
  (`view of tasks`, `would refuse`, `stays open for good`, `not moved`, `return on condition`,
  `Back to refinement`) over the repository without `.runs/` and `docs/`: no other place states
  either reason, and the places that state the rules (`project-level/lead/skill/SKILL.md:90-94`,
  `project-level/lead/skill/task_return.md:9`, `project-level/task/skill/draft.md:16`) agree with
  them.

## Declined to judge

- The rule that a met condition on a row that can no longer move is closed with no move, and the
  rest of the "Back to refinement" section: written by the change before this range; this review
  judges only the range's two sentences of reason.

## Checks

- `python -B elements/common/foundation_check.py` — exit 0, "0 errors".
- `python -B gate/run_tests.py project-level` — exit 0, 302 tests, OK (about 147 s).
- `git diff --check 8c797a67..e39cb55d` — exit 0, no whitespace error.
- Line length of the changed lines (awk over both files, lines over 100 characters) — none of the
  changed lines (`task_line.md:85-86`, `template.md:194-195`) is listed; the lines listed already
  stood before the range.
- Search for a test that reads `return on condition` or `task_line.md` (Grep over `*.py`) — none, so
  no test holds a part of either sentence; the range adds no binding part, only reasons.
- `git status --short` after the checks — empty; the reviewed worktree was not changed.
- Not run: the whole gate, as the handoff bounds; the `agent-instructions` and `elements/common`
  suites, since the range touches neither.

No command ran longer than 15 minutes.

## Reach beyond the dispatch

- `task-cycle/skill/SKILL.md:31-39` — to check that a cycle refuses a document not reading
  `Status: ready for cycle`, the claim of the new sentence in `task_line.md`.
- `project-level/lead/skill/SKILL.md:82-97` — to check the new sentence of the template against how
  the project orchestrator searches for open `return on condition` items.
- `foundations/decisions.md:6000` (found by a search for "view of tasks") — to check that the term is
  the foundation's own.

## Working copies

none made; the checks ran read-only in the reviewed worktree, and `.runs/review-return/` was not
created.

## Unread material

none

## Searches not found or unclear

none
