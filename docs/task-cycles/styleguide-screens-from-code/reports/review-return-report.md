PASS 71980912fb5baac95c537406bc94980223f5df6a

# Review of the return step

Range `2efea09d..71980912` (one commit, `71980912`), reviewed against the frozen task
`.runs/task-cycles/styleguide-screens-from-code/task.md` and the entries the return step writes or
corrects: WAY-05 (its third paragraph, *Relations*, the *complies* example of the pair for a sentence
that does not fit, *Rationale*) and its new precedence over WAY-114. `git rev-parse HEAD` is
`71980912fb5baac95c537406bc94980223f5df6a`, the head given.

## Findings

### Critical

none

### Important

none

### Minor

**M1. The template's restatement of WAY-114 under "Changing a decision" lacks the exception the
return step gave WAY-05.** `elements/decisions/template.md:234-236` reads: "A human accepts the
changed meaning by merging the request that carries the change (WAY-14), unless the change was
written whole from an accepted row of a task's *Settlements to record*, whose meaning the human
accepted with the task document (WAY-114)." WAY-05 now says a kept row that its named decision cannot
hold "is written as such a new decision, and in this area this decision prevails over WAY-134 and
over WAY-114, so that the human sees that decision at the merge although the row was accepted with
the task document" (`foundations/decisions.md:710-713`), and `task-cycle/skill/request_template.md:321-336`
puts such a decision under *You accept by merging*. Read alone, the template line says a decision a
row is written as needs no acceptance at the merge. The consequence is small: the same template's
paragraph at `elements/decisions/template.md:151-160` marks such a decision `the cycle's` "so that the
human sees it at the merge", and the writer of the request follows `request_template.md`, which
already lists it; so no request would leave it out. The line predates the range, but the return
step's correction narrows exactly the area it restates, and the author's search for other places
(by `narrows WAY-134`, `split off`, `does not fit`, ...) did not use the words of WAY-114's area
("accepted row", "written whole from"), which find it. Suggested: "..., unless the change was
written whole from an accepted row ..., save a decision a row is written as because the decision it
names cannot hold it (WAY-05)." Minor: no reader acts wrongly while the two other places stand.

**M2. The *Rationale* of WAY-05 now says twice that the human sees the new decision at the merge.**
`foundations/decisions.md:761` ("and the human sees the new decision at the merge") and `:763-764`
("the new decision is one the task document did not show, so the human sees it at the merge"). The
second clause carries the reason for the precedence over WAY-114 (the task document did not show
that decision), which the first does not; folding the reason into one place would read shorter.
Polish only.

## What was checked

- **The collision and its settlement (WAY-25).** WAY-114 gives the meaning of an entry written whole
  from an accepted row as accepted with the task document, and its *Verification* calls listing
  entries written from accepted rows in the section for the human's decisions a violation
  (`foundations/decisions.md:1404-1405`, `:1430-1431`). The task's answer to "Czy ta odpowiedź
  obejmuje też wiersz tabeli ustaleń…" says "a człowiek widzi ją przy scaleniu". So the two
  decisions collide for a row written as a split-off decision, and nothing followed along the chain
  WAY-05 → WAY-134 → WAY-114 (WAY-25: "nothing follows along a chain"). The return step recorded the
  precedence in the decision that prevails (WAY-05, which the change may write, being `the cycle's`
  in this change), stated the area in its binding sentence, named `narrows WAY-114` in *Relations*,
  and its report quotes the passage of what the human accepted that gives the outcome, for the
  request. This meets WAY-25 as written. No mutual narrowing: WAY-114 *Relations* `none`, WAY-134
  *Relations* `derives from WAY-33 · narrows WAY-114 · narrows WAY-100`.
- **The new sentence against the task.** It keeps settlement row 3 and the answer above; it does not
  widen the split-off rule or move anything into *Verification*, *Rationale* or examples. The
  *complies* example's added clause ("the request putting that decision before the human") agrees
  with the binding sentence and with `request_template.md` item 6.
- **Limits of WAY-05 on itself.** The three paragraphs of binding sentences of WAY-05 count 229, 72
  and 154 words (455 in all, under 600); the third paragraph has three sentences.
- **The template clause** (`elements/decisions/template.md:154-155`, "since they are what tells why
  that part binds") gives the one sentence of reason WAY-293 asks of a rule of a template; it says
  nothing the entry contradicts.
- **Other places that state the area.** Searched the tracked files (outside `.runs/`) for "from
  (an) accepted row(s)", "written from a row", "from rows", "no row or projected", "human's
  decisions", "did not see at the task document". `request_template.md:321-336` already names "a
  decision split off ..., one a kept row is written as included (WAY-05)" and excepts it from the
  entries written whole from rows; WAY-14's area statement at `foundations/decisions.md:8251-8264`
  holds "the foundation entries the human did not see at the task document", which covers it;
  `agent-instructions/README.md:137-138` likewise. The one place left as before is M1.

## Declined to judge

- Whether a split-off decision holds the row's meaning alone or also a part moved out of the named
  decision (the wording "such a new decision" in WAY-05) — written before this range and reviewed in
  the earlier rounds; the return step did not touch it.
- `elements/glossary/template.md:60` (a term written whole from an accepted row) — the split-off rule
  is for decisions only; outside the task.

## Checks

| Command | Exit | Result |
|---|---|---|
| `git diff 2efea09d..71980912`, `git log --oneline 2efea09d..71980912` | 0 | one commit, two files, as the return report says |
| `git rev-parse HEAD` | 0 | `71980912fb5baac95c537406bc94980223f5df6a` |
| `python -B elements/common/foundation_check.py` (in the reviewed worktree, read-only, `git status --short` empty before) | 0 | `0 errors` |
| `git diff --check 2efea09d..71980912` | 0 | no whitespace errors |
| `python -B -c` count of the words of WAY-05's binding paragraphs (lines 685-713 of `foundations/decisions.md`, split on blank lines, words split on whitespace) | 0 | `[229, 72, 154] 455` |

Not run: the gate and the test directories, as the handoff bounds it; the range changes two Markdown
files whose only machine reader in the gate is `foundation_check.py`, run above with its test
citations.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `foundations/decisions.md`, WAY-25 (lines 1278-1307), WAY-114 (lines 1399-1451) and WAY-134 (lines
  5693-5752) — to judge the collision and the precedence the return step recorded.
- `foundations/decisions.md:8251-8264` (WAY-14's section for the human's decisions) — the other
  statement of which entries go before the human.
- `task-cycle/skill/request_template.md:300-359` (item 6) and `agent-instructions/README.md:130-141`
  — other places that state what the human sees at the merge.
- `elements/decisions/template.md:135-169` and `:225-244` — the context of the changed clause and the
  restatement of WAY-114 (M1).

## Working copies

None made. The directory `.runs/review-return/` was not created; nothing to remove.

## Unread material

none

## Searches not found or unclear

none
