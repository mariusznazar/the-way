"""The rows of the task's *Settlements to record* that a slice's handoff names, and the lines that
carry them (WAY-148, WAY-344).

Usage, from the root of the repository:

    python -B task-cycle/handoff_rows_check.py HANDOFF TASK PLAN [--fix]

HANDOFF is the handoff of a slice's executor or of a slice's reviewer. A copied section runs from a
line that opens with `### Slice ` to the line before the first of these: the block's marker line,
the next heading of level 1 to 3, the end of the file. A handoff that carries the sections of
several slices, as the handoff of a reviewer of a group of slices does, holds one such section for
each line that opens with `### Slice `, and each is read with the block under it. TASK is the
frozen task; its table under the heading `## Settlements to record` gives each row by the number of
its cell `#` and the text of its cell *Settlement*, the columns found by their names. PLAN is the
plan of the cycle's record; of its table under the heading `## Foundation entries` the script reads
the column `From`, found by its name, and row <n> of that table is its <n>-th row under its header.
In either table a pipe written with a backslash before it, `\\|`, is text of its cell, read as
`|`, and divides no cells.

A row number is every number in the copied section that stands after the word `row` or `rows`, in
any case of its letters, save as the next paragraph gives: the first number after the word and each
further number joined to it by `,`, `and`, `or` or `·`, or a range `<first>-<last>` or
`<first>–<last>` with no space, a range giving each number from its first to its last. A number
counts only where the task's table holds a row with that number.

A number after `row` or `rows` that follows the name of another table of the plan, `Foundation
entries`, `Coverage` or `Choices`, written with these capitals, plain or marked with `*`, and broken
over lines or not, with or without a comma between, names a row of that table, and so does each
number joined to it as above. After `Coverage` or `Choices` it does not count. After `Foundation entries`
it counts as the rows of *Settlements to record* that the cell `From` of that row of the plan's
table names, read by the rule of the paragraph above, a number there that follows the name of a
table of the plan counting as none, and as no row where the cell names none. A row that the plan's
table does not hold counts as no row and changes no exit code; for each such number the script
prints on stdout, above whatever else it prints, a line
`Warning: PLAN holds no row <n> in the table under `## Foundation entries``.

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
wrong, a file that cannot be read as UTF-8, a handoff with no copied section, a task without the
heading, the table or one of its two columns, and a plan without the heading, the table or the
column `From`, whether or not a section refers to the plan's table, the message naming the file and
the field. With --fix the script writes, in each section, the marker line where it lacks it and the
missing lines after the last list item of the block, in the order of their numbers, and changes
nothing else of the file; without --fix it writes nothing.
Its output is UTF-8.

Standard library only.
"""

from __future__ import annotations

import re
import sys
from collections.abc import Iterator
from itertools import chain
from pathlib import Path

MARKER = "Rows of the task's *Settlements to record* that the section above names:"
SLICE_OPENING = "### Slice "
TASK_HEADING = "## Settlements to record"
NUMBER_COLUMN = "#"
TEXT_COLUMN = "Settlement"
PLAN_HEADING = "## Foundation entries"
SOURCE_COLUMN = "From"
ENTRIES_TABLE = "Foundation entries"
TABLE_NAMES = r"Foundation\s+entries|Coverage|Choices"
DELIMITER_ROW = re.compile(r"[\s|:-]*-[\s|:-]*")
HEADING = re.compile(r"#{1,3} ")
NUMBER_TEXT = r"\d+(?:[-–]\d+)?"
JOINER = r"(?:\s*,\s*|\s+and\s+|\s+or\s+|\s*·\s*)"
ROW_NAMES = re.compile(
    rf"(?:\b(?P<table>{TABLE_NAMES})\**(?:\s*,\s*|\s+))?"
    rf"\b(?i:(?:row|rows)\s+(?P<numbers>{NUMBER_TEXT}(?:{JOINER}{NUMBER_TEXT})*))"
)
NUMBER = re.compile(NUMBER_TEXT)
CELL_NUMBER = re.compile(r"\d+")
BLOCK_LINE = re.compile(r"- row (\d+) — (.*)")
OUTER_PIPES = re.compile(r"^\|+|(?<!\\)\|+$")
CELL_DIVIDER = re.compile(r"(?<!\\)\|")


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


def arguments_of(arguments: list[str]) -> tuple[Path, Path, Path, bool]:
    """The handoff, the task, the plan and whether --fix is given; any other call is wrong."""
    flags = [argument for argument in arguments if argument.startswith("-")]
    names = [argument for argument in arguments if not argument.startswith("-")]
    if flags not in ([], ["--fix"]) or len(names) != 3:
        raise CheckError("give the handoff, the task and the plan, and --fix once at most")
    return Path(names[0]), Path(names[1]), Path(names[2]), bool(flags)


def cells(row: str) -> list[str]:
    """The cells of a line of a Markdown table, stripped, a pipe with a backslash before it read as
    a pipe of its cell's text."""
    parts = CELL_DIVIDER.split(OUTER_PIPES.sub("", row.strip()))
    return [part.replace("\\|", "|").strip() for part in parts]


def table_rows(lines: list[str], heading: int) -> list[str]:
    """The lines of the first table under the heading, from its first line to its last."""
    rows: list[str] = []
    for line in lines[heading + 1 :]:
        if line.strip().startswith("|"):
            rows.append(line.strip())
        elif rows or HEADING.match(line):
            break
    return rows


def table_under(text: str, name: str, heading: str, columns: tuple[str, ...]) -> list[str]:
    """The lines of the first table under the heading, its header holding each of the columns."""
    lines = text.split("\n")
    headings = [index for index, line in enumerate(lines) if line.strip() == heading]
    if not headings:
        raise CheckError(f"{name} holds no heading `{heading}`")
    rows = table_rows(lines, headings[0])
    if not rows:
        raise CheckError(f"{name} holds no table under `{heading}`")
    for column in columns:
        if column not in cells(rows[0]):
            raise CheckError(f"{name}: the table under `{heading}` has no column `{column}`")
    return rows


def settlements(task: str, name: str) -> dict[int, str]:
    """Each row of the table under the task's heading, by its number, with its normal text."""
    rows = table_under(task, name, TASK_HEADING, (NUMBER_COLUMN, TEXT_COLUMN))
    header = cells(rows[0])
    number_at, text_at = header.index(NUMBER_COLUMN), header.index(TEXT_COLUMN)
    table: dict[int, str] = {}
    for row in rows[1:]:
        values = cells(row)
        if len(values) > max(number_at, text_at) and CELL_NUMBER.fullmatch(values[number_at]):
            table.setdefault(int(values[number_at]), normal(values[text_at]))
    return table


def entry_sources(plan: str, name: str) -> list[str]:
    """The cell `From` of each row under the header of the table under the plan's heading, in the
    order of the rows."""
    rows = table_under(plan, name, PLAN_HEADING, (SOURCE_COLUMN,))
    source_at = cells(rows[0]).index(SOURCE_COLUMN)
    below = rows[1:]
    if below and DELIMITER_ROW.fullmatch(below[0]):
        below = below[1:]
    return ["".join(cells(row)[source_at : source_at + 1]) for row in below]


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


def row_references(text: str) -> Iterator[tuple[str | None, list[range]]]:
    """Each group of numbers after `row` or `rows`, as spans, with the name of the table of the plan
    that it follows, none where it follows no such name."""
    for found in ROW_NAMES.finditer(text):
        spans = []
        for item in NUMBER.finditer(found["numbers"]):
            low, _, high = item.group(0).replace("–", "-").partition("-")
            spans.append(range(int(low), int(high or low) + 1))
        yield (normal(found["table"]) if found["table"] else None), spans


def own_rows(text: str, table: dict[int, str]) -> set[int]:
    """The rows of the task's table that the text names with no name of a table of the plan before
    the word `row` or `rows`."""
    named: set[int] = set()
    for plan_table, spans in row_references(text):
        if plan_table is None:
            named.update(number for number in table if any(number in span for span in spans))
    return named


def entry_rows(
    section: str, sources: list[str], table: dict[int, str]
) -> tuple[set[int], set[int]]:
    """For the rows of the plan's table of entries that the section names: the rows of the task's
    table that their cells `From` name, and the numbers of the rows that the plan's table lacks."""
    named: set[int] = set()
    lacked: set[int] = set()
    for plan_table, spans in row_references(section):
        if plan_table != ENTRIES_TABLE:
            continue
        for number in chain.from_iterable(spans):
            if 1 <= number <= len(sources):
                named |= own_rows(sources[number - 1], table)
            else:
                lacked.add(number)
    return named, lacked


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
    lines: list[str], start: int, end: int, table: dict[int, str], sources: list[str]
) -> tuple[int | None, list[str], set[int]]:
    """The index of the marker line under a copied section, none where it lacks it, the lines that
    the section's block lacks, and the rows of the plan's table of entries that the section names and
    the plan lacks."""
    marker = end if end < len(lines) and lines[end].strip() == MARKER else None
    section = "\n".join(lines[start:end])
    through_entries, lacked = entry_rows(section, sources, table)
    named = sorted(own_rows(section, table) | through_entries)
    block = [] if marker is None else lines[marker + 1 : block_end(lines, marker + 1)]
    return marker, missing_lines(named, table, block), lacked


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


def warnings(plan: Path, lacked: set[int]) -> str:
    """The line printed for each row of the plan's table of entries that a section names and the
    plan lacks, in the order of their numbers."""
    return "".join(
        f"Warning: {plan} holds no row {number} in the table under `{PLAN_HEADING}`\n"
        for number in sorted(lacked)
    )


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        handoff_path, task_path, plan_path, fix = arguments_of(arguments)
        table = settlements(read_text(task_path), str(task_path))
        sources = entry_sources(read_text(plan_path), str(plan_path))
        raw = read_text(handoff_path)
        bom = "﻿" if raw.startswith("﻿") else ""
        eol = "\r" if "\r\n" in raw else ""
        lines = raw[len(bom) :].split("\n")
        sections = copied_sections(lines, str(handoff_path))
        found = [
            (start, end, *section_lacks(lines, start, end, table, sources))
            for start, end in sections
        ]
        sys.stdout.write(warnings(plan_path, set().union(*(lacked for *_, lacked in found))))
        lacking = [(start, end, marker, added) for start, end, marker, added, _ in found if added]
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
