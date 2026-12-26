"""The rows of the task's *Settlements to record* and of the plan's *Foundation entries* that a
slice's handoff names, and the lines that carry them (WAY-429, WAY-344).

Usage, from the root of the repository:

    python -B task-cycle/handoff_rows_check.py HANDOFF TASK PLAN [--fix]

HANDOFF is the handoff of a slice's executor or of a slice's reviewer. A copied section runs from a
line that opens with `### Slice ` to the line before the first of these: a block's marker line, the
next heading of level 1 to 3, the end of the file. A handoff that carries the sections of several
slices, as the handoff of a reviewer of a group of slices does, holds one such section for each line
that opens with `### Slice `, and each is read with the blocks under it. TASK is the frozen task; its
table under the heading `## Settlements to record` gives each row by the number of its cell `#` and
the text of its cell *Settlement*, the columns found by their names. PLAN is the plan of the cycle's
record; of its table under the heading `## Foundation entries` the script reads the columns `Entry`
and `From`, found by their names, and row <n> of that table is its <n>-th row under its header. In
either table a pipe written with a backslash before it, `\\|`, is text of its cell, read as `|`, and
divides no cells.

A row number is every number in the copied section that stands after the word `row` or `rows`, in
any case of its letters, save as the next paragraph gives: the first number after the word and each
further number joined to it by `,`, `and`, `or` or `·`, a comma before `and` or `or` included, as in
`1, 2, and 3`. A range `<first>-<last>` or `<first>–<last>`, with spaces around its hyphen or dash
or with none, or written `<first> to <last>` or `<first> through <last>`, gives each number from its
first to its last. A hyphen or dash that opens a line is an item of a list and joins no numbers. A
range whose last number is smaller than its first gives its first number alone, and its passage is
warned of as the next paragraph gives. A number counts only where the task's table holds a row with
that number.

Where the numbers read after `row` or `rows` are followed by one more word or sign and a further
number, the script passes that number over and prints on stdout, above the other output save the
warnings of a row that the plan lacks, a line `Warning: HANDOFF: ...` that quotes the passage and
says to check it and to write by hand the line of each row the script did not read, since --fix does
not write it. A passage after `Coverage` or `Choices` is not warned of. A passage in a cell `From`
of an entry that the section names is warned of the same way, the line opening
`Warning: PLAN row <n>:`. These warnings change no exit code.

A number after `row` or `rows` that follows the name of another table of the plan, `Foundation
entries`, `Coverage` or `Choices`, written with these capitals, plain or marked with `*`, and broken
over lines or not, with or without a comma between, names a row of that table, and so does each
number joined to it as above. After `Coverage` or `Choices` it does not count. After `Foundation
entries` it names that row of the plan's table, which the second block carries, and counts as the
rows of *Settlements to record* that the cell `From` of that row names, read by the rule of the
paragraph above, a number there that follows the name of a table of the plan counting as none. A row
that the plan's table does not hold counts as no row and changes no exit code; for each such number
the script prints on stdout, above whatever else it prints, a line
`Warning: PLAN holds no row <n> in the table under `## Foundation entries``.

Two blocks stand under the copied section, each a marker line and under it one list item for each
row. The first, for the rows of *Settlements to record*:
`Rows of the task's *Settlements to record* that the section above names:` and
`- Settlements to record, row <n> — <the text of that row's cell Settlement>`. The second, for the
rows of the plan's table that the section names, whatever their cells `From` hold:
`Rows of the plan's *Foundation entries* that the section above names:` and
`- Foundation entries, row <n> — <the text of that row's cell Entry>`. After the words of either
line stands ` — <identifier>` of the entry, or ` — no entry`. In the second block the script ends a
line it writes with ` — <identifier>` where the cell `Entry` begins with the identifier of a
decision, capitals and digits, a hyphen and digits, such as `WAY-148`, also after an ordinal `1.` or
`(1)`. A block ends at the first line under its marker that is neither a list item, indented or not,
nor blank, so text written under it is no part of it; the marker line of the other block is read
wherever it stands before the next heading of level 1 to 3, text between the two included. A line
counts for a row where it opens as above with the row's table and number and its text then begins
with the cell's words, every run of whitespace taken as one space; what follows them is not checked,
so the script never checks an identifier.

For each line of a block that counts for a row the section names and has nothing after its words but
spaces and dashes, also once --fix has written it, the script prints on stdout, above the other
output save the warnings of the paragraphs above, a line `Warning: HANDOFF line <l>: ...` that names
the table and the row and says to write the identifier of the entry or `no entry`. It changes no
exit code.

Exit code: 0 where every named row has its line, and after --fix once the lines are written; 1 where
one or more lack it, printing on stdout each missing marker line and line, ready to paste, each
section that lacks lines under a line `Under "<its opening line>":` where the handoff holds more
than one; 2 with `Error: <message>` on stderr for a call that is wrong, a file that cannot be read
as UTF-8, a handoff with no copied section, a task without the heading, the table or one of its two
columns, and a plan without the heading, the table or one of the columns `Entry` and `From`, whether
or not a section refers to the plan's table, the message naming the file and the field. With --fix
the script writes, in each section, each marker line it lacks and the missing lines after the last
list item of their block, in the order of their numbers, a second block it lacks under the first,
and changes nothing else of the file; without --fix it writes nothing.
Its output is UTF-8.

Standard library only.
"""

from __future__ import annotations

import re
import sys
from collections.abc import Iterator
from itertools import chain
from pathlib import Path
from typing import NamedTuple

MARKER = "Rows of the task's *Settlements to record* that the section above names:"
ENTRIES_MARKER = "Rows of the plan's *Foundation entries* that the section above names:"
SLICE_OPENING = "### Slice "
TASK_HEADING = "## Settlements to record"
NUMBER_COLUMN = "#"
TEXT_COLUMN = "Settlement"
PLAN_HEADING = "## Foundation entries"
SOURCE_COLUMN = "From"
ENTRY_COLUMN = "Entry"
TASK_TABLE = "Settlements to record"
ENTRIES_TABLE = "Foundation entries"
# In the order in which the blocks are written.
MARKERS = {TASK_TABLE: MARKER, ENTRIES_TABLE: ENTRIES_MARKER}
TABLE_NAMES = r"Foundation\s+entries|Coverage|Choices"
DELIMITER_ROW = re.compile(r"[\s|:-]*-[\s|:-]*")
HEADING = re.compile(r"#{1,3} ")
# No line break before a spaced dash: a dash that opens a line is an item of a list.
RANGE_SIGN = r"(?:[-–]|[^\S\n]+[-–]\s+|\s+(?:to|through)\s+)"
NUMBER_TEXT = rf"\d+(?:{RANGE_SIGN}\d+)?"
JOINER = r"(?:\s*,\s*(?:(?:and|or)\s+)?|\s+and\s+|\s+or\s+|\s*·\s*)"
ROW_NAMES = re.compile(
    rf"(?:\b(?P<table>{TABLE_NAMES})\**(?:\s*,\s*|\s+))?"
    rf"\b(?i:(?:row|rows)\s+(?P<numbers>{NUMBER_TEXT}(?:{JOINER}{NUMBER_TEXT})*))"
)
NUMBER = re.compile(rf"(\d+)(?:{RANGE_SIGN}(\d+))?", re.IGNORECASE)
# One more word or sign and a further number after the numbers read.
PASSED_OVER = re.compile(r"(?:\s*[^\w\s]+|\s+[^\W\d_]+)\s*\d+")
CELL_NUMBER = re.compile(r"\d+")
BLOCK_LINE = re.compile(
    rf"- (?P<table>{'|'.join(MARKERS)}), row (?P<number>\d+) —(?: (?P<rest>.*))?"
)
LEADING_DECISION = re.compile(r"(?:(?:\d+\.|\(\d+\))\s*)?(?P<id>[A-Z][A-Z0-9]*-[0-9]+)(?![\w-])")
OUTER_PIPES = re.compile(r"^\|+|(?<!\\)\|+$")
CELL_DIVIDER = re.compile(r"(?<!\\)\|")


class CheckError(Exception):
    """A call that is wrong, or a file the check cannot read as it reads it."""


class Row(NamedTuple):
    """What the line of a named row holds: the words that make it count, and what the script adds
    after them when it writes the line."""

    words: str
    suffix: str


class Reference(NamedTuple):
    """A group of numbers after `row` or `rows`: the name of the table of the plan it follows, none
    where it follows no such name, its numbers as spans, and the passage with a number passed
    over, none where there is none."""

    table: str | None
    spans: list[range]
    passage: str | None


class Named(NamedTuple):
    """The rows that a copied section names, by table and number, the numbers of the rows of the
    plan's table of entries that it names and the plan lacks, and each passage with a number passed
    over, with the row of the plan's table whose cell `From` holds it, none for the section."""

    rows: dict[str, dict[int, Row]]
    lacked: set[int]
    passed: list[tuple[int | None, str]]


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


def entry_cells(plan: str, name: str) -> list[tuple[str, str]]:
    """The cells `Entry` and `From` of each row under the header of the table under the plan's
    heading, in the order of the rows."""
    rows = table_under(plan, name, PLAN_HEADING, (ENTRY_COLUMN, SOURCE_COLUMN))
    header = cells(rows[0])
    entry_at, source_at = header.index(ENTRY_COLUMN), header.index(SOURCE_COLUMN)
    below = rows[1:]
    if below and DELIMITER_ROW.fullmatch(below[0]):
        below = below[1:]
    return [
        ("".join(values[entry_at : entry_at + 1]), "".join(values[source_at : source_at + 1]))
        for values in map(cells, below)
    ]


def entry_row(cell: str) -> Row:
    """The line of a row of the plan's table of entries whose cell `Entry` is that."""
    words = normal(cell)
    found = LEADING_DECISION.match(words)
    return Row(words, f" — {found['id']}" if found else "")


def section_end(lines: list[str], start: int) -> int:
    """The index of the line that ends the copied section opened at `start`."""
    for index in range(start + 1, len(lines)):
        if lines[index].strip() in MARKERS.values() or HEADING.match(lines[index]):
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


def row_references(text: str) -> Iterator[Reference]:
    """Each group of numbers after `row` or `rows`."""
    for found in ROW_NAMES.finditer(text):
        spans = []
        descending = False
        for item in NUMBER.finditer(found["numbers"]):
            first, last = int(item[1]), int(item[2] or item[1])
            descending |= last < first
            spans.append(range(first, max(first, last) + 1))
        table = normal(found["table"]) if found["table"] else None
        passed = PASSED_OVER.match(text, found.end())
        end = passed.end() if passed else found.end()
        passage = normal(text[found.start() : end]) if passed or descending else None
        yield Reference(table, spans, passage)


def own_rows(text: str, table: dict[int, str]) -> set[int]:
    """The rows of the task's table that the text names with no name of a table of the plan before
    the word `row` or `rows`."""
    named: set[int] = set()
    for plan_table, spans, _ in row_references(text):
        if plan_table is None:
            named.update(number for number in table if any(number in span for span in spans))
    return named


def passed_over(text: str) -> list[str]:
    """Each passage of the text with a number passed over, save after the name of a table of the plan
    whose rows the script does not read."""
    return [
        reference.passage
        for reference in row_references(text)
        if reference.passage and reference.table in (None, ENTRIES_TABLE)
    ]


def named_in(section: str, entries: list[tuple[str, str]], table: dict[int, str]) -> Named:
    """The rows that a copied section names, itself or through the cells `From` of the rows of the
    plan's table of entries that it names."""
    settlements_named = own_rows(section, table)
    entries_named: set[int] = set()
    lacked: set[int] = set()
    passed: list[tuple[int | None, str]] = [(None, passage) for passage in passed_over(section)]
    for plan_table, spans, _ in row_references(section):
        if plan_table != ENTRIES_TABLE:
            continue
        for number in chain.from_iterable(spans):
            if 1 <= number <= len(entries):
                entries_named.add(number)
                source = entries[number - 1][1]
                settlements_named |= own_rows(source, table)
                passed += [(number, passage) for passage in passed_over(source)]
            else:
                lacked.add(number)
    rows = {
        TASK_TABLE: {number: Row(table[number], "") for number in sorted(settlements_named)},
        ENTRIES_TABLE: {n: entry_row(entries[n - 1][0]) for n in sorted(entries_named)},
    }
    return Named(rows, lacked, passed)


def blocks_under(lines: list[str], end: int) -> dict[str, int]:
    """The index of the first marker line of each block from `end`, the end of a copied section,
    to the next heading, by the table of its block."""
    tables = {marker: table for table, marker in MARKERS.items()}
    found: dict[str, int] = {}
    for at in range(end, len(lines)):
        if HEADING.match(lines[at]):
            break
        if table := tables.get(lines[at].strip()):
            found.setdefault(table, at)
    return found


def counted(lines: list[str], marker: int, table: str, rows: dict[int, Row]) -> Iterator[tuple]:
    """The index, row number and text after the words of each line of a block that counts for a
    named row."""
    for index in range(marker + 1, block_end(lines, marker + 1)):
        found = BLOCK_LINE.fullmatch(normal(lines[index]))
        if found is None or found["table"] != table:
            continue
        number, rest = int(found["number"]), found["rest"] or ""
        if number in rows and rest.startswith(rows[number].words):
            yield index, number, rest[len(rows[number].words) :]


def missing_lines(lines: list[str], start: int, named: Named) -> dict[str, list[str]]:
    """The lines to write under the copied section opened at `start`, by the table of their block,
    a table with none left out."""
    blocks = blocks_under(lines, section_end(lines, start))
    missing: dict[str, list[str]] = {}
    for table, rows in named.rows.items():
        held = set()
        if table in blocks:
            held = {number for _, number, _ in counted(lines, blocks[table], table, rows)}
        added = [
            f"- {table}, row {number} — {row.words}{row.suffix}"
            for number, row in rows.items()
            if number not in held
        ]
        if added:
            missing[table] = added
    return missing


def last_filled(lines: list[str], first: int, stop: int) -> int:
    """The index of the last line holding text from `first` to `stop`, or `first` minus one."""
    filled = [index for index in range(first, stop) if lines[index].strip()]
    return filled[-1] if filled else first - 1


def with_missing(lines: list[str], start: int, table: str, added: list[str], eol: str) -> list[str]:
    """The lines with those of a table's block written: at the end of that block where the handoff
    holds it, else with its marker under the first block or the copied section."""
    end = section_end(lines, start)
    blocks = blocks_under(lines, end)
    new = [line + eol for line in added]
    if table in blocks:
        first, stop = blocks[table] + 1, block_end(lines, blocks[table] + 1)
    else:
        new = [eol, MARKERS[table] + eol, *new]
        if table == ENTRIES_TABLE and TASK_TABLE in blocks:
            first, stop = blocks[TASK_TABLE] + 1, block_end(lines, blocks[TASK_TABLE] + 1)
        else:
            first, stop = start, end
    at = last_filled(lines, first, stop) + 1
    return lines[:at] + new + lines[at:]


def printed(lines: list[str], lacking: list[tuple[int, dict[str, list[str]]]]) -> str:
    """What the run prints for the sections that lack lines: each missing marker line and line, a
    line naming the section above them where there are several."""
    several = len([line for line in lines if line.startswith(SLICE_OPENING)]) > 1
    out: list[str] = []
    for start, missing in lacking:
        blocks = blocks_under(lines, section_end(lines, start))
        if several:
            out.append(f'Under "{lines[start].strip()}":')
        for table, added in missing.items():
            out += ([] if table in blocks else [MARKERS[table]]) + added
    return "\n".join(out) + "\n"


def unidentified(handoff: Path, lines: list[str], named: list[Named]) -> str:
    """The warning for each line of a block that has nothing after its words, `named` holding the
    rows of each copied section in their order."""
    out = []
    for (start, end), section in zip(copied_sections(lines, str(handoff)), named, strict=True):
        for table, marker in blocks_under(lines, end).items():
            for index, number, after in counted(lines, marker, table, section.rows[table]):
                if not after.strip(" -–—"):
                    out.append(
                        f"Warning: {handoff} line {index + 1}: nothing follows the words of "
                        f"`{table}, row {number}`; write after them ` — <identifier of the entry>`, "
                        "or ` — no entry` where the row gives none or it does not stand yet\n"
                    )
    return "".join(out)


def passages(handoff: Path, plan: Path, named: list[Named]) -> str:
    """The line printed for each passage with a number passed over, once for each place."""
    found = dict.fromkeys(item for section in named for item in section.passed)
    return "".join(
        f"Warning: {handoff if row is None else f'{plan} row {row}'}: `{passage}` holds a number "
        "that is not read; check the passage and write by hand the line of each row it names that "
        "the blocks lack, since --fix does not write it\n"
        for row, passage in found
    )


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
        entries = entry_cells(read_text(plan_path), str(plan_path))
        raw = read_text(handoff_path)
        bom = "\ufeff" if raw.startswith("\ufeff") else ""
        eol = "\r" if "\r\n" in raw else ""
        lines = raw[len(bom) :].split("\n")
        sections = copied_sections(lines, str(handoff_path))
        named = [named_in("\n".join(lines[start:end]), entries, table) for start, end in sections]
        lacking = [
            (start, missing)
            for (start, _), section in zip(sections, named, strict=True)
            if (missing := missing_lines(lines, start, section))
        ]
        if fix:
            for start, missing in reversed(lacking):
                for name, added in missing.items():
                    lines = with_missing(lines, start, name, added, eol)
            if lacking:
                handoff_path.write_bytes((bom + "\n".join(lines)).encode("utf-8"))
        sys.stdout.write(warnings(plan_path, set().union(*(section.lacked for section in named))))
        sys.stdout.write(passages(handoff_path, plan_path, named))
        sys.stdout.write(unidentified(handoff_path, lines, named))
    except (CheckError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if not lacking:
        return 0
    if fix:
        total = sum(len(added) for _, missing in lacking for added in missing.values())
        print(f"wrote {total} missing line(s) to {handoff_path}")
        return 0
    sys.stdout.write(printed(lines, lacking))
    return 1


if __name__ == "__main__":
    sys.exit(main())
