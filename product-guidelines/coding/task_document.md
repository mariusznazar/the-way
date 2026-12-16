# What reaches the task document

On the route of one kind, take from the items below what concerns that kind, as "The route of one
kind" in `SKILL.md` gives: its file with the index row, the test of each new invariant it settles,
its choices and what the comparison found. For a new kind in a product that has coding guidelines,
take of the standing checks only those the kind touches, as "A new kind" in step 3 of `SKILL.md`
gives.

- *To do*:
  - write or extend `guidelines/coding.md`, and `guidelines/coding-<kind>.md` for each kind whose
    exemplar the task settles, from `.the-way/product-guidelines/coding/template.md`, as its section
    "Writing the files" gives;
  - install and configure the tool of each standing check the task adopts, at the version, with the
    set and for the parts the task settles, as the coding template's section "The tools of the
    standing checks" gives;
  - where the task brings a formatter to code it would rewrite, reformat the whole of the code once
    (WAY-205);
  - where the task settles the rules on failures and logs, write the six rules in
    `guidelines/coding.md`, or their markers, with the list of `### Logging scope` at adoption, as
    the coding template gives, and install and configure the library that writes
    a log line, where the task settles one;
  - where the task settles the rule of size, write `### Size of a function and a file` in
    `guidelines/coding.md`, or its marker, and, where the task adopts it, configure the tool that
    counts sizes with the thresholds and the exceptions of the decision and write the test of the
    rule's invariant as the coding template gives (WAY-360, WAY-361);
  - where the task settles the rule of comments, write `### Comments` in `guidelines/coding.md`,
    or its marker, and, where the task adopts it, bring the comments of each exemplar of the product
    to it; an exemplar the task designates under that rule is brought to it too (WAY-423);
  - write the test of each new invariant in the product's suite, seen failing once (WAY-08,
    WAY-61);
  - apply `maintain-instruction-files` for the pointer in the product's root `AGENTS.md`, outside
    the block the-way's installer writes: one line naming `guidelines/coding.md` in backticks with
    the condition of changing the product's code, naming no file of a kind and no command of its
    own (WAY-212, WAY-16);
  - through `update-part-map`, give the configuration files of the standing checks to the part of
    the product's map that holds its build configuration, and add each part step 1 found missing
    for code the task brings (WAY-44);
  - for the product's first guidelines: add `guidelines/**` to the files of the part of the map
    whose files direct whoever carries out its tasks, through `update-part-map` (WAY-167);
  - one item for the fix of each cause of the audit's list the task takes, naming the cause by its
    number (step 3).
- *Questions to settle*: each choice step 4 settles — every standing check adopted or departed
  from with its reason, each tool and its version, set and edition, the parts, the audit's
  database and severity, the split of the set, each kind's exemplar and the status of its files,
  the rules a script checks of each exemplar, each invariant, the flag by which the linter's test
  makes a comment that turns a rule off have no effect, where the tool has one, the rules on
  failures and logs adopted or each departure with its reason, the form of a log line, the principle
  of the logging scope, the boundary of what an agent adds alone, the list of today with the number
  the product gives a user, the library that writes a line, where one is chosen, and the rule of
  size adopted with its thresholds, its exceptions and the tool that counts, or departed from with
  its reason, the rule of comments adopted or departed from with its reason — each with
  the human's words and date as its source, and the ways the human did not choose under it as the
  task template gives (WAY-134). The human's decision on the top of the audit's list and each answer
  on a backlog task stand here too, with the human's words and date.
- *Context*: the trial run's evidence — how many reports each rule gave and what the judging agent
  found of them, with the paths of the output and of its verdicts; the audit's list, in the form
  `product-guidelines/audit_end.md` gives, with the weights, the causes with their places, the order
  and the deferred causes with their reasons; apart from it each `do not copy` file with its file and
  line and, in an audit, the number of its cause; the research's sources where research ran, each
  page with its version; what the audit or the trial run could not see.
- *Settlements to record*: `refine-task` step 5 builds them through `find-foundation-entries` —
  the product's decisions, its invariants and the environment facts they rest on, the fact of each
  adopted set's edition among them. A change of the part map is never a row, which is why it stands
  in *To do*.
