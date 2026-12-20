"""The size of each slice of a task's plan — how much its agent has to read and how many files it
changes — and which slices are too large for one agent (WAY-136). It measures a plan after the
cycle selects planning; it does not decide whether a change fits the one-author route. That
judgment comes from the task document, also after a reviewed spec, without a preliminary plan.

Usage:

    python -B task-cycle/slice_size.py PLAN [--root DIR]

PLAN is a plan in the form `task-cycle/plan/SKILL.md` gives: each slice under a heading
`### Slice <id> — <goal>`, with a field `- **Change:**` naming the files the slice changes or
creates and a field `- **Read:**` naming the files its agent reads, each path in backticks, the
fields' lines continued on lines indented below them, and `none` for an empty field. A path in
*Read* may end in `:<first>-<last>` to count only those lines of the file. Paths are relative to
DIR, the repository the plan is for, which defaults to the current directory. A path of *Change*
that names nothing under DIR is a file the slice creates, with nothing to read. A path pattern in
*Change* counts as one file and is not expanded against files under DIR.

A slice reads every file of *Read* and every file of *Change* that exists, each counted once. A file
of *Change* that *Read* names by ranges counts the lines those ranges name where it is a file of the
foundation, one under `foundations/` of DIR: the five files that the part map lists there as the
files of its parts and WAY-04 names as the foundation's elements — the decision log, the
invariants, the glossary, the environment facts and the part map — which a slice changes entry by
entry and reads by the ranges of its entries. A file of *Change* that is no file of the foundation
counts whole, as its agent reads it, whatever ranges of it *Read* names within its lines, with one
exception: a slice too large only because one file of *Change* counts whole — one that would fit
were that file counted by the ranges *Read* names of it — is reported `fits by ranges of <file>`,
the first such file in *Change*, instead of `too large`; its agent changes that file by search, and
the characters and tokens of its row are those with that file counted by its ranges. A slice over
the limit of files, or one that no single file counted by ranges brings under the limit of
reading, stays `too large`. Any other file counts whole where either field names it whole,
otherwise the lines its ranges name; a file that *Read* names whole counts whole, whatever ranges
of it *Read* names beside within its lines. Its size to read is the number of characters of that
text, and its tokens are estimated from them as the source below gives, never counted by a
tokenizer: the estimate is rough, and how many steps an agent takes is not in it. A
slice is too large when its estimated tokens exceed READ_LIMIT_TOKENS or it changes more than
CHANGE_LIMIT files. A slice with neither field, a path that leaves DIR or names something other than
a file there — in *Read*, anything but an existing file — or a range in *Change* leaves the slice
unchecked: its size is not known. A range in *Read* beyond its file does so too, also where the
file counts whole. It is named in the verdict at the first measure of the slice, not only where a
measure by ranges reaches it; a slice over the limit of files stays `too large`, with that range
among its reasons.

The limits are corrected as cycles bring data:

- CHARACTERS_PER_TOKEN comes from
  https://platform.claude.com/docs/en/about-claude/models/overview.md, read on 2026-10-10: its
  note on the context window says "1M tokens is roughly 555k words or 2.5M Unicode characters on
  the current tokenizer".
- READ_LIMIT_TOKENS is 150 000 tokens. It was measured on the slices of one game product: of its
  220 slices, 20 (9%) would reach that limit, and those 20 took 25% of the input tokens of all its
  executors; 5 of its 10 long runs of executors are among them. Slices with a planned reading of
  150 000 to 250 000 tokens ended with more than 100 model calls in 23 to 29% of cases, those under
  150 000 tokens in 3 to 4%. Slices above 150 000 tokens used about 21 000 input tokens per changed
  line, against 13 000 to 16 000 for slices reading 50 000 to 150 000 tokens.
- CHANGE_LIMIT is a starting value with no source.

The report is Markdown, printed: a row for each slice with the files it changes, the characters
and estimated tokens it reads, its verdict — `fits`, `fits by ranges of <file>`, `too large` or
`unchecked` — and why. Exit code: 0 when every slice fits, by ranges of a file or not; 1 when a
slice is too large or unchecked; 2 with `Error: <message>` on stderr when the plan cannot be read,
holds no slice, names two slices alike, or holds a heading `### Slice` in another form.

Standard library only.
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

CHARACTERS_PER_TOKEN = 2.5
READ_LIMIT_TOKENS = 150_000
CHANGE_LIMIT = 10
FOUNDATION_DIRECTORY = "foundations"

SLICE_HEADING = re.compile(r"### Slice (\S+?)(?:\s+—.*)?\s*")
SLICE_START = re.compile(r"###\s+Slice\b")
FIELD = re.compile(r"- \*\*(Change|Read):\*\*(.*)")
OTHER_FIELD = re.compile(r"- \*\*[^*]+:\*\*")
PATH = re.compile(r"`([^`]+)`")
RANGE = re.compile(r"(.+):(\d+)-(\d+)")


class SliceSizeError(Exception):
    """The plan cannot be read as a plan."""


@dataclass
class Slice:
    ident: str
    change: list[str] = field(default_factory=list)
    read: list[str] = field(default_factory=list)
    fields: set[str] = field(default_factory=set)


@dataclass
class Size:
    ident: str
    changed: int
    characters: int | None
    problems: list[str]
    ranged: str | None = None  # the file of *Change* counted by its ranges for the slice to fit
    whole_tokens: int | None = None  # the tokens of the reading with every file counted whole

    @property
    def tokens(self) -> int | None:
        if self.characters is None:
            return None
        return math.ceil(self.characters / CHARACTERS_PER_TOKEN)

    @property
    def verdict(self) -> tuple[str, list[str]]:
        reasons = []
        if self.changed > CHANGE_LIMIT:
            reasons.append(f"changes {self.changed} files, more than {CHANGE_LIMIT}")
        if self.tokens is not None and self.tokens > READ_LIMIT_TOKENS:
            reasons.append(f"reads about {self.tokens} tokens, more than {READ_LIMIT_TOKENS}")
        if reasons:
            return "too large", reasons + self.problems
        if self.problems:
            return "unchecked", self.problems
        if self.ranged is not None:
            return f"fits by ranges of {self.ranged}", [
                f"counted whole it reads about {self.whole_tokens} tokens, "
                f"more than {READ_LIMIT_TOKENS}"
            ]
        return "fits", []


def parse_plan(text: str) -> list[Slice]:
    slices: list[Slice] = []
    current: Slice | None = None
    target: list[str] | None = None
    for line in text.splitlines():
        heading = SLICE_HEADING.fullmatch(line)
        if heading:
            current = Slice(heading.group(1))
            slices.append(current)
            target = None
            continue
        if SLICE_START.match(line):
            raise SliceSizeError(f"a slice heading is not `### Slice <id> — <goal>`: {line}")
        if line.startswith("#"):
            current = target = None
            continue
        if current is None:
            continue
        found = FIELD.fullmatch(line)
        if found:
            target = current.change if found.group(1) == "Change" else current.read
            current.fields.add(found.group(1))
            target.extend(paths(found.group(2)))
        elif target is not None and line.startswith("  ") and not OTHER_FIELD.match(line.strip()):
            target.extend(paths(line))
        else:
            target = None
    if not slices:
        raise SliceSizeError("the plan holds no heading `### Slice <id>`")
    seen = set()
    for item in slices:
        if item.ident in seen:
            raise SliceSizeError(f"two slices are named {item.ident}")
        seen.add(item.ident)
    return slices


def paths(text: str) -> list[str]:
    return [path for path in PATH.findall(text) if path != "none"]


def locate(root: Path, written: str) -> Path | None:
    """The file a path of the plan names under the root, or None where it names none there."""
    candidate = (root / written).resolve()
    if not candidate.is_relative_to(root) or not candidate.is_file():
        return None
    return candidate


def measure(item: Slice, root: Path, ranged: frozenset[Path] = frozenset()) -> Size:
    """The size of a slice; a file of RANGED that is no file of the foundation is counted by the
    ranges *Read* names of it, as a file of the foundation is."""
    problems: list[str] = []
    if not item.fields:
        problems.append("the slice has neither *Change* nor *Read*")
    whole: set[Path] = set()
    ranges: dict[Path, list[tuple[int, int, str]]] = {}
    existing: list[Path] = []
    changed = dict.fromkeys(item.change)
    for written in changed:
        found = locate(root, written)
        if RANGE.fullmatch(written):
            problems.append(f"`{written}` in *Change* names a range, not a file")
        elif found is not None:
            existing.append(found)
        elif (root / written).resolve().is_relative_to(root) and not (root / written).exists():
            continue  # a file the slice creates has nothing to read
        else:
            problems.append(f"`{written}` names no file under the root")
    for written in dict.fromkeys(item.read):
        span = RANGE.fullmatch(written)
        name = span.group(1) if span else written
        found = locate(root, name)
        if found is None:
            problems.append(f"`{written}` names no file under the root")
        elif span:
            first, last = int(span.group(2)), int(span.group(3))
            if first < 1 or last < first:
                problems.append(f"`{written}` names no range of lines")
            else:
                ranges.setdefault(found, []).append((first, last, written))
        else:
            whole.add(found)
    for found in existing:
        by_ranges = found.relative_to(root).parts[0] == FOUNDATION_DIRECTORY or found in ranged
        if found not in ranges or not by_ranges:
            whole.add(found)
    characters = 0
    for path in whole:
        characters += len(path.read_text(encoding="utf-8", errors="replace"))
    for path, spans in ranges.items():
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        counted: set[int] = set()
        for first, last, written in spans:
            if last > len(lines):
                problems.append(f"`{written}` goes beyond the file's {len(lines)} lines")
                continue
            counted.update(range(first - 1, last))
        if path not in whole:
            characters += sum(len(lines[index]) for index in counted)
    return Size(item.ident, len(changed), None if problems else characters, problems)


def fitted_by_ranges(item: Slice, root: Path, size: Size) -> Size:
    """The size of a slice that is too large only by its reading, as it is where the first file of
    *Change* whose ranges *Read* names and whose counting by them brings the reading under the
    limit is counted by those ranges; the size as it stands where there is no such file."""
    if size.problems or size.changed > CHANGE_LIMIT or size.tokens <= READ_LIMIT_TOKENS:
        return size
    for written in dict.fromkeys(item.change):
        found = locate(root, written)
        if found is None:
            continue
        trial = measure(item, root, frozenset({found}))
        # The first measure's checks leave a trial no problems of its own; one that has them has
        # no size to compare and is skipped.
        if trial.problems:
            continue
        if trial.characters < size.characters and trial.tokens <= READ_LIMIT_TOKENS:
            return Size(trial.ident, trial.changed, trial.characters, [], written, size.tokens)
    return size


def report(sizes: list[Size]) -> str:
    lines = [
        "# Slice sizes",
        "",
        f"Too large: more than {READ_LIMIT_TOKENS} estimated tokens to read at "
        f"{CHARACTERS_PER_TOKEN} characters a token, or more than {CHANGE_LIMIT} files to change.",
        "",
        "| Slice | Files to change | Characters to read | Estimated tokens | Verdict | Why |",
        "|---|---|---|---|---|---|",
    ]
    for size in sizes:
        verdict, reasons = size.verdict
        characters = "unknown" if size.characters is None else str(size.characters)
        tokens = "unknown" if size.tokens is None else str(size.tokens)
        lines.append(
            f"| {size.ident} | {size.changed} | {characters} | {tokens} | {verdict} | "
            f"{'; '.join(reasons) or '—'} |"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("plan", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)
    try:
        try:
            text = args.plan.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise SliceSizeError(f"cannot read {args.plan}: {error}") from error
        root = args.root.resolve()
        if not root.is_dir():
            raise SliceSizeError(f"{args.root} is not a directory")
        sizes = [fitted_by_ranges(item, root, measure(item, root)) for item in parse_plan(text)]
    except SliceSizeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(report(sizes))
    return 0 if all(size.verdict[0].startswith("fits") for size in sizes) else 1


if __name__ == "__main__":
    sys.exit(main())
