# Invariants

What the-way states as true or false on every commit, each checked by a test or by review. The
rules of an entry stand in `elements/invariants/template.md`.

## foundation-file-kinds

Every file in `foundations/` holds the entries of one of the five foundation elements, or is a file an element's template or the part the elements share names.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-04
- **Part:** every
- **Violated:** no

## foundation-change-merge-route

Where {merge-onto} exists, every commit of the first-parent history of {merge-onto} that alters a foundation entry against its first parent is a merge.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-01
- **Part:** every
- **Violated:** no

## repository-file-location

Where {merge-onto} exists, every file git tracks lies in `foundations/` or in a directory that the part map gives to a part of the process as its files (WAY-09), belongs to the `repository` or the `agent-instructions` part of the part map, or is the `README.md` or the `LICENSE` at the root.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-09
- **Part:** every
- **Violated:** no

## element-directory-contents

Where {merge-onto} exists, every element directory holds a template, examples or a pointer to entries of the-way that serve as its examples, and a skill.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-09
- **Part:** decisions · part-map · invariants · glossary · environment-facts
- **Violated:** no

## return-step-record

Where {merge-onto} exists, every change against {fork-point} holds, in one of its commits, the record of its task's return step.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-11
- **Part:** every
- **Violated:** no

## derived-file-content

Every derived file git tracks that its generator can produce from scratch is identical to what the generator produces on the same commit, except for the values that file declares as varying between runs.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-225 · WAY-53
- **Part:** every
- **Violated:** no

## ci-checking-commands

No CI configuration git tracks runs a checking command other than `python -B gate/run_tests.py`.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-16
- **Part:** every
- **Violated:** no

## outbound-link-reach

No file git tracks contains a link into a repository that a reader not signed in to its host cannot open, or into a private note collection.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-27
- **Part:** every
- **Violated:** no

## tracked-file-private-paths

No file git tracks, other than `task-cycle/private_paths_check.py`, `task-cycle/test_private_paths_check.py`, `instruction-files/check_instructions.py` and `instruction-files/test_check_instructions.py`, contains an absolute path or, in a Markdown file, a note link, as WAY-309 names them.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-320 · WAY-309 · WAY-324
- **Part:** every
- **Violated:** no

## skill-rule-source

Every element's skill names its element's template and `elements/common/` as the source of the rules of its entries, and `elements/common/` as the source of the way of working the skills share.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-35
- **Part:** decisions · part-map · invariants · glossary · environment-facts
- **Violated:** no

## elements-pending-marker

No file git tracks under `elements/` holds the text "decision pending", every run of spaces and line breaks counting as one space.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-35
- **Part:** decisions · part-map · invariants · glossary · environment-facts · elements-common
- **Violated:** no

## script-language

Every script git tracks is a Python file.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-38
- **Part:** every
- **Violated:** no

## script-imports

No script git tracks imports a module other than one of the standard library of Python 3.14 or a Python file git tracks.

- **Method:** test
- **Rests on:** python-stdlib-modules
- **Derives from:** WAY-38 · WAY-89
- **Part:** every
- **Violated:** no

## script-subprocesses

No script git tracks starts a program other than git, the Python interpreter running the script, a command the product declares in its repository or, in a test of a standing check, the tool that check pins, run from the environment the repository declares.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-38
- **Part:** every
- **Violated:** no

## fingerprint-definition

The script of `relation-model` gives a text the first eight characters, in lower-case hexadecimal, of the SHA-256 digest of that text encoded in UTF-8, after every run of spaces and line breaks is replaced by a single space and both ends are trimmed.

- **Method:** test
- **Rests on:** sha-256 · utf-8
- **Derives from:** WAY-02
- **Part:** relation-model
- **Violated:** no

## map-reference-target

Every part map identifier a field of a foundation entry names is an entry of the part map.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-02
- **Part:** every
- **Violated:** no

## test-method-citation

Every invariant whose method is `test` is cited by a comment line `invariant: <its identifier>` in a file git tracks whose name does not end in `.md`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-61 · WAY-321
- **Part:** every
- **Violated:** no

## own-foundation-check-report

`elements/common/foundation_check.py`, run with no switch on the repository of the-way as a commit leaves it, reports no error.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-09
- **Part:** every
- **Violated:** no

## generated-overview

No file generated for an agent holds an overview of the repository's directories.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-52
- **Part:** part-map · agent-instructions · installation
- **Violated:** no

## gate-exit-code

`gate/run_tests.py` exits non-zero when a test it runs fails or errs, a test module it finds cannot be imported, a test marked as an expected failure passes or a directory it runs holds no test, and zero when every test it runs passes; run without a directory, it runs the tests of every directory holding a `test_*.py` file that git tracks and the working tree holds, and exits non-zero also when no directory holds such a file or a directory's run exits zero without a report that `unittest` ends with OK.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-63 · WAY-16
- **Part:** gate
- **Violated:** no

## python-version-declared

The repository declares Python 3.14 in `.python-version`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-89
- **Part:** repository
- **Violated:** no

## project-definition-form

The project readiness check rejects a definition with no valid `Status:` line, a missing,
repeated or unexpected required second-level section, or required sections out of order.

- **Method:** test
- **Rests on:** none
- **Derives from:** none
- **Part:** project-level
- **Violated:** no

## project-readiness-check

Before approval, the project readiness check rejects a definition with a missing or unresolved
required section, an open question with no place of resolution, an unfinished candidate search, or
a projected decision whose binding sentences run past a limit of WAY-05.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-118
- **Part:** project-level
- **Violated:** no

## project-technology-record

Before approval, the project readiness check rejects a definition whose Technology section is missing or reads `none`, or holds a line that is no choice item, a choice still open, or a choice that names neither a decision as `<PREFIX>-<NN>` nor a question a heading of a projected decision holds.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-121
- **Part:** project-level
- **Violated:** no

## project-plan-form

The project plan check rejects a plan whose `Status:` line, sections, tables, change log or task
states depart from the form the plan template gives, in which two tasks hold one number or one name
or a task's state names the task itself, whose header names no definition the check can read or a
fingerprint other than the one that definition's approval record holds and its text gives, or whose
definition holds an In scope that is neither `none` nor a list.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-142 · WAY-144 · WAY-146 · WAY-147
- **Part:** project-level
- **Violated:** no

## project-plan-check

The project plan check rejects a plan in which a projected entry of its definition has no task
realizing it, not exactly one task writing it into the foundation, or more than one row; an item of
the definition's In scope has no task; a task depends on itself, directly or through other tasks; a
preparatory task has no task depending on it; two tasks, neither done, delivered by another task
or dropped, realize the same projected entry while neither depends on the other, directly or
through other tasks, and no item of the change log lets the two go side by side on that entry with
a reason; an open question of the definition does not stand in the plan exactly once, word for
word with the place its definition gives it, with a task of the plan or an answer; a cell or an
item of the open questions names a task, an entry, an item or a question that the plan or its
definition does not hold; or, in a plan whose `Status:` line reads closed, a task is in a state
other than done, delivered by another task or dropped, or a task's goal is delivered in another
task and following the deliveries from task to task never reaches a task that is done, because they
end in a dropped task or run in a loop.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-142 · WAY-143 · WAY-145 · WAY-146 · WAY-230
- **Part:** project-level
- **Violated:** no

## skill-entry-points

Every file named `SKILL.md` that git tracks, or that stands untracked and not ignored by git, outside the `.claude/` and `.agents/` directories at the repository's root, with `<name>` the name its frontmatter gives, has a byte-identical pair of entry points, `.claude/skills/the-way-<name>/SKILL.md` and `.agents/skills/the-way-<name>/SKILL.md`, whose frontmatter names `the-way-<name>`, gives a description starting with that skill's description and holds `disable-model-invocation: true`, and whose text leads a session to that `SKILL.md` in the checkout or worktree it works in, tells it not to call another such skill but to read that skill's `SKILL.md` there, and lists every such skill in backticks with the path of its `SKILL.md` in backticks; and every directory in `.claude/skills/` or `.agents/skills/` whose name begins with `the-way-` is named `the-way-<name>` for the `<name>` of such a `SKILL.md`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-127
- **Part:** every
- **Violated:** no

## instruction-file-imports

No repository instruction file of the-way holds, outside code spans and fenced code blocks, an `@` that a tool loading the file would take for an import, except the first line of the root `CLAUDE.md` when it reads `@AGENTS.md` and nothing else.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-129
- **Part:** every
- **Violated:** no

## root-claude-md-import

Where git tracks a `CLAUDE.md` at the repository's root, its text begins with `@AGENTS.md` followed directly by a line break, `\n` or `\r\n`, or by the end of the text.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-132
- **Part:** agent-instructions
- **Violated:** no

## installation-claude-guidance

For a product with no root `CLAUDE.md`, the installation command creates that file with `@AGENTS.md` as its sole line; for a product with an existing root `CLAUDE.md`, it preserves the file byte for byte and warns in the installation plan before confirmation when the file has no effective `@AGENTS.md` import; in neither case does it write `.claude/rules/the-way.md`.

- **Method:** test
- **Rests on:** claude-code-imports
- **Derives from:** WAY-141
- **Part:** installation
- **Violated:** no

## installation-paths-through-links

The installation command, with its own code, neither writes nor deletes anything through a symbolic link or a Windows junction that stands in a path of a product, `.the-way` included, and it refuses before it writes anything where such a link stands on the path of a file it is to write or is `.the-way`.

- **Method:** test
- **Rests on:** python-junction-detection
- **Derives from:** WAY-48 · WAY-235 · WAY-368
- **Part:** installation
- **Violated:** no

## installation-agents-md-warnings

In a product made by a full run of the installation command, before any skill of the-way has run in it, the script that checks instruction files, run on the product's root, reports no warning on the root `AGENTS.md` that the run created.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-418
- **Part:** installation · instruction-files
- **Violated:** no

## project-plan-state-evidence

For each task of a valid handed-over plan with an approved definition, the plan-state reader
proposes a move to in cycle only from the task's working cycle directory in a worktree git lists or
a commit of its archived cycle directory, and a move to done only from a cycle record reachable in
the product's freshly fetched integration history, each tied to the task by its recorded
provenance; it proposes both moves together where both proofs hold, reports missing or ambiguous
provenance as unchecked and contradictory provenance for the human to reconcile, reports
incomplete, failed or conflicting evidence instead of proposing progress from it, and edits no plan
or task document.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-153
- **Part:** project-level
- **Violated:** no

## project-plan-state-subprocesses

Every subprocess the plan-state reader starts runs Git.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-153
- **Part:** project-level
- **Violated:** no

## cross-part-imports

No Python file git tracks imports a Python file git tracks of another part that the *Depends on* of its own part does not name — by an `import` or `from … import` statement or an import function, through a directory it adds to `sys.path` as well, or by running it as a script with `runpy`, `exec` or a new process of the running interpreter, the code it runs as a string included — unless the importing file is a test, named `test_*.py`, and the imported file belongs to a part of test helpers, or an invariant "the part `<X>` does not depend on `<Y>`" reads `Violated: yes`, where `<X>` is the part of the importing file and `<Y>` the part of the imported one.

- **Method:** test
- **Rests on:** git-path-patterns
- **Derives from:** WAY-44
- **Part:** every
- **Violated:** no

## record-copy-image-check

The script of `task-cycle` that checks the copy of a cycle record for image files lists each file below the directory it is given whose name ends, in either case of its letters, in `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.bmp`, `.tif`, `.tiff`, `.ico`, `.svg`, `.avif` or `.heic`, and exits 1 when it lists any file and 0 when it lists none.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-316
- **Part:** task-cycle
- **Violated:** no

## record-copy-image-files

Where {merge-onto} exists, no commit of a change against {fork-point} adds a file below `docs/task-cycles/` whose name ends in an image extension that `record-copy-image-check` names.

- **Method:** review
- **Rests on:** none
- **Derives from:** WAY-316
- **Part:** every
- **Violated:** no

## blocked-request-wording

The wording that `project-level/plan_state.py` takes for the field *Request URL and status* of a record committed before its request exists stands, word for word and in backticks, in `task-cycle/skill/reserved_return.md` and in `task-cycle/skill/blocked_finding.md`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-153
- **Part:** project-level · task-cycle
- **Violated:** no

## blocked-request-label

`task-cycle/record_template.md` has a line that begins with the label that `project-level/plan_state.py` takes for the field *Request URL and status* of a record committed before its request exists.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-153
- **Part:** project-level · task-cycle
- **Violated:** no

## audit-series-script-paths

Each path of a script whose history `process-audit/audit_count.py` reads through `process-audit/version_analysis.py`, which it imports, to start a new series of the cost of cycles, of the measures of how a cycle's agents use context and the prompt cache or of the gate times — the script that measures the cost, `task-cycle/cycle_stages.py` with the module `task-cycle/stage_transcripts.py` that it imports, the script that counts those measures, the script that records the gate times and the test runner of the gate — is a file git tracks.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-339
- **Part:** process-audit · task-cycle · gate
- **Violated:** no

## review-tag-pattern

Every name that `foundation-review/SKILL.md` gives the tag that marks a review done — the name with the date, and with `-2` or `-3` added where a tag of that date exists — is found by the pattern from which `task-cycle/review_reminder.py` finds the last review.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-300
- **Part:** task-cycle · foundation-review
- **Violated:** no

## guidelines-file-place

Every file of a product's guidelines that `product-guidelines/template.md` names in its section on where guidelines go, and the directory it names for them, match the place where `elements/common/foundation_check.py` reads files of guidelines: a file whose name ends in `.md` directly in `guidelines/`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-167
- **Part:** elements-common · product-guidelines
- **Violated:** no

## ruff-blocking-rules

No file of a part named in the *Scope* of WAY-379 breaks a rule that WAY-380 gives as blocking when the Ruff that WAY-381 pins runs over it with the configuration `ruff.toml` and the flag `--ignore-noqa`.

- **Method:** test
- **Rests on:** ruff-default-rules
- **Derives from:** WAY-380
- **Part:** elements-common · part-map · relation-model · project-level · task-cycle · gate · agent-instructions · instruction-files · installation · process-audit · product-guidelines · repository
- **Violated:** no

## formatter-layout

Every `.py` file that git tracks in a part named in the *Scope* of WAY-379 stands as the formatter of the Ruff that WAY-381 pins leaves it when run with the configuration `ruff.toml`, with no part of it left out of the formatter by a comment `fmt: off`, `fmt: on`, `fmt: skip`, `yapf: disable` or `yapf: enable`.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-382
- **Part:** elements-common · part-map · relation-model · project-level · task-cycle · gate · agent-instructions · instruction-files · installation · process-audit · product-guidelines · repository
- **Violated:** no

## function-and-file-size

No function of a script of a part named in the *Scope* of WAY-379 has more lines than WAY-385 allows a function, counted with the functions nested in it, and no such script has more lines than WAY-385 allows a file, a file named `test_*.py` being no script here.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-385
- **Part:** elements-common · part-map · relation-model · project-level · task-cycle · gate · agent-instructions · instruction-files · installation · process-audit · product-guidelines
- **Violated:** no

## generator-writes-only-with-write

Run without `--write`, `agent-instructions/skill_entry_points.py` and `agent-instructions/agent_type_copies.py` change no file of the repository they run in, also where they find a file to create, a file to change or an orphan to list.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-388
- **Part:** agent-instructions
- **Violated:** no

## repository-changer-acts-only-when-told

Without `--apply`, or where the confirmation is declined, `task-cycle/remove_merged_worktrees.py`, `elements/common/migrate_foundation.py` and `installation/install.py` change no file that the repository tracks, other than a report that the human names with `--report`, and no working directory.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-389
- **Part:** task-cycle · elements-common · installation
- **Violated:** no

## command-runner-passes-exit-code

`task-cycle/gate_times.py`, run with a command, ends with the exit code of that command unchanged, and with 128 plus the number of the signal where a signal kills the command.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-390
- **Part:** task-cycle
- **Violated:** no

## shared-module-import-runs-nothing

A new process of the Python interpreter that imports `relation-model/fingerprint.py`, with its input open and empty, ends with exit code 0, writes nothing to either output and reads nothing from its input.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-391
- **Part:** relation-model
- **Violated:** no

## readiness-check-refuses-non-utf-8

The project readiness check, given a file that is not UTF-8 text, ends with exit code 2 and a message that the file is not UTF-8 text.

- **Method:** test
- **Rests on:** utf-8
- **Derives from:** WAY-48 · WAY-235
- **Part:** project-level
- **Violated:** no

## cycle-stages-refuses-crafted-names

In the report of the stages of a cycle, the column of files named holds only names of files of `reports/` that are well formed as the description of `task-cycle/cycle_stages.py` gives, and no name that a message of a session carries splits a row of the report.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-48 · WAY-235
- **Part:** task-cycle
- **Violated:** no

## cycle-measures-refuses-nested-line

The script that counts the measures of the agents of a cycle, given a transcript with a line nested too deeply to be read, ends with exit code 2 and a line `Error:` that names the file and the line, and writes no result.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-48 · WAY-235
- **Part:** task-cycle
- **Violated:** no

## gate-times-refuses-impossible-entry

The script that runs the gate for the task cycle deletes a file of its registry whose end or start lies more than a minute after the present, or whose end lies before its start, and counts that file as no other run.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-48 · WAY-235
- **Part:** task-cycle
- **Violated:** no

## audit-count-refuses-record-links

The command that counts the audit follows no symbolic link that leaves the record of a cycle: it reads no file through such a link and gives the values that need that file as unknown.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-48 · WAY-235
- **Part:** process-audit
- **Violated:** no

## check-instructions-refuses-outside-links

The script that checks instruction files neither reads nor lists a file that is a link out of the repository, and reports the link as not read.

- **Method:** test
- **Rests on:** none
- **Derives from:** WAY-48 · WAY-235
- **Part:** instruction-files
- **Violated:** no
