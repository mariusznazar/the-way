# Prose guidelines — the text of the-way

- **Discipline:** prose
- **Applies to:** decisions · part-map · relation-model · invariants · glossary · environment-facts · elements-common · project-level · task-cycle · foundation-review · process-audit · gate · repository · agent-instructions · instruction-files · installation · product-guidelines

## When to read

Before you write or change a text of the-way.

The rules reach each text an agent writes into this repository:

- Markdown files and foundation entries,
- comments, descriptions of scripts and the messages that scripts print,
- the description of a request with its title,
- commit messages.

They do not reach quotations, the records of a cycle, or a form that a script reads or a template
imposes (WAY-431). They bind the-way alone and no product (WAY-430).

The rules bind each sentence that a change writes or alters. The rest of the paragraph stays as it is
(WAY-432). A sentence that a change only breaks into lines anew is not altered.

The review of each change compares its new and altered sentences with these rules (WAY-434). The
*Invariant* of each rule is `none`, so no test checks them.

## Rules

### Concrete words

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "fix the total of the cart and the discount code"
- **Bad:** "fix a few things in the cart"

Name the thing as its source names it. Where the source gives no name, do not make one up.

### A name that the text gives

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** under the heading "To fix": "Round the total after the discount."
- **Bad:** under the heading "To fix": "To fix is the rounding of the total."

A text may name a verdict, a category or a group of items. Do not use that name as an ordinary
description in the sentences around it. Quote the names of statuses and fields of a tool word for
word, each time you mean them.

### Verbs over nouns

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "check the file"
- **Bad:** "perform a verification of the file"

State an action with a verb. A title or a heading may be a noun.

### No rhetorical effects

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "The fault is in the configuration."
- **Bad:** "This is not a code problem. It is a configuration problem."

Do not end on a contrast for effect. Do not list three items for rhythm. List as many items as there
are.

### One thought in a sentence

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "The script stops at a missing file. A dry run only lists the file."
- **Bad:** "The script stops at a missing file, unless it is a dry run, which only lists the file."

Give a sentence one thought. Give an exception or a condition a sentence of its own. No number of
words limits a sentence.

The limits on the sentences of a foundation entry take precedence over this rule. A decision has a
limit on its binding sentences (WAY-05). The sentence of an invariant or of an environment fact and
the definition of a glossary term stay one sentence each.

### The identifier of a decision

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "The check reads each file and reports each line (WAY-NN)."
- **Bad:** "The check reads each file (WAY-NN) and reports each line (WAY-NN)."

Write the identifier once, at the end of the passage that the decision carries. Do not repeat it
beside each part of the passage.

### A hyphen in place of a dash

- **Decision:** WAY-433
- **Invariant:** none
- **Good:** "the gate - one command - runs every test"
- **Bad:** "the gate — one command — runs every test"

Write a hyphen where you would write an em dash or an en dash. Put spaces around it where it stands
for a dash. In a range of numbers, such as 12-40, put no space around it. A dash stays where it
belongs to a form or a quotation. Do not start a line with a hyphen and a space, because Markdown makes a list item of it.

Before you hand a change over, add each new file to git (`git add`), or the command below passes over
it. Run the command from the root of the repository in a POSIX shell such as Git Bash:

```bash
git diff --no-color -U0 $(git merge-base HEAD origin/HEAD) | grep -E '^\+\+\+ |^\+.*(—|–)'
```

It prints the name of each changed file and the added lines that hold a dash. For each line, decide
whether the dash belongs to a form, to a quotation, to the command itself or to a sentence that the
change leaves alone. Replace every other dash (WAY-434).

## Examples

## Where in code

- `AGENTS.md`
- `foundations/`
