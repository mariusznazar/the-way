# Report of the return step

**Status:** done

No commit: nothing in the range 05c7b2724b8d246d007518ad38d3e955c977fef8..281506cd558f9d7545da298446a048f4a0589c7f stopped matching the foundation or the part map. The rule followed is that of the base, so no finding was taken over.

## What was compared

- **The entry the change alters.** WAY-162 against the files that carry it out: `task-cycle/skill/SKILL.md`, `blocked_stop.md`, `correction.md`, `return_step.md`, `request_template.md`, `task-cycle/review/SKILL.md`, `review/fix.md`, `task-cycle/change/fix.md`, `change/SKILL.md` and `task-cycle/record_template.md`. They agree on who gives the line, when the cycle goes on, what remains, the one fix, the stop for wrong code and the exception of a fix made for Minor findings alone.
- **The entries the task names.**
  - WAY-161: no finding changes its kind or grade; a finding taken over stays blocking.
  - WAY-419: the duty in `change/fix.md` and the limit on `yes` in `review/fix.md` say the same.
  - WAY-420: a place a fix left unchanged stays a blocking finding, which the return step may now take over.
  - WAY-263: the grade is unchanged.
  - WAY-11: its account of what the step compares and writes still holds.
- **The entries found by the search.** WAY-160, WAY-229, WAY-287, WAY-289 and WAY-438 hold. WAY-438 is kept because the findings taken over stand in the handoff and not in a findings file. The glossary entry "return step" holds too.
- **The step's own search**, by the words the change adds: "fixed line", "required outcome", "takes/took/taken over" beside "finding", "Parts and their checks", and "return step" over the whole repository without `docs/task-cycles`. No stale place was found.
- **The part map**, `task-cycle` and `decisions`: no file was added or moved, and no dependency is new.
- **The comparison of `agent-instructions/README.md`**: the same entries and the part map. Its own rule for changes made without a task cycle is untouched, as the author's first report says.

## For the record's section *Return step*

- Decisions written or changed: WAY-162, by the author's commit; none by this step
- Invariants written or changed: none
- Environment facts: none
- Glossary terms: none
- Part-map changes: none
- Projected entries written: none
- Rows of *Settlements to record* written: row 1, WAY-162; row 2, `task-cycle/change/fix.md`; row 3, `task-cycle/skill/request_template.md`. All by the author's commit, none missing

**Parts and their checks:** the change writes two paragraphs of WAY-162 and alters its second sentence. Each part is unchecked:

- the exception in the second sentence: the cycle does not open blocked where the return step takes the finding over;
- the return step takes over what remains or is new after a fix for blocking findings of the review of the whole change, where every such finding carries the line;
- what the line says: the code is right, the required outcome, whether unchecked may stand in place of a test;
- when the reviewer may give the line, with what counts as a description and what as a change of the code;
- one finding without the line stops the cycle;
- the return step gets the findings in the reviewer's words and gives each its required outcome;
- its reviewer says of each whether it is gone, and one for which nothing changed remains;
- one that remains blocks and gets one fix and one review of it;
- where the code proves wrong, it is not changed, no fix runs and the request opens blocked at once.

*Verification* of WAY-162 names the whole decision as unchecked and keeps a pair of examples. No part lost a test or an invariant: no line `decision:` cited WAY-162 at the base.

## Checks

- `python -B elements/common/foundation_check.py`: exit 0, 0 errors.
- No test was run: this step changed no file.

**Own-work check.** Requirement most likely unmet: no other entry contradicts the new exception to the stop. I listed every line of `foundations/decisions.md` that names the return step and read those lines, opening only the entries named above. None of them says that a finding left after a fix always blocks.

**Reaches beyond the handoff:** the glossary entry "return step", found by the search.

**Other places that state what changed:** none altered by this step.

**Unread material:** `return_step.md` and `foundation_step.md` at the base were not opened again; I read both whole at that commit before the change. Of WAY-160, WAY-287 and WAY-438 the *Rationale* and *Rejected* were not read, nor the end of the *Verification* of WAY-287 and the fields of WAY-438.

**Searches not found or unclear:** none

**Working copies:** one output of the foundation check, `.runs/fc.tmp`, removed. It stood directly in `.runs/` and not in `.runs/author/`.
