# Findings of the review of the whole change (range f9f03314..0fb25a46), in the reviewer's words

## Findings

### Important

1. **`task-cycle/review/whole_change.md:63-65` still states WAY-363 as a grade alone.** The
   sentence reads "Where that heading holds `none —`, or the product's guidelines hold no such
   rule, there is no such test, the first numbers and the diff are your material, and a finding of
   structure is Minor (WAY-363)." The change rewrote WAY-363 to "A reviewer reports, and grades as
   Minor, a finding about the structure of code …" and rewrote `task-cycle/review/SKILL.md:156` the
   same way, because the reviewer of the whole change read "is Minor" as "need not be reported"
   (task, *Need*, first point; *Context*, the loop2 report: "below any threshold, so at most Minor
   and I do not raise it as a finding"). This file is the one that reviewer follows for the
   structure of the code, the change edits the same section (lines 43-46), and the sentence it
   left keeps the very wording the task removes, in the case of a product with no rule of size,
   where this sentence is the one statement of the grade in the section. Under WAY-263 a file of the change that
   restates an entry the change writes "differently, including … without a qualification" is
   Important; WAY-420 also had the author find it by the distinctive words of the rule (the author's
   report names `product-guidelines/coding/settle.md:97` and `template.md:80` as left, not this
   line). Evidence: `git grep -n "Minor" -- task-cycle/review` at the head; the line is unchanged
   since the base. Fix: say that the finding is reported and graded Minor, e.g. "… and a finding of
   structure is reported and is Minor (WAY-363)".
   Contradiction: yes — WAY-363 as the change writes it, and row 1 of *Settlements to record*
   ("recenzent je zgłasza").

2. **`foundations/part_map.md:141` adds `elements-common` to the *Depends on* of `process-audit`
   with no source that allows it.** Commit `e793c8ff` writes the dependency because the new
   `elements/common/command_line.py` is imported by `process-audit/audit_count.py`,
   `audit_report.py`, `audit_shared.py`, `problem_register.py`, `record_reading.py` and
   `version_analysis.py`. `elements/part-map/template.md:113-123` ("Allowed dependencies") allows
   only "a dependency that a settlement of the task names, or that the human allows, … its source
   named in the commit message"; "a dependency of a part that the code holds and *Depends on* does
   not allow goes to the human", and "*Depends on* is never rewritten to fit what the code reaches
   for today (WAY-225, WAY-51)". WAY-225 lists among its violations "the allowed dependencies of a
   part in the part map copied from the current import graph". The task names no such settlement:
   its *Context* says only that the map does not let `elements-common` import from `task-cycle`
   and that "gdzie trafi scalony kod, wybiera cykl" — the place of the merged code, not a new
   dependency; the commit message of `e793c8ff` has no body and names no source; the author's
   report lists the dependency among its own choices. Why it matters: the test of
   `cross-part-imports` passes only because the map was widened to the new imports, so the one
   check that guards the boundaries of parts was satisfied by the change itself, and the human
   who merges sees a rule of the foundation changed as a side effect of a refactoring. Evidence:
   `git show e793c8ff -- foundations/part_map.md`; `git log -1 --format=%B e793c8ff`. Ways to
   resolve, for the orchestrator: (a) put the dependency before the human, who allows it or not
   (the orchestrator's delegation does not make its own answer the human's allowance); with an
   allowance the fix names it as the source in its commit; (b) put the module where every
   importing part may already reach: `project-level` is named in the *Depends on* of
   `elements-common`, `task-cycle` and `process-audit` and holds one of the five `display` copies
   (`plan_state.py`), so no dependency is added, at the cost of a module of the command line in a
   part that answers for project definitions and plans, whose sentence would have to grow; (c)
   leave `process-audit` reaching the merged code through `task-cycle` as at the base
   (`remarks_check.display`), which keeps the map but reaches code of `elements-common` through a
   name another module only imports. I recommend (a): the place the author chose fits the
   responsibility of `elements-common`, and only the allowance is missing.
   Contradiction: yes — WAY-225 and the rule "Allowed dependencies" of
   `elements/part-map/template.md`.

### Minor

3. **`task-cycle/record_form_check.py:31`** — the description says "Standard library and
   `process-audit/record_items.py`.", while the script imports `remarks_check` (already at the
   base) and, since this change, `command_line` from `elements/common/`. The sentence reads as the
   complete list of what the script imports, and the change made it wrong by one more module;
   WAY-424 brings a description to the rule `### Comments` where the change alters what it says,
   and `gate_times.py:55` shows the form the change itself chose for the same fact ("with
   `markdown_cell.py` beside it and `command_line.py` of `elements/common/`"). Within the task.
4. **`foundations/decisions.md:8172-8199`, WAY-363** — commit `d9e7c521` is named "Reflow WAY-363",
   yet line 8174 runs to 113 characters, line 8187 breaks after "that a script of", and line 8196
   runs past 130 characters, while the rest of the log stays near 100. Polish only: no reader reads
   the entry wrongly through it. Within the task.

