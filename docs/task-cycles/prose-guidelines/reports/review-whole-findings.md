# Findings of the review of the whole change, range ac0cfe55..9c648a1b

Blocking findings: none. The Minor findings within the task, in the reviewer's words:

## Minor

1. **The *Rationale* of WAY-433 misnames one of its two sources.** `foundations/decisions.md:12903`.
   - What is wrong: it says that five rules are taken from "private notes of the author of the-way on how he writes in Polish and in public". That fits the author's note on style. The other source is a set of rules for agents that write Polish text to an issue tracker and a wiki, kept in a team's repository. The sentence "readers take a dash for a sign of text an AI wrote" comes from that second source alone, and so do the omitted rule on Polish verbs of place and motion and the *Good*/*Bad* pairs on the cart and on "To fix".
   - Why it matters: WAY-100 asks the entry to describe what was seen in a source its reader cannot open. What the entry says of the rules themselves is faithful; only the origin is described too narrowly. No rule changes through it.
   - Evidence: both sources read against the entry. Row 4 of *Settlements to record* itself says "z prywatnych zasad autora the way", while the task's *Context* names both sources, so this is no contradiction with the settlement.
   - Repair: say "private rules of writing: the author's notes on his own style, and rules for agents that write Polish text to an issue tracker and a wiki", with no path or title (WAY-27).

2. **WAY-09 does not record what was weighed for its rewritten sentence.** `foundations/decisions.md:12`, its *Rationale* at line 72 and its *Rejected*.
   - What is wrong: the decisions template gives a sentence the change rewrites "the ways of its row or the line `unknown`". The change adds neither, though the author marks the edit `the cycle's`. The *Rationale* still gives the reason for "code and tests" alone and is silent on prose.
   - Why it matters: a reader of WAY-09 does not learn why prose guidelines stand there. WAY-430 gives it, and WAY-09 does not lead to it.
   - Grade: a departure from the form of the template whose content agrees with the files, with no sentence read wrongly (WAY-364).

3. **Two added lines are not wrapped at about 100 characters as the text around them is.** `foundations/decisions.md:21` ("that gives the terms on which others may use the-way. A directory ... only once it holds what") and `guidelines/prose.md:100` ("belongs to a form or a quotation. Do not start a line ... a list item of it."). They come from the last rewrap the author's report names. No effect on what is rendered or checked.
