# Install the-way in a product repository

This directory owns the first connection between a product repository and the-way. The installer
pins one commit of this repository, creates the five empty foundation files, makes its project skills
available to Claude Code and Codex in local and cloud sessions, gives Claude Code the definitions of
the two agent types its task cycle dispatches its stages with, gives both tools
the same guidance for working with the pinned process, and makes Git ignore the working files of
the-way's skills. It does not write product entries or start the product's task cycle. The
`installation` part is in `foundations/part_map.md`; WAY-09 describes its place in this repository
and WAY-34 governs the pin.

## Requirements

- Python 3.14, as declared by `.python-version` (WAY-38), and Git on `PATH`.
- A Git repository for the product, with a reachable root directory.
- A Git URL from which the selected the-way commit can be fetched. By default this is this
  checkout's `origin`; `--url` selects another URL. The URL is stored in the product's
  `.gitmodules`, so it must work on every machine and cloud session that uses the product. While
  the-way is private, each of them needs read access to it.
- Claude Code or Codex as the agent. Claude Code reads the project skills from `.claude/skills/`
  and imports the product's root `AGENTS.md` through root `CLAUDE.md`; Codex reads the same
  skills from `.agents/skills/` and the shared guidance from root `AGENTS.md`.

The installer uses Python's standard library and Git. It calls no shell and installs no package.
Its paths and subprocess arguments do not depend on PowerShell, Bash, or a particular operating
system. The repository's tests exercise it on a separate Git repository; a platform is covered
only when those tests run there.

## Use

From any working directory, with this repository checked out at the commit the product is to use:

```text
python -B <the-way>/installation/install.py <product-repository>
python -B <the-way>/installation/install.py <product-repository> --apply
```

The first command only prints the commit, submodule URL, and proposed changes, including the
contents of new files and the lines added to existing ones. The second prints the same plan and asks for `y` before writing. A
noninteractive run without an answer stops. `--help` lists the arguments.

The script pins this checkout's `HEAD`, not a moving branch. It verifies that the selected commit
can be fetched from the URL before changing the product. A local checkout ahead of its remote can
be used for a local test with `--url <local-the-way-path>`; that URL is unsuitable for a product
used on other machines or in the cloud. Git refuses local paths in submodules by default, so the
installer allows Git's file protocol only when the URL is a local path or a `file://` URL.

## Files in the product

| Path | Purpose |
|---|---|
| `.gitmodules` and `.the-way` | A Git submodule whose gitlink records the exact the-way commit. Git stages these two paths when it adds the submodule. |
| `foundations/decisions.md` | Empty decision log. |
| `foundations/invariants.md` | Empty invariant file with its withdrawn identifiers table. |
| `foundations/glossary.md` | Empty glossary with its required description. |
| `foundations/part_map.md` | Empty map with its external context, files left out on purpose and withdrawn identifiers tables. |
| `foundations/environment_facts.md` | Empty fact file with its required withdrawn identifiers table. |
| `.claude/skills/the-way-*/SKILL.md` | Project skill entry points for Claude Code: the five foundation entry skills, `find-foundation-entries`, `define-project`, `plan-project`, `lead-project`, `settle-technology`, `refine-task`, `implement-task`, `plan-task`, `write-spec`, `make-change`, `review-change`, `critique`, `review-foundation`, `maintain-styleguide`, `maintain-coding-guidelines`, and `maintain-testing-guidelines`. Each checks that the gitlink and the `.the-way` checkout show the same commit, reads its source skill from `.the-way` and each file the skill names there when the step that names it comes, then sends work that skill hands to another the-way skill to the `the-way-` project skill of that name. It names no commit. The installer owns it and rewrites it when the pin moves; do not edit it by hand. |
| `.agents/skills/the-way-*/SKILL.md` | The same entry points for Codex, byte for byte. |
| `.claude/agents/the-way-stage.md`, `.claude/agents/the-way-author.md` | The definitions of the two agent types Claude Code dispatches the stages of a task cycle with: `the-way-stage` for every stage, and `the-way-author` for the one author, whose prompt cache lives an hour. Each gives its agent every tool of the session except the skill tool and a body of its own, so the agent starts without the list of skills and reads the method of its stage from a file. They are copies of `task-cycle/agent-types/` at the pinned commit, byte for byte as git stores them, and name no commit; a checkout may write them with CRLF line endings, which the installer keeps as they are. The installer owns them and rewrites them when the pin moves; do not edit them by hand. Codex has no such files. |
| `AGENTS.md` | The shared product guidance for Claude Code and Codex, between `<!-- the-way:begin -->` and `<!-- the-way:end -->`: initializing the submodule, using only the `the-way-*` skills, the-way's methods in a task cycle even where a plugin offers its own, running the-way's scripts as `.the-way/<path>`, the empty part map's report and the skill that writes the first map, and running the product's tests with its one command before a merge, `elements/common/foundation_check.py` and `instruction-files/check_instructions.py` among them, or either check on its own while the command does not run it. By the block, CI runs these tests where it runs on the merge request, and the agent runs them where it does not. Where the repository has a CI file, the block says that CI runs the command on every merge request, that its run on the last commit pushed is the full run before the merge and that no full run is then required on the machine where the change is made. Where that CI run gives no result within 30 minutes of the push, the agent runs the command. The block points to the description in "Run the one command in CI" below. It names no commit. The installer owns the block and rewrites it in place when the pin moves; do not edit it by hand, and keep the product's own instructions outside the markers. |
| `CLAUDE.md` | Created at the product root with the sole line `@AGENTS.md` when absent, so Claude Code receives the shared guidance and the product's other instructions in `AGENTS.md`. An existing file is preserved byte for byte. |
| `.gitignore` | The line `.runs/`, under which the-way's skills keep their working files: a task cycle's record, the reports of research and the conversation of a project's refinement. |

The `implement-task` entry point requires a harness that can dispatch subagents; the skill checks
it before starting a task cycle. The methods the cycle uses are skills of the-way, installed with
it.

Claude Code loads the files of `.claude/agents/` when a session starts, and follows a change to one
without a restart only in a directory that existed at the start: a session started before the
installer created `.claude/agents/` does not have the two types until it is restarted, and the
cycle then dispatches its stages as it does where a harness has no such types (`implement-task`).

The product commits the gitlink, `.gitmodules`, the foundation files, the `.claude` and `.agents`
files, `AGENTS.md`, `CLAUDE.md` and `.gitignore` as one product change. The installer stages only
the two submodule paths; review and stage the other files in the product's normal workflow.

The installer does not change the product's tests. The product adds
`python -B .the-way/elements/common/foundation_check.py`, run from its root, to the one command
that runs all its tests (WAY-16), without the switch `--skip-test-citations`, so that the command
reports an invariant that reads `test` and which no test cites (WAY-321). It adds
`python -B .the-way/instruction-files/check_instructions.py`, run from its root, the same way: the
script exits 1 when it reports an error, which stops the tests, and 0 when it reports only
warnings, which stop nothing. Until the command runs one of the two checks, the guidance in
`AGENTS.md` tells the agent to run that check on its own and to report that the one command
leaves it unchecked.

A warning is the change's to fix as an error is: the product keeps the script at no warning, and a
change that adds one corrects the path or names it where the script does not read it.

A product whose repository is public adds a second check, that no file git tracks holds an absolute
path on the author's disk or, in a Markdown file, a link to a private note (WAY-324). The
installer writes none of it; the product writes two things, and its one command of tests then runs
the check:

1. An invariant in `foundations/invariants.md` with the method `test`, whose sentence says that no
   file git tracks, other than the files it names, holds an absolute path or, in a Markdown file, a
   note link, as WAY-309 names them. The files it names are those that write example
   paths on purpose; each stands between backticks, as git writes its path, and the command skips
   exactly the files so written. Every text between backticks in the sentence is read as the path
   of such a file, so the sentence holds no other backticked text. `tracked-file-private-paths` in
   the-way is such an invariant. Its *Derives from* names a decision of the product's own log that
   records the choice (the repository is public, so no tracked file holds such a path or link), or,
   where the product has no such decision, the source of the rule as the invariant template's
   "Links" gives; a decision of the-way is no decision entry of the product, so WAY-324 is not
   written there.
2. A short test, a `test_*.py` file that `gate/run_tests.py` finds, that runs the command from the
   product's root with the identifier of the invariant, expects exit code 0 and cites the invariant
   in a comment line `invariant: <identifier>` at the test:

   ```python
   import subprocess
   import sys
   import unittest
   from pathlib import Path

   ROOT = Path(__file__).resolve().parent.parent  # the product's root; adjust to where this lies
   COMMAND = ROOT / ".the-way" / "task-cycle" / "tracked_private_paths_check.py"


   class TrackedFilesTest(unittest.TestCase):
       # invariant: tracked-file-private-paths
       def test_no_tracked_file_holds_a_private_path(self) -> None:
           run = subprocess.run(
               [sys.executable, "-B", str(COMMAND), "tracked-file-private-paths"],
               cwd=ROOT,
               capture_output=True,
               encoding="utf-8",
           )
           self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
   ```

The command checks the repository in which it is run. It lists, as `<file>:<line>: <kind>: <text>`,
each absolute path in a file of any kind and each note link in a Markdown file, a file whose name
ends in `.md`, `.markdown`, `.mdx` or `.mdc` in any letter case, and exits 1 when it lists any, and
2 with `Error: <message>` on stderr when it cannot check: the identifier is not given once, the
directory lies in no git repository, `foundations/invariants.md` or the invariant is not there, the
sentence names a file git does not track, or a tracked file is not UTF-8 text (a file that starts
with a UTF-16 byte order mark is read as UTF-16, as `private_paths_check.py` reads it, and a file
with a NUL byte near its start is counted as binary and not read). The test runs the
command and does not import its functions: the command keeps its path, its argument, the meaning of
the backticked texts of the sentence and its exit codes (the surface `tracked-private-paths-command`
of the-way's part map), and its functions are not promised. A product that does not write the
invariant and the test has no such check, and nothing in the product says so.

## Run the one command in CI

The installer writes no CI file. It does not know the product's host, language or environment, and a
file it wrote would be overwritten at each move of the pin, or the installer would have to stop
managing it once the product edited it. The product writes its own CI file by this description, so
that its one command of tests (WAY-16) runs on every merge request, on every system on which the
product runs, and a red result shows before the merge. `.github/workflows/tests.yml` in the-way is
the-way's own file for GitHub; it checks out the-way itself, not a product with a submodule, and is
no file to copy.

The CI file of a product:

1. Runs on every merge request into the product's main branch, on the code of the request and with
   no secret of the product but the one item 3 allows, so that a request from outside cannot read
   one (on GitHub, the event `pull_request`, never `pull_request_target`).
2. Runs the product's one command of tests, the one its `AGENTS.md` names, and no other checking
   command beside it.
3. Has `.the-way` at the commit the product's gitlink records, never at the latest the-way (WAY-34):
   it checks the product out with its submodules (on GitHub, `submodules: true`) and never moves the
   submodule to a branch of the-way. Where the URL in `.gitmodules` needs a credential, the job
   holds one that can only read: it is the one secret the job may hold, and where the host gives a
   request from outside no secret, such a request cannot then be checked.
4. Has the Python that `.the-way/.python-version` declares, on which the-way's scripts run (WAY-89).
5. Fetches the whole history of the request's branch and of the main branch, and makes
   `refs/remotes/origin/HEAD` name the main branch. `foundation_check.py` compares the foundation
   with the commit the branch left the main branch from, which `git merge-base HEAD <main branch>`
   gives, taking the main branch from `origin/HEAD`. With a shallow history, or with no
   `origin/HEAD`, it has nothing to compare with, skips the comparison and lists that it did, and
   the run passes without it. On GitHub: `fetch-depth: 0` on the checkout, then
   `git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/<main branch>`.
6. Runs on every system on which the product runs, one job for each, because the result of the run
   is the final gate of the product's task cycle (`task-cycle/skill/SKILL.md`, step 10, WAY-160): an
   error that shows only on a system the CI file leaves out is then checked by no one, since the
   cycle runs the command on its own system only where CI gives no result.

The result of each job is a required check. Set each in the branch rules of the main branch as
required before a merge, with the repository's owner allowed to bypass. A check that only shows lets
a red request be merged by oversight; the bypass lets the owner merge while the CI itself is broken.
Give each job a name that stays: the rule names the check.

## Moving the pin

A later version of the process enters the product only when the product moves its pin (WAY-34).
The move is one commit, made when a task of the product needs a change of the process, or in a
step of its own that takes several changes of the-way at once, or one change where the human wants
it. In a task cycle the move is the task branch's first commit, made before the cycle chooses its
route, so the whole cycle works under the new commit (step 2 of `task-cycle/skill/SKILL.md`). It
takes one command, run from a checkout of the-way at the commit the product is to use, once that
commit is published where the URL in `.gitmodules` reaches it:

```text
python -B <the-way>/installation/install.py <product-repository>
python -B <the-way>/installation/install.py <product-repository> --apply
```

The first prints what the move changes, and says when the commit is older than the pin; the second
prints it again and asks for `y`. The URL is that checkout's `origin` unless `--url` names another;
it must be the one `.gitmodules` holds. The installer stops before writing when `.the-way` holds
uncommitted changes to files git tracks, and names them; it warns about files git does not track
there, which the move keeps. It checks that the commit can be fetched from that URL, checks it out
in `.the-way` and stages the gitlink. It rewrites what it owns to match the new commit: its block in
`AGENTS.md`, where the block stands, the skill entry points in both tool directories and the agent
type definitions in `.claude/agents/`. It
creates the entry points of skills the commit adds and deletes those of skills the commit no longer
has, and deletes the definition of an agent type the commit no longer has. An entry point is its own, whatever commit wrote it, when its header names the skill of its
directory, its description ends with "Use this product's pinned the-way commit." and it points to
`.the-way`. A definition is its own, whatever commit wrote it, when it is a regular UTF-8 file
`.claude/agents/the-way-<words>.md` whose header names the type of its file name and whose description ends with
"Dispatched only by the task cycle of the-way." It leaves the foundation
files, root `CLAUDE.md` and every other file, every other file of `.claude/agents/` included, as
they are, and stops before writing on a file at an entry point's or a definition's path that is not
its own. Commit the gitlink together with everything the installer
rewrote; where nothing reads differently at the new commit, the gitlink is the only change. The
block and the entry points are generated: an edit by hand is lost at the next move. Only when
moving from an older pin that installed `.claude/rules/the-way.md`, remove that old rule; the
installer neither writes nor deletes it.

Moving the pin changes the product's test command: `foundation_check.py`, and every other script
of the-way that command runs, now comes from the new commit and may judge the same files
differently. Run the product's tests with the new pin and name the result in the request. A
foundation in the form of an earlier the-way is brought to the current form with
`python -B .the-way/elements/common/migrate_foundation.py`.

## Existing files and incomplete setup

An existing foundation file is preserved byte for byte. A file at an entry point's path is
rewritten when it is the installer's own entry point and stops the run otherwise; a file at a
definition's path in `.claude/agents/` is treated the same way, and so is a directory, a symlink or
a file that is not UTF-8 text there, or a `.claude` or `.claude/agents` that is a symlink or not a
directory. A Windows junction, which Git does not carry to a clone and which looks like a directory,
counts as a symlink wherever the installer checks for one: a junction on the path of a file it
writes (`.claude`, `.claude/skills`, the folder of an entry point, `.agents/skills`, `foundations`
and the rest) stops the run before anything is written, a junction at `.the-way` stops it, and a
junction at the folder of a skill the commit lacks, or at the path of an agent type's file, is not
followed, so nothing is deleted through it. A file at an entry point's path or a definition's path
that holds the installer's text with CRLF line endings instead of LF, as a checkout with
`core.autocrlf=true` writes it, is kept as it is and shows no difference; a file whose text differs
in anything other than those line endings is rewritten with LF.
An existing `AGENTS.md` without the markers gets the block appended after a blank line, and an
existing `.gitignore` without the exact line `.runs/` gets that line appended on a line of its own;
the existing content of both stays byte for byte, and the added lines use the file's own line
ending. An `AGENTS.md` that holds the same block, or a `.gitignore` that holds the line, is left
unchanged; one that holds a different block gets it rewritten where it stands, in the file's own
line ending. The run stops when `AGENTS.md` holds only one of the markers or two blocks, and when
either file is not a regular UTF-8 file. It also stops when Git ignores
`.the-way` while the submodule is still to be added, since `git submodule add` refuses an ignored
path. Every refusal happens before
anything is written. The plan, shown both in the preview and before the `--apply` confirmation, warns when Git
ignores a path the installer writes — through `.gitignore` or any other ignore source Git applies —
since such a file cannot be committed and other clones and cloud sessions never get it; it warns
when an `AGENTS.override.md` at the root would hide `AGENTS.md` from Codex, and when `AGENTS.md`
would exceed the 32 KiB Codex reads. It also warns when an existing root `CLAUDE.md` has no
effective `@AGENTS.md` import: add the import by hand so Claude Code receives the shared
instructions. A mention inside a Markdown code span or fenced code block does not count as an
import, nor does an import followed immediately by punctuation. A warning does not stop the run.
An existing `CLAUDE.md` must be a regular UTF-8 file; otherwise the run stops before writing.
An existing `.the-way` pin to another commit is moved, as "Moving the pin" gives; a `.the-way`
checkout that differs from its gitlink stops the run. The installer never changes an
existing product entry to make it fit a template. Before adding a new submodule, an existing
`.gitmodules` must be tracked and clean; Git then adds the new section without replacing its
other sections.

An empty map has no parts to claim the product's tracked files, so
`elements/common/foundation_check.py`, and with it the product's tests, reports each of them as
claimed by no part until the product writes its first parts with `the-way-update-part-map`. The
installer does not treat that report as a successful product check, and the product guidance tells
the agent the report is expected and which skill writes the first map.

After a fresh clone, run `git submodule update --init -- .the-way` before using the skills or
scripts. A cloud session must have read access to the Git URL in `.gitmodules`. If it cannot
fetch the pinned commit, the project skills and the guidance instruct the agent to stop rather than
use a personal copy of the-way.

## Check the installer

```text
python -B gate/run_tests.py installation
```

The tests use temporary Git repositories to check the preview, refusal, exact gitlink, repeated
run, preservation of existing files, a conflicting wrapper in either skill directory, entry points
and guidance without a commit, guidance naming only scripts and README sections the pinned commit holds, the root `AGENTS.md` of
a fresh installation drawing no warning of `instruction-files/check_instructions.py`, a moved
pin — the gitlink alone where nothing else reads differently, and otherwise the block rewritten in
place, every entry point rewritten, one created for an added skill and one deleted for a removed
skill, with the product's own skill kept —, a preview of a move that changes nothing, a move
refused for uncommitted changes in `.the-way` or for a commit its URL does not reach, a move back
named as older than the pin, its own entry point rewritten and a file lacking a mark of one kept,
an entry point or a definition with the installer's text in CRLF kept with no diff, not rewritten and
answered with "Already installed; no changes", a CRLF file with a real change replaced with that change
alone and written with LF, the Codex limit counted on a rewritten `AGENTS.md`, each case of
`AGENTS.md` and `.gitignore` above — created, appended with the lines the preview shows, kept,
rewritten in place, or refused as a directory, as non-UTF-8 text or for its markers — the refusal
of an ignored `.the-way`, the four warnings, creation and preservation of root `CLAUDE.md`, effective import detection,
the absence of a generated Claude rule, the empty files in the current form with the foundation
check's report on them, the `maintain-styleguide` entry points and the foundation check the block
names, the `maintain-coding-guidelines` and `maintain-testing-guidelines` entry points and the refusal of a conflicting file, a
directory or a non-UTF-8 file at their path in either skill directory, the agent type definitions
(shown by the plan, written unchanged, an own definition of an earlier commit rewritten, the product's
other files of `.claude/agents/` kept, the definition of a type the commit lacks deleted and no other,
a moved pin rewriting one and deleting another, and the refusal, before anything is written, of a
file that is not the installer's, a directory, a symlink, a non-UTF-8 file and a `.claude` or
`.claude/agents` that is a symlink or a file), the refusal of a Windows junction on the path of a
file it writes, at `.the-way`, and the deletion it does not make through a junction at the folder of
a stale entry point (these run only on Windows, which makes the junctions), and initialization in a
fresh checkout.
A symlinked `AGENTS.md` or `.gitignore` is refused by the same check as a directory but is not
tested, since creating a symlink needs extra rights on Windows. They
install this checkout's committed `HEAD`, so uncommitted changes to skills, templates or scripts
are not exercised until they are committed.
