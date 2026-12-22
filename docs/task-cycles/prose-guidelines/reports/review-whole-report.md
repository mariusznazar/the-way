PASS 9c648a1bb09b96a933a8f196276a696b897c3b0c

# Review of the whole change, task `prose-guidelines`

Range `ac0cfe5503c4be7ee9cbfb33e7a7eab79caccd9d..9c648a1bb09b96a933a8f196276a696b897c3b0c`, one commit.

## Critical

none

## Important

none

## Minor

1. **The *Rationale* of WAY-433 misnames one of its two sources.** `foundations/decisions.md:12903`.
   - What is wrong: it says that five rules are taken from "private notes of the author of the-way on how he writes in Polish and in public". That fits the author's note on style. The other source is a set of rules for agents that write Polish text to an issue tracker and a wiki, kept in a team's repository. The sentence "readers take a dash for a sign of text an AI wrote" comes from that second source alone, and so do the omitted rule on Polish verbs of place and motion and the *Good*/*Bad* pairs on the cart and on "To fix".
   - Why it matters: WAY-100 asks the entry to describe what was seen in a source its reader cannot open. What the entry says of the rules themselves is faithful; only the origin is described too narrowly. No rule changes through it.
   - Evidence: both sources read against the entry. Row 4 of *Settlements to record* itself says "z prywatnych zasad autora the way", while the task's *Context* names both sources, so this is no contradiction with the settlement.
   - Repair: say "private rules of writing: the author's notes on his own style, and rules for agents that write Polish text to an issue tracker and a wiki", with no path or title (WAY-27).

2. **WAY-09 does not record what was weighed for its rewritten sentence.** `foundations/decisions.md:12`, its *Rationale* at line 72 and its *Rejected*.
   - What is wrong: the decisions template gives a sentence the change rewrites "the ways of its row or the line `unknown`". The change adds neither, though the author marks the edit `the cycle's`. The *Rationale* still gives the reason for "code and tests" alone and is silent on prose.
   - Why it matters: a reader of WAY-09 does not learn why prose guidelines stand there. WAY-430 gives it, and WAY-09 does not lead to it.
   - Grade: a departure from the form of the template whose content agrees with the files, with no sentence read wrongly (WAY-364).

3. **Two added lines are not wrapped at about 100 characters as the text around them is.** `foundations/decisions.md:21` ("that gives the terms on which others may use the-way. A directory ... only once it holds what") and `guidelines/prose.md:100` ("belongs to a form or a quotation. Do not start a line ... a list item of it."). They come from the last rewrap the author's report names. No effect on what is rendered or checked.

## Out of scope

none

## The task, point by point

- *To do* 1: met. Form of `product-guidelines/template.md`; *Discipline* `prose`; *Applies to* holds all 17 parts of the map.
- *To do* 2, 3 and 6: met under `## When to read`, the sentence only rewrapped included.
- *To do* 4: met. Seven rules, each under its own heading, each with one pair on one case, *Decision* WAY-433, *Invariant* `none`. The precedence of the limits of foundation entries is stated.
- *To do* 5: met. The command stands in a code block, with the sentence on `git add` and the judgement of each line. No script, test or list of exceptions.
- *To do* 7: met. The line names a comment, the description of a request and a commit message.
- *To do* 8: met. WAY-09 (binding sentence and *Verification*), the map (a separate added sentence, the old one kept) and `README.md` (dash made a hyphen).
- *Settlements to record* 1 to 5: written as WAY-430 to WAY-434 with their meaning kept. Each *Rejected* holds the ways the row's source keeps and none the writer derived.
- Acceptance criterion 1: I compared the added and altered sentences with the seven rules by reading. The long sentences of WAY-09 stay: the binding one stands in a paragraph already at three sentences, so the limit prevails; the *Verification* one is an old list with one word added. I found no breach worth a finding.
- Acceptance criterion 2: met, by my own run (below).
- No invariant test changed. No reserved choice taken. No code changed, so there is no code that serves a test alone.
- The author's own-work check names criterion 2 and its command would show it unmet. Criterion 1 is the weaker place; the author says so and names it as read by hand. The judgement that no behaviour a user sees changes agrees with the diff.

## Structure

`python -B task-cycle/change_file_sizes.py ac0cfe55 9c648a1b`: `AGENTS.md` 42 to 44, `README.md` 253 to 253, `foundations/decisions.md` 12985 to 13122, `foundations/part_map.md` 305 to 306, `guidelines/prose.md` new with 118. No Python file changed, so no function or file under the rule of size could cross a threshold; the size test was not run on base and head for that reason.

## Declined to judge

- `README.md` bullet, "for each kind of file" made "for each kind of code": not asked for, but inside the sentence the task alters, and it agrees with `guidelines/coding.md`.
- `## Examples` of `guidelines/prose.md` is empty: the template requires the heading and gives no marker for a section with nothing in it.
- The numbers WAY-430 to WAY-434 against a parallel cycle: no branch of this repository not merged into the head holds them today; a later clash is settled at the reconciliation.
- Whether seven rules are the right ones, and whether products should be bound: settled by questions 1 and 4.

## Checks

- `git rev-parse HEAD`: the head given. `git status --short`: clean.
- `python -B elements/common/foundation_check.py`: `0 errors`.
- `python -B instruction-files/check_instructions.py`, the check of the instruction files, in the reviewed worktree: `0 error, 0 warn, 6 info`.
- `python -B gate/run_tests.py agent-instructions`: 53 tests, OK.
- `python -B gate/run_tests.py elements/common`: 329 tests, OK, 171 s.
- The exit codes of these four were not captured, since their output went through `tail`; the results are read from their last lines.
- The command of `guidelines/prose.md`, run in Git Bash on the branch: it printed the five decision headings (form), the title of `guidelines/prose.md` (form), its *Bad* line on the dash (a quoted faulty use) and the command itself, beside the names of the five files.
- *Applies to* and the *Scope* of the five decisions compared with the part map by a one-off script: the same 17 parts in each, none missing.
- `git grep -il` for "worth noting" and "crucial" on the base: no hit, as WAY-433 says.
- Search for other places that state what changed ("coding and testing", "code and tests", "own code", "guidelines of the-way"): none left stale beyond finding 2.
- Not run: the full gate (the handoff forbids it).
- No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `agent-instructions/README.md`: the route `AGENTS.md` gives for changes to the-way.
- `elements/decisions/template.md` and `elements/common/rules.md`: the form of the entries the change writes.
- WAY-364 and WAY-420: the grade of finding 2, and which places a search leaves alone.
- The opening description of `task-cycle/remarks_check.py`: the form of this report.

## Working copies

`.runs/review-whole/` under the worktree held the index of decisions, the list of sections, an extract of invariants and the script that made it. It is removed.

## Unread material

20 decisions of the index of my selection were read whole, of the 48 it lists in full: WAY-05, 09, 10, 16, 27, 44, 100, 128, 130, 134, 167, 168, 213, 424, 428 and WAY-430 to WAY-434. The binding sentences of the other 28 were read in the index. Decisions that bear on the change and stayed unread: none. Guideline files: `guidelines/coding.md`, `guidelines/testing.md` and `guidelines/prose.md` read whole; the files `guidelines/coding-<kind>.md` were not read, since no code of any kind changed. Of the part map I read the entries from `agent-instructions` on only in part, beside the diff; of the glossary, the entry `guidelines` and its neighbours.

## Searches not found or unclear

none
