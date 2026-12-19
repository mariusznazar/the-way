# Handoff — the one author (`make-change`, the whole change as the one author)

## Delegation and place

The person who requested this cycle has delegated the intermediate choices to the orchestrator; no
answer in this handoff is that person's approval. You are the one author of the whole change on the
one-author route. The change has no plan and no spec (its settlements are fixed by the task's
*Settlements to record* and *Questions to settle*, all answered by a human-delegated source).

- Worktree (your working directory; work only here): `the task's worktree`
- Branch: `task/resume-reads-conversation-ranges`; base commit `33adedc8` (target `foundations`).
- Method: read `task-cycle/change/SKILL.md` in this worktree whole and follow it, variant "the whole change as the one author"; read a file it names, or one beside it, only when the step or variant that names it comes. You call no skill; a skill the method names by name alone is read as a file: `elements/decisions/skill/SKILL.md` for `record-decision`, etc., at their paths in this worktree.
- The foundation step and the return step: read `task-cycle/skill/foundation_step.md` whole; the return step (`task-cycle/skill/return_step.md`) is a later handoff, not now.
- Frozen task: `.runs/task-cycles/resume-reads-conversation-ranges/task.md` (read whole).
- Your directory for working copies: `.runs/author/` (create it only if you need a copy; remove copies before you return, as the paragraph below gives).
- Report: `.runs/task-cycles/resume-reads-conversation-ranges/reports/author-report.md`. That report file is the input of the cycle's scripts (`task-cycle/remarks_check.py` reads it), so write it there although its name starts with the role; if the harness refuses the write, return the report whole as your answer.
- The files of the cycle's record directory other than your handoff and the frozen task — `cycle.md`, other agents' handoffs, reports and findings — are not yours to read.

## Working copies (word for word from the skill)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository.

## Answers of step 4

- Trust boundary: no. The change edits instruction text of skills and one decision; it touches no script, no file that reads from the network, keys or the deployment.
- Irreversible operation: no.
- Open design choice: none — each of the task's three questions is answered, and its two rows of *Settlements to record* settle their entries (both go to decisions).

## What the change is

Carry out the task `task.md` in full: its *To do* 1–7 and *Acceptance criteria*; its *Settlements to record* rows 1 and 2 are written as decisions of the foundation (WAY-134) in the foundation step, before or with the instruction text. Do not touch the existing conversations of products; do not add a script (the task excludes it).

## What you read (selected by the orchestrator)

- Decisions (by identifier, each whole where the work changes or relies on it): WAY-154 and WAY-155 (the task's *Decisions in play* — read whole, with *Rationale* and *Rejected*; the task says the change does not alter their sentences and the two rows go to new decisions), WAY-150, WAY-134, WAY-113, WAY-256, WAY-265. For the rest, select your decisions as `elements/decisions/skill/SKILL.md` step 1 gives, by the part `project-level` (`python -B elements/common/decision_index.py --output .runs/author/index.md --part project-level`), and the glossary entries of the terms you use.
- The files the change edits, each read whole before its edit: `project-level/lead/conversation_template.md`, `project-level/lead/answering.md`, `project-level/lead/skill/SKILL.md`, `project-level/task/skill/orchestrated_mode.md`, `project-level/plan/skill/delegated_mode.md`.
- Guidelines: the change writes no code; `guidelines/coding.md` and `guidelines/testing.md` apply only if you end up changing a script or a test (you should not; if a test or the foundation check names a sentence you change, read `guidelines/testing.md` first).
- Search once, as `agent-instructions/README.md` ("Make the change") gives, the whole repository for other places that tell an agent to read "all turns" of a conversation or state the rule you change (a skill, a template, the part map's text, a test, a glossary entry) — the task lists seven places; correct any further place in this change, and name it in your report under **Other places that state what changed**.

## Constraints that bind your wording

- The guarantees the task lists (unfinished write, pending human answer, changed answer or answer on a source that stopped holding, human-struck quotation; the package for the human carries each open question's full material) must stay, and the paragraph of item 1 must keep the sentences the task names word for word.
- Code, identifiers and the text of instruction files are English; the task document is Polish — write the files in the language they are in (English).
- The foundation check (`python -B elements/common/foundation_check.py`) and the focused tests of the project-level part must pass; a decision you add obeys the length limits the check reports. Run the focused checks; the product's full gate is not yours to run (the orchestrator's / CI's).
- Make the commits on the task branch by explicit paths (`git add <path>…`); commit messages in English.

## What you return

Your report to the report path, with: status (`done`, `done with concerns`, `questions`, `returned`, `reserved`, `blocked`), the commits, every check with its command and exit code, **Unread material** (what this handoff names that you left unread or read in part, or `none`), **Searches not found or unclear** (each thing looked for and not found or unclear, or `none`), **Other places that state what changed**, your own-work check (WAY-164: requirement named, the check, what it showed), **Working copies** (where each stood and that it was removed, or the remainder), and the decisions/entries you wrote (the numbers) with the meaning sentences of each. The short answer you return is the status, commits, a one-line check result and the report path.
