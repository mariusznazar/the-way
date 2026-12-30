"""The reports of a task cycle that name unread material and for which the cycle record holds no
decision of the orchestrator (WAY-442).

Usage:

    python -B task-cycle/unread_material_check.py RECORD

In a product, the path starts with `.the-way/`. RECORD is the cycle-record directory,
`.runs/task-cycles/<task-slug>/` or its committed copy under `docs/task-cycles/`: it holds
`cycle.md` and `reports/`. The reports are those `task-cycle/remarks_check.py` reads.

A report gives its section of unread material in any of these forms, and may give several:

- a heading, at any level, whose text is `Unread material`, or joins it with other parts by a
  comma, a slash, a semicolon, `&` or `and`, after an optional section number. Where lines under it
  carry the label below, they give the section: under a heading that joins parts nothing else does,
  and under one that does not the lines above the first label count as well. A joined heading with
  no label gives all its lines;
- a label `Unread material` at the start of a line or a list item, bold or not, with an optional
  parenthesis before the colon or full stop. A label that is not bold needs the colon. A bold label
  with neither colon nor full stop stands at the start of a paragraph or of a list item. The section
  ends where one of **Searches not found or unclear** would.

Fenced code is not read. A section needs a decision unless its first entry, with emphasis marks and
backticks taken off, begins with the word `none`. A section with no entry counts as no section.

The decision stands in a cell of a row of a table under `## Slices` or `## Events` of `cycle.md`,
in the form `task-cycle/record_template.md` gives:
`unread material, reports/<file>.md: <what>; <resumed | carried to <handoff> | bears on nothing,
since <reason>>`. One entry serves a report.

Each report that needs an entry and has none is printed as `<report path>: no entry in Slices or
Events`, and each report with no section as `<report path>: no **Unread material** section`. A last
line follows, `checked: ...`. The script writes no file.

Exit code: 0 when no report lacks its entry, a report with no section included; 1 with at least one
that does; 2 with `Error: <message>` on stderr when the argument is wrong, when `cycle.md` or a
report cannot be read as UTF-8, or when a report needs an entry and `cycle.md` holds no table under
`## Events`, or under `## Slices` neither a table nor a sentence in its place.

Standard library only.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import remarks_check  # noqa: E402  the reading of a record and of the sections of its reports

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "elements" / "common"))
from command_line import Parser, display  # noqa: E402

LABEL = re.compile(
    r"(?P<indent>[ \t]*)(?:(?P<marker>[-*+]|\d+[.)])[ \t]+)?"
    r"(?:\*\*[ \t]*Unread material(?:[ \t]*\([^)]*\))?[ \t]*(?P<stop>[:.])?[ \t]*\*\*"
    r"[ \t]*(?P<colon>:)?"
    r"|Unread material(?:[ \t]*\([^)]*\))?[ \t]*:)"
    r"[ \t]*(?P<rest>.*)",
    re.I,
)
HEADING_PARTS = re.compile(r"[,/;&]|\band\b")
CELL_BORDER = re.compile(r"(?<!\\)\|")
ENTRY_START = "unread material, "
OUTCOME = re.compile(
    r"\s*[^;\s].*?;\s*(?:resumed\b|carried to\s+\S|bears on nothing, since\s+\S)", re.I
)


class UnreadMaterialError(Exception):
    """An argument that is wrong or a record that lacks what the script needs."""


def label_at(lines: list[str], fenced: list[bool], index: int) -> re.Match[str] | None:
    label = None if fenced[index] else LABEL.fullmatch(lines[index])
    if not label:
        return None
    bare = lines[index].lstrip().startswith("**") and not (label["stop"] or label["colon"])
    if bare and not remarks_check.opens_paragraph(lines, fenced, index):
        return None
    return label


def heading_parts(text: str) -> list[str]:
    """The parts a heading joins, the number before the first taken off."""
    text = re.sub(r"[*_`]", "", text).strip().rstrip(":").strip()
    number = remarks_check.SECTION_NUMBER.match(text)
    text = text[number.end() :] if number else text
    return [part.strip().casefold() for part in HEADING_PARTS.split(text)]


def sections(text: str) -> list[list[str]]:
    """The entries of every section of unread material of a report's text that holds any."""
    lines = remarks_check.split_lines(text)
    fenced = remarks_check.fenced_flags(lines)
    labels = {
        index: label
        for index in range(len(lines))
        if (label := label_at(lines, fenced, index)) is not None
    }
    bodies = []
    for index, line in enumerate(lines):
        heading = None if fenced[index] else remarks_check.HEADING.fullmatch(line)
        if not heading:
            continue
        parts = heading_parts(heading.group(2) or "")
        if not any(part.startswith("unread material") for part in parts):
            continue
        end = remarks_check.section_end(lines, fenced, index, len(heading.group(1)))
        first = next((at for at in labels if index < at < end), None)
        if first is not None:
            if len(parts) > 1:
                continue
            end = first
        bodies.append(list(zip(lines[index + 1 : end], fenced[index + 1 : end])))
    bodies += [
        remarks_check.label_body(lines, fenced, index, label)[0] for index, label in labels.items()
    ]
    return [items for items in map(remarks_check.split_items, bodies) if items]


def needs_entry(found: list[list[str]]) -> bool:
    return any(not re.match(r"none\b", items[0].lstrip(" *_`"), re.I) for items in found)


def table_cells(lines: list[str], fenced: list[bool], name: str, prose_stands: bool) -> list[str]:
    """The cells of the table under the heading `name`. Where `prose_stands`, a section that holds
    a sentence and no table has no rows; any other section with no table is an error."""
    for index, line in enumerate(lines):
        heading = None if fenced[index] else remarks_check.HEADING.fullmatch(line)
        if not heading or (heading.group(2) or "").casefold() != name.casefold():
            continue
        end = remarks_check.section_end(lines, fenced, index, len(heading.group(1)))
        body = [lines[at] for at in range(index + 1, end) if not fenced[at] and lines[at].strip()]
        rows = [line.strip() for line in body if line.lstrip().startswith("|")]
        if rows or (body and prose_stands):
            return [cell for row in rows for cell in CELL_BORDER.split(row)]
        break
    raise UnreadMaterialError(f"cycle.md holds no table under `## {name}`")


def has_entry(cells: list[str], report: str) -> bool:
    start = re.compile(rf"{ENTRY_START}`?reports/{re.escape(report)}`?:", re.I)
    for cell in cells:
        for match in start.finditer(cell):
            rest = cell[match.end() :]
            following = rest.casefold().find(ENTRY_START)
            if OUTCOME.match(rest if following < 0 else rest[:following]):
                return True
    return False


@dataclass
class Result:
    reports: int = 0
    unread: int = 0
    lacking: list[Path] = field(default_factory=list)
    no_section: list[Path] = field(default_factory=list)


def check(record: Path) -> Result:
    cycle = remarks_check.record_cycle(record)
    text = remarks_check.read(cycle)
    result = Result()
    need = []
    for name in remarks_check.report_names(record):
        result.reports += 1
        path = record / "reports" / name
        found = sections(remarks_check.read(path))
        if not found:
            result.no_section.append(path)
        elif needs_entry(found):
            need.append(path)
    result.unread = len(need)
    if need:
        lines = remarks_check.split_lines(text)
        fenced = remarks_check.fenced_flags(lines)
        cells = table_cells(lines, fenced, "Slices", prose_stands=True)
        cells += table_cells(lines, fenced, "Events", prose_stands=False)
        result.lacking = [path for path in need if not has_entry(cells, path.name)]
    return result


def main(argv: list[str] | None = None) -> int:
    parser = Parser(UnreadMaterialError, description=__doc__.split("\n\n")[0])
    parser.add_argument("record", type=Path, metavar="RECORD")
    try:
        result = check(parser.parse_args(argv).record)
    except (UnreadMaterialError, remarks_check.RemarksCheckError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    for path in result.lacking:
        sys.stdout.write(f"{display(path.as_posix())}: no entry in Slices or Events\n")
    for path in result.no_section:
        sys.stdout.write(f"{display(path.as_posix())}: no **Unread material** section\n")
    sys.stdout.write(
        f"checked: {result.reports} reports, {result.unread} with unread material, "
        f"{len(result.lacking)} without an entry, {len(result.no_section)} without the section\n"
    )
    return 1 if result.lacking else 0


if __name__ == "__main__":
    sys.exit(main())
