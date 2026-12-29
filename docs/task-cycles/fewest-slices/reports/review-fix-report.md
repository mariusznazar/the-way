FAIL 0762c950c0229d182e5c86e76ab627aaedc5e6f7

# Review of the fix - fewest-slices

Range: 6e7e165a..0762c950. Findings of the file: 3 fixed. New in the fix diff: 1 Important, which
blocks. Minor: 0. Out of scope: 0.

## New finding in the fix diff

### Important

1. `foundations/decisions.md:6918-6919` (WAY-136, *Rejected*): "the time they would save is at most
   what this measurement gives". The sentence speaks of slices made side by side in general, so it
   turns a measurement of three tasks into a bound on every task.
   - Item 8 of the task asks for the measurement without a general bound, by WAY-05. WAY-05 lets a
     measurement stand "with what was measured and under which conditions, never as a general bound".
   - The bound is also false by the task's own table. The figures in the entry are those of splitting
     the work once. For the second task the column "Wiele rozdzieleń" gives 3:57, more than the 2:41
     the entry names, and the third task gives 1:49 against 1:40.
   - Why it matters: whoever proposes two authors at once later, which the task only puts off, reads
     here that the gain cannot be larger.
   - Source of the fault: the words I proposed in finding 2 of the review of the whole change ("say
     that the time saved is at most what the measurement gives") led to it. The author followed them.
     The text before the fix stated no bound.
   - Repair: take the clause out and let the figures speak, for example "... a cost the change meets
     without gaining a check - on three finished tasks of one game product, with 23, 26 and 27
     slices, the whole cycle took ..., while the most that splitting the work once into two chains of
     slices and joining it once would have saved was ...", the rest unchanged.
   - The sentence of meaning in the author's fix report, "Two chains of slices would save at most
     what a measurement on three tasks gives", with its Polish version, states the same bound and is
     meant for the request. It needs the same repair, for example "On three measured tasks, splitting
     the work once into two chains would have saved at most 2:42, 2:41 and 1:40 of cycles of 12:48,
     13:25 and 7:37."

## Findings of the file

1. **Fixed.** WAY-440 and the second item of "Do not join" name the merge of the main branch, with
   another task's change, into the task's branch. The old words stand nowhere in the files git lists.
2. **Fixed.** "small beside the whole cycle" is gone. What replaced it is the new finding above.
3. **Fixed.** "(WAY-440)" stands once in section 3, at the end of the passage it carries.

The author contests no finding.

**Declined to judge**

none

## Checks run

- `python -B elements/common/foundation_check.py` - exit 0, 0 errors.
- `python -B instruction-files/check_instructions.py` - 0 errors, 0 warnings.
- `git diff --check 6e7e165a 0762c950` - exit 0.
- `git ls-files -z | xargs -0 rg -U -n 'joining\s+the\s+main\s+branch|small\s+beside\s+the\s+whole|at\s+most\s+what\s+this'` -
  one match, the sentence of the new finding.
- The figures of WAY-136 compared by hand with the table in the task's *Context*.
- Not run: the test directories, since the fix changes only words of Markdown, and the whole gate
  (CI's).

## Reaches beyond the dispatch

- The table of the task's *Context* and item 8 of its *To do*, and WAY-05, all read whole in the
  review of the whole change: to judge the new sentence of WAY-136.

## Working copies

none made; `.runs/review-whole/` was not created again.

**Unread material:** none

**Searches not found or unclear:** none
