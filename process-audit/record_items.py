"""The reading of the item `Review rounds` of a cycle record (`task-cycle/record_template.md`), which
gives the findings files of the fix rounds, and the helpers that cut an item out of the record's
lines. `process-audit/audit_count.py` imports it and gives it the lines of a record it read from git
history; the lines are untrusted input and are read in one pass, with no pattern that tries a line
again (WAY-48).

Each sub-item of the item `Review rounds` opens in one of three forms (WAY-337):

- ``findings `reports/<file>.md` `` is a fix round; an old mark after the path, `, contradiction yes`
  or `, contradiction no`, is read as no part of the round, so a record with the mark and the same
  record without it give the same fix rounds;
- ``review `reports/<file>.md`, PASS`` is a review that passed with no fix, which is no fix round;
- ``spec `reports/<file>.md` `` with nothing after it but the end or a colon is the round of the
  review of a spec, a fix round with its findings file.

Only the start of each sub-item is read, and a line at the left margin ends the item.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "task-cycle"))
import remarks_check  # noqa: E402  the cutting of a record's lines, shared with its check

# A file of the cycle's `reports/` as `task-cycle/cycle_stages.py` writes it and as the record's
# item `Review rounds` names a findings file: a name that starts with a letter, a digit or `_`,
# holds letters, digits, `_`, `-` and `.`, ends in `.md` and is at most 120 characters long. The
# repetition is bounded and nothing follows it but the end, so no text makes it try again.
REPORT_FILE = re.compile(r"reports/[A-Za-z0-9_][A-Za-z0-9_.-]{0,116}\.md")
ROUNDS_LABEL = "Review rounds"
# The three forms of a sub-item of the item `Review rounds` (`task-cycle/record_template.md`), each
# read only at the start of the sub-item's text. The form of a fix round takes the path alone: an
# old mark after it, `, contradiction yes` or `no`, is no part of the path and is not read, so the
# round is the same with or without it. The form of a spec's round ends at the colon or at the end
# of the text, so a mark after its path, `, contradiction`, leaves it in no form. Every repetition
# is bounded, and nothing is tried again.
ROUND_ENTRY = re.compile(r"findings `([^`\n]{1,200})`")
REVIEW_ENTRY = re.compile(r"review `([^`\n]{1,200})`, PASS(?=:|$)")
SPEC_ENTRY = re.compile(r"spec `([^`\n]{1,200})`(?=:|$)")
FINDINGS = "findings"
REVIEW = "review"
SPEC = "spec"


def header_field(line: str) -> tuple[str, str] | None:
    """The label and the value of a header line `- <label>: <value>`, or None. It is cut at the
    first colon in one pass, never by a pattern that could try every way of splitting a run of
    blanks, so that no crafted line costs more than its length."""
    if line[:1] != "-" or line[1:2] not in (" ", "\t"):
        return None
    label, colon, value = line[1:].partition(":")
    label = label.strip(" \t")
    if not colon or not label:
        return None
    return label, value.strip(" \t")


def is_report_file(path: str) -> bool:
    """A file of `reports/` written as `reports/<name>` in the form REPORT_FILE gives, with no
    `..` in it."""
    return REPORT_FILE.fullmatch(path) is not None and ".." not in path


@dataclass(frozen=True)
class Round:
    """A sub-item of the item `Review rounds`: its form (FINDINGS, REVIEW or SPEC) and the report
    it names."""

    kind: str
    path: str


def rounds_item(lines: list[str], fenced: list[bool]) -> tuple[list[str] | None, str | None]:
    """The texts of the sub-items of the record's item `Review rounds`, the
    ones at its first indent,
    or [] where the item reads `none`; None with the reason where the item is missing, doubled, or
    holds neither `none` nor sub-items, or text beside its sub-items. Outside code fences only; one
    pass over the lines."""
    openers = [
        index
        for index, line in enumerate(lines)
        if not fenced[index]
        and line.startswith("- ")
        and (header_field(line) or ("", ""))[0] == ROUNDS_LABEL
    ]
    if not openers:
        return None, "the record holds no item `Review rounds`: an earlier form"
    if len(openers) > 1:
        return None, "the record holds the item `Review rounds` more than once"
    start = openers[0]
    rest = header_field(lines[start])[1]
    markers: list[tuple[int, str]] = []
    for line, inside in zip(lines[start + 1 :], fenced[start + 1 :]):
        if not line.strip():
            continue
        indent = remarks_check.indent_of(line)
        if indent == 0:
            break
        marker = None if inside else remarks_check.MARKER.fullmatch(line)
        if marker:
            markers.append((indent, marker.group("text")))
    if not markers:
        if remarks_check.reads_none(rest):
            return [], None
        return None, (
            "the item `Review rounds` names no findings file: it reads neither `none` nor "
            "a sub-item for each round"
        )
    if rest:
        return None, "the item `Review rounds` holds text beside its sub-items"
    base = min(indent for indent, _ in markers)
    return [text for indent, text in markers if indent == base], None


def round_of(text: str) -> Round | None:
    """The sub-item that `text` is, in one of the three forms, or None. The path stands in the form
    of a file of `reports/`."""
    entry = ROUND_ENTRY.match(text)
    if entry and is_report_file(entry.group(1)):
        return Round(FINDINGS, entry.group(1))
    entry = REVIEW_ENTRY.match(text)
    if entry and is_report_file(entry.group(1)):
        return Round(REVIEW, entry.group(1))
    entry = SPEC_ENTRY.match(text)
    if entry and is_report_file(entry.group(1)):
        return Round(SPEC, entry.group(1))
    return None


def read_rounds(lines: list[str], fenced: list[bool]) -> tuple[list[Round] | None, str | None]:
    """The sub-items of the record's item `Review rounds`, in their order, each in one of its
    three forms; [] where the item reads `none`. None with the reason where the item is not in its
    form, a sub-item is in none of its forms, or a findings file is named twice."""
    texts, reason = rounds_item(lines, fenced)
    if texts is None:
        return None, reason
    rounds: list[Round] = []
    findings: set[str] = set()
    for text in texts:
        entry = round_of(text)
        if entry is None:
            return None, (
                "a sub-item of the item `Review rounds` names no findings file and is in none "
                "of its forms: it opens with the word findings and reports/<file>.md between "
                "backticks, with the word review, reports/<file>.md between backticks and PASS, "
                "or with the word spec and reports/<file>.md between backticks, nothing after "
                "them but a colon"
            )
        # A findings file named twice, in either form, keeps the item from being read: a spec's
        # findings file counts as one of the findings files the rounds name.
        if entry.kind in (FINDINGS, SPEC):
            if entry.path in findings:
                return None, "the item `Review rounds` names a findings file twice"
            findings.add(entry.path)
        rounds.append(entry)
    return rounds, None


def review_rounds(lines: list[str], fenced: list[bool]) -> tuple[list[str] | None, str | None]:
    """The findings files of the fix rounds that the record's item `Review rounds` names, in its
    form: the item reading `none`, or nothing after its colon and one sub-item indented under it for
    each round, opening with the word `findings` or `spec` and `reports/<file>.md` between
    backticks. The round of a spec's review is a fix round and gives its file (WAY-337). A
    sub-item of a review that passed with no fix is no fix round and gives no file. None with the
    reason where the item is missing, doubled, or not in that form."""
    rounds, reason = read_rounds(lines, fenced)
    if rounds is None:
        return None, reason
    return [entry.path for entry in rounds if entry.kind in (FINDINGS, SPEC)], None


def item_texts(
    lines: list[str], fenced: list[bool], label: str
) -> list[tuple[str, list[tuple[str, bool]]]]:
    """The items `- <label>: ...` of a record outside code fences, each as its text on its line and
    the lines indented under it with their fence flags. The whole record is read, since the items
    of the spec and the plan sit below the header. One pass: each item reads down to the next line
    that starts at the margin: a line written there, a continuation of a
    sub-item included, is no part
    of the item and is not read."""
    found = []
    for index, line in enumerate(lines):
        if fenced[index] or not line.startswith("- "):
            continue
        field_found = header_field(line)
        if field_found is None or field_found[0] != label:
            continue
        below = []
        for next_index in range(index + 1, len(lines)):
            text = lines[next_index]
            if not text.strip():
                continue
            if remarks_check.indent_of(text) == 0:
                break
            below.append((text, fenced[next_index]))
        found.append((field_found[1], below))
    return found


def item_count_reason(label: str, items: list) -> str:
    return (
        f"the record holds the item `{label}` more than once"
        if items
        else f"the record holds no item `{label}`"
    )


def item_words(rest: str, below: list[tuple[str, bool]]) -> str:
    """The item's text: its line and the lines under it, joined."""
    return " ".join([rest] + [text.strip() for text, _ in below if text.strip()]).strip()


def reads_none_first(text: str) -> bool:
    """Whether the text opens with the word `none`, as `none on the one-author route` does."""
    word = text.strip(" \t*_`.").casefold()
    return word.startswith("none") and not word[4:5].isalnum()
