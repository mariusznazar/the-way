# Return step report - misleading-sentences

**Status:** done

**Commits:** none. I found nothing that fails to match; head stays `a6b34bae`.

## What was compared

- The entries the change edits: WAY-27, 30, 100, 102, 113, 114, 134, 138, 174, 251, 300, 361, 403 and
  `return-step-record`, against the skill, template and guideline files the change carries. They agree.
- The entries the task names under *Decisions in play* that the change does not edit, and WAY-123,
  which WAY-113 now narrows: no sentence left to correct.
- Part map of the touched parts: no file added, moved or removed, and no part's responsibility
  changed.
- A search by the words the change adds (the goal asked in the request, a choice with no
  recommendation, the preferred tool that reaches the goal, a text for which the product has
  guidelines, the callers of `product-guidelines/reading.md`, the numbers of the kinds of items): no
  other place states the old rule. No script reads the number of a kind of item.
- Decisions that the change touches and that still describe their tests: WAY-300 was the only one,
  and the change already removed the clause.

## Settlements and where they went

All rows of *Settlements to record* are written; the step writes none.

| Row | Place |
|---|---|
| 1 | WAY-361 and `task-cycle/review/whole_change.md` |
| 2 | WAY-113, `elements/common/way_of_working.md`, `task-cycle/skill/request_template.md` |
| 3 | WAY-300, `task-cycle/skill/SKILL.md`, `task-cycle/skill/long_checks.md` |
| 4 | `project-level/task/skill/find_settlements.md`, `elements/common/skill/task_variant.md` |
| 5 | invariant `return-step-record` |
| 6 | WAY-174, `product-guidelines/coding/SKILL.md` |
| 7 | WAY-138, `project-level/technology/settle.md`, `project-level/definition_template.md` |
| 8 | WAY-30 |
| 9 | `task-cycle/review/SKILL.md`, `product-guidelines/reading.md` |
| 10 | the three `new_tools.md`, the three starting files, WAY-251 |

No environment fact, glossary term or projected entry is due. No choice of the cycle that binds after
the merge lacks a place: those of the fix stand in `request_template.md` and `correction.md`.

## Parts and their checks:

No test of the-way carries a line `decision:` for any entry below except WAY-300, and no invariant
derives from a part the change writes or alters. No invariant was taken from any part.

| Entry and part | Holds it |
|---|---|
| WAY-30, the exemption for the removal of a description and for naming a part unchecked, and where approval is still needed | unchecked, named in *Verification* |
| WAY-100, third paragraph (words) | unchecked, named |
| WAY-113, the goal of a task asked in the request or a blocked draft | unchecked, named |
| WAY-113, the question under *Fix or let through* kept by a merge with no answer | unchecked, named |
| WAY-113, a technology choice with no way to the goal; precedence over WAY-123 | unchecked, named |
| WAY-114, the entry altered only in what checks it; precedence over WAY-287 | unchecked, named |
| WAY-134, third paragraph (words) | unchecked, named |
| WAY-138, the choice with no recommendation | unchecked, named |
| WAY-174, no single rules of a linter's set | unchecked, named |
| WAY-251, the preferred tool that reaches the goal | unchecked, named |
| WAY-300, the cycle adds no line to the backlog and changes only its task's | unchecked, named ("how the cycle reads and writes the backlog") |
| WAY-361, the run on the head, on the base only where it names something, no run where no covered file changed | unchecked, named |
| `return-step-record`, its sentence | *Method* review |

## Checks

- `python -B elements/common/foundation_check.py` - exit 0, `0 errors`.
- No test run: the step changed no file. The last runs are in the reports of the change and the fix.

## Walk

the-way has no walk through a running product.

## Other places that state what changed

The search above found no other place; nothing changed.

## Working copies

none

## Reaches beyond the dispatch

- `agent-instructions/test_size_invariant.py`: whether a line `decision:` there holds WAY-361; its
  line names WAY-385 alone.
- `project-level/task/skill/read_sources.md`, `project-level/plan/skill/read.md`: callers of the
  reading of guidelines.

## Unread material

none

## Searches not found or unclear

none
