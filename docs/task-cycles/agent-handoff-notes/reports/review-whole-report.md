FAIL d1d76a080146cdc3fc7c2b58a454b68a58bb0002

Review of the whole change, range `88eec3e7..d1d76a08`, one author, no plan.

## Findings

### Critical

none

### Important

1. **The new paragraph of WAY-148 has no check, and *Verification* does not say so.** Blocking, within the task (row 1 of *Settlements to record*).
   - **Place:** `foundations/decisions.md:6932-6935` (the new binding paragraph) and the *Verification* of the same entry, which the change leaves as it was.
   - **What is wrong:** the paragraph has four parts: the definition of each type tells the agent to wait for a missing or empty handoff; it tells the agent to read no other file of the record directory until then; the general ban stays in the handoff and out of the definitions; an agent in Codex or in a session without the types gets no rule of waiting. No invariant holds any of them. No test holds them: no file has a line `decision: WAY-148`, and the eight tests of `task-cycle/test_agent_types.py` check nothing of the waiting paragraph. *Verification* has an agent compare "the stage handoff, return, report and orchestrator's ruling" with the decision. The definitions of the types are not among those objects, neither example names them, and nothing says the parts are unchecked.
   - **Why it matters:** a later change can delete the paragraph from both definitions, or move the general ban into them, with every test green. The generated copies would follow the definitions, so their test stays green too. A reviewer who compares by *Verification* is not pointed at the definitions. WAY-419 grades this Important whatever the form of the entry; WAY-12 asks for the unchecked part in *Verification*.
   - **Evidence:** `git grep -n "decision: WAY-148"` finds nothing; `grep -n "148" foundations/invariants.md` finds nothing; `task-cycle/test_agent_types.py` read whole; the diff of the entry touches only the binding paragraph, *Rationale* and *Rejected*.
   - **What would settle it:** name the parts in *Verification* as unchecked, or hold the sentence on the definitions with a test that carries a line `decision:` and name the remaining parts as unchecked.

### Minor

none

### Out of scope

none

## Coverage of the task

- Points 1, 3 and 4 of *To do*: the three texts stand word for word at the places the task names.
- Point 2: both copies in `.claude/agents/` hold the text, and the test of the copies passes.
- Point 5 and row 1: every part of the row stands in the new paragraph of WAY-148 with nothing broader. Its lack of a check is finding 1.
- *Rejected* of WAY-148 adds one of the two ways the row's source keeps. The other, leaving the decision untouched, is a way of recording the answer, which `elements/decisions/template.md` keeps out. The author's choice holds.
- *Out of scope* of the task is respected. No reserved choice is taken.
- The claims of point 4 are true: `agent-instructions/test_linter_invariant.py` takes Ruff from the main checkout, and `README.md` gives the format command under "Installing the linter".
- Guidelines: the added sentences keep the rules of `guidelines/prose.md`; no added line holds an em dash or an en dash.
- The author's own-work check names a fitting requirement (the texts word for word), and I repeated it with the same result. It did not reach finding 1.
- No test was changed. No invariant was changed.
- The task says the answer behind row 1 is not yet confirmed by the human. The author's concern 1 is right that the request has to show it.

## Structure of the code

The change touches Markdown files alone, which the rule of size does not cover, so I did not run its test. Growth per file is 2 to 9 lines, 24 in all.

## Declined to judge

- *Rationale* of WAY-370 (`foundations/decisions.md:3990`) says a stage dispatched without its type "loses only the saving", which is no longer the whole loss. WAY-420 leaves the *Rationale* of decisions as it is, no binding sentence of WAY-370 changes, and WAY-148 now states the lack. The author named it as concern 2.
- Whether a wait of about 20 seconds, up to three times, is long enough: the task settles it.

## Parts neither checked nor named

- WAY-148: the definition of each agent type tells an agent whose handoff is missing or empty to wait for it.
- WAY-148: the definition tells it to read no other file of the record directory until it has the handoff.
- WAY-148: the general ban stays in the handoff and not in the definitions.
- WAY-148: an agent in Codex or in a session without the types gets no rule of waiting.

## Checks

| Command or method | Exit | Result |
|---|---|---|
| `git rev-parse HEAD` | 0 | the head given |
| comparison of the three fenced texts of the task with the six files, line breaks ignored | 0 | all six match |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B instruction-files/check_instructions.py` | 0 | 0 error, 0 warn, 7 info |
| `python -B task-cycle/change_file_sizes.py 88eec3e7 d1d76a08` | 0 | 7 files, +24 lines |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B -m unittest discover -s task-cycle -p "test_agent_types.py"` | 0 | 8 tests, `OK` |
| `python -B -m unittest discover -s product-guidelines -p "test_skill_references.py"` | 0 | 14 tests, `OK` |
| search of the added lines of the range for an em dash or an en dash | - | none |
| repeat of the author's search for other places, over git's files outside `docs/` | - | no place left that states the old thing as what holds today |

Not run: the full gate, which is the orchestrator's; `installation/test_agent_types_installation.py` and `installation/test_coding_guidelines_installation.py`, which the author reports as passing and which I did not repeat.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `elements/decisions/template.md`, passages on *Rejected* and *Verification*: to judge the form of the changed entry.
- `task-cycle/skill/foundation_step.md` and `task-cycle/skill/return_step.md`, their opening passages: to see who names the unchecked parts.
- `task-cycle/change/SKILL.md`, section 1: for the search for other places.
- WAY-12, WAY-17 and WAY-428, without *Rationale* and *Rejected*: outside the sections I selected, for *Verification*, links and *Rejected*.

## Working copies

`.runs/review-whole/` held the index of decisions, extracts, the output of the foundation check and the comparison script. Removed. No worktree or clone was made.

## Unread material

- Decisions of the index read whole: 12 of the 41 listed in full (WAY-05, WAY-16, WAY-33, WAY-148, WAY-160, WAY-263, WAY-368, WAY-370, WAY-381, WAY-382, WAY-419, WAY-433). No decision that bears on the change stayed unread.
- Guideline files: `guidelines/coding.md`, `guidelines/prose.md` and `guidelines/testing.md` read whole. No file of a kind of code was due, since the change touches no script.
- Invariants: five read whole (`derived-file-content`, `formatter-layout`, `tracked-file-private-paths`, `outbound-link-reach`, `installation-paths-through-links`); the others of the touched parts by heading.
- Glossary: searched by headings only.

## Searches not found or unclear

none
