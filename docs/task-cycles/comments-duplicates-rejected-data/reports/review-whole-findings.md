# Findings of the review of the whole change (range 58f27efd..27cb527f), in the reviewer's words

Blocking findings first (I-1 to I-3), then the Minor findings within the task (M-1 to M-4).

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
