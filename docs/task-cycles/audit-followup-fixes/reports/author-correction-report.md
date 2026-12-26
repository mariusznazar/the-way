# Report of correction 1

**Status:** done with concerns

Commit `b45f522c` "Make the audit's command say how many comparisons it read from each count", one
file, `process-audit/SKILL.md`, 7 lines added and 2 removed. Not pushed.

## Each remark, and how it was made

1. **The command can stop finding new comparisons with no sign when the form of the count changes -
   fix, with no test.** Made.
   - The command counts, for each of the two counts, the rows of comparisons with an answer that it
     keyed, and always ends with one line:
     `comparisons read: N in the earlier count, M in the latest`.
   - Added to the command: `total[file]++` in the loop over the kept rows, and
     `END { print "comparisons read: " total[1] + 0 " in the earlier count, " total[2] + 0 " in the latest" }`.
     The closing quote of the program moved to its own line before `EARLIER LATEST`.
   - Skill, at the command: "Its last line gives the number of comparisons it read from each of the
     two counts. Zero for either count means that the form of the counts has changed and the command
     does not work, not that nothing is new."
   - No test added.
2. **Old comparisons shown as new when an older cycle joins the start of a series - let through.**
   Nothing done.
3. **Two sentences of the skill with several thoughts - let through unless the fix alters them.**
   The fix altered no existing sentence; it added two sentences. Nothing done.

No task made.

## Trials

The command taken from the skill's text, in Git Bash; saved counts read only, changed copies under
`.runs/author/`. "Rows" leaves out the last line with the two numbers.

| EARLIER -> LATEST | Rows | Read, earlier / latest |
|---|---|---|
| 22.12 -> 26.12 | 214: cost 13, count of remarks 6, mechanism 195 | 1818 / 1691 |
| 19.12 -> 22.12 | 0 | 1818 / 1818 |
| 26.12 -> 26.12 | 0 | 1691 / 1691 |
| 26.12 -> copy with one answer changed from `unknown` to `yes` | 1 | 1691 / 1691 |
| 26.12 -> copy with every series number shifted | 0 | 1691 / 1691 |
| 26.12 -> copy with the header *Side* renamed | 0 | 1691 / **0** |
| 26.12 -> copy with the header *Version (commit)* renamed | 0 | 1691 / **0** |
| copy with *Side* renamed -> 26.12 | 1691 | **0** / 1691 |
| 26.12 -> copy with *Side* renamed in the mechanism tables alone | 0 | 1691 / 221 |

All runs: exit 0, nothing on stderr.

## Concerns

1. **A change of form in the tables of one kind alone gives no zero** (last row above): the count of
   that file drops from 1691 to 221, and the new comparisons of that kind are missed with no line
   that says so. The sentence about zero catches a change that reaches every table. The remark asks
   for one number for each count, so I did not add numbers for each kind. Numbers for each kind would
   also need a rule for a kind that has no comparison for a legitimate reason.
2. **The acceptance criterion of item 2 says the command prints 214 rows.** It still prints 214 rows
   of comparisons, and now one more line, the last, with the two numbers: 215 lines of output.
3. A count with no comparison at all, such as one of a register with no fixed issue, would also read
   zero and be taken for a changed form. None of the counts tried is such a one. This is read from the
   command, not tried.

## Checks

| Command | Exit | Result |
|---|---|---|
| `python -B elements/common/foundation_check.py` | 0 | 0 errors |
| `python -B gate/run_tests.py agent-instructions` | 0 | 53 tests |
| `python -B task-cycle/test_private_paths_check.py` | 0 | passed |
| dash search of the added lines of this commit | n/a | no line |

Not run: the `process-audit` directory, since no script and no test changed; the whole gate;
`audit_count.py`.

## The walk

The-way has no walk. No script that reads records was altered.

## Other places that state what changed

What the command prints is stated in `process-audit/SKILL.md`, step 3, point 4, alone, which is
changed. Step 2 refers to the command and says nothing of its output. WAY-436 states nothing of the
command. No code taken over.

## Defects left uncorrected

None beyond those under "Concerns".

## Reaches beyond the dispatch

None.

## Working copies

`.runs/author/` held the edit and trial scripts, the changed copies of the count of 26.12 and the
logs of the checks. Removed whole.

## Unread material

None.

## Searches not found or unclear

None.
