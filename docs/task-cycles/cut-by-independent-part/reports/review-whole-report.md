FAIL 0eb75c95b2282d74253fa0c13057ee858a2aebb4

# Review of the whole change: cut-by-independent-part

Range `87f1e64778ee95f109b37b682c639a2ef1ca163d..0eb75c95b2282d74253fa0c13057ee858a2aebb4`, two
commits (`5dfcb451`, `0eb75c95`), one author without a plan. `git rev-parse HEAD` in the reviewed
worktree is `0eb75c95b2282d74253fa0c13057ee858a2aebb4`, the head given.

Parts the change touches, by the part map: `decisions` (`foundations/decisions.md`), `task-cycle`
(`task-cycle/**`), `agent-instructions` (`guidelines/coding.md`).

## Blocking findings

### Important

1. **The blocked request of a move question takes the variant of a foundation-step question, which
   leaves out the stages not run and gives the lower part of an ordinary request to code no review
   has judged** — `task-cycle/skill/request_template.md:601`, with
   `task-cycle/skill/SKILL.md:344-353` and `task-cycle/change/SKILL.md:114-118`.

   What is wrong: the change gives the stop of WAY-365 its route by widening the row "A question from
   the foundation step" to "A question from the foundation step, or of a move where no part can be
   split off (WAY-365)". That row puts under *For you to decide* only "in *Needed from you*, the
   question as kind 2 gives it" and gives the lower part "as an ordinary request". A foundation-step
   question comes before any code. A move question does not: the one author and a slice's executor
   "commit what you have and return the status `blocked`" (`task-cycle/change/SKILL.md:114`), the
   orchestrator opens the request "as the paragraph above gives for a question about a test, the
   branch not reset" (`task-cycle/skill/SKILL.md:351-352`), so the request carries the agent's
   commits, which no review has judged, and the stages not run — the review of the whole change, the
   return step, the reconciliation, the slices not made. That is the situation of the row for a
   question about a test (`request_template.md:602`), whose *For you to decide* names the stages not
   run and whose lower part gives **Route** with "the agent's report and its commits, which no review
   has judged", *Technical changes* "the code made so far", *Checks* "each stage not run with why" and
   *How to merge* "do not merge, answer the question". Under the row the change chose, *How to
   merge* is the ordinary one (`request_template.md:483`, "A merge that keeps the commits, …"), and
   the template, which is what the orchestrator writes the description from, gives no place to the
   stages that `SKILL.md:338-340` says are named as not run. Two texts the orchestrator follows at
   once disagree, and the one that shapes the description is the wrong one.

   Why it matters: the human meets the stop the task requires (row 1 of *Settlements to record*:
   "cykl zatrzymuje się pytaniem w prośbie `blocked`") on a request whose description tells how to
   merge partial, unreviewed code and does not say which stages did not run. The author saw the risk
   (Choices, row 4: "its lower part may need more than 'as an ordinary request' for unfinished code")
   and left it.

   Evidence: the two rows side by side, `request_template.md:601` and `:602`; the instruction
   "the description in the variant of the template for the question of a move",
   `task-cycle/skill/SKILL.md:352-353`; the requirement of WAY-287 quoted below. Fix: give the move
   question a row of its own, or join it to the row of a question about a test, with the stages not
   run under *Needed from you* and the lower part of that row (for a planner that wrote no plan,
   *Technical changes* `none`).

   Slice: none — one author without a plan.

   Contradiction: yes — WAY-287, "A blocked request keeps the same skeleton, with `blocked` in its
   first sentence and what the cycle needs, in plain words, and the stages it did not run because it
   stopped, under *Needed from you*".

### Critical

none

## Minor findings

All within the task unless said otherwise.

1. `guidelines/coding.md:90` with `:99` — the *Bad* line says "one of which passes on the functions
   of the other", while the binding text of the same rule says "re-exports what the other defines".
   Two words for one thing in one section: an agent that reads the examples first, as the task's
   answer on the examples expects ("Przykłady to pierwsze, co agent czyta"), does not see that the
   *Bad* line is the condition of line 99. The author named this in Choices, last row. Write
   "re-exports" in the *Bad* line, or "passes on (re-exports)".

2. `guidelines/coding.md:94-102` and `:87` — the rule now repeats the three paragraphs of WAY-365
   almost word for word, a fourth copy of the cut conditions beside WAY-365
   (`foundations/decisions.md:7195-7216`), `task-cycle/change/SKILL.md:108-119` and
   `task-cycle/plan/SKILL.md:219-240`. `product-guidelines/template.md:90-97` (WAY-312) holds that a
   rule "repeats neither a decision of the product's log", since "a sentence that repeats a decision
   … is a second copy that drifts from the first". The task mandates it — item 4 of *To do*: "mówi
   to samo co WAY-365 w nowym brzmieniu" — so this is a defect the task asks for: today the four
   copies agree (checked side by side), and each later change of WAY-365 has four places to keep in
   step. Beside it, *Decision* (line 87) names WAY-385 alone though *Good* and *Bad* now illustrate
   WAY-365, whose identifier stands only in the body; the template's *Decision* names "at least one
   decision … that carries the rule's choice", so this is no breach, only a weaker pointer.

3. `task-cycle/change/SKILL.md:103-105` with `:108-119` — "without that estimate written, move
   nothing ahead of the threshold" stands only in the paragraph addressed "As the one author"; the
   paragraph for a slice, a fix and a correction says how every move cuts but not that no move is
   made ahead of the threshold without a written estimate, which WAY-365 states for every move
   ("Without an estimate so written, no move is made ahead of the threshold",
   `foundations/decisions.md:7201-7202`). An executor or a fix agent that sees its addition will
   cross the threshold has no word on whether it may move first, or where it would write the
   estimate. WAY-365 itself names only the plan and the author as the places of an estimate, so the
   gap starts in the entry; graded Minor for that reason.

4. `task-cycle/skill/SKILL.md:350-351` — "The question of a move gets no retry, since a stronger
   class does not make a part separable". The reason is borrowed from WAY-410 ("a stronger model
   does not remove a contradiction in the requirement", `foundations/decisions.md:7687-7688`), where
   the fact lies in the task; here whether a part can be split off is the judgment of the agent that
   looked, an executor on the cheaper class by default (WAY-229). The cycle then stops for the human
   on that judgment alone, close to the way WAY-365 rejects, "sending a cut whose sense cannot be seen
   to a spec or to the human — further stages or a stop at each such addition"
   (`foundations/decisions.md:7269-7270`). The author recorded the cost ("a retry that might have
   found a part is not made", Choices, row 3). The stop is reversible — the human may answer with a
   cut — so Minor; the sentence's reason is the part to correct.

5. `product-guidelines/coding/settle.md:78-79` — "a change that adds to one already past it begins
   by moving a part out" shows the human the rule of size by its effect and still says only the old
   reach of WAY-365. It stays true, but no longer whole: a change that the estimated addition takes
   over the threshold now begins with a move too. The author's report says `settle.md` states "the
   price of a size rule and no move"; line 79 states a move. Add "or that the addition would take past
   it".

6. `task-cycle/skill/planning.md:11-12` — the planner's dispatch lists what the orchestrator does
   when the planner returns an open design choice or `reserved`, and not the new `blocked` of
   `task-cycle/plan/SKILL.md:282`. The route stands in `task-cycle/skill/SKILL.md:344-353`, so
   nothing is lost, but the orchestrator on the planning route reads `planning.md` for the planner's
   returns and finds two of three there. A clause "and where it returns `blocked` for a move, as
   `SKILL.md` gives for `blocked`" closes it.

## Findings outside the task's scope

1. **In a product, no reviewer is told the cut conditions** — `task-cycle/review/whole_change.md:41-66`
   and `task-cycle/review/SKILL.md` section 2. Outside the task: its *To do* names four files, none of
   the review skill, and its *Out of scope* sends the review's handling of findings about the
   structure of code to a separate task. Graded Important by its effect, not blocking. The task's
   first question asks "po czym przegląd pozna złe cięcie?", and its answer gives the conditions as
   "warunki sprawdzalne w przeglądzie". In the-way the reviewer of the whole change reaches them
   through WAY-365 (Scope `task-cycle`) or through `guidelines/coding.md`. In a product the reviewer
   reads the product's foundation and guidelines, and neither the product's rule of size (from
   `product-guidelines/coding/template.md:235-256`) nor `whole_change.md` "The structure of the code
   the change leaves" says anything of a move or of its four conditions; the source case of the task,
   the cut of the program editor in loop2, is a product's cut that passed its review. The author
   raised it as Concern 1 and proposed one line in `whole_change.md`. For the request: a task, or a
   correction where the human holds it within the question.

## Declined to judge

- Whether the-way's own WAY-385 ("no function and no file is kept whole over a threshold as an
  exception") makes the way "an exception in the product's decision on the rule" of the stop question
  a change of a decision in the-way itself — the task's answer prescribes the three ways, and the
  question puts each way with its cost before the human, who may change WAY-385; no defect of the
  change.
- The use of "part" (a glossary term of the-way, "a piece of a product with a responsibility of its
  own") for a piece of a function or file in WAY-365 and the skills — the use stood in WAY-365 and
  WAY-05 before the change; no sentence the change wrote is misread through it.
- The long unwrapped lines the change leaves in `task-cycle/skill/SKILL.md:23`, `:272`, `:311`,
  `task-cycle/plan/SKILL.md:283` and `task-cycle/skill/request_template.md:5`, `:368` — the files
  already hold such lines and no rule or check of the-way sets a width for Markdown.

## Coverage of the task

- *To do* 1 (WAY-365): met — the move ahead of the threshold with its estimate, the roles, the
  within-file reach, the four conditions, the stop and the form of its question, the rationale citing
  the paragraph of WAY-05 that opens "Where a sentence does not fit a decision within these limits"
  and the price named in WAY-360, and the loop2 cut as a violating example
  (`foundations/decisions.md:7193-7280`).
- *To do* 2 (`task-cycle/plan/SKILL.md:219-242`): met.
- *To do* 3 (`task-cycle/change/SKILL.md:99-119`): met, with Minor 3.
- *To do* 4 (`guidelines/coding.md:85-105`): met, with Minor 1 and 2.
- *Settlements to record*, rows 1-4: held by WAY-365; row 5 by the *Good* and *Bad* of the rule.
  The heading of WAY-365 gains "or takes it over", as *Decisions in play* asks.
- Fidelity: the *Rejected* of WAY-365 carries each way the task's answers did not choose; "no cost to
  the product known" for the one rule for every hard limit is the wording WAY-134 prescribes for a
  way whose cost is one of the process (`foundations/decisions.md:5719-5721`), not an invented reason.
- The stop's route beyond *To do* (`task-cycle/skill/SKILL.md`, `correction.md`,
  `request_template.md`, the status list of `plan/SKILL.md`): needed to make the required stop
  reachable; Important 1 lies in it.
- The author's own-work check names the requirement where the change is weakest and its second check
  found the gap of the out-of-scope finding above. The walk: the change alters no behaviour a user
  sees in a running product; agreed.
- The search for other places (WAY-420), repeated by "rule of size", "re-export", "room is made",
  "first commit that changes", "threshold", "move of a part" and "question about a test": it found
  `product-guidelines/coding/settle.md:78-79` (Minor 5) and `task-cycle/skill/planning.md:11-12`
  (Minor 6) beyond the author's list.

## Checks

| Command | Where | Exit | Result |
|---|---|---|---|
| `python -B instruction-files/check_instructions.py` | reviewed worktree, head | 0 | 0 error, 0 warn, 5 info |
| `python -B elements/common/foundation_check.py` | reviewed worktree, head | 0 | 0 errors |
| `python -B task-cycle/change_file_sizes.py 87f1e647… 0eb75c95…` | reviewed worktree | 0 | 7 files modified, +91 lines, all Markdown |
| `python -B -m unittest test_size_invariant` (in `agent-instructions/`) | worktree of the base | 0 | 4 tests OK |
| `python -B -m unittest test_size_invariant` (in `agent-instructions/`) | worktree of the head | 0 | 4 tests OK; no test marked as an expected failure |
| `python -B gate/run_tests.py task-cycle` | worktree of the head | 0 | 642 tests OK, 2 skipped |
| `python -B gate/run_tests.py agent-instructions` | worktree of the head | 0 | 53 tests OK |
| `python -B gate/run_tests.py product-guidelines` | worktree of the head | 0 | 14 tests OK |
| `python -B elements/common/decision_index.py --sections …` and the index of the selection (below) | reviewed worktree, output in the working directory | 0 | 29 sections; 67 decisions in full, 121 by heading |

Manual checks: the four statements of the cut conditions (WAY-365, `change/SKILL.md`,
`plan/SKILL.md`, `guidelines/coding.md`) read side by side against the task's answers — they agree,
save Minor 3; the variant rows of `request_template.md:597-608` read against WAY-287 and the
paragraphs of `task-cycle/skill/SKILL.md:325-353` — Important 1.

Structure: no script changed, so no function or file grew; the size test names nothing on either
side. The three narrowed gate runs took about three minutes together (started 23:25, ended 23:28);
none ran longer than 15 minutes. The full suite was not run: it is the cycle's own run.

## Selection

Index written with `python -B elements/common/decision_index.py --output <working dir>/index.md
--section "The work of a cycle's agents" --section "Coding guidelines" --section "The-way's own
coding and testing guidelines" --section "The request and the human" --section "The course of a task
cycle" --part decisions --part task-cycle --part agent-instructions --decision 365 --decision 5
--decision 360 --decision 135 --decision 363 --decision 227 --decision 410 .`, and read whole. The
headings listed alone were run through; none besides those opened below pointed to a bearing beyond
what the index's binding sentences give. Part map entries `decisions`, `task-cycle`,
`agent-instructions` read whole; invariants of those parts and `every` read by their sentences, the
ones bearing on the change (`skill-entry-points`, `blocked-request-wording`, `blocked-request-label`,
`function-and-file-size` by its test) read whole; glossary entry "part" read. Guidelines: of the
parts touched, `guidelines/coding.md` read whole (the change edits it); `guidelines/testing.md` and
the files of kinds not selected, since the change writes no code and no test.

## Reaches beyond the selection

- `foundations/decisions.md`, WAY-134 (lines 5712-5726, found by a search for "no cost to the product
  known") — to judge whether that phrase in WAY-365's *Rejected* was invented; it is prescribed.
- WAY-312, binding sentences — the rule of the guidelines template on repeating a decision (Minor 2).
- `elements/decisions/template.md`, section "Verification" and the hits for it — whether every part
  of the binding sentences needs a pair of examples (it does not; the pair is optional).
- `product-guidelines/template.md`, whole — section 2 of the review skill, for a change that writes
  a product's guidelines (the-way's own).
- `task-cycle/skill/foundation_step.md:20-60` — when a foundation-step question arises, to compare its
  variant with the move question (Important 1).
- `task-cycle/skill/planning.md:1-30`, `task-cycle/skill/correction.md` whole,
  `task-cycle/skill/request_template.md:580-609` and its headings — the route of the new `blocked`.
- `product-guidelines/coding/settle.md:78-162` and the hits of `product-guidelines/coding/template.md`
  — places that state the rule of size to a product (Minor 5, out-of-scope finding).
- `installation/README.md:76-87` — the command of the instruction-file check.

## Working copies

- `.runs/review-whole/` — the decision index,
  the outputs of the checks, and two detached worktrees, `wt-base` (base) and `wt-head` (head).
  Worktrees removed with `git worktree remove --force` and `git worktree prune`, then the directory
  removed; `git worktree list` no longer names them and `.runs/` holds only `task-cycles/`. No probe
  file is needed by this report, so nothing was kept in `reports/`.

## Unread material

Decisions of the index read whole: 9 — WAY-365, WAY-05, WAY-385, WAY-360, WAY-168, WAY-19,
WAY-410, WAY-135, WAY-363.

- WAY-287, WAY-229 and WAY-227 bear on the change (the blocked request, the retry, the human's
  contact) and were read by their binding sentences in the index, not whole.
- WAY-114 (what the human accepts of an entry, and when) bears on the mark `the cycle's` of WAY-365
  and was read only by its heading.
- `product-guidelines/coding/template.md` was read by search hits (lines 63-81, 235-256), not whole;
  the change does not edit it.
- `elements/decisions/template.md` was read in its section "Verification" and by search hits, not
  whole.

## Searches not found or unclear

- `task-cycle/review/SKILL.md` section 2, "Against the guidelines: compare a change of code with each
  rule of the guidelines you read that has no invariant": the rule `### Size of a function and a file`
  has an invariant, yet its text now holds conditions of a move that the invariant's test does not
  check; it is unclear whether the reviewer compares a change with that untested part of a rule that
  has an invariant.
- `product-guidelines/reading.md` classifies work by whether it changes a user interface, code or a
  test; it is unclear whether a change of the-way's skills and guidelines in prose alone counts as
  code work for the selection of guidelines. I read `guidelines/coding.md` because the change edits
  it.
