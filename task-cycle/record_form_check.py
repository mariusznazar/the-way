"""The form of the item *Review rounds* of a cycle record, checked as the count of the audit reads it
(WAY-404, WAY-337).

Usage:

    python -B task-cycle/record_form_check.py RECORD

In a product, the path starts with `.the-way/`. RECORD is the cycle-record directory,
`.runs/task-cycles/<task-slug>/` or its committed copy under `docs/task-cycles/`, as
`task-cycle/remarks_check.py` takes it: it holds `cycle.md`.

The script reads the item *Review rounds* of `cycle.md` with the reader the count of the audit uses,
`read_rounds` of `process-audit/record_items.py`, on the lines and the fence flags of
`task-cycle/remarks_check.py`, and judges the item as the count judges it. It checks no other item.
The item is in its form where it reads `none`, or where it holds nothing after its colon and one
sub-item for each round, each in one of the three forms of `task-cycle/record_template.md`, naming
one findings file each; a sub-item of the form `findings` carries the mark of a contradiction, `yes`
or `no`, and a spec round carries none.

The script lists, on stdout as `<path of cycle.md>: <reason>`, the reason the reader gives where it
reads none of the item's sub-items (the item missing or doubled, text beside its sub-items, a
sub-item in none of its forms, a findings file named twice), and, for each sub-item of the form
`findings` with no mark of a contradiction, the reason `read_contradiction` of the same module gives
for it, followed by the file the sub-item names; then a last line, `checked: ...`.

Exit code: 0 when nothing is listed; 1 with the reasons listed, a missing item *Review rounds*
included; 2 with `Error: <message>` on stderr when the argument is wrong, RECORD holds no `cycle.md`
or `cycle.md` cannot be read as UTF-8. The script reads `cycle.md` and nothing else, runs nothing and
writes no file.

Standard library, with `process-audit/record_items.py` and `elements/common/command_line.py`.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "process-audit"))
sys.path.insert(0, str(HERE.parent / "elements" / "common"))

import record_items  # noqa: E402  the reader of the item that the count of the audit uses
from command_line import Parser, display  # noqa: E402
import remarks_check  # noqa: E402  the lines and the fence flags, and the way of a wrong call


@dataclass
class Result:
    listed: list[str] = field(default_factory=list)
    rounds: int = 0


def unmarked_reason(path: str) -> str:
    """The reason `read_contradiction` gives for a sub-item of the form `findings` that names `path`
    and has no mark of a contradiction. It is asked of a record that holds that sub-item and a
    discarded attempt reading `none` and nothing else, so that no other item of the record and no
    other sub-item changes the answer."""
    lines = ["- Review rounds:", f"  - findings `{path}`", "- Discarded attempt: none"]
    _, reason = record_items.read_contradiction(lines, remarks_check.fenced_flags(lines))
    return reason or "the sub-item of a round does not say whether there was a contradiction"


def check(record: Path) -> Result:
    """The reasons the count of the audit gives for the item *Review rounds* of the record's
    `cycle.md`."""
    cycle = record / "cycle.md"
    if not cycle.is_file():
        raise remarks_check.RemarksCheckError(
            f"{display(record)} holds no cycle.md; give the cycle-record directory"
        )
    lines = remarks_check.split_lines(remarks_check.read(cycle))
    rounds, reason = record_items.read_rounds(lines, remarks_check.fenced_flags(lines))
    where = display(cycle.as_posix())
    result = Result()
    if rounds is None:
        result.listed.append(f"{where}: {reason}")
        return result
    result.rounds = len(rounds)
    for entry in rounds:
        if entry.kind == record_items.FINDINGS and entry.contradiction is None:
            path = display(entry.path)
            result.listed.append(f"{where}: {unmarked_reason(entry.path)} ({path})")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = Parser(remarks_check.RemarksCheckError, description=__doc__.split("\n\n")[0])
    parser.add_argument("record", type=Path, metavar="RECORD")
    try:
        args = parser.parse_args(argv)
        result = check(args.record)
    except remarks_check.RemarksCheckError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    for line in result.listed:
        sys.stdout.write(f"{line}\n")
    sys.stdout.write(
        f"checked: the item `Review rounds`, {result.rounds} sub-items read, "
        f"{len(result.listed)} reasons listed\n"
    )
    return 1 if result.listed else 0


if __name__ == "__main__":
    sys.exit(main())
