"""The rows of the task's *Settlements to record* that a slice's handoff names, and the lines that
carry them (WAY-148, WAY-344).

Usage, from the root of the repository:

    python -B task-cycle/handoff_rows_check.py HANDOFF TASK [--fix]

HANDOFF is the handoff of a slice's executor or of a slice's reviewer. A copied section runs from a
line that opens with `### Slice ` to the line before the first of these: the block's marker line,
the next heading of level 1 to 3, the end of the file. A handoff that carries the sections of
several slices, as the handoff of a reviewer of a group of slices does, holds one such section for
each line that opens with `### Slice `, and each is read with the block under it. TASK is the
frozen task; its table under the heading `## Settlements to record` gives each row by the number of
its cell `#` and the text of its cell *Settlement*, the columns found by their names.

A row number is every number in the copied section that stands after the word `row` or `rows`, in
any case of its letters: the first number after the word and each further number joined to it by
`,`, `and`, `or` or `·`, or a range `<first>-<last>` or `<first>–<last>` with no space, a range
giving each number from its first to its last. A number counts only where the table holds a row
with that number.

The block stands right under the copied section: the marker line
`Rows of the task's *Settlements to record* that the section above names:` and under it one list
item for each number, `- row <n> — <the text of that row's cell Settlement>`, with ` — <identifier>`
after the words where the entry stands. The block ends at the first line under the marker that is
neither a list item, indented or not, nor blank, so text written under it is no part of it. A line
counts for row <n> where its text after `- row <n> — ` begins with the cell's words, every run of
whitespace taken as one space; what follows them is not checked, so the script never checks an
identifier.

Exit code: 0 where every number has its line, and after --fix once the lines are written; 1 where
one or more lack it, printing on stdout the marker line where the section lacks it and each missing
line, ready to paste, each section that lacks lines under a line `Under "<its opening line>":`
where the handoff holds more than one; 2 with `Error: <message>` on stderr for a call that is
wrong, a file that cannot be read as UTF-8, a handoff with no copied section, and a task without
the heading, the table or one of its two columns, the message naming the file and the field. With
--fix the script writes, in each section, the marker line where it lacks it and the missing lines
after the last list item of the block, in the order of their numbers, and changes nothing else of
the file; without --fix it writes nothing.
Its output is UTF-8.

Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MARKER = "Rows of the task's *Settlements to record* that the section above names:"
SLICE_OPENING = "### Slice "
TASK_HEADING = "## Settlements to record"
NUMBER_COLUMN = "#"
TEXT_COLUMN = "Settlement"
HEADING = re.compile(r"#{1,3} ")
NUMBER_TEXT = r"\d+(?:[-–]\d+)?"
JOINER = r"(?:\s*,\s*|\s+and\s+|\s+or\s+|\s*·\s*)"
ROW_NAMES = re.compile(
    rf"\b(?:row|rows)\s+({NUMBER_TEXT}(?:{JOINER}{NUMBER_TEXT})*)", re.IGNORECASE
)
NUMBER = re.compile(NUMBER_TEXT)
CELL_NUMBER = re.compile(r"\d+")
BLOCK_LINE = re.compile(r"- row (\d+) — (.*)")


class CheckError(Exception):
    """A call that is wrong, or a file the check cannot read as it reads it."""


def read_text(path: Path) -> str:
    """The text of a file as UTF-8, with its line ends as they stand."""
    try:
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise CheckError(f"cannot read {path}: {error}") from error


def normal(text: str) -> str:
    """The text with every run of whitespace taken as one space."""
    return " ".join(text.split())


def arguments_of(arguments: list[str]) -> tuple[Path, Path, bool]:
    """The handoff, the task and whether --fix is given; any other call is wrong."""
    flags = [argument for argument in arguments if argument.startswith("-")]
    names = [argument for argument in arguments if not argument.startswith("-")]
    if flags not in ([], ["--fix"]) or len(names) != 2:
        raise CheckError("give the handoff and the task, and --fix once at most")
    return Path(names[0]), Path(names[1]), bool(flags)


def cells(row: str) -> list[str]:
    """The cells of a line of a Markdown table, stripped."""
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def table_rows(lines: list[str], heading: int) -> list[str]:
    """The lines of the first table under the heading, from its first line to its last."""
    rows: list[str] = []
    for line in lines[heading + 1 :]:
        if line.strip().startswith("|"):
            rows.append(line.strip())
        elif rows or HEADING.match(line):
            break
    return rows


def settlements(task: str, name: str) -> dict[int, str]:
    """Each row of the table under the task's heading, by its number, with its normal text."""
    lines = task.split("\n")
    headings = [index for index, line in enumerate(lines) if line.strip() == TASK_HEADING]
    if not headings:
        raise CheckError(f"{name} holds no heading `{TASK_HEADING}`")
    rows = table_rows(lines, headings[0])
    if not rows:
        raise CheckError(f"{name} holds no table under `{TASK_HEADING}`")
    header = cells(rows[0])
    for column in (NUMBER_COLUMN, TEXT_COLUMN):
        if column not in header:
            raise CheckError(f"{name}: the table under `{TASK_HEADING}` has no column `{column}`")
    number_at, text_at = header.index(NUMBER_COLUMN), header.index(TEXT_COLUMN)
    table: dict[int, str] = {}
    for row in rows[1:]:
        values = cells(row)
        if len(values) > max(number_at, text_at) and CELL_NUMBER.fullmatch(values[number_at]):
            table.setdefault(int(values[number_at]), normal(values[text_at]))
    return table


def section_end(lines: list[str], start: int) -> int:
    """The index of the line that ends the copied section opened at `start`."""
    for index in range(start + 1, len(lines)):
        if lines[index].strip() == MARKER or HEADING.match(lines[index]):
            return index
    return len(lines)


def copied_sections(lines: list[str], name: str) -> list[tuple[int, int]]:
    """The index of each copied section's first line and of the line that ends it."""
    openings = [index for index, line in enumerate(lines) if line.startswith(SLICE_OPENING)]
    if not openings:
        raise CheckError(f"{name} holds no copied section: no line opens with `{SLICE_OPENING}`")
    return [(start, section_end(lines, start)) for start in openings]


def block_end(lines: list[str], first: int) -> int:
    """The index of the first line from `first` that is neither a list item nor blank, or the end of
    the file."""
    for index in range(first, len(lines)):
        if lines[index].strip() and not lines[index].strip().startswith("- "):
            return index
    return len(lines)


def named_rows(section: str, table: dict[int, str]) -> list[int]:
    """The numbers the copied section names after `row` or `rows` that the table holds, in order."""
    named: set[int] = set()
    for found in ROW_NAMES.finditer(section):
        for item in NUMBER.finditer(found.group(1)):
            low, _, high = item.group(0).replace("–", "-").partition("-")
            span = range(int(low), int(high or low) + 1)
            named.update(number for number in table if number in span)
    return sorted(named)


def covers(line: str, number: int, words: str) -> bool:
    """Whether a line of the block is the line of a row: its number and its words at the start."""
    found = BLOCK_LINE.fullmatch(normal(line))
    return found is not None and int(found.group(1)) == number and found.group(2).startswith(words)


def missing_lines(named: list[int], table: dict[int, str], block: list[str]) -> list[str]:
    """The lines to write for the named rows that the block holds no line for."""
    lines = []
    for number in named:
        if not any(covers(line, number, table[number]) for line in block):
            lines.append(f"- row {number} — {table[number]}")
    return lines


def last_filled(lines: list[str], first: int, stop: int) -> int:
    """The index of the last line holding text from `first` to `stop`, or `first` minus one."""
    filled = [index for index in range(first, stop) if lines[index].strip()]
    return filled[-1] if filled else first - 1


def with_missing(
    lines: list[str], start: int, end: int, marker: int | None, added: list[str], eol: str
) -> list[str]:
    """The lines with the missing ones written: under the copied section, with the marker where the
    handoff lacks it, else at the end of the block."""
    if marker is None:
        at = last_filled(lines, start, end) + 1
        new = [eol, MARKER + eol] + [line + eol for line in added]
    else:
        at = last_filled(lines, marker + 1, block_end(lines, marker + 1)) + 1
        new = [line + eol for line in added]
    return lines[:at] + new + lines[at:]


def section_lacks(
    lines: list[str], start: int, end: int, table: dict[int, str]
) -> tuple[int | None, list[str]]:
    """The index of the marker line under a copied section, none where it lacks it, and the lines
    that the section's block lacks."""
    marker = end if end < len(lines) and lines[end].strip() == MARKER else None
    named = named_rows("\n".join(lines[start:end]), table)
    block = [] if marker is None else lines[marker + 1 : block_end(lines, marker + 1)]
    return marker, missing_lines(named, table, block)


def printed(lines: list[str], lacking: list[tuple[int, int | None, list[str]]]) -> str:
    """What the run prints for the sections that lack lines: each section's marker line where it
    lacks it and its missing lines, a line naming the section above them where there are several."""
    several = len([line for line in lines if line.startswith(SLICE_OPENING)]) > 1
    out: list[str] = []
    for start, marker, added in lacking:
        if several:
            out.append(f'Under "{lines[start].strip()}":')
        out += ([MARKER] if marker is None else []) + added
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        handoff_path, task_path, fix = arguments_of(arguments)
        table = settlements(read_text(task_path), str(task_path))
        raw = read_text(handoff_path)
        bom = "﻿" if raw.startswith("﻿") else ""
        eol = "\r" if "\r\n" in raw else ""
        lines = raw[len(bom) :].split("\n")
        sections = copied_sections(lines, str(handoff_path))
        found = [(start, end, *section_lacks(lines, start, end, table)) for start, end in sections]
        lacking = [(start, end, marker, added) for start, end, marker, added in found if added]
        if lacking and fix:
            for start, end, marker, added in reversed(lacking):
                lines = with_missing(lines, start, end, marker, added, eol)
            handoff_path.write_bytes((bom + "\n".join(lines)).encode("utf-8"))
            total = sum(len(added) for _, _, _, added in lacking)
            print(f"wrote {total} missing line(s) to {handoff_path}")
            return 0
    except (CheckError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if not lacking:
        return 0
    shown = [(start, marker, added) for start, _, marker, added in lacking]
    sys.stdout.write(printed(lines, shown))
    return 1


if __name__ == "__main__":
    sys.exit(main())
