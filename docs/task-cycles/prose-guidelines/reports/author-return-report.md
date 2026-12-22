# Return step report: `prose-guidelines`

**Status:** done

No correction and no commit. The head stays `64b3f840e91e9a55c22dabf7a6445385e4f9434d`, the base `ac0cfe5503c4be7ee9cbfb33e7a7eab79caccd9d`.

## Settlements the step writes

none. The five rows of *Settlements to record* are decisions that the foundation step wrote: row 1 WAY-430, row 2 WAY-431, row 3 WAY-432, row 4 WAY-433, row 5 WAY-434. The task carries no projected entry.

## Compared with the files

- WAY-430 to WAY-434 against `guidelines/prose.md` and the `## Guidelines` line of `AGENTS.md`: they agree. Outside the log, `AGENTS.md` alone names the guideline file by its path; no skill or template that a product takes names it (WAY-430).
- WAY-09 against `guidelines/` and `README.md`: they agree.
- The entries the task names under *Decisions in play* (WAY-167, WAY-168, WAY-213, WAY-128, WAY-130, WAY-100, WAY-27, WAY-05, WAY-424, WAY-16) and the glossary term `guidelines`: no sentence of them is made false by the change.
- Part map: `guidelines/prose.md` falls under `agent-instructions` by `guidelines/**`; its *Depends on* already holds `decisions`; no surface is altered. The *Scope* of the new decisions and the *Applies to* of the guideline name the 17 parts the map holds.

## Other things the step checks

- Environment fact: none. The sources of WAY-433 are closed to a reader and are described in its *Rationale*.
- Glossary entry: none. The change uses no word in a meaning a reader of the field would not give it.
- Invariant: none. No task, decision or human sets one.
- Pairs of examples: they stay, since no test holds a part of the new decisions.
- Choices that bind after the merge: the three that the decisions do not carry (a title may be a noun, names of statuses and fields are quoted word for word, a sentence only rewrapped is not altered) stand in `guidelines/prose.md`, as points 3 and 4 of the task place them.

## Other places that state what changed

Searched: `prose.md`, the numbers WAY-430 to WAY-434, "rules of writing", "writing rules", "prose guidelines", "guidelines of the-way", "the-way's guidelines", and read `product-guidelines/reading.md`. Changed: none. The places left as they are stand in the author report.

## Observation

`product-guidelines/reading.md` opens with "Use this procedure whenever an agent's work touches a product's user interface, code or tests". Its rule of selection takes every file whose *Applies to* names a touched part, so `guidelines/prose.md` is selected where that reading runs. A change of prose alone does not meet the opening sentence's condition; there the line of `AGENTS.md` leads to the file. The sentence was not made false by this change and the task keeps the skills of the cycle as they are, so I did not alter it.

## Checks

No file changed, so no check was run again. `git status --short` is empty. The full gate was not run (the handoff forbids it).

## Reaches beyond the dispatch

`product-guidelines/reading.md`, to see how a guideline file of a new discipline is selected.

## Working copies

none made in this step.

## Unread material

none

## Searches not found or unclear

none
