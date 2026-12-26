"""The reading of a cycle's record and of its files in git history, moved out of `audit_count.py`.

The values of a `Cycle` read from the copy of a record that a commit holds: the record `cycle.md`
(its *Process pin*, its process remarks and the items the questions of a process version read),
`stages.md` (the times, the cost and the two shares of the fix rounds), the handoffs of `reports/`
that tie a turn to its round (WAY-438) or show whether the cost is incomplete (WAY-337) and
`mechanism_measures.md` (WAY-337, WAY-339), as `process-audit/audit_count.py` counts them; the
classes the reading fills (`Cycle` and `Read`). The git it runs to read only, the error of the
command and the cells of a table stand in `audit_shared.py`. A record and each file of a copy are
untrusted input (WAY-48). It is imported, never run, and runs nothing when imported. Standard
library only.
"""

from __future__ import annotations

import re
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

from audit_shared import MAX_BYTES, Git, GitError, is_separator, table_cells
from stage_pricing import (
    TEXT_CAP,
    UNKNOWN,
    Prices,
    StageTokens,
    is_orchestrator_row,
    priced,
    priced_older,
)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "task-cycle"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "elements" / "common"))
from command_line import display  # noqa: E402
import remarks_check  # noqa: E402  the cutting of a record's lines, shared with its check
from record_items import (  # noqa: E402  the reading of the items of a record
    FixRound,
    files_in,
    header_field,
    is_findings_file,
    is_handoff_file,
    is_remarks_file,
    is_report_file,
    item_count_reason,
    item_texts,
    item_words,
    reads_none_first,
    refresh_only_remarks,
    review_rounds,
)
from stage_transcripts import MAX_FILES_NAMED  # noqa: E402  the files a cell keeps at most

RECORDS = "docs/task-cycles/"
# A commit as a record writes it: 7 to 40 hexadecimal characters, a digit among them, so that an
# English word written in the letters a-f is not taken for one, standing apart from other letters
# and digits.
COMMIT = r"(?<![0-9A-Za-z])(?=[0-9a-fA-F]*[0-9])[0-9a-fA-F]{7,40}(?![0-9A-Za-z])"
COMMIT_IN_TEXT = re.compile(COMMIT)
MOVED_PIN = re.compile(r"moved to `?(" + COMMIT + r")`?", re.I)
REMARKS_OPENER = re.compile(
    r"(?P<indent>[ \t]*)[-*+][ \t]+Process remarks on the-way(?![\w-])"
    r"[ \t]*:?[ \t]*(?P<rest>.*)"
)
DURATION = re.compile(r"(\d{1,7}):([0-5]\d):([0-5]\d)")
SECTION_TITLE = "Stages: start, waiting for tools and tokens by model"
STAGES_HEADING = "## " + SECTION_TITLE
STAGE_COLUMNS = [
    "#",
    "Stage",
    "Start",
    "Waiting for tools",
    "Model",
    "Input",
    "Cached input",
    "Output",
]
FILES_COLUMN = "Files named"
# The two columns of the cache writes of each lifetime, a pair that follows *Files named* in the
# newest form of the section and is never missing when neither stands (WAY-416).
WRITE_5M_COLUMN = "Cache write (5 minutes)"
WRITE_1H_COLUMN = "Cache write (1 hour)"
WRITE_COLUMNS = [WRITE_5M_COLUMN, WRITE_1H_COLUMN]
# The three forms of the header of the section, each a prefix of the next.
SECTION_FORMS = (
    STAGE_COLUMNS,
    STAGE_COLUMNS + [FILES_COLUMN],
    STAGE_COLUMNS + [FILES_COLUMN] + WRITE_COLUMNS,
)
# The table of tokens by model, which every form of `stages.md` has and the older form is read
# from: the table whose header row begins with `Model`.
MODEL_COLUMN = "Model"
OLDER_COLUMNS = [MODEL_COLUMN, "Total tokens", "Input", "Cached input", "Output"]
OLDER_NEEDED = ("Input", "Cached input", "Output")
# The fields of `stages.md` a form needs, as an `Error:` line names them (WAY-416): no backtick
# stands in a name, since the line writes the name between backticks.
FIELD_SECTION = f"section {SECTION_TITLE}"
FIELD_SECTION_TABLE = f"table of the section {SECTION_TITLE}"
FIELD_OLDER_TABLE = f"table with the first cell {MODEL_COLUMN}"
# The values of the two shares, as *Unknown values* names them.
REVIEW_SHARE = "Share after a review"
REMARKS_SHARE = "Share after the human's remarks"
# The value of *Unknown values* that says why a cost lacks a whole correction.
COMPLETE_COST = "Complete cost"
REVIEW_ALL_AFTER_REMARKS = (
    "every turn of the rounds after a review also serves a correction, and is counted after the "
    "human's remarks"
)
OLDER_NO_TURNS = (
    "`stages.md` is of the older form, whose table of tokens by model gives no turns, "
    "so no round is tied to the turns that served it"
)
# A token count longer than this is not a count of tokens: no model's input comes near it.
TOKEN_DIGITS = 15
# A cost at or above this many dollars is not given: a crafted count would otherwise overrun the
# precision the cost is written with.
COST_CEILING = Decimal(10) ** 18
# The items of the record the questions of a process version read (task-cycle/record_template.md).
ITEM_PLAN = "Plan"
ITEM_TOO_LARGE = "Slices returned too large"
SLICES_WORD = re.compile(r"slices", re.I)
# The count of slices written just before the word, as `8 slices`: a figure standing alone, no
# letter or digit before it, so `F1a` and `F1–F4` give none. Every repetition is bounded.
SLICES_COUNT = re.compile(r"(?<![A-Za-z0-9])([0-9]{1,6})[ \t]{1,8}slices(?![A-Za-z0-9])", re.I)
# The file of a cycle's record that the count reads for the mechanism measures (WAY-339):
# `mechanism_measures.md`, written by task-cycle/cycle_measures.py. A copy that lacks it is
# of an earlier cycle or of one whose script failed; the cause is named in ABSENCE_CAUSES below.
MEASURES_FILE = "mechanism_measures.md"
ABSENCE_CAUSES = {
    MEASURES_FILE: "an earlier cycle, or a script that failed",
}
MEASURE_LABELS = (
    "Calls in all",
    "Calls of the orchestrator",
    "Calls of subagents",
    "Mean context per call",
    "Mean context per call of the orchestrator",
    "Share of the context in calls above 200000 tokens",
    "Context of the orchestrator's first call",
    "Context of the orchestrator's middle call",
    "Context of the orchestrator's last call",
    "Cache written, 5 minutes",
    "Cache written, 1 hour",
    "Cache written again by the orchestrator",
    "Calls of the orchestrator with a cache write again",
    "Cache written again by subagents",
    "Calls of subagents with a cache write again",
)
SHARE_LABEL = "Share of the context in calls above 200000 tokens"
MEASURE_WHOLE = re.compile(r"[0-9]{1,15}")
MEASURE_SHARE = re.compile(r"([0-9]{1,3}\.[0-9])%")


# Reading a cycle


@dataclass
class Cycle:
    repository: str
    folder: str
    record: str
    committed: str
    later: list[str] = field(default_factory=list)
    # The commit date of each copy, the first and the later ones, by its commit; `unknown` where
    # the date cannot be read.
    copies: dict[str, str] = field(default_factory=dict)
    pin: str | None = None
    remarks: int | None = None
    working: int | None = None
    waiting: int | None = None
    cost: Decimal | None = None
    # Whether the cost lacks a whole correction: it is then only the least the cycle cost
    # (WAY-337).
    incomplete: bool = False
    rounds: int | None = None
    share_after_review: Decimal | None = None
    share_after_remarks: Decimal | None = None
    # The questions of the process version: the plan's slices, and the slices returned too large,
    # each None where unknown; and whether the plan is left out (the one-author route).
    plan_left_out: bool = False
    planned: int | None = None
    too_large: int | None = None
    unknown: list[tuple[str, str]] = field(default_factory=list)
    # The fields of `stages.md` a form needs that the copy lacks, as an `Error:` line names them
    # (WAY-416): the run ends with exit code 1 where any cycle has one.
    missing: list[str] = field(default_factory=list)
    # The values of `mechanism_measures.md` by label, each as the file writes it; a label not here
    # is unknown.
    measures: dict[str, str] = field(default_factory=dict)
    # The fields of `mechanism_measures.md` that the copy lacks, as (file, field), for the
    # `Error:` line.
    missing_in: list[tuple[str, str]] = field(default_factory=list)
    # The files of the copy that held a text to read (`stages.md` and `mechanism_measures.md`), an
    # empty text included: a copy that holds no such file is of an earlier form and is not put in
    # doubt by a change of the tool that would write it.
    held: set[str] = field(default_factory=set)


@dataclass
class Read:
    key: str
    cycles: list[Cycle] = field(default_factory=list)
    error: str | None = None
    shallow: bool = False


def header_fields(lines: list[str], fenced: list[bool], label: str) -> list[str]:
    """The values of the record's header lines `- <label>: ...`, or `- <label> and ...: ...` as
    earlier records join two fields, before its first `## ` heading, each with the indented lines
    that continue it joined to it."""
    values: list[list[str]] = []
    collecting = False
    for line, inside_fence in zip(lines, fenced):
        if inside_fence:
            collecting = False
            continue
        if line.startswith("## "):
            break
        found = header_field(line)
        if found:
            collecting = found[0] == label or found[0].startswith(label + " and ")
            if collecting:
                values.append([found[1]])
        elif collecting and line.strip() and line[:1] in " \t":
            values[-1].append(line.strip())
        else:
            collecting = False
    return [" ".join(part for part in parts if part) for parts in values]


def process_pin(text_lines, fenced, own: bool) -> tuple[str | None, str | None]:
    """The version of the-way the record names, or None with the reason."""
    pins = header_fields(text_lines, fenced, "Process pin")
    if len(pins) > 1:
        return None, "the record holds the line `Process pin` more than once"
    if pins:
        moved = MOVED_PIN.search(pins[0])
        if moved:
            return moved.group(1).lower(), None
        found = COMMIT_IN_TEXT.search(pins[0])
        if found:
            return found.group(0).lower(), None
        if not own:
            return None, "the line `Process pin` names no commit"
    elif not own:
        return None, "the record holds no line `Process pin`"
    bases = header_fields(text_lines, fenced, "Target branch and base")
    if len(bases) != 1:
        return None, (
            "the line `Process pin` names no commit, and the line "
            "`Target branch and base` is " + ("doubled" if bases else "missing")
        )
    found = COMMIT_IN_TEXT.search(bases[0])
    if not found:
        return None, "neither the line `Process pin` nor `Target branch and base` names a commit"
    return found.group(0).lower(), None


def remarks_count(lines: list[str], fenced: list[bool]) -> tuple[int | None, str | None]:
    """The number of sub-items under the item `Process remarks on the-way`, or None with the
    reason."""
    openers = [
        index
        for index, line in enumerate(lines)
        if not fenced[index] and REMARKS_OPENER.fullmatch(line)
    ]
    if not openers:
        return None, "the record holds no item `Process remarks on the-way`: an earlier form"
    if len(openers) > 1:
        return None, "the record holds the item `Process remarks on the-way` more than once"
    start = openers[0]
    opener = REMARKS_OPENER.fullmatch(lines[start])
    base = remarks_check.indent_of(lines[start])
    markers: list[int] = []
    for line, inside_fence in zip(lines[start + 1 :], fenced[start + 1 :]):
        if not line.strip():
            continue
        indent = remarks_check.indent_of(line)
        if indent <= base or (not inside_fence and remarks_check.HEADING.fullmatch(line)):
            break
        if not inside_fence and remarks_check.MARKER.fullmatch(line):
            markers.append(indent)
    if markers:
        return markers.count(min(markers)), None
    if remarks_check.reads_none(opener.group("rest")):
        return 0, None
    return None, (
        "the item `Process remarks on the-way` holds no sub-items under it and does not "
        "read `none`: an earlier form"
    )


def stages_time(
    lines: list[str], fenced: list[bool], prefix: str, what: str
) -> tuple[int | None, str | None]:
    """The seconds a line of `stages.md` gives, or None with the reason."""
    values = [
        line[len(prefix) :].strip()
        for line, inside_fence in zip(lines, fenced)
        if not inside_fence and line.startswith(prefix)
    ]
    if not values:
        return None, f"`stages.md` holds no line `{prefix[2:-1]}`: an earlier form"
    if len(values) > 1:
        return None, f"`stages.md` holds the line `{prefix[2:-1]}` more than once"
    if values[0].casefold().startswith(UNKNOWN):
        return None, f"`stages.md` gives the {what} as unknown"
    match = DURATION.fullmatch(values[0])
    if not match:
        return None, f"`stages.md` gives the {what} in a form that is not h:mm:ss"
    hours, minutes, seconds = (int(part) for part in match.groups())
    return hours * 3600 + minutes * 60 + seconds, None


def has_line(lines: list[str], fenced: list[bool], prefix: str) -> bool:
    """Whether a line of `stages.md` outside code fences begins with `prefix`."""
    return any(not inside and line.startswith(prefix) for line, inside in zip(lines, fenced))


def missing_line(cycle: Cycle, prefix: str) -> str:
    """Record the time line `prefix` as a field `stages.md` lacks, and give the reason."""
    name = f"line {prefix[2:-1]}"
    cycle.missing.append(name)
    return missing_reason(name)


def token_count(text: str) -> int | None:
    digits = text.replace(",", "")
    if digits.isascii() and digits.isdigit() and len(digits) <= TOKEN_DIGITS:
        return int(digits)
    return None


def files_cell(text: str) -> tuple[frozenset[str] | None, bool]:
    """The files a cell *Files named* gives, and whether it reads as such: empty, `unknown`, or
    files of `reports/` joined by `, `."""
    if not text:
        return frozenset(), True
    if text == UNKNOWN:
        return None, True
    files = [part.strip() for part in text.split(",")]
    if not all(is_report_file(path) for path in files):
        return None, False
    return frozenset(files), True


@dataclass
class StageTable:
    """What `stages.md` gives for its cost, in the form its own signs name (WAY-337): the
    rows of the section of the newer form, or of the table of tokens by model of the older form
    (`older`); `named` is whether the section's table has the column *Files named*. `rows` is None
    with the `reason` where they cannot be read; `missing` holds the fields the form needs that the
    file lacks (WAY-416), which are no refusal of the form but a field not found."""

    rows: list[StageTokens] | None = None
    named: bool = False
    older: bool = False
    reason: str | None = None
    missing: list[str] = field(default_factory=list)


def missing_columns(found: list[str], needed, where: str) -> list[str]:
    """The fields that name each column of `needed` that the header row `found` lacks, in the
    order of `needed`."""
    return [f"column {name} of the table {where}" for name in needed if name not in found]


def stage_table(lines: list[str], fenced: list[bool]) -> StageTable:
    """The rows `stages.md` gives for the cost. The newer form is known by the heading of its
    section, and is read from the table of that section; without the heading the file is of the
    older form, read from its table of tokens by model. A file with neither lacks the section and
    the table (WAY-416)."""
    headings = [
        index
        for index, (line, inside) in enumerate(zip(lines, fenced))
        if not inside and line.strip() == STAGES_HEADING
    ]
    if len(headings) > 1:
        return StageTable(reason="`stages.md` holds that section more than once")
    if headings:
        return section_table(lines, fenced, headings[0])
    return older_table(lines, fenced)


def section_table(lines: list[str], fenced: list[bool], heading: int) -> StageTable:
    """The newer form: the rows of the table under the heading of the section. A heading with no
    table, or a table whose header row lacks one of the columns the form needs, is a field missing;
    the column *Files named* is never one: a section without it is the earlier form of the
    section. The two columns of the cache writes are a pair: with neither the table is of an earlier
    form, and with one the other is a field missing."""
    table: list[list[str]] = []
    for line, inside in zip(lines[heading + 1 :], fenced[heading + 1 :]):
        if inside:
            continue
        if line.startswith("#"):
            break
        if line.startswith("|"):
            table.append(table_cells(line))
    if not table:
        return StageTable(
            reason="the section in `stages.md` holds no table", missing=[FIELD_SECTION_TABLE]
        )
    where = f"of the section {SECTION_TITLE}"
    absent = missing_columns(table[0], STAGE_COLUMNS, where)
    written = [name for name in WRITE_COLUMNS if name in table[0]]
    if len(written) == 1:
        absent += missing_columns(
            table[0], [name for name in WRITE_COLUMNS if name not in written], where
        )
    if absent:
        return StageTable(
            reason="the table of the section in `stages.md` lacks a column", missing=absent
        )
    if table[0] not in SECTION_FORMS:
        return StageTable(
            reason=(
                "the table of the section in `stages.md` is not of the form the stage report gives"
            )
        )
    named = len(table[0]) > len(STAGE_COLUMNS)
    writes = len(table[0]) > len(STAGE_COLUMNS) + 1
    columns = len(table[0])
    body = [cells for cells in table[1:] if not is_separator(cells)]
    if not body:
        return StageTable(reason="the section in `stages.md` holds no stage row")
    rows: list[StageTokens] = []
    for cells in body:
        if len(cells) != columns:
            return StageTable(
                reason=(
                    f"a row of the section in `stages.md` has {len(cells)} cells, not {columns}"
                )
            )
        counts = [token_count(cells[index]) for index in (5, 6, 7)]
        if writes:
            counts += [token_count(cells[index]) for index in (9, 10)]
        if any(count is None for count in counts):
            return StageTable(
                reason=(
                    "a token count in the section of `stages.md` is not a number "
                    f"of at most {TOKEN_DIGITS} digits"
                )
            )
        row = StageTokens(cells[0], cells[1], cells[4], *counts[:3])
        if writes:
            row.write_5m, row.write_1h = counts[3], counts[4]
        if named:
            row.files, row.files_read = files_cell(cells[8])
        rows.append(row)
    return StageTable(rows=rows, named=named)


def older_table(lines: list[str], fenced: list[bool]) -> StageTable:
    """The older form: the rows of the table of tokens by model, the one table of `stages.md`
    whose header row begins with `Model`, found exactly once. Without it the file lacks the section
    and the table; written twice, no row is chosen and the cost is unknown with no field missing;
    a header row without one of the columns the cost needs is a field missing, and in another
    order, or with another column beside them, none is and the table is refused."""
    starts = [
        index
        for index, (line, inside) in enumerate(zip(lines, fenced))
        if not inside
        and line.startswith("|")
        and table_cells(line)[:1] == [MODEL_COLUMN]
        and (index == 0 or fenced[index - 1] or not lines[index - 1].startswith("|"))
    ]
    if not starts:
        return StageTable(
            reason=(
                "`stages.md` holds neither the section `"
                + SECTION_TITLE
                + "` nor a table of tokens by model"
            ),
            missing=[FIELD_SECTION, FIELD_OLDER_TABLE],
        )
    if len(starts) > 1:
        return StageTable(reason="`stages.md` holds the table of tokens by model more than once")
    start = starts[0]
    header = table_cells(lines[start])
    absent = missing_columns(header, OLDER_NEEDED, f"with the first cell {MODEL_COLUMN}")
    if absent:
        return StageTable(
            reason="the table of tokens by model in `stages.md` lacks a column", missing=absent
        )
    form = "the table of tokens by model in `stages.md` is not of the form the stage report gives"
    if header != OLDER_COLUMNS:
        return StageTable(reason=form)
    if (
        start + 1 >= len(lines)
        or fenced[start + 1]
        or not lines[start + 1].startswith("|")
        or not is_separator(table_cells(lines[start + 1]))
    ):
        return StageTable(reason=form)
    body: list[list[str]] = []
    for index in range(start + 2, len(lines)):
        if fenced[index] or not lines[index].startswith("|"):
            break
        body.append(table_cells(lines[index]))
    if not body:
        return StageTable(reason="the table of tokens by model in `stages.md` holds no model row")
    rows: list[StageTokens] = []
    for number, cells in enumerate(body, 1):
        if len(cells) != len(OLDER_COLUMNS):
            return StageTable(
                reason=(
                    f"a row of the table of tokens by model in `stages.md` has "
                    f"{len(cells)} cells, not {len(OLDER_COLUMNS)}"
                )
            )
        counts = [token_count(cells[index]) for index in range(1, len(OLDER_COLUMNS))]
        if any(count is None for count in counts):
            return StageTable(
                reason=(
                    "a token count in the table of tokens by model in "
                    f"`stages.md` is not a number of at most {TOKEN_DIGITS} "
                    "digits"
                )
            )
        rows.append(StageTokens(str(number), cells[0], cells[0], counts[1], counts[2], counts[3]))
    return StageTable(rows=rows, older=True)


def read_plan(lines: list[str], fenced: list[bool]) -> tuple[bool, int | None, str | None]:
    """The item *Plan* of a record: whether the plan is left out (the one-author route), the
    slices it made, or None with the reason. The count is the figure written just before the word
    `slices`, as in `8 slices`; with no such figure or with more than one, the count is not
    read."""
    items = item_texts(lines, fenced, ITEM_PLAN)
    if len(items) != 1:
        return False, None, item_count_reason(ITEM_PLAN, items)
    text = item_words(items[0][0], items[0][1])
    if reads_none_first(text):
        return True, None, None
    if SLICES_WORD.search(text) is None:
        return False, None, "the item `Plan` names no count of slices"
    figures = SLICES_COUNT.findall(text)
    if len(figures) != 1:
        return (
            False,
            None,
            ("the item `Plan` does not give one count of slices before the word `slices`"),
        )
    return False, int(figures[0]), None


def read_too_large(lines: list[str], fenced: list[bool]) -> tuple[int | None, str | None]:
    """The item *Slices returned too large*: 0 where it reads `none`; 1 where other text stands
    beside its colon, the lines under it being the details of that one slice; with nothing beside
    the colon, the number of its sub-items where it lists them; or None with the reason."""
    items = item_texts(lines, fenced, ITEM_TOO_LARGE)
    if len(items) != 1:
        return None, item_count_reason(ITEM_TOO_LARGE, items)
    rest, below = items[0]
    if reads_none_first(rest):
        if not any(text.strip() for text, _ in below):
            return 0, None
    elif rest.strip():
        return 1, None
    markers = [
        remarks_check.indent_of(text)
        for text, inside in below
        if not inside and remarks_check.MARKER.fullmatch(text)
    ]
    if rest.strip() or not markers:
        return None, (
            "the item `Slices returned too large` reads neither none nor a sub-item per slice"
        )
    base = min(markers)
    return sum(1 for indent in markers if indent == base), None


def process_questions(
    cycle: Cycle, lines: list[str] | None, fenced: list[bool] | None, reason: str | None
) -> None:
    """Read the questions of a process version from the cycle's record; a value that cannot be
    read is `unknown` with its reason, and the record missing makes all of them unknown."""
    if lines is None or fenced is None:
        cycle.unknown += [(ITEM_PLAN, reason), (ITEM_TOO_LARGE, reason)]
        return
    cycle.plan_left_out, cycle.planned, why = read_plan(lines, fenced)
    if cycle.plan_left_out:
        return
    if why:
        cycle.unknown.append((ITEM_PLAN, why))
    cycle.too_large, why = read_too_large(lines, fenced)
    if why:
        cycle.unknown.append((ITEM_TOO_LARGE, why))
    elif cycle.planned is not None and cycle.too_large > cycle.planned:
        cycle.too_large = None
        cycle.unknown.append(
            (ITEM_TOO_LARGE, "more slices are returned too large than the plan made")
        )


def missing_reason(name: str, file: str = "stages.md") -> str:
    return f"the file `{file}` of the copy lacks the field `{name}`"


def unknown_shares(cycle: Cycle, reason: str) -> None:
    cycle.unknown += [(REVIEW_SHARE, reason), (REMARKS_SHARE, reason)]


def remarks_files(entries: dict, prefix: bytes) -> list[str]:
    """The files of the human's remarks that the copy holds, as `reports/<name>`, sorted."""
    names = (
        path[len(prefix) :].decode("ascii", "replace")
        for path in entries
        if path.startswith(prefix)
    )
    return sorted(name for name in names if is_remarks_file(name))


def add_cost(
    cycle: Cycle,
    record_lines: list[str] | None,
    record_fenced: list[bool] | None,
    record_reason: str | None,
    stages_lines: list[str],
    stages_fenced: list[bool],
    prices: Prices,
    handoff_names: Callable[[str], frozenset[str] | None],
    copy_remarks: list[str],
) -> None:
    """The cycle's cost at the list's prices and the two shares of its fix rounds in it; a value
    that cannot be given is `unknown` with its reason, never zero. A field the form of `stages.md`
    needs and the file lacks is also put on the cycle's `missing`, for the `Error:` line (WAY-416).
    `handoff_names` gives the files of `reports/` that a handoff of the copy names, and
    `copy_remarks` the files of the human's remarks that the copy holds. A cost that lacks a
    whole correction is marked and gives no share, whatever the tie of turns to rounds."""
    table = stage_table(stages_lines, stages_fenced)
    if table.rows is None:
        if table.missing:
            for name in table.missing:
                cycle.missing.append(name)
                cycle.unknown.append(("Cost", missing_reason(name)))
                unknown_shares(cycle, missing_reason(name))
        else:
            cycle.unknown.append(("Cost", table.reason))
            unknown_shares(cycle, table.reason)
        return
    costs, reason = (priced_older if table.older else priced)(table.rows, prices)
    if costs is None:
        cycle.unknown.append(("Cost", reason))
        unknown_shares(cycle, reason)
        return
    total = sum(costs, Decimal(0))
    if total >= COST_CEILING:
        cycle.unknown.append(("Cost", "the cost is at or above the command's limit of 10^18 USD"))
        unknown_shares(cycle, "the cost is at or above the command's limit")
        return
    cycle.cost = total
    unseen = []
    if table.named:
        refreshed = frozenset()
        if record_lines is not None:
            refreshed = refresh_only_remarks(record_lines, record_fenced)
        wanted = [path for path in copy_remarks if path not in refreshed]
        unseen = unseen_corrections(table.rows, costs, wanted, handoff_names)
    if unseen:
        mark_incomplete(cycle, unseen)
        rounds, reason = None, record_reason
        if record_lines is not None:
            rounds, reason = review_rounds(record_lines, record_fenced)
        if rounds is None:
            # The reason of the shares is the missing correction, so the number needs its own.
            cycle.unknown.append(("Fix rounds", reason))
        else:
            cycle.rounds = len(rounds)
        return
    if table.older:
        # The table of tokens by model ties no round to the turns that served it: the shares are
        # unknown, but the number of rounds stands in the record.
        unknown_shares(cycle, OLDER_NO_TURNS)
    if record_lines is None:
        unknown_shares(cycle, record_reason)
        return
    rounds, reason = review_rounds(record_lines, record_fenced)
    if rounds is None:
        unknown_shares(cycle, reason)
        return
    cycle.rounds = len(rounds)
    if table.older:
        return
    shares, reason = fix_rounds_shares(table.rows, costs, total, table.named, rounds, handoff_names)
    if shares is None:
        unknown_shares(cycle, reason)
        return
    cycle.share_after_review, cycle.share_after_remarks = shares
    if cycle.share_after_review is None:
        cycle.unknown.append((REVIEW_SHARE, REVIEW_ALL_AFTER_REMARKS))
    opened = {entry.path for entry in rounds} | refresh_only_remarks(record_lines, record_fenced)
    unnamed = [path for path in copy_remarks if path not in opened]
    if unnamed:
        cycle.share_after_remarks = None
        cycle.unknown.append(
            (
                REMARKS_SHARE,
                f"the copy holds {first_of(unnamed)}, with which no sub-item of the item "
                "`Review rounds` opens: the record of the cycle and the report of its stages "
                "do not agree",
            )
        )


def first_of(paths: list[str]) -> str:
    """The first of `paths` in a reason, with the number of the others."""
    more = f" and {len(paths) - 1} more" if len(paths) > 1 else ""
    return f"`{paths[0]}`{more}"


def mark_incomplete(cycle: Cycle, unseen: list[str]) -> None:
    """Mark the cost as lacking the corrections of the remarks `unseen`: both shares would
    be divided by too small an amount."""
    reason = (
        f"the copy holds {first_of(unseen)}, which no message and no handoff file of a "
        "subagent turn in `stages.md` names: the cost lacks that correction"
    )
    cycle.incomplete = True
    cycle.unknown.append((COMPLETE_COST, reason))
    unknown_shares(cycle, reason)


def unseen_corrections(
    rows: list[StageTokens],
    costs: list[Decimal],
    remarks: list[str],
    handoff_names: Callable[[str], frozenset[str] | None],
) -> list[str]:
    """The files of `remarks` that no subagent turn was given, by its message or by its
    handoff file (WAY-337). None of them where the files the turns were given are not all
    known: nobody then established that a correction is missing. A turn with as many files
    as the stage report keeps may have been given more."""
    if not remarks:
        return []
    turns, _ = subagent_turns(rows, costs)
    if turns is None or any(files is None or len(files) >= MAX_FILES_NAMED for files, _ in turns):
        return []
    given = frozenset().union(*(files for files, _ in turns))
    unseen = set(remarks) - given
    for path in sorted(filter(is_handoff_file, given)):
        if not unseen:
            break
        named = handoff_names(path)
        if named is None:
            return []
        unseen.difference_update(named)
    return sorted(unseen)


def fix_rounds_shares(
    rows: list[StageTokens],
    costs: list[Decimal],
    total: Decimal,
    named: bool,
    rounds: list[FixRound],
    handoff_names: Callable[[str], frozenset[str]],
) -> tuple[tuple[Decimal | None, Decimal] | None, str | None]:
    """The shares of the cost spent in the fix rounds the record names, first after a review and
    second after the human's remarks: the cost of the subagent turns that serve a round (WAY-438),
    each turn once, over the cycle's cost, a turn of both kinds in the second (WAY-337). None with
    the reason where they cannot be given. The first alone is None where the record names a round
    after a review and each turn of such rounds is counted in the second, since `0.0%` says that
    the cycle had no such round."""
    if not named:
        return None, f"`stages.md` has no column `{FILES_COLUMN}`: an earlier form"
    if total == 0:
        return None, "the stages hold no tokens"
    turns, reason = subagent_turns(rows, costs)
    if turns is None:
        return None, reason
    findings = frozenset().union(*(entry.findings for entry in rounds))
    extra = {
        path
        for files, _ in turns
        if files is not None
        for path in files
        if is_findings_file(path) and path not in findings
    }
    if extra:
        return None, (
            f"{len(extra)} findings file(s) the subagent turns were given are not named by "
            f"the item `Review rounds`, which names {len(rounds)}: the record and "
            "`stages.md` do not agree"
        )
    unread = sum(files is None for files, _ in turns)
    if unread:
        # Such a turn may be a fix or the review of a fix: neither `none` nor a share without it
        # can be told.
        return None, (
            f"the message of {unread} subagent turn(s) could not be read, so whether they "
            "serve a fix round is not known"
        )
    unread_handoffs = []

    def noting(path: str) -> frozenset[str] | None:
        named = handoff_names(path)
        if named is None:
            unread_handoffs.append(path)
        return named

    serving, after_remarks, pointing = tied_turns([files for files, _ in turns], rounds, noting)
    for entry, found in zip(rounds, pointing):
        if len(found) < 2:
            unread_note = ""
            if unread_handoffs:
                unread_note = (
                    f"; the handoff file {first_of(sorted(unread_handoffs))} could not be read"
                )
            return None, (
                f"the round that opens with `{entry.path}` in the item `Review rounds` "
                f"is tied to {len(found)} subagent turn(s), and a round has a fix and the "
                f"review of that fix{unread_note}"
            )
    review, remarks = (
        sum((turns[index][1] for index in kind), Decimal(0)) / total * 100
        for kind in (serving - after_remarks, after_remarks)
    )
    reviewed = any(not is_remarks_file(entry.path) for entry in rounds)
    if reviewed and serving <= after_remarks:
        review = None
    return (review, remarks), None


def subagent_turns(
    rows: list[StageTokens], costs: list[Decimal]
) -> tuple[list[tuple[frozenset[str] | None, Decimal]] | None, str | None]:
    """The turns of subagents in their order, each as the files it was given and its cost, or
    None with the reason where the rows do not tell them."""
    turns: dict[str, tuple[frozenset[str] | None, Decimal]] = {}
    names: dict[str, str] = {}
    for row, cost in zip(rows, costs):
        if is_orchestrator_row(row.name):
            continue
        if not row.files_read:
            return None, (
                f"the cell `{FILES_COLUMN}` of stage `{row.name[:TEXT_CAP]}` is not a list of "
                "files of `reports/`"
            )
        if row.number in turns:
            # The model rows of one turn repeat its stage and its files; rows that disagree do
            # not tell which of them the turn was given.
            files, spent = turns[row.number]
            if names[row.number] != row.name or files != row.files:
                return None, (
                    f"the rows of stage number {row.number[:TEXT_CAP]} disagree in their stage "
                    f"or in their cell `{FILES_COLUMN}`"
                )
            turns[row.number] = (files, spent + cost)
        else:
            turns[row.number] = (row.files, cost)
            names[row.number] = row.name
    return list(turns.values()), None


# The ties of turns to rounds (WAY-438). Each keeps at most two turns of a round or of a file,
# since a round needs no more, so that no crafted record or stage report makes the count of each
# round's turns grow with the product of the two.


def tied_turns(
    turns: list[frozenset[str]],
    rounds: list[FixRound],
    handoff_names: Callable[[str], frozenset[str]],
) -> tuple[set[int], set[int], list[set[int]]]:
    """The turns that serve a fix round, as their places in `turns`, the files each turn was
    given; those of them that serve a correction after the human's remarks; and for each round up
    to two of its turns."""
    by_file: dict[str, list[int]] = {}
    for index, files in enumerate(turns):
        for path in files:
            add_turn(by_file, path, index)
    pointing = [two_turns(by_file, entry.findings) for entry in rounds]
    findings = frozenset().union(*(entry.findings for entry in rounds))
    remarks = frozenset().union(
        *(entry.findings for entry in rounds if is_remarks_file(entry.path))
    )
    serving = {index for index, files in enumerate(turns) if not files.isdisjoint(findings)}
    after_remarks = {index for index, files in enumerate(turns) if not files.isdisjoint(remarks)}
    for tied, tied_after_remarks in (
        tie_by_handoff(turns, rounds, pointing, remarks, handoff_names),
        tie_by_report(turns, rounds, pointing),
    ):
        serving |= tied
        after_remarks |= tied_after_remarks
    return serving, after_remarks, pointing


def add_turn(by_file: dict[str, list[int]], path: str, index: int) -> None:
    found = by_file.setdefault(path, [])
    if len(found) < 2 and index not in found:
        found.append(index)


def two_turns(by_file: dict[str, list[int]], files: frozenset[str]) -> set[int]:
    found: set[int] = set()
    for path in files:
        found.update(by_file.get(path, ()))
        if len(found) >= 2:
            break
    return found


def tie_by_handoff(
    turns: list[frozenset[str]],
    rounds: list[FixRound],
    pointing: list[set[int]],
    remarks: frozenset[str],
    handoff_names: Callable[[str], frozenset[str]],
) -> tuple[set[int], set[int]]:
    """The turns whose handoff names a findings file or the human's remarks of a round that fewer
    than two turns point to, and those of them whose handoff names one of `remarks`; adds them to
    that round's `pointing`. A round may open with another file, such as the report of the review
    that raised its findings, whose handoff names it as the file to write: that review is no part
    of the round. Each handoff is read once, and none where no round lacks a turn."""
    lacking = [(entry, found) for entry, found in zip(rounds, pointing) if len(found) < 2]
    wanted = {
        path
        for entry, _ in lacking
        for path in entry.findings
        if is_findings_file(path) or is_remarks_file(path)
    }
    if not wanted:
        return set(), set()
    given: dict[str, list[int]] = {}
    for index, files in enumerate(turns):
        for path in filter(is_handoff_file, files):
            given.setdefault(path, []).append(index)
    tied: set[int] = set()
    tied_after_remarks: set[int] = set()
    by_file: dict[str, list[int]] = {}
    for handoff, indexes in given.items():
        named = (handoff_names(handoff) or frozenset()) & wanted
        if not named:
            continue
        tied.update(indexes)
        if not named.isdisjoint(remarks):
            tied_after_remarks.update(indexes)
        for path in named:
            for index in indexes[:2]:
                add_turn(by_file, path, index)
    for entry, found in lacking:
        found |= two_turns(by_file, entry.findings)
    return tied, tied_after_remarks


def tie_by_report(
    turns: list[frozenset[str]], rounds: list[FixRound], pointing: list[set[int]]
) -> tuple[set[int], set[int]]:
    """The turns that, later than the one turn of a round, name a report of that round's text and
    no findings file and no remarks of the human, and those of them whose round is a correction
    after the human's remarks; adds one of them to that round's `pointing`."""
    single = [
        (entry, found, min(found)) for entry, found in zip(rounds, pointing) if len(found) == 1
    ]
    earliest: dict[str, int] = {}
    earliest_after_remarks: dict[str, int] = {}
    for entry, _, first in single:
        for path in entry.reports:
            earliest[path] = min(first, earliest.get(path, first))
            if is_remarks_file(entry.path):
                earliest_after_remarks[path] = min(first, earliest_after_remarks.get(path, first))
    tied: set[int] = set()
    tied_after_remarks: set[int] = set()
    latest: dict[str, int] = {}
    for index, files in enumerate(turns):
        if any(is_findings_file(path) or is_remarks_file(path) for path in files):
            continue
        for path in files:
            if path in earliest:
                latest[path] = index
                if earliest[path] < index:
                    tied.add(index)
                if earliest_after_remarks.get(path, index) < index:
                    tied_after_remarks.add(index)
    for entry, found, first in single:
        last = max((latest[path] for path in entry.reports if path in latest), default=first)
        if last > first:
            found.add(last)
    return tied, tied_after_remarks


def tree_entries(git: Git, commit: str) -> dict[bytes, tuple[bytes, bytes, str, str]]:
    """Every file under docs/task-cycles/ at a commit: its mode, type, object and size."""
    raw = git.run("ls-tree", "-r", "-z", "-l", "--full-tree", commit, "--", ":(literal)" + RECORDS)
    found = {}
    for entry in raw.split(b"\0"):
        if entry:
            metadata, path = entry.split(b"\t", 1)
            mode, kind, sha, size = metadata.split()
            found[path] = (mode, kind, sha.decode("ascii"), size.decode("ascii"))
    return found


def read_file(git: Git, entries: dict, path: bytes) -> tuple[str | None, str | None]:
    """The text of a file of the copy, or None with the reason; a symbolic link or a submodule
    is not followed."""
    name = path.rsplit(b"/", 1)[-1].decode("ascii")
    if path not in entries:
        return None, f"the copy holds no `{name}`"
    mode, kind, sha, size = entries[path]
    if kind != b"blob" or not mode.startswith(b"100"):
        return None, f"`{name}` of the copy is no regular file"
    if not size.isdigit() or int(size) > MAX_BYTES:
        return None, f"`{name}` of the copy is larger than {MAX_BYTES} bytes"
    data = git.run("cat-file", "blob", sha)
    try:
        return data.decode("utf-8-sig"), None
    except UnicodeDecodeError:
        return None, f"`{name}` of the copy is not UTF-8"


def handoff_reader(
    git: Git, entries: dict, prefix: bytes
) -> Callable[[str], frozenset[str] | None]:
    """What gives the files of `reports/` that the handoff `path` of the copy names, or None
    where it cannot be read, a failure of git included. Nothing it gave is kept, since a
    crafted copy may hold any number of large handoffs (WAY-48)."""

    def names(path: str) -> frozenset[str] | None:
        try:
            text, _ = read_file(git, entries, prefix + path.encode("ascii"))
        except GitError, ValueError, UnicodeError:
            return None
        return None if text is None else files_in(text)

    return names


def read_optional(
    git: Git, entries: dict, prefix: bytes, name: str
) -> tuple[str | None, str | None]:
    """The text of a file of the copy that an earlier form lacks, or None with the reason: the
    copy may be of an earlier cycle or of one whose script failed."""
    path = prefix + name.encode("ascii")
    if path not in entries:
        return None, (
            f"the copy holds no `{name}`: {ABSENCE_CAUSES[name]} "
            "(the record's *Verification* says which)"
        )
    return read_file(git, entries, path)


def guarded_optional(
    git: Git, entries: dict, prefix: bytes, name: str
) -> tuple[str | None, str | None]:
    """`read_optional`, with a failure of git on this file given as its reason."""
    try:
        return read_optional(git, entries, prefix, name)
    except (GitError, ValueError, UnicodeError) as error:
        return None, f"git could not read the copy: {display(error)}"


def measure_fits(label: str, value: str) -> bool:
    """Whether a value of `mechanism_measures.md` is what its label gives: a whole number, and for
    the share a number of percent up to 100."""
    if label == SHARE_LABEL:
        found = MEASURE_SHARE.fullmatch(value)
        return found is not None and Decimal(found.group(1)) <= 100
    return MEASURE_WHOLE.fullmatch(value) is not None


def read_measures(cycle: Cycle, text: str | None, reason: str | None) -> None:
    """Read the cycle-level lines of `mechanism_measures.md` by their labels. A label the
    file lacks is a missing field: then every value of the file is unknown, and the field is named
    for the `Error:` line (WAY-416). A label written twice, a value that is not what its label gives
    or `unknown` is unknown with its reason, and the count goes on."""
    if text is None:
        cycle.unknown.append(("Mechanism measures", reason))
        return
    lines = remarks_check.split_lines(text)
    fenced = remarks_check.fenced_flags(lines)
    found = {label: header_fields(lines, fenced, label) for label in MEASURE_LABELS}
    absent = [label for label in MEASURE_LABELS if not found[label]]
    if absent:
        for label in MEASURE_LABELS:
            if label in absent:
                cycle.missing_in.append((MEASURES_FILE, label))
                cycle.unknown.append((label, missing_reason(label, MEASURES_FILE)))
            else:
                cycle.unknown.append(
                    (label, f"`{MEASURES_FILE}` lacks a field, so its values are unknown")
                )
        return
    for label in MEASURE_LABELS:
        values = found[label]
        if len(values) > 1:
            cycle.unknown.append(
                (label, f"`{MEASURES_FILE}` holds the line `{label}` more than once")
            )
        elif values[0] == UNKNOWN:
            cycle.unknown.append((label, f"`{MEASURES_FILE}` gives it as unknown"))
        elif measure_fits(label, values[0]):
            cycle.measures[label] = values[0]
        else:
            cycle.unknown.append(
                (label, f"`{MEASURES_FILE}` gives it in a form that is not what its label gives")
            )
