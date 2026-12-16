FAIL 27cb527fd569008a01526ff8b5f57bdd7050d6e8

# Review of the whole change — comments-duplicates-rejected-data

Range `58f27efd..27cb527f` (three commits: `8cdc7e34`, `2abea855`, `27cb527f`), one author, no plan.
`git rev-parse HEAD` in the reviewed worktree gives `27cb527fd569008a01526ff8b5f57bdd7050d6e8`, the
head of the dispatch.

Counts: 3 blocking (Important), 4 Minor within the task, 1 out of scope.

## Findings

### Important

**I-1. `task-cycle/gate_times.py:40-43` — the trimmed description no longer says that a file whose
time cannot be counts for nothing, and its "for ever" now invites the opposite reading.**

At the base the description said (base lines 43-45): "A file whose time cannot be (...) is deleted at
the start of a run as well and counted for nothing, so that one damaged or hand-made file cannot
count as another run for ever." At the head (lines 40-43) the clause "and counted for nothing" is
gone: "A run starts by deleting ended files over a day old, running files over six hours old, and
files whose time cannot be (...), so that one damaged or hand-made file cannot count as another run
for ever." Read alone, the new sentence says such a file is only kept from counting *for ever*,
i.e. that it may count until it is deleted, and says nothing of a file that cannot be deleted.

The code does more than the new text says: `count_others` skips every malformed file itself
(`if malformed(begin, finish, end): continue`), independent of the deletion in `prepare`. That
guarantee is the second half of the invariant `gate-times-refuses-impossible-entry` ("... and counts
that file as no other run") and is held by
`task-cycle/test_gate_times.py::...test_a_malformed_file_that_cannot_be_deleted_still_counts_for_nothing`
(line 957). The same change writes in `guidelines/testing.md:144-146` that such a file "is deleted
and counted for nothing", so the change now states the contract one way in the guidelines and leaves
it out of the script that carries it.

Why it matters: this is the description at the head of a trust-boundary script and of the exemplar
of the kind `command-runner`. The-way's coding rule `### Comments` that this change writes keeps the
description as "such a contract" (`guidelines/coding.md:109-111`), and WAY-394 makes the
description at the head of a script a source of tests' expected values
(`guidelines/testing.md:75`). The author's report claims the trim kept the contracts that tests take
their values from; this one was dropped. A later agent copying the exemplar, or writing a test from
its description, gets the weaker contract.

Evidence: `git show 58f27efd:task-cycle/gate_times.py | sed -n 41,46p` against
`sed -n 38,44p task-cycle/gate_times.py` at the head; `task-cycle/gate_times.py` `count_others`;
`foundations/invariants.md:551-553`.

Fix: restore "and counted for nothing" (or "and never counted, also where it cannot be deleted").

Contradiction: no

**I-2. `task-cycle/remove_merged_worktrees.py:31-33` — the trimmed description widens which
directories belong to a cycle: it drops "on a branch" from the condition of the cycle record.**

At the base (lines 33-34): "it stands on a branch whose name begins with `task/`, or on any other
branch whose directory holds `.runs/task-cycles/`, the record directory of a cycle; or it is a
detached copy of a base ...". At the head (lines 31-33): "its branch begins with `task/` or it holds
`.runs/task-cycles/`, or it is a detached copy of a base directly under `.runs/` ...". The head text
reads that any directory holding `.runs/task-cycles/` belongs to a cycle, a detached one included.

The code does not do that: `Cleanup.describe_owner` reads the cycle record only where
`entry.branch is not None`; a detached checkout is owned only as a named copy of a base under
`.runs/`, and otherwise gets the soft reason "not a cycle's directory: a detached checkout that is no
copy of a base under a `.runs/` directory". WAY-375, whose binding sentence the description restates,
keeps the qualifier: "standing on a branch whose name begins with `task/` or whose directory holds
the record of a cycle".

Why it matters: the script removes working directories, an operation that cannot be undone
(the description itself says so), and is the exemplar of the kind `repository-changer`. Its
description is the contract a human reads before `--apply` and the source of tests' expected values
(WAY-394); it now states a wider removal set than the code and the decision give. The direction is
safe for data today, but a test written from the description, or a new script of the kind copied
from it, would follow the wider rule.

Evidence: `git show 58f27efd:task-cycle/remove_merged_worktrees.py | sed -n 33,38p` against the head
lines 31-33; `task-cycle/remove_merged_worktrees.py` `describe_owner`; WAY-375.

Fix: "its branch begins with `task/`, or it stands on a branch and holds `.runs/task-cycles/`, ...".

Contradiction: yes — WAY-375 (the description restates its condition of belonging to a cycle without
the qualifier "standing on a branch").

**I-3. `product-guidelines/coding/settle.md:97-104` and `:159-160`,
`product-guidelines/coding/task_document.md:26-27` — a product that adopts the rule of comments gets
no step that brings its exemplars to the rule, though WAY-423 and the template say the exemplar of a
kind meets it.**

WAY-423, which this change writes, binds: "... a rule of what a comment says under the heading
`### Comments` ..., and the exemplar of a kind meets it", and its pair of examples gives as complying
"the exemplar of a kind carries no comment that the rule rules out". The template repeats it
(`product-guidelines/coding/template.md:267-268`: "The exemplar of a kind of code meets this rule,
since its comments are copied with it"). The skill that brings the rule to a product does nothing to
make that true for a product that already has exemplars:

- `settle.md:97-104` asks only whether the product adopts the rule or departs from it;
- `task_document.md:26-27` has the task write only "`### Comments` in `guidelines/coding.md`, or its
  marker";
- `settle.md:159-160` tells the human, as the rule's weak point, that "only the review of each change
  compares the comments it brings with it" — which leaves the existing comments of an exemplar
  unreached for good;
- `kinds.md`, which designates a new exemplar, has no word on comments either.

Where the-way adopted the rule for itself, the task needed a decision of its own for exactly this
(WAY-424: the exemplars "stand in the form of the rule also where no change touches it", with the
rejected way "the exemplars met only when touched ... every new script copies the old style until
then"). For a product nothing carries it. The product that motivated the task (its comments are the
style the *Need* describes) will, at its next refresh, adopt the rule as an extension whose task
writes one heading, and its exemplars keep the comments the rule rules out — the copying the task
sets out to stop.

Cost of each way: left as it is, every product with existing code adopts a rule its own exemplars
break, with nothing in its guidelines that says so; fixed, the skill gains one sentence in
`settle.md` (propose bringing each exemplar's comments to the rule in the task that adopts it, or
record which exemplars do not yet meet it) and one in `task_document.md`.

Contradiction: yes — WAY-423 ("and the exemplar of a kind meets it"; the skill's files fail to do
what the entry requires, WAY-263).

### Minor (within the task unless marked)

**M-1. `product-guidelines/coding/settle.md:101-103` — within the task.** The skill shows the rule to
the human as "a function whose name and types say what it does gets no comment above it". The
template's rule (`product-guidelines/coding/template.md:262-268`) says that a *doc comment* stands only
where the contract does not follow from the name and types; a comment that says why the code is as
it is stays allowed above such a function. The human is asked to adopt a broader rule than the one
the template writes into the product's guidelines. Suggest "gets no doc comment".

**M-2. `guidelines/testing.md:144-146` — within the task.** The new paragraph applies the rule to
the-way's boundaries by restating the content of WAY-350 ("WAY-350 decides that a file of it whose
times cannot be is deleted and counted for nothing") and by naming which script keeps the registry
where. The shared template rules out a rule that "repeats ... a decision of the product's log" or
lists the state of the product's code (`product-guidelines/template.md:90-95`, WAY-312), since the
copy drifts from its source — I-1 shows the drift already, inside this change. Saying that the
registry of running gates is such data and that WAY-350 settles what becomes of a refused file of it
would be enough.

**M-3. `task-cycle/cycle_measures.py:402`, `:549`, `:676` — within the task.** The exemplar of the
kind `measuring-report` keeps the label comments `# Codex`, `# The measures` and `# Finding sessions`,
which say what follows rather than why. The rule `### Comments` the change writes says "A comment says
why, not what" and that the exemplar of a kind meets it (To do 3). Harmless as section marks, but they
are the kind of comment the rule names, in the file the task brings to it.

**M-4. `task-cycle/cycle_measures.py:12` — within the task.** "Name every session of the run, in any
order, of both tools together." reads as a requirement to name sessions of both tools; the base said
"sessions of both tools may be named together". Suggest "sessions of both tools may be named
together".

**M-5. `task-cycle/cycle_measures.py` `cell` and `task-cycle/gate_times.py` `cell` — outside the
task.** The two exemplars hold the same function body (control characters to spaces, whitespace
joined, `|` to `/`); this change edited both docstrings side by side. Under the rule this change
writes into WAY-420 that would be a repeat to merge if a change took it over, and neither kind's
*The rest of the exemplar* lists it as repeated on purpose. WAY-420 reaches only code a change takes
over, so this change owes nothing here; noted for the human as a possible task.

## Declined to judge

- `task-cycle/review/SKILL.md` and `task-cycle/review/fix.md` give the reviewer of a fix no sentence
  that an unmerged repeat the fix added is a finding in the fix (the author names this under
  *Problems observed*) — the task's *Context* and *Out of scope* leave the review to the task
  o zgłaszaniu słabości budowy przez przegląd.
- The function docstrings of `elements/common/decision_index.py` below its head description — the
  task (question 4) limits the trim of that file to the head description.
- The `# noqa: E402` comments of `task-cycle/tracked_private_paths_check.py:37-38` — directives, not
  comments the rule of comments judges, present at the base and untouched by the change.
- Other existing comments of the-way's code outside the six exemplars and the head of
  `decision_index.py` — the task (questions 4 and 5) leaves them to "at touch".

## Against the task

- To do 1 (template `### Comments`, required form and "What each section carries"): done
  (`product-guidelines/coding/template.md:51`, `:81-84`, `:262-268`); content matches the five points.
- To do 2 (recognize, settle, task document): done; I-3 and M-1 concern it.
- To do 3 (the-way's `### Comments`, trim of `decision_index.py`'s head and of six exemplars): done
  (`guidelines/coding.md:100-114`); I-1, I-2, M-3 and M-4 concern the trim.
- To do 4 (merging repeats as a second case of WAY-420): done in `task-cycle/change/SKILL.md:66-82`
  and `:250-252`, `task-cycle/change/fix.md:16-17`, `task-cycle/skill/SKILL.md:516-517`,
  `task-cycle/skill/planning.md:68-69`, the template's `## Examples` bullet
  (`product-guidelines/coding/template.md:284-288`) and WAY-420; the English text of the rule holds
  no word `copy` (checked by reading the added lines).
- To do 5 (trust-boundary rule of the testing template): done
  (`product-guidelines/testing/template.md:184-206`), both sentences, the sender, the user-side data
  sentence, the test that stays as it is.
- To do 6 (settle, audit, the-way's testing guidelines): done (`product-guidelines/testing/settle.md:39-41`,
  `product-guidelines/testing/audit.md:22-24`, `guidelines/testing.md:139-146`); M-2 concerns the last.
- *Settlements to record* rows 1-5: each carried — row 1 by WAY-423, row 2 by WAY-424, row 3 by
  WAY-420's three new paragraphs, rows 4 and 5 by WAY-235's two new paragraphs; the rejected ways of
  each row and of questions 1-10 stand in the *Rejected* of those entries. Each new binding part has
  a pair of examples; no pair or test of the base was removed (WAY-419).
- Trust boundaries (start answer yes): `task-cycle/cycle_measures.py` and `task-cycle/gate_times.py`
  differ from the base in docstrings and comments only — their ASTs with docstrings removed are
  equal at the base and at the head (my own check, run on `git show` of both commits, not on the
  working tree); no removed comment is a directive (`noqa`, `type:`, `fmt:`); the only behaviour
  that reads a docstring is the `--help` text of `cycle_measures.py`, its first paragraph. The
  crafted-input invariants of both boundaries (`cycle-measures-refuses-nested-line`,
  `gate-times-refuses-impossible-entry`) pass in the `task-cycle` run. I-1 is the one defect at
  these boundaries, in the description only.
- Irreversible operation (start answer no): the change prepares none; the code of
  `remove_merged_worktrees.py` is unchanged (AST equal); I-2 concerns its description.
- Reserved choice: none settled.
- Instruction files: `instruction-files/check_instructions.py` at the head, 0 errors, 0 warnings.

## The author's own-work check and walk

- Own-work check: the requirement it names (the six exemplars meet the rule) fits where the change is
  weakest, but the check — listing the remaining function docstrings through `ast` — reads function
  docstrings and does not compare the module descriptions with the code, so it could not catch I-1
  and I-2, where the trim dropped part of a contract.
- Walk: the judgment that the change alters only `--help` text is right
  (`cycle_measures.py:711` and `remove_merged_worktrees.py:551` build `--help` from the first
  paragraph of `__doc__`; the first paragraph of `remove_merged_worktrees.py` is unchanged, so its
  case passes trivially). The unchecked scripts give their reason (a literal description).

## Structure of the code

`python -B task-cycle/change_file_sizes.py 58f27efd 27cb527f`: every changed Python file shrank
(`cycle_measures.py` 798 to 745, `gate_times.py` 476 to 445, `remove_merged_worktrees.py` 613 to 596,
`skill_entry_points.py` 287 to 280, `decision_index.py` 373 to 371, `tracked_private_paths_check.py`
135 to 131, `fingerprint.py` 21 to 20); the size invariant `function-and-file-size`
(`agent-instructions/test_size_invariant.py`) passes at the head. No code without a user, no name
that stopped being true. Nothing to report.

## Checks run

| Command or method | Exit / result |
|---|---|
| `git rev-parse HEAD` | 0; `27cb527f...` as dispatched |
| `git log` / `git diff 58f27efd..27cb527f` (whole diff read) | 0 |
| `python -B elements/common/decision_index.py --sections --output .runs/review-whole/sections.md` | 0 |
| `python -B elements/common/decision_index.py --output .runs/review-whole/index.md` with six `--section`, twelve `--part` and thirteen `--decision` | 0; 75 in full, 160 by heading |
| `python -B .runs/review-whole/ast_check.py 58f27efd 27cb527f <out>` (AST of each changed `.py` at base and head via `git show`, docstrings removed; comments and docstrings listed) | 0; all seven files EQUAL |
| search of the removed comment lines for `noqa`, `pragma`, `type: ignore`, `fmt:` | no hit |
| `grep -rn __doc__ --include=*.py` | only `--help` descriptions; `cycle_measures.py` and `remove_merged_worktrees.py` among the changed files |
| `python -B elements/common/decision_index.py --section "Withdrawn identifiers" --output ...` (the new head description says it "cannot be" given) | 2, `Error: ... no section "Withdrawn identifiers"` — agrees |
| `python -B instruction-files/check_instructions.py` (head, reviewed worktree) | 0; 0 error, 0 warn |
| `python -B elements/common/foundation_check.py` | 0; 0 errors |
| `python -B task-cycle/change_file_sizes.py 58f27efd 27cb527f` | 0 |
| `git diff --check 58f27efd..27cb527f` | 0 |
| `python -B gate/run_tests.py agent-instructions` | 0; 53 tests (linter, formatter, size and entry-point invariants among them) |
| `python -B gate/run_tests.py product-guidelines` | 0; 14 tests |
| `python -B gate/run_tests.py relation-model` | 0; 13 tests |
| `python -B gate/run_tests.py elements/common` | 0; 317 tests, 221 s |
| `python -B gate/run_tests.py task-cycle` | 0; 642 tests, 2 skipped, 129 s |
| manual: read `count_others`/`prepare` of `gate_times.py`, `describe_owner`/`judge` of `remove_merged_worktrees.py`, `test_gate_times.py:928-964` against the descriptions | shows I-1 and I-2 |

The five test runs ran one after another from 21:45:08 to 21:51:21; no command ran longer than 15
minutes.

Not run, with the reason:
- the size invariant's test in a worktree of the base: every changed Python file only shrank and its
  AST without docstrings is equal to the base, so no function or file can have crossed a threshold;
  the head run passed.
- `process-audit`, `project-level`, `instruction-files`, `installation`, `gate` test directories: no
  file of theirs changed, and the changed scripts' code is AST-equal; the author ran them.
- Ruff on its own: the linter and formatter invariants ran in the `agent-instructions` run.

## Reaches beyond the dispatch

- WAY-375 (index line, binding sentence) — the source of the condition I-2 compares the description
  with.
- `foundations/invariants.md:551-559`, `gate-times-refuses-impossible-entry`, whole — I-1.
- `task-cycle/test_gate_times.py:370-460` and `:928-964`, `elements/common/test_decision_index.py:490-505`
  — which phrases of the descriptions tests quote and rely on.
- Code of `task-cycle/gate_times.py` (`malformed`, `prepare`, `count_others`) and of
  `task-cycle/remove_merged_worktrees.py` (`inspect`, `inspect_state`, `describe_owner`, `judge`) —
  to compare the trimmed descriptions with what the code does.
- `product-guidelines/template.md:80-104` — the template the change's guidelines are compared with
  (section 2), for M-2.
- `product-guidelines/coding/settle.md:70-110`, `product-guidelines/coding/template.md:55-85` and
  `:245-268`, `product-guidelines/coding/task_document.md:20-28`, the file list of
  `product-guidelines/coding/` — I-3 and M-1.
- `foundations/part_map.md:65-230` — to name the touched parts and the trust boundaries.
- `elements/common/way_of_working.md:60-139` and `product-guidelines/reading.md` — the selection
  method.
- `installation/README.md:76-90` — the command of the instruction-files check.

## Working copies

`.runs/review-whole/` in the reviewed worktree
(`.runs/review-whole`) held the
extracted diffs, the decision index and list of sections, my AST check script and its output, and
the test logs. No worktree or clone was made. The findings are shown by `git show` of the two commits
and by lines of the tracked files, so nothing is kept in `reports/`. The directory was removed by its
full path before returning.

## Unread material

Decisions of the index read whole: 11 — WAY-420, WAY-235, WAY-423, WAY-424, WAY-360, WAY-419,
WAY-263, WAY-168, WAY-173, WAY-198, WAY-379.

Decisions that bear on the change and stayed unread whole (binding sentences read in the index only):
WAY-02, WAY-13, WAY-392, WAY-350, WAY-375, WAY-394.

Guideline files: none unread — `guidelines/coding.md`, `guidelines/testing.md` and the six
`guidelines/coding-<kind>.md` were read whole.

Invariants: of the invariants whose *Part* names a touched part, only
`gate-times-refuses-impossible-entry` was read whole; the others were not read, since the change
alters no code behaviour (AST-equal) and their tests ran green. Part-map entries: the entries from
`elements-common` to `product-guidelines` were read; `relation-model` and `invariants` only by their
*Files* and *Trust boundary* lines. No glossary entry was selected.

## Searches not found or unclear

- Unclear: whether WAY-263 reaches a description that restates a decision the change does not write
  or change (WAY-375 in I-2); I graded I-2 Important by its consequence for a script that removes
  directories, not by WAY-263.
