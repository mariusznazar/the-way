# Part map

What this repository is made of, and what joins it: which part may depend on which, and what it
promises to the products pinned to its commits. The map says which dependencies of a part are allowed; the
return step of a change compares them with the code.

## decisions

The part answers for the decision log: the form of an entry, the skill that writes one and the
log of the-way itself.

- **Files:** elements/decisions/**
  foundations/decisions.md
- **Depends on:** elements-common · invariants · product-guidelines · project-level
- **Trust boundary:** none

## part-map

The part answers for the part map: the form of an entry, the skill that writes one, the map of
the-way itself and the test that holds the imports of the-way's code to the dependencies it allows.

- **Files:** elements/part-map/**
  foundations/part_map.md
- **Depends on:** elements-common · invariants · decisions
- **Trust boundary:** none

## relation-model

The part answers for how the fingerprint of a text is computed, with which a project plan notices
that the project definition it was written from has changed.

- **Files:** relation-model/**
- **Depends on:** none
- **Trust boundary:** none

## invariants

The part answers for what a product states as an invariant and for how that statement is checked,
and for the invariants of the-way itself.

- **Files:** elements/invariants/**
  foundations/invariants.md
- **Depends on:** decisions · part-map · environment-facts · elements-common
- **Trust boundary:** none

## glossary

The part answers for the words a foundation's rules use, each in one meaning: the form of an entry,
the skill that writes one, and the glossary of the-way itself.

- **Files:** elements/glossary/**
  foundations/glossary.md
- **Depends on:** decisions · part-map · invariants · environment-facts · elements-common
- **Trust boundary:** none

## environment-facts

The part answers for a product's environment facts.

- **Files:** elements/environment-facts/**
  foundations/environment_facts.md
- **Depends on:** decisions · part-map · invariants · elements-common
- **Trust boundary:** none

## elements-common

The part answers for rules of form and the way of working shared by foundation-entry skills, the
way a skill hands work on to another skill of the-way, which every skill that hands work on shares,
the script that checks a whole foundation's identifiers, references and assignment of files to parts,
the references of a product's guidelines included, with the module that reads the files and git for
it and the module that reads the text of an entry for it, the script that migrates a foundation from
the earlier form of the-way, the script that writes the index of the decisions a reading selects
from a product's decision log, the script that compares the entries of two copies of a decision log,
the module that scripts of several parts import for the parser of their command line and for holding
text they do not control inside one line of their output, the skill that finds entries in a source,
the critique skill, which reads a proposal critically before the human sees it, and the test that
every directory of an element holds its template, its examples or a pointer to them, and its skill.

- **Files:** elements/common/**
- **Depends on:** project-level · decisions · invariants · glossary · part-map · environment-facts ·
  product-guidelines
- **Trust boundary:** none

## project-level

The part answers for the form and writing of a project definition, its readiness approval, the
breakdown of an approved definition into a project plan and the check of that plan, the refinement
of a task before its implementation cycle, whether the task belongs to a project, uses its
settlements as a source, or stands on its own, the leading of a handed-over plan through refinement
and the evidence-backed upkeep of task states, the closing of a project once each of its tasks is
done, delivered in another task or dropped, and the tests of its readiness check, its plan check
and its reader of task-cycle evidence for plan states. It also answers for the guide that an agent
writing or completing a product's deployment skill reads,
`project-level/task/deployment_skill_guide.md`, for when the line of a task in the product's
backlog is written, given its dependencies, moved to ready and returned to refinement, and for the
derivation of the identifier of a task of a plan, but not for the rest of how a line is made, which
the rules of the task place say (WAY-107).

- **Files:** project-level/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · relation-model · product-guidelines · task-cycle
- **Trust boundary:** project-level/readiness_check.py
  project-level/plan_check.py
  project-level/plan_state.py

## task-cycle

The part answers for the steps a task runs through, for the review its change gets along
them and for the definitions of the agent types that run those steps in Claude Code.

- **Files:** task-cycle/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · project-level · gate · product-guidelines · installation · foundation-review ·
  process-audit
- **Trust boundary:** task-cycle/cycle_stages.py
  task-cycle/stage_transcripts.py
  task-cycle/cycle_measures.py
  task-cycle/gate_times.py
  task-cycle/markdown_cell.py

## foundation-review

The part answers for the review of a product's foundation against the product: the skill that reads
the foundation and the unfixed remarks of merged requests, lists what to change and marks the
review done.

- **Files:** foundation-review/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · project-level
- **Trust boundary:** none

## process-audit

The part answers for the audit of whether the process gets better, cheaper and faster across
cycles: the template of the register of problems, the dated price list of models, the command that
counts the audit and the skill that leads its weekly session. It is a part of its own because it
answers how the whole process fares over many cycles, which is not how one task is carried out, so
what only work on the audit needs stays out of what every agent of the cycle reads.

- **Files:** process-audit/**
- **Depends on:** task-cycle · project-level · gate · elements-common
- **Trust boundary:** process-audit/audit_count.py
  process-audit/record_items.py
  process-audit/problem_register.py
  process-audit/record_reading.py
  process-audit/audit_shared.py

## gate

The part answers for the command that runs every test of the-way, with its tests, and for the tests
of critical flows.

- **Files:** gate/**
- **Depends on:** none
- **Trust boundary:** none

## repository

The part answers for the files that configure the repository itself rather than any one part.

- **Files:** /.git-blame-ignore-revs
  /.gitattributes
  /.gitignore
  /.python-version
  /requirements-quality.in
  /requirements-quality.txt
  /ruff.toml
- **Depends on:** none
- **Trust boundary:** none

## agent-instructions

The part answers for the instructions agents read when they work on this repository, for the
project skill entry points through which a human starts the-way's skills in sessions on it, which
Claude Code keeps from the model because of the field in their header while Codex ignores that field
and the skills stay visible to the model there, and the script that generates them, for the copies
of the cycle's agent type definitions that make those types available
to sessions on it and the script that generates them, and for the hooks and the configuration of
agents' tools and of CI that direct them, and for the guidelines of the-way's own code that those
instructions point to, and for the tests of the rules every script of the-way keeps: the language it
is written in, the version of Python it runs on and the modules it imports. It also answers for the
guidelines of writing the-way's text, to which those instructions point.

- **Files:** /AGENTS.md
  /CLAUDE.md
  agent-instructions/**
  .claude/skills/**
  .claude/agents/**
  .agents/skills/**
  .github/workflows/**
  guidelines/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · project-level · task-cycle · gate · instruction-files · product-guidelines ·
  foundation-review · process-audit · repository
- **Trust boundary:** none

## instruction-files

The part answers for the principles by which instruction files for coding agents are written,
judged and kept, for the account of how Claude Code, Codex and Cursor load them, and for the skill
that applies those principles with the script that checks instruction files mechanically and its
tests.

- **Files:** instruction-files/**
- **Depends on:** decisions · environment-facts · installation
- **Trust boundary:** instruction-files/check_instructions.py

## installation

The part answers for preparing a product repository to use one pinned commit of the-way: the
installer, its tests and a README explaining how a product uses the pinned version.

- **Files:** installation/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · project-level · product-guidelines · task-cycle · foundation-review ·
  instruction-files
- **Trust boundary:** installation/install.py

## product-guidelines

The part answers for the form every product's guidelines share, for the template of each discipline
of guidelines with the skill that leads the work on them, for the shared reading that selects
guidelines for a change and recognizes what is missing, and for the test that finds a pointer to a
file, a step or a heading that is not there in the skills of this part and of project-level.

- **Files:** product-guidelines/**
- **Depends on:** decisions · invariants · glossary · part-map · environment-facts ·
  elements-common · project-level · instruction-files · task-cycle · installation
- **Trust boundary:** none

## test-runner-command

The command that runs every test of a repository, or the tests of one directory, keeps its name, its
argument and its exit codes.

- **Relied on by:** a product pinned to a commit of the-way

## installation-command

The command that installs a pinned the-way checkout, empty foundation files, project skills, the
definitions of the cycle's agent types for Claude Code, agent guidance for Claude Code and Codex and
a `.runs/` ignore line in a product, or moves the product's pin to the checkout's commit, keeps its
preview and confirmation. Of the files it finds, it rewrites only its own — the skill entry points
it wrote, which point to `.the-way`, the agent type definitions it wrote, whose description ends
with the sentence every definition of the-way ends with, and its marked block in `AGENTS.md`, where
the block stands — and deletes only its own entry points of skills and its own definitions of agent
types the commit lacks; to another existing file of the working tree it adds only the `.the-way`
section of `.gitmodules`, a marked block at the end of `AGENTS.md` and the `.runs/` line at the end
of `.gitignore`.

- **Relied on by:** a product pinned to a commit of the-way

## foundation-check-command

The command that checks a repository's foundation keeps its path, its argument and its exit codes.

- **Relied on by:** a product pinned to a commit of the-way

## project-plan-state-command

The command that reads a project's plan and product repository keeps its name, positional
arguments, evidence-bearing proposals and unchecked observations, exit codes and preservation of
plan and task documents.

- **Relied on by:** a product pinned to a commit of the-way

## tracked-private-paths-command

The command that checks the files git tracks in the repository where it is run for absolute paths,
and for note links in Markdown files, and skips the files that the sentence of the invariant named
by its argument lists, keeps its path, its argument, the meaning of the backticked texts in that
sentence and its exit codes.

- **Relied on by:** a product pinned to a commit of the-way

## External context

| Partner | Direction | What comes in |
|---|---|---|
| a product pinned to a commit | both | untrusted |
| git | them → us | trusted |
| a repository or a user's files an agent's instructions are read from — instruction files, tool configuration, session records | them → us | untrusted |
| a user's places outside every repository — the locations file, the places its keys name, such as the register of problems and the results of the audit, and the registry of running gates that the script that runs the gate for the task cycle keeps | both | untrusted |

## Files left out on purpose

| File | Why |
|---|---|
| README.md | it binds nothing, so no part answers for it (WAY-09) |
| LICENSE | it gives the terms of use and binds nothing in the process, so no part answers for it (WAY-09) |

## Withdrawn identifiers

| Identifier | Why | Successors |
|---|---|---|
| entry-format | withdrawn: the form of an entry is no surface; a product takes it with the commit it pins | none |
| content-fingerprint | withdrawn: no reference carries a fingerprint | none |
| decisions-guard-command | withdrawn: no format guard checks a product's foundation | foundation-check-command |
| run-record-keys | withdrawn: the-way keeps no record of a run | none |
| part-map-guard-command | withdrawn: no format guard checks a product's foundation | foundation-check-command |
| invariants-guard-command | withdrawn: no format guard checks a product's foundation | foundation-check-command |
| environment-facts-guard-command | withdrawn: no format guard checks a product's foundation | foundation-check-command |
| glossary-guard-command | withdrawn: no format guard checks a product's foundation | foundation-check-command |
| guidelines-form-check-command | withdrawn: no script of the-way checks the form of a product's guidelines | none |
| wording-reaches-dependants | withdrawn: a critical flow has no entry in the map, and no reference carries a fingerprint | none |
| skills-reach-the-way-sessions | withdrawn: a critical flow has no entry in the map; the invariant skill-entry-points and its test hold it | none |
