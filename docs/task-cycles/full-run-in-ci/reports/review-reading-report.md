PASS 14f71f9ac11385acf129035f32415baa7e484e13

# Review against the decisions left unread - full-run-in-ci

Range `9614d4fd..14f71f9a`. Read whole for this report: WAY-05, WAY-33, WAY-34, WAY-114, WAY-134, WAY-392, WAY-430, WAY-431, WAY-432, WAY-433, WAY-434.

## Critical

none

## Important

none

## Minor

1. `installation/README.md`, table "Files in the product", row `AGENTS.md`: the new sentence "Where the repository has a CI file, the block says that CI runs the command on every merge request, that its run on the last commit pushed is the full run before the merge and that no full run is then required on the machine where the change is made." carries a condition and three statements. WAY-433 gives one thought to a sentence, and WAY-432 binds each sentence a change writes. Within the task's scope. It is Minor because the meaning is clear and no reader is misled; two or three sentences would carry it. My first report judged the prose rules and did not name this.
   - Evidence: the sentence itself.

## The range against each decision

- WAY-05: the paragraphs of WAY-16 stand within the limits (`foundation_check.py` gave 0 errors in the review of the fix). What the range adds to the *Rationale* and *Rejected* names no particular file, no script and no count, and does not tell how the decision was reached.
- WAY-33: the author's report gives a search from WAY-16 by its identifier and by the distinctive words. My repeat of the search for other places, in the first review, found no place that contradicts the new sentences. The sentence that the fix adds agrees with WAY-160.
- WAY-34: the block still names the commit the product pins and no commit of its own, and a product gets the new text only when it moves its pin.
- WAY-114: WAY-16 now holds a sentence that no row carries, on the orchestrator. The fix report marks the entry `the cycle's` and gives the sentence of its meaning in both languages, so it has to stand in the request's section for the human's decisions. The request is not in this range, so I could not check it.
- WAY-134: rows 1 and 2 stand in WAY-16 with their meaning kept. *Rejected* holds the ways that questions 1 and 3 keep, each with its cost. The way "only the block" of question 2 is left out. I read it as a way of where a rule is recorded, which WAY-134 keeps out of *Rejected*, so it gives no finding; the author's report names the omission.
- WAY-392: `installation` stands in its *Scope*, and no part gains its first test.
- WAY-430: nothing a product takes names `guidelines/prose.md` through this change.
- WAY-431: the two commit messages keep the rules of writing.
- WAY-432: sentences outside the task's reach stay as they were. The one altered beyond the task's texts, "While this repository has no CI file", had lost the noun of its "it" through the new sentences.
- WAY-433: finding 1. The long sentences of the block follow the task's wording, and those of WAY-16 stand under the limit of sentences, which prevails.
- WAY-434: the dash search found no hit in either part of the range, and no test or script checks the rules.

## Declined to judge

none

## Checks

No tests run, as the dispatch gives. `git rev-parse HEAD` gave the head above. The method was reading the eleven entries against the diffs of both parts of the range.

## Reaches beyond the dispatch

none

## Working copies

none

## Unread material:

none. With the 8 decisions of the first report, 19 of the 113 decisions of the index are now read whole.

## Searches not found or unclear:

none
