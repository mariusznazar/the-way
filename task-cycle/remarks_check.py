"""The items the stage reports of a task cycle give under **Searches not found or unclear** that the
cycle record's process remarks do not hold (WAY-260). With `--apply` the script adds them there
(WAY-294).

Usage:

    python -B task-cycle/remarks_check.py [--apply] RECORD

In a product, the path starts with `.the-way/`. RECORD is the cycle-record directory,
`.runs/task-cycles/<task-slug>/` or its committed copy under `docs/task-cycles/`: it holds
`cycle.md` and `reports/`.

The reports are the `.md` files of `reports/` whose name holds neither `handoff` nor `findings`,
read in the order of their names; a handoff, a findings file and a log are not read. A report gives
its section in either of two forms, and may give both:

- a heading, at any level, whose text is `Searches not found or unclear`, after an optional section
  number such as `12.`, with an optional trailing colon, emphasis or parenthesis; the section runs
  to the next heading of the same or a higher level;
- a bold label `**Searches not found or unclear**`, its colon inside or outside the bold or absent,
  at the start of a paragraph, of a list item, on the line right under a list item (the layout of
  the plan's report), or after a line opening with another bold label; a label on the line under
  a line of a paragraph opens no section. The text after the label on its line belongs to the
  section. A label that is a list item ends at the next line indented no deeper than its marker.
  A label that is no list item ends at the next heading, the next rule, or the next line that is
  no list item and starts with bold text, so that `**Choices:** ...` ends it.

A mention of the name inside a sentence and a section inside fenced code are not read, and a
report with no section gives no item. The items of a section are its list items, each with the
lines that continue it and its sub-items, and its paragraphs, a paragraph after a list included, so
that nothing written in the section goes unread; a sub-heading and a thematic break are no items.
An item
reads `none` when, with emphasis marks, backticks and a final full stop taken off, it is `none` in
any case; every other item is listed, `none found` and `None unresolved. Unclear: ...` among them.

The process remarks are the blocks of `cycle.md` that open as the nightly review of cycles cuts
them: a list item, a heading or a paragraph that begins with `Process remark`,
`Process improvements`, `Other process remarks` or `Searches not found`, with the lines under it
as that review cuts them. An item is in the remarks when its words, with each run of whitespace
taken as one space, stand in them word for word and in the same case. An item that two
reports give stands once for each report that gives it: the remarks hold it as many times as the
reports do, since repeated items are kept apart. Words that stand only inside a longer item of the
reports count for that longer item. The opening words of the item `Process remarks on the-way` and a
`none` that is all it holds count for no item. A remark that names its report, as `reports/<file>.md: <item>`,
counts for that report first.

Without `--apply` the script writes no file. It prints each item the remarks do not hold on stdout
as `<report path>: <item>`, the item as one line, in the order of the reports and of the items in
each. A last line follows, `checked: ...`.

With `--apply` the script adds each of these items to `cycle.md`, as the sub-item
`- reports/<file>.md: <item>` after the last line of the item `Process remarks on the-way`. It
changes and removes no other line. The one exception is a `none` that is all the item holds, which
goes when the first remark comes. The script prints `added: <report path>: <number>` for each report
whose items it added, then the last line, with the number of all it added. A second run on the same
record adds nothing and leaves the file as it is.

Exit code: 0 when nothing is listed, and with `--apply` once the items stand in the record; 1 with
the items listed; 2 with `Error: <message>` on stderr when the argument is wrong, when `cycle.md` or
a report cannot be read as UTF-8, or when `--apply` has an item to add and `cycle.md` does not hold
the list item `Process remarks on the-way` exactly once or cannot be written. With exit code 2
`cycle.md` stays as it was. The script reads the record and nothing else and runs nothing. A record
with no `reports/` directory has no reports and lists nothing.

Standard library only.
"""

from __future__ import annotations

import os
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "elements" / "common"))
from command_line import Parser, display  # noqa: E402

SECTION = "searches not found or unclear"
REMARKS_PREFIXES = (
    "process remark",
    "process improvements",
    "other process remarks",
    "searches not found",
)

# The number a report may put before a section's name: `12.`, `12)`, `3.1`, `3.1.`.
SECTION_NUMBER = re.compile(r"\d+(?:\.\d+)*[.)]?[ \t]+")
HEADING = re.compile(r" {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
LABEL = re.compile(
    r"(?P<indent>[ \t]*)(?:(?P<marker>[-*+]|\d+[.)])[ \t]+)?"
    r"\*\*[ \t]*Searches not found or unclear[ \t]*:?[ \t]*\*\*[ \t]*:?[ \t]*"
    r"(?P<rest>.*)",
    re.I,
)
MARKER = re.compile(r"(?P<indent>[ \t]*)(?P<marker>[-*+]|\d+[.)])[ \t]+(?P<text>.*)")
RULE = re.compile(r" {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*")
BOLD_START = re.compile(r"[ \t]{0,3}\*\*")
# The opening and the cutting of a block of remarks, as the nightly review of cycles has them.
DIGEST_MARKER = re.compile(r"^(?:[-*]|\d+\.)\s+")
DIGEST_HEADING = re.compile(r"^(#{1,6})\s")
BLOCK_SEPARATOR = "\x00"
# The item of the record that takes the remarks, in the form `task-cycle/record_template.md` gives.
ENTRY = re.compile(
    r"(?P<lead>(?P<indent>[ \t]*)[-*][ \t]+Process remarks on the-way[ \t]*:?)(?P<rest>.*)", re.I
)


class RemarksCheckError(Exception):
    """An argument that is wrong or a file that cannot be read."""


def split_lines(text: str) -> list[str]:
    lines = re.split(r"\r\n|\r|\n", text)
    lines = lines[:-1] if lines and lines[-1] == "" else lines
    return [line.expandtabs(4) for line in lines]


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def collapse(text: str) -> str:
    return " ".join(text.split())


def fenced_flags(lines: list[str]) -> list[bool]:
    """Whether each line is a fence line or stands inside fenced code."""
    flags = []
    fence = ""
    for line in lines:
        match = FENCE.match(line)
        if fence:
            flags.append(True)
            if (
                match
                and match.group(1)[0] == fence[0]
                and len(match.group(1)) >= len(fence)
                and not line.strip().strip(fence[0])
            ):
                fence = ""
        elif match:
            fence = match.group(1)
            flags.append(True)
        else:
            flags.append(False)
    return flags


def names_section(heading_text: str) -> bool:
    text = re.sub(r"[*_`]", "", heading_text).strip().rstrip(":").strip().casefold()
    number = SECTION_NUMBER.match(text)
    text = text[number.end() :] if number else text
    return text.startswith(SECTION) and not text[len(SECTION) : len(SECTION) + 1].isalnum()


def is_report(path: Path) -> bool:
    """A file of `reports/` the script reads: a `.md` file whose name holds neither word."""
    return (
        path.is_file()
        and path.name.endswith(".md")
        and "handoff" not in path.name
        and "findings" not in path.name
    )


def reads_none(item: str) -> bool:
    return item.strip(" \t*_`.").casefold() == "none"


@dataclass
class Item:
    kind: str  # "list" or "paragraph"
    parts: list[str] = field(default_factory=list)


def split_items(body: list[tuple[str, bool]]) -> list[str]:
    """The items of a section's lines, each as one line of text."""
    items: list[Item] = []
    current: Item | None = None
    base: int | None = None
    blank = False
    for text, fenced in body:
        if fenced:
            if current is None:
                current = Item("paragraph")
                items.append(current)
            current.parts.append(text)
            blank = False
            continue
        if not text.strip() or HEADING.fullmatch(text) or RULE.fullmatch(text):
            # A sub-heading or a thematic break inside a section is no item; it parts what comes
            # before and after it.
            blank = True
            if HEADING.fullmatch(text) or RULE.fullmatch(text):
                current = None
            continue
        indent = indent_of(text)
        marker = MARKER.fullmatch(text)
        if marker and (base is None or indent <= base):
            base = indent if base is None else min(base, indent)
            current = Item("list", [marker.group("text")])
            items.append(current)
        elif marker and current is not None:
            current.parts.append(text.strip())
        elif current is None or (blank and (current.kind == "paragraph" or indent <= (base or 0))):
            current = Item("paragraph", [text.strip()])
            items.append(current)
        else:
            current.parts.append(text.strip())
        blank = False
    return [text for text in (collapse(" ".join(item.parts)) for item in items) if text]


def opens_paragraph(lines: list[str], fenced: list[bool], index: int) -> bool:
    """Whether line `index` starts a paragraph: it is the first line, or follows a blank line, a
    heading, a thematic break, a list item or a line opening with bold text."""
    if index == 0:
        return True
    if fenced[index - 1]:
        # The line is not fenced itself, so the line before it can only be the closing fence.
        return True
    before = lines[index - 1]
    return (
        not before.strip()
        or HEADING.fullmatch(before) is not None
        or RULE.fullmatch(before) is not None
        or MARKER.fullmatch(before) is not None
        or BOLD_START.match(before) is not None
    )


def label_end(lines: list[str], fenced: list[bool], start: int, indent: int, is_list: bool) -> int:
    """The index of the line that ends the section a bold label opens on line `start`."""
    end = start + 1
    while end < len(lines):
        line = lines[end]
        if not fenced[end]:
            if HEADING.fullmatch(line):
                break
            if line.strip():
                if is_list:
                    if indent_of(line) <= indent:
                        break
                elif RULE.fullmatch(line) or (
                    BOLD_START.match(line) and not MARKER.fullmatch(line)
                ):
                    break
        end += 1
    return end


def section_end(lines: list[str], fenced: list[bool], start: int, level: int) -> int:
    """The index of the heading that ends the section a heading of `level` opens on line `start`."""
    end = start + 1
    while end < len(lines):
        other = None if fenced[end] else HEADING.fullmatch(lines[end])
        if other and len(other.group(1)) <= level:
            break
        end += 1
    return end


def label_body(
    lines: list[str], fenced: list[bool], start: int, label: re.Match[str]
) -> tuple[list[tuple[str, bool]], int]:
    """The lines of the section the label matched on line `start` opens, the rest of that line
    among them, and the index of the line that ends it. `label` has the groups `indent`, `marker`
    and `rest`."""
    end = label_end(
        lines, fenced, start, len(label.group("indent")), label.group("marker") is not None
    )
    body = list(zip(lines[start + 1 : end], fenced[start + 1 : end]))
    if label.group("rest").strip():
        body.insert(0, (label.group("rest"), False))
    return body, end


def section_items(text: str) -> list[str]:
    """The items other than `none`'s of every **Searches not found or unclear** section of a
    report's text, each as one line."""
    lines = split_lines(text)
    fenced = fenced_flags(lines)
    found: list[str] = []
    index = 0
    while index < len(lines):
        if fenced[index]:
            index += 1
            continue
        heading = HEADING.fullmatch(lines[index])
        if heading and names_section(heading.group(2) or ""):
            end = section_end(lines, fenced, index, len(heading.group(1)))
            found += split_items(list(zip(lines[index + 1 : end], fenced[index + 1 : end])))
            index = end
            continue
        label = LABEL.fullmatch(lines[index])
        if label and (label.group("marker") is not None or opens_paragraph(lines, fenced, index)):
            body, end = label_body(lines, fenced, index, label)
            found += split_items(body)
            index = end
            continue
        index += 1
    return [item for item in found if not reads_none(item)]


def heading_level(line: str) -> int:
    match = DIGEST_HEADING.match(line)
    return len(match.group(1)) if match else 0


def opens_block(line: str) -> str | None:
    """The kind of block of remarks a line opens: "heading", "bullet", "paragraph" or None."""
    if heading_level(line):
        opens = line.lstrip("#").strip().lower().startswith(REMARKS_PREFIXES)
        return "heading" if opens else None
    body = line.lstrip(" \t")
    marker = DIGEST_MARKER.match(body)
    if marker:
        return "bullet" if body[marker.end() :].lower().startswith(REMARKS_PREFIXES) else None
    return "paragraph" if body.lower().startswith(REMARKS_PREFIXES) else None


def remark_blocks(text: str) -> list[str]:
    """Every block of the record's text that opens as a block of process remarks.

    A heading block runs to the next heading of the same or a higher rank; a list item to the first
    non-blank line indented no deeper than its marker; a paragraph to the first blank line; any
    heading ends a list item or a paragraph. A list item followed by a blank line and another item
    at its level is a lead-in to a list, which runs to the next heading.
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks = []
    index = 0
    while index < len(lines):
        kind = opens_block(lines[index])
        if kind is None:
            index += 1
            continue
        start = index
        level = heading_level(lines[index])
        indent = len(lines[index]) - len(lines[index].lstrip(" \t"))
        listing = False
        end = index + 1
        while end < len(lines):
            line = lines[end]
            line_level = heading_level(line)
            if kind == "heading":
                if line_level and line_level <= level:
                    break
            elif line_level:
                break
            elif kind == "bullet":
                if line.strip() and len(line) - len(line.lstrip(" \t")) <= indent:
                    after_blank = not lines[end - 1].strip()
                    if not (listing or (after_blank and DIGEST_MARKER.match(line.lstrip()))):
                        break
                    listing = True
            elif not line.strip():
                break
            end += 1
        body = lines[start:end]
        while body and not body[-1].strip():
            body.pop()
        blocks.append("\n".join(body))
        index = end
    return blocks


def held_remarks(block: str) -> str:
    """The text of a block in which the items are looked for. The opening words of the item
    `Process remarks on the-way` and a `none` that is all it holds are no remark."""
    first, _, rest = block.partition("\n")
    entry = ENTRY.fullmatch(first)
    if not entry:
        return block
    held = f"{entry.group('rest')}\n{rest}".strip()
    marker = MARKER.fullmatch(held)
    return "" if reads_none(marker.group("text") if marker else held) else held


def missing_items(given: list[tuple[str, str]], remarks: str) -> list[bool]:
    """Whether the remarks lack each pair of a report's name and an item, in the order given."""
    places: dict[str, list[int]] = {}
    for index, (_, item) in enumerate(given):
        places.setdefault(item, []).append(index)
    missing = [False] * len(given)
    # The longest first, each remark found taken out, so that an item whose words stand inside a
    # longer one is not taken for held.
    for item in sorted(places, key=len, reverse=True):
        unnamed = []
        for index in places[item]:
            name = f"reports/{given[index][0]}"
            named = next(
                (form for form in (f"{name}: {item}", f"{name}`: {item}") if form in remarks), ""
            )
            if named:
                remarks = remarks.replace(named, BLOCK_SEPARATOR, 1)
            else:
                unnamed.append(index)
        for index in unnamed:
            missing[index] = item not in remarks
            remarks = remarks.replace(item, BLOCK_SEPARATOR, 1)
    return missing


def with_remarks(text: str, added: list[tuple[str, str]], where: str) -> str:
    """The record's text with each pair of a report's name and an item added as a sub-item under
    the item `Process remarks on the-way`."""
    lines = re.findall(r"[^\r\n]*(?:\r\n|\r|\n)|[^\r\n]+", text)
    entries = [index for index, line in enumerate(lines) if ENTRY.fullmatch(line.rstrip("\r\n"))]
    if len(entries) != 1:
        raise RemarksCheckError(
            f"{where} holds the list item `Process remarks on the-way` {len(entries)} times; "
            "it takes the remarks where it stands once"
        )
    start = entries[0]
    body = lines[start].rstrip("\r\n")
    ending = lines[start][len(body) :] or "\n"
    entry = ENTRY.fullmatch(body)
    indent = entry.group("indent")
    end = last = start + 1
    while end < len(lines):
        line = lines[end]
        if line.strip():
            if len(line) - len(line.lstrip(" \t")) <= len(indent):
                break
            last = end + 1
        end += 1
    held = [index for index in range(start + 1, last) if lines[index].strip()]
    if not held and reads_none(entry.group("rest")):
        lines[start] = entry.group("lead") + ending
    elif len(held) == 1 and not entry.group("rest").strip():
        marker = MARKER.fullmatch(lines[held[0]].rstrip("\r\n"))
        if marker and reads_none(marker.group("text")):
            del lines[held[0]]
            last -= 1
    if not lines[last - 1].endswith(("\r", "\n")):
        lines[last - 1] += ending
    lines[last:last] = [f"{indent}  - reports/{name}: {item}{ending}" for name, item in added]
    return "".join(lines)


def write(path: Path, text: str) -> None:
    """The text put in the place of the file whole, so that a failed write leaves the file as it was:
    the record is the cycle's only log."""
    draft = path.with_name(path.name + ".new")
    try:
        draft.write_bytes(text.encode("utf-8"))
        os.replace(draft, path)
    except OSError as error:
        draft.unlink(missing_ok=True)
        raise RemarksCheckError(f"cannot write {display(path)}: {display(error)}") from error


@dataclass
class Result:
    listed: list[tuple[Path, str]] = field(default_factory=list)
    reports: int = 0
    items: int = 0


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise RemarksCheckError(
            f"cannot read {display(path)} as UTF-8: {display(error)}"
        ) from error


def record_cycle(record: Path) -> Path:
    cycle = record / "cycle.md"
    if not cycle.is_file():
        raise RemarksCheckError(
            f"{display(record)} holds no cycle.md; give the cycle-record directory"
        )
    return cycle


def report_names(record: Path) -> list[str]:
    """The names of the reports of `record`, in order; none where it has no `reports/`."""
    reports_dir = record / "reports"
    if not reports_dir.is_dir():
        return []
    return sorted(path.name for path in reports_dir.glob("*.md") if is_report(path))


def check(record: Path) -> Result:
    """The items of the reports of `record` that its process remarks do not hold."""
    cycle = record_cycle(record)
    remarks = collapse(BLOCK_SEPARATOR.join(map(held_remarks, remark_blocks(read(cycle)))))
    result = Result()
    reports_dir = record / "reports"
    given = []
    for name in report_names(record):
        result.reports += 1
        given += [(name, item) for item in section_items(read(reports_dir / name))]
    result.items = len(given)
    result.listed = [
        (reports_dir / name, item)
        for (name, item), missing in zip(given, missing_items(given, remarks), strict=True)
        if missing
    ]
    return result


def apply(record: Path, result: Result) -> None:
    """The items `result` lists, added to the process remarks of the record's `cycle.md`."""
    cycle = record / "cycle.md"
    try:
        text = cycle.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise RemarksCheckError(
            f"cannot read {display(cycle)} as UTF-8: {display(error)}"
        ) from error
    added = [(path.name, item) for path, item in result.listed]
    write(cycle, with_remarks(text, added, display(cycle)))


def main(argv: list[str] | None = None) -> int:
    parser = Parser(RemarksCheckError, description=__doc__.split("\n\n")[0])
    parser.add_argument("record", type=Path, metavar="RECORD")
    parser.add_argument("--apply", action="store_true", help="add the items to the process remarks")
    try:
        args = parser.parse_args(argv)
        result = check(args.record)
        if args.apply and result.listed:
            apply(args.record, result)
    except RemarksCheckError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.apply:
        for path, number in Counter(path for path, _ in result.listed).items():
            sys.stdout.write(f"added: {display(path.as_posix())}: {number}\n")
        sys.stdout.write(
            f"checked: {result.reports} reports, {result.items} items other than none, "
            f"{len(result.listed)} added to the process remarks\n"
        )
        return 0
    for path, item in result.listed:
        sys.stdout.write(f"{display(path.as_posix())}: {display(item)}\n")
    sys.stdout.write(
        f"checked: {result.reports} reports, {result.items} items other than none, "
        f"{len(result.listed)} not in the process remarks\n"
    )
    return 1 if result.listed else 0


if __name__ == "__main__":
    sys.exit(main())
