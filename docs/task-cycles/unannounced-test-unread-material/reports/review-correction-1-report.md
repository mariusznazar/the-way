PASS aa0f7720e04495179f2053ae43b1fc10853f0016

Review of correction 1 for the human's remarks, range `e49d51ea..aa0f7720` (one commit, four Markdown files).

## The remarks

1. The plan is edited after the last slice too - **made**.
   - `task-cycle/skill/SKILL.md:511`, step 9.4: "After the last slice, do this before the review of the whole change." It stands after the edit it refers to and before the sentence on a presumed cause, so "this" reads as the edit of the plan.
   - The remark asks to check `task-cycle/plan/SKILL.md` and the sentence of the rule in `foundations/decisions.md` for the same gap. Both had it and both are extended, at `task-cycle/plan/SKILL.md:213-214` and `foundations/decisions.md:6800` (WAY-136).
   - `task-cycle/skill/planning.md:79-80` had it as well and is extended. The remark does not name that file, but it states the same rule, so the correction had to change it (WAY-420).
2. Points 2 to 10 stay as they are - **nothing to make** in the files.
3. The draft mark and the description of the request - **not judged here**: it concerns only the request's description. The remark's ban on changing the form check in this request is kept: the range touches no script.

## Findings

### Critical

none

### Important

none

### Minor

1. **The binding sentence of WAY-136 lost the words "after the last slice".** Within the task.
   - Place: `foundations/decisions.md:6799-6800`: "a gap of the plan that the orchestrator closes by editing it before the next slice or the whole-change review".
   - What is wrong: read alone, "before the next slice or the whole-change review" can be taken as a choice between two times, so that an edit made after the next slice and before the review would keep the rule. The three skill passages and *Verification* of the same entry say that the review is the limit only after the last slice.
   - Why it is Minor: *Verification* counts as a breach that "the work goes on to the next slice, or after the last slice to the review of the whole change, with the plan not edited", and each skill the orchestrator follows gives the two cases apart. The index of decisions shows the binding sentence without *Verification*, so a reader of the index alone sees the loose form.
   - Repair: "before the next slice or, after the last one, before the whole-change review".

## What else was checked

- The rule holds the same meaning in step 9.4, `planning.md`, `plan/SKILL.md` and WAY-136. WAY-229 and `slice.md` give no time of the edit and need no change.
- Search repeated over tracked files outside `docs/`: "before the next slice", "before you dispatch the next slice", "after the last slice", "by editing", in either case of the letters. No other place gives the time of this edit. `task-cycle/skill/planning.md:85` concerns places outside a slice's *Change*, not a failing test; the correction names it under *Defects left uncorrected* and rightly leaves it.
- The altered part of the binding sentence is named unchecked in *Verification* ("No invariant and no test checks any part of this decision") and is covered by the *violates* example (WAY-419).
- The new sentences keep the rules of `guidelines/prose.md`; no added line holds an em or en dash or starts as a list item. The word diff shows only the added words; the other changed lines are broken anew.
- No test, invariant, script or trust boundary changed. the-way has no walk, and the correction alters no script that reads records.
- The own-work check of the correction fits its weakest point, a place left with the old time; my search gives the same four places.

## Declined to judge

none

## Checks

- `git rev-parse HEAD` - the head given; `git status --short` empty.
- `git diff e49d51ea..aa0f7720`, and the same with `--word-diff=porcelain` - exit 0, read whole.
- `python -B elements/common/foundation_check.py` - exit 0, 0 errors, so the entry stays within the limits of a decision.
- `python -B instruction-files/check_instructions.py` - 0 errors, 0 warnings, read from its last line.
- Not run: the directory tests of `task-cycle`, `elements/common` and `agent-instructions`, which the report of the correction gives as passed on the same tree; the whole gate, which is the CI run on the request.

No check ran longer than 15 minutes.

## Reaches beyond the dispatch

- `git diff 7379dc44..ea37213a`, the return step's commit: to see where the present wording of *Verification* of WAY-136 and WAY-229 comes from. It is outside the range and not judged.

## Working copies

none made

**Unread material:** none

**Searches not found or unclear:** none
