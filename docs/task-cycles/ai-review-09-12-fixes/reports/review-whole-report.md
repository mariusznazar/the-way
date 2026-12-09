PASS b347b850061d172cc324337b9dbab0f3cbe357ed

# Review of the whole change — ai-review-09-12-fixes

Range: `1c4e3df4f2b9d2e30ab8a93d5345ad27b0ef5178..b347b850061d172cc324337b9dbab0f3cbe357ed`
(`git rev-parse HEAD` in the worktree gave `b347b850061d172cc324337b9dbab0f3cbe357ed`, the head of the
handoff). One commit, `b347b850` "Search the distinctive words of a changed rule and have the
reviewer repeat the author's search"; two files, `task-cycle/change/SKILL.md` (+5 −1) and
`task-cycle/review/SKILL.md` (+5 −1). One author, no plan, no slices: every finding comes from
that one commit.

## Findings

### Critical

none

### Important

none

### Minor

**M1 — `task-cycle/change/SKILL.md:47` and `task-cycle/review/SKILL.md:44-46`: the two new passages
name the kinds of change that are not a rule differently, and the review sentence credits section 1
of the change skill with "by the old value alone", which section 1 does not say.** Within the task.

- The change skill's sentence reads: "Where what changed is a rule or a principle and not a name or
  a count, other places state it in other words: …". The sentence before it in the same paragraph
  (line 40) and the review skill's new sentence both name four kinds: "a count, a name, a list, a
  path" and "by the old value alone where a name, a count, a list or a path changed, by the
  distinctive words of the rule where a rule or a principle changed".
- The review sentence says the reviewer repeats the search "as section 1 of
  `task-cycle/change/SKILL.md` gives it — by the old value alone where a name, a count, a list or a
  path changed". Section 1 of the change skill gives the search for those kinds as a search for "the
  other places that state it, so that none is left saying the old thing", with phrase search by
  `rg -U` and `\s+`; it never says "the old value alone". The words come from the task's answer to
  question 3 ("po samej starej wartości"), which settles the reviewer's search, so the content is
  right; only the attribution to section 1 is not.
- Why it matters: the handoff and the task (*Questions to settle*, question 4, "dwa skille mają
  mówić o liście tak samo") ask the two skills to speak of the search the same way. No reader acts
  wrongly through either difference — a list or a path is plainly no rule, and the reviewer still
  searches by the old value — so this is polish. A wording that would close both: in the change
  skill, "and not a count, a name, a list or a path"; in the review skill, keep the dash clause but
  let "as section 1 … gives it" govern only "repeat the search" (for example: "repeat the search, as
  section 1 of `task-cycle/change/SKILL.md` gives it, before you rely on it: by the old value alone
  …").
- Evidence: the diff of the range; `task-cycle/change/SKILL.md:40-51` read in the head.
- The change skill's wording "not a name or a count" is word for word the task's accepted draft of
  *To do* 1 and its *Settlements to record* row 1 ("a nie nazwa czy liczba"); the task marks the
  draft as "accepted as to meaning", so the cycle may set the final words.

**M2 — `.runs/task-cycles/ai-review-09-12-fixes/reports/author-report.md` (no line; the item is
missing): the author's report does not state whether the change alters behaviour a user sees in the
running product.** Within the task.

- `task-cycle/change/SKILL.md:216-221` requires of the one author, "where the change alters no such
  behaviour, that it alters none, with one sentence why" (WAY-406: the author "judges whether its
  change is one and says so in its report"). The author's report has no such line; section 2 of the
  review skill has the reviewer check that judgment against the change, and there is none to check.
- My own judgment: the change alters no behaviour a user sees in a running product — it adds two
  passages of prose to two skill files that agents read; no script, test or output of the-way
  changes. So the omission hides nothing; its only effect is that the request's description has no
  sentence of the author to carry for the walk.
- Evidence: the author's report, read whole (sections: Files changed, The sentences, Checks,
  Own-work check, Other places, Reaches, Unread material, Searches not found, Choices, Working
  copies, Problems observed — no walk item).
- The commits hold nothing to change for it; the remedy is one sentence in the report of the agent
  that takes this finding.

### Out of scope

**O1 — `foundations/decisions.md`, WAY-33 (the line "The search is not repeated before the merge and
leaves no record.") beside the new sentence of `task-cycle/review/SKILL.md:42-46`.** Minor, outside
the task's scope: the task changes no foundation entry, and its *Out of scope* leaves the search
rules of the foundation as they are.

- What: WAY-33 has the author of a foundation change search the whole foundation once and says the
  search "is not repeated before the merge"; its *Rejected* turns down "a second search against the
  main branch before the merge, with the record of both". The new review sentence has the reviewer
  repeat "the author's search for the other places that state what changed", the search of WAY-420,
  over the whole repository. Where the rule that changed stands in the foundation — the source case
  of the task, where the missed places were decisions D-416 and D-338 of the product — the two
  searches cover the same entries, so the reviewer now repeats, for those entries, a search that
  WAY-33's sentence read alone says is not repeated.
- Why I do not grade it as a contradiction: WAY-33's subject is the author's own search of the
  foundation when it writes an entry, and its *Rejected* is a second run by the process against
  the main branch with a record; the review sentence ties the reviewer's repetition to the search of
  WAY-420, a separate decision, and the task (*Questions to settle*, question 2, *Not chosen*) treats
  WAY-33 as a rule of what to find when writing an entry, not of the cycle's change step. A
  reviewer's check of a claim is not the author's search run twice.
- Why it is worth a human's look: a later agent that reads WAY-33 alone could take "not repeated
  before the merge" as forbidding the reviewer's repetition, or the reverse. A wording such as
  "The author does not repeat the search before the merge" would remove the reading. This is a
  change to a decision, for a task of its own if the human wants it.

## Declined to judge

- WAY-420's own wording ("a count, a name, a list, a path" as the only examples) — the task's *Out
  of scope* keeps it unchanged; the new sentence supplements it.
- The second remark of the source case's reviewer ("a departure from loop" as the same rule in a
  weaker form) — the task's *Out of scope* leaves it without a change.
- Whether the refinement skill (`project-level/task/skill/`) should mark a *Context* list as found by
  a named search — *Not chosen* under question 2 of the task.

## Against the task

- *To do* 1: the sentence stands in section "1. Read" of `task-cycle/change/SKILL.md`, in the
  paragraph of WAY-420, right after "…otherwise passed over." (lines 47-51); its text is the task's
  accepted draft word for word. Met.
- *To do* 2: the sentence stands in section "1. Read" of `task-cycle/review/SKILL.md`, in the item
  "The author's report.", right after "…never lowers a finding's grade." (lines 42-46), and extends
  the draft by answers 3 and 4. Met.
- *Settlements to record* row 1 (to `task-cycle/change/SKILL.md`): each distinctive word alone, not
  every word ("not those every entry uses") and not guessed phrases ("rather than by the phrases you
  guess it takes"), in each language of the repository, the list of the task, spec or plan as the
  start and not the result. Carried out; *Not chosen* of question 1 ("each of its key words") is
  absent; *Not chosen* of question 2 (the refinement skill, WAY-33 alone) is absent — the diff
  touches no other file.
- *Settlements to record* row 2 (to `task-cycle/review/SKILL.md`): the reviewer does not rely on the
  author's search nor on a list from the task, spec or plan until it repeats the search; by the old
  value for a name, a count, a list or a path, by the distinctive words for a rule. Carried out;
  answer 3 a (every reported search, not only a rule's) and answer 4 a (the list of the task, spec
  and plan, not of the task alone) are both in the words; *Not chosen* 3 b and 4 b are absent.
- The two passages agree in substance — the same search, the same three sources of a list, the same
  "distinctive words" — with the differences of wording of M1.
- Fidelity to the source: nothing in the two sentences is invented beyond the task; the pointer "as
  section 1 of `task-cycle/change/SKILL.md` gives it" is the author's choice to keep the method of
  the search in one place, and the-way already points from one skill's file to section 1 of the
  change skill (`task-cycle/skill/return_step.md:11-12`, `task-cycle/change/fix.md:15`).
- No projected entry, no spec, no plan, no foundation entry written.

## Against the foundation

- WAY-420 (read whole): the new change-skill sentence says how to make the search WAY-420 lays on
  the agent where the thing changed is a rule; it does not widen who searches, where, or what is
  changed. No departure.
- WAY-128 (index): the rule for the activity of searching stands in the step of the skill that
  carries it out (section 1 of each skill). Holds.
- WAY-256 and `instruction-files/kind_skill.md`: each new passage is one instruction of a step every
  use comes to; it stays in `SKILL.md`. Holds.
- WAY-33 (read whole): see O1.
- Invariants of the touched part and of `every` that the change reaches — `skill-entry-points` (no
  description changed), `instruction-file-imports` (no `@`), `tracked-file-private-paths` (no
  absolute path or note link), `repository-file-location`, `outbound-link-reach`: none broken;
  checks below. No invariant test changed.
- Glossary: "entry" in "not those every entry uses" is read with its glossary meaning (an entry of
  the foundation) and the sentence still holds for places outside the foundation; no finding.

## The author's search for other places, repeated

I repeated it, as the new review sentence asks, by the words that carry the rule, in English and in
Polish, over the files git lists (`git ls-files -z -- ':!.the-way' | xargs -0 rg -U -n -i …`), and
read the hits:

- `other\s+places|WAY-420|old\s+value|old\s+thing` — hits in `task-cycle/change/SKILL.md:41,47,225,235`,
  `task-cycle/change/fix.md:14-16`, `task-cycle/review/fix.md:27`, `task-cycle/skill/return_step.md:11-15`,
  `task-cycle/skill/planning.md:69`, `task-cycle/skill/SKILL.md:489,506,686`,
  `task-cycle/skill/request_template.md:263,563`, `foundations/decisions.md` (WAY-420 and its section
  sentence, line 1430 of another matter), `project-level/task/deployment_skill_guide.md:125` (another
  matter). None states a way of searching by phrases for a changed rule, or has the reviewer rely on
  the author's search; `fix.md` and `return_step.md` defer to section 1 of the change skill, so the
  new sentence reaches them.
- `claims?\s+to\s+verify|not\s+evidence|author.s\s+search|repeat\s+the\s+search|places\s+that\s+state|state\s+it\s+as\s+what\s+holds`
  — beyond the changed lines, only the author's search of the foundation (WAY-33) in
  `elements/decisions/template.md:126,129`, `elements/environment-facts/template.md:168,205` and
  decisions; nothing on the reviewer and the author's search of WAY-420.
- `search(es)?\s+(the\s+whole\s+)?(repository|foundation)\s+(once\s+)?for` — the WAY-33 search in
  `agent-instructions/README.md:40-41`, `elements/common/way_of_working.md:150`,
  `project-level/skill/readiness_approval.md:18`; of another rule (O1).
- Polish: `innych\s+miejsc|inne\s+miejsca|wyszukiwani|słowach` and `distinctive|key\s+words|phrases?\s+you\s+guess`
  — no hit outside the two changed lines; the only Polish text in tracked files is in tests' fixtures.
- `task-cycle/plan/SKILL.md:185-191`, which the author named: the phrase search of a slice's
  *Checks*, of another matter. Holds.

Result: the author's claim "none changed beyond the two files of the task" holds.

## The author's own-work check and walk

- Own-work check: the author named the agreement of the two sentences as the requirement most likely
  unmet and checked shared terms with `rg -U`. That is where the change is weakest, and the check
  would catch a missing shared term; it did not catch the differences of M1, which are of wording.
- Walk: missing from the report (M2); the change alters no behaviour a user sees.

## Structure of the code

`task-cycle/change/SKILL.md` 250 → 254 lines, `task-cycle/review/SKILL.md` 222 → 226 lines; no
script changed. The rule of size (WAY-385, invariant `function-and-file-size`) covers scripts; its
test gives the same result on base and head. No finding.

## Checks

- `python -B instruction-files/check_instructions.py .` in the reviewed worktree at the head — exit 0,
  "0 error, 0 warn, 5 info". No warning.
- `python -B task-cycle/change_file_sizes.py 1c4e3df4 b347b850` in the reviewed worktree — exit 0;
  the numbers above.
- `python -B -m pytest -q agent-instructions/test_size_invariant.py` in a worktree of the base — exit
  0, 4 passed; in a worktree of the head — exit 0, 4 passed. No mark of an expected failure to take
  off.
- `python -B -m pytest -q agent-instructions/test_skill_entry_points.py agent-instructions/test_instruction_files.py task-cycle/test_tracked_private_paths_check.py`
  in the head worktree — exit 0, 43 passed, 38 subtests passed.
- `python -B -m pytest -q task-cycle/test_tracked_files_private_paths.py` in the head worktree — exit
  0, 1 passed.
- `python -B -m pytest -q product-guidelines/test_skill_references.py` in the head worktree — exit 0,
  14 passed.
- `python -B task-cycle/private_paths_check.py task-cycle/change/SKILL.md` and the same for
  `task-cycle/review/SKILL.md` in the head worktree — exit 0 each, "0 listed".
- Search for tests or files that quote the sentences beside which the new ones stand
  (`otherwise\s+passed\s+over|finding.s\s+grade|is\s+where\s+the\s+search\s+starts`) — only the two
  changed files.
- Manual: the diff and the two sections read against the task's *To do*, *Questions to settle* and
  *Settlements to record* (above).
- Not run: the product's gate and the full suite — the orchestrator's or CI's, as the handoff gives.
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `instruction-files/kind_skill.md`, read whole — the rules of where a fragment of a skill stands,
  to judge the placement of the two sentences.
- `elements/common/reaching_another_skill.md`, read in part (its opening), and
  `task-cycle/skill/return_step.md:8-18`, `task-cycle/change/fix.md:10-18`,
  `task-cycle/review/fix.md:20-30`, `task-cycle/skill/planning.md:60-80`,
  `task-cycle/plan/SKILL.md:180-195` — to judge the pointer from the review skill to section 1 of the
  change skill and the places the author's search named.
- `foundations/invariants.md`, the entries `repository-file-location`, `outbound-link-reach`,
  `tracked-file-private-paths`, `map-reference-target`, `skill-entry-points`,
  `instruction-file-imports`, each whole; `foundations/glossary.md`, the entry `entry`.

## Selection

- Part touched: `task-cycle` (both files, by the part map's `task-cycle/**`).
- Decisions: `python -B elements/common/decision_index.py --output .runs/review-whole/sections.md --sections .`,
  then `python -B elements/common/decision_index.py --output .runs/review-whole/index.md --section "The work of a cycle's agents" --section "Review of a change" --section "Instruction files" --part task-cycle --decision 420 .`
  (exit 0 each): 31 listed in full, 105 by heading alone. I read the index whole and ran through the
  headings; opened whole WAY-420 (named by the task's *Decisions in play*) and WAY-33 (named by the
  task's *Not chosen*, and its question bears on a reviewer's search).
- Guidelines: none selected — the change writes no code, no user interface and no test
  (`product-guidelines/reading.md`, "Name the affected work"); the files of `guidelines/` whose
  *Applies to* names `task-cycle` cover the-way's code and tests.

## Working copies

- `.runs/review-whole/base` (detached worktree of `1c4e3df4`) and `.runs/review-whole/head` (detached
  worktree of `b347b850`), under the task's worktree — removed with
  `git worktree remove --force` each (exit 0), then `git worktree prune`.
- `.runs/review-whole/sections.md` and `.runs/review-whole/index.md` (the outputs of the index
  script) — removed, and the directory `.runs/review-whole/` with them. Nothing remains.

## Unread material

- Decisions of the index read whole: 2 (WAY-420, WAY-33). No decision that bears on the change
  stayed unread: the 30 others listed in full were read in the index, and of the 105 by heading
  none but WAY-33 points to a bearing on the change.
- Guideline files: none selected; `guidelines/coding.md` and `guidelines/testing.md` not read
  (reason in *Selection*).
- `elements/common/reaching_another_skill.md` read in its opening only.

## Searches not found or unclear

none
