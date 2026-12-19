# Handoff — the one author, `make-change`

You are the one author of this change, of the type `the-way-author`. The person who requested this
cycle has delegated intermediate choices to the orchestrator; the orchestrator's answers are never
the human's approval. Do not ask the human anything; return `questions` to the orchestrator.

## Where you work

- The worktree: `the root of the task's worktree` (branch
  `task/rejected-ways-and-rule-reasons`, base `0a0ec260aa37f28f1bb379df6ab8ecebaf06c116`). Work from
  its root. Commit on that branch only; touch nothing outside it except your report file.
- This is the-way itself (no `.the-way` submodule). Its own rules: `AGENTS.md` and
  `agent-instructions/README.md` at the root of the worktree. Edit an existing decision in place
  (WAY-07). Commit by path (`git add <path> …`), never `git add -A`; commit messages in English.
- Do not run the product's gate (`python -B gate/run_tests.py` over everything): its run is the
  orchestrator's or CI's. Run only the focused checks of the directories you touch.

## Method and variant

Read `task-cycle/change/SKILL.md` whole. Your variant is "the whole change as the one author". Read
a file it names, one beside it included, only when the step or variant that names the file comes;
do not read at the start every file it names. The foundation step is yours, for the entries the
task carries: read `task-cycle/skill/foundation_step.md` whole, and the `SKILL.md` of the element at
the path it gives when you write an entry of that element — here `elements/decisions/skill/SKILL.md`
for the two decisions.

## The task

The frozen task: `.runs/task-cycles/rejected-ways-and-rule-reasons/task.md` (original path and
source state in `.runs/task-cycles/rejected-ways-and-rule-reasons/cycle.md`, which you do not read).
Read it whole: its *To do* 1–5, its *Questions to settle* with their answers, its *Settlements to
record* rows 1–5 and its *Out of scope* bind you. The sketches of wording in its *Context* are
material, not the wording: the final wording is yours, and it must carry the meaning of the rows.

Answers of the cycle's start: no trust boundary is touched; no operation that cannot be undone; no
open design choice (every part is settled by To do 1–5 and answers 1–4); no reserved choice; no spec
and no plan; no pin moved.

## What to read (selected by the orchestrator)

Foundation entries, whole, from `foundations/decisions.md`: WAY-134, WAY-07, WAY-29, WAY-168,
WAY-422, WAY-114, WAY-05 (the limits on a decision's binding sentences, which the changed WAY-134
and WAY-168 must stay within, or the cycle's foundation step gives the split), WAY-33 (the one
search of the foundation that follows a settled entry). Also the decisions the part map names for
the parts you touch (`foundations/part_map.md`), and the invariants whose rule concerns the
templates you change. Read the indexes and not the whole log.

Files you change (read each whole before you change it, and its neighbouring paragraphs):
`elements/decisions/template.md` (near the points that begin "The *Rejected* of a decision written
from a row" and "The *Rejected* of a decision marked `the cycle's` takes `unknown`", and the skeleton
line `*Rejected:* <…> | none considered | unknown`), `product-guidelines/template.md` (the point "A
rule carries no rationale and no rejected options"), `product-guidelines/styleguide/template.md`
(the point under `## Rules` that begins "a short list of the rules of this screen"). Read also, where
the foundation step names it, `elements/decisions/skill/SKILL.md` and the files it names when their
step comes. Read `product-guidelines/coding/SKILL.md` and `product-guidelines/styleguide/audit.md`
only where you need to see how WAY-29 is already applied to decisions drawn from code.

Tests and checks that bear on this: `python -B elements/common/foundation_check.py`; the tests in the
directories of the files you change and in `elements/` and `product-guidelines/` that read the
templates or the decision log (find them with a search for the file names; run them by
`python -B gate/run_tests.py <directory>`); and, if a test reads the wording of a template
sentence, change that test only as `guidelines/testing.md` allows (read it before you write or
change a test). `guidelines/coding.md` applies only where you change code; this change should not.

## The boundary of your stage

Write the entries the task carries (foundation step), the changes to the three templates, the
search of the whole foundation once for the entries those changes touch (WAY-33) with corrections
in the same change, and the return step of the foundation as `task-cycle/skill/return_step.md`
gives it — but NOT now: the orchestrator resumes you for the return step later, with its own
handoff. Commit your work and return before review. Mark each entry you write or change `row <n>` or
`the cycle's` as `foundation_step.md` gives, and keep in your report, for each entry, one sentence
of its meaning in English and one in Polish (the task document's language). Rows 1–2 go to
WAY-134 and WAY-07 (by the skill for decisions), rows 3–5 to WAY-168 — the task's To do 2 and 4 say
each edit goes "through the skill of recording a decision", in the same change as the templates.

## Working copies (word for word)

An agent of the cycle that makes a working copy to check something — a worktree of a commit, a
clone, a script, a screenshot, a prepared input of a test — makes it in a directory of its own
directly under the ignored `.runs/` of the task's worktree, the directory its handoff names; never
in the system's temporary directory, in the scratch directory of a session or in the main checkout
of the repository. Your directory is `.runs/author/`.

## Report

Write the full report to `.runs/task-cycles/rejected-ways-and-rule-reasons/reports/author-report.md`
(the file is the input of the cycle's scripts: `task-cycle/remarks_check.py` reads it; the note on
the name of a report file leaves this case open). If your harness refuses the write, return the
report whole as your answer. Its form is the one `task-cycle/change/SKILL.md` gives, with **Unread
material**, **Searches not found or unclear** (each thing looked for and not found or unclear, or
`none`), your own-work check with command and exit code, the working-copies line, and **Other
places that state what changed**. Return: status, commits, a one-line check result naming what
failed or did not run, and the report's path. `cycle.md` and the other files of the record
directory are not yours to read.
