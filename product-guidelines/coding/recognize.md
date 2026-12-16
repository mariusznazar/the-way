# Recognize

- Name the parts of the product's map that hold code, the scripts of its build included, however
  small. An agent left free does something different in every task, and a small part of code drifts
  as surely as a large one. Before the first code, name the parts the product's plan gives that
  code; where
  the map holds no part for it yet, its identifier is a question of the task, and *To do* gains
  adding that part, with the files the task creates, through `update-part-map`.
- Read the product's root `AGENTS.md` whole, of which `refine-task` read only the section
  `## Backlog`, and every file under `guidelines/` that `refine-task` did not read at its step 1. Of
  the product's foundation, read — besides what `refine-task` selected at its step 1 — the
  decisions that settle the product's technology and every decision that already adopts a standing
  check, a set of rules or an exemplar, or departs from one (WAY-150).
- Find in the product's files what it has for that code — a linter, a formatter, an audit of
  dependencies, each with its configuration and version; what writes its log lines; kinds of code it
  already holds files of other than tests (WAY-231), such as endpoints, migrations or modules; or
  nothing — and whether it has coding guidelines. Say plainly when it has nothing.
- That gives the mode, and modes combine:
  - no code: the starting set of step 2, so that the general file with its standing checks comes
    into being before the first task that writes the product's code, and the file of a kind of code
    comes into being with the task that creates the first file of that kind, since the first code
    written with no standing check is the code every later change copies and checks brought to it
    afterwards find code to clean;
  - code and no coding guidelines: step 2, and the trial run and the audit of step 3;
  - a task that creates the first file of a kind of code: "A new kind" in step 3; where the product
    has coding guidelines and none of its standing checks reads the language of that kind's files,
    the task is an extension, so steps 2 and 3 run as for one (WAY-251, WAY-216);
  - a kind of code whose files the product already has, with no row in the index of
    `guidelines/coding.md`, where that file stands, and the task neither refreshes nor extends the
    coding guidelines: "Kinds" of step 3 for that kind alone, with no step 2 and no trial run; where
    it combines with another mode, the wider mode governs (WAY-216);
  - existing coding guidelines, refreshed or extended: step 2, and step 3, which tries the set and
    audits each kind again.
- At a refresh, before step 2, look in `guidelines/coding.md` for the required headings of the rules
  on failures and logs: `### Recording a failure`, `### Hiding a failure`,
  `### Identifiers in log lines`, `### Business events`, `### Secrets and personal data` and
  `### Logging scope`, which stand in `product-guidelines/coding/template.md` and stay in English in
  every product; a heading holding `none —` is no absence. Where they are missing, propose the
  rules as `settle.md` beside this skill words them. The human's yes makes the task an extension,
  so steps 2 and 3 run as for one; the human's no is a departure with its reason, which the same
  task writes as the coding template gives. Adding these rules covers something new, so it is an
  extension, and a refresh, which stays within what the guidelines cover, can only notice the
  absence and put it to the human.
- At a refresh, look in the same file for the heading `### Size of a function and a file`, which
  stands in the coding template and stays in English; a heading holding `none —` is no absence.
  Where it is missing, propose the rule as `settle.md` words it, and the human's yes or no goes as
  the bullet above gives for the rules on failures and logs: the yes makes the task an extension,
  and the no is a departure with its reason (WAY-360).
- At a refresh, look in the same file for the heading `### Comments`, which stands in the coding
  template and stays in English; a heading holding `none —` is no absence. Where it is missing,
  propose the rule as `settle.md` words it, and the human's yes or no goes the same way: the yes
  makes the task an extension, and the no is a departure with its reason (WAY-423).

A refresh updates or corrects accepted guidelines within the scope they already cover,
including adapting them to a new version of a tool the product uses. An extension covers something
new; its research checks whether to use what the product has or something else (WAY-251).
