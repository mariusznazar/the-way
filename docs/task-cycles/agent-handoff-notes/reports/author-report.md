# Author report - the whole change

**Status:** done with concerns

## Commits and files

Commit `d1d76a08` on `task/agent-handoff-notes` (base `88eec3e7`). Not pushed.

| File | Added | Removed |
|---|---|---|
| `task-cycle/agent-types/the-way-stage.md` | 2 | 0 |
| `task-cycle/agent-types/the-way-author.md` | 2 | 0 |
| `.claude/agents/the-way-stage.md` (generated) | 2 | 0 |
| `.claude/agents/the-way-author.md` (generated) | 2 | 0 |
| `task-cycle/skill/planning.md` | 5 | 2 |
| `guidelines/coding.md` | 5 | 1 |
| `foundations/decisions.md` (WAY-148) | 11 | 2 |

## Concerns

1. The source of row 1 in the frozen task says the answer was given by the day's adviser on the human's behalf and is "jeszcze niepotwierdzone przez Mariusza" (not yet confirmed). I wrote the row as the task gives it. The request should put that before the human.
2. The *Rationale* of WAY-370 says a stage dispatched without its type "loses only the saving". With this change such a stage also has no rule of waiting. No binding sentence of WAY-370 changes, and I left its *Rationale* as it is. The new sentences and *Rationale* of WAY-148 state the lack.

## Foundation entry

**WAY-148**, mark: `row 1`. It is a new third paragraph of binding sentences.

- English: the definition of an agent type tells an agent that lacks its handoff to wait and to read no other file of the record directory until it has it; the general ban stays in the handoff, and Codex and a session without the types get no rule of waiting.
- Polish: Definicja typu agenta każe agentowi bez zlecenia czekać i do tego czasu nie czytać innych plików katalogu cyklu; ogólny zakaz zostaje w zleceniu, a w Codeksie i w sesji bez typów agent nie dostaje reguły czekania.

Also added: four sentences of *Rationale* (why the rule of waiting stands in the definition, and its price), and one way in *Rejected* from the row's source ("waiting alone, with no word on the other files"). The other way the source keeps ("the text stays, the decision is not touched") is a way of recording the answer, so it stays out, as the decisions' template gives. No pair of examples, no link and no field added or changed.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B agent-instructions/agent_type_copies.py --write` | 0 | both copies rewritten |
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests, 26 s |
| `unittest` of `task-cycle/test_agent_types.py` | 0 | 8 tests |
| `unittest` of `installation/test_agent_types_installation.py` | 0 | 12 tests, 147 s |
| `unittest` of `installation/test_coding_guidelines_installation.py` | 0 | 2 tests |
| `unittest` of `product-guidelines/test_skill_references.py` | 0 | 14 tests |
| `python -B instruction-files/check_instructions.py` | 0 | |
| main checkout's `ruff.exe format --config ruff.toml --check agent-instructions` | 0 | 8 files already formatted |
| dash check of `guidelines/prose.md` | - | prints file names only, no added line with a dash |

Not run: the full gate (the orchestrator's). No test was written: the change is prose and its copies.

## Own-work check

Requirement most likely to be missed: the texts of points 1, 3 and 4 stand word for word, in the sources and in the generated copies. A script compared the three fenced blocks of the task with the six files, line breaks ignored: all six matched.

Point 4's claims were tried from this worktree: the one-directory gate command passes here, and the Ruff of the main checkout runs from its path.

## Walk

The-way has no walk. The change alters no script that reads records.

## Choices

| Choice | Rejected | Cost if wrong |
|---|---|---|
| A paragraph of its own in WAY-148 for the row | a sentence appended to the first paragraph, which would stretch that paragraph to its limit of sentences | a wording edit |
| Three sentences for the one row, one thought each | one long sentence | a wording edit |
| Added *Rationale* for the new paragraph | no rationale; the existing one says the sentence of the ban "stands in one place" and would leave the new rule unexplained | delete four sentences |

## Other places that state what changed

Searched, over git's files outside `docs/`, case ignored and any whitespace between words: a missing, empty or unwritten handoff; "loses only"; "current ones hold"; "system's path"; "quality-venv"; "definition of a/each/the agent type"; "body of its own"; "record directory". Also searched `foundations/decisions.md` for "agent types", "handoff" and "record directory".

- `task-cycle/skill/SKILL.md:188` states the general ban carried by the handoff: still true, unchanged.
- `installation/README.md:60` says each definition gives "a body of its own": still true, unchanged.
- `foundations/decisions.md`, WAY-368 (what a type's body and fields hold): still true, unchanged.
- `foundations/decisions.md`, WAY-370 *Rationale*: named only, concern 2.
- `README.md` "Installing the linter", `.github/workflows/tests.yml`, `agent-instructions/test_linter_invariant.py`, WAY-381: agree with the new sentences of the guidelines, unchanged.

No code was taken over, so there is no repeat.

## Reaches beyond the handoff

- `elements/decisions/` (skill, `read.md`, `decide_entry.md`, template, examples), `elements/common/way_of_working.md` and `rules.md`: the reading the foundation step needs.
- WAY-03 (the element's example) and WAY-30 (whether an accepted row needs a further approval).
- WAY-05, for the limits on the new paragraph.
- Part map entries `task-cycle` and `agent-instructions`.
- `README.md` "Installing the linter", `agent-instructions/test_linter_invariant.py` and `gate/run_tests.py`, to check the claims of point 4.

## Invariants the change reaches

`derived-file-content` (the copies), `own-foundation-check-report`, `tracked-file-private-paths` and `outbound-link-reach` (new text; it holds no absolute path and no link).

## Unread material

- Invariant entries: I read only the heading, the *Part* and the start of the sentence of those whose part is `task-cycle`, `agent-instructions`, `decisions` or `every`.
- The index of decisions that `decision_index.py` wrote for `task-cycle`: written, not read. I selected by the handoff's list and by search.
- Glossary: searched by headings only.

## Searches not found or unclear

none

## Working copies

`.runs/author/` held the decision index and the output of checks. Removed. No worktree or clone was made.
