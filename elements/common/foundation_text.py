"""The ways `foundation_check.py` reads the text of the entries of a foundation: the blocks a heading
opens, the fields of a block, the items of a list, the rows of a table and the binding sentences of
a decision, cut into paragraphs, with the place where a sentence of one begins, and the limits of
a paragraph and of all the binding sentences of a decision (WAY-05).

The module is imported by `foundation_check.py`, which reports what the text breaks, and by
`project-level/readiness_check.py`, which reports the same limits in the projected decisions of a
definition; the scripts that import other names from `foundation_check.py` get these through it.
Importing it runs nothing. It reads no file and asks no git.
"""

import re
import sys
from bisect import bisect_right

sys.dont_write_bytecode = True

FIELD = re.compile(r"^- \*\*(.+?):\*\*(?: (.*))?$")
ITEM = re.compile(r"[^·,\n]+")
QUOTED = re.compile(r"\"[^\"]*\"|[\u201c\u201e][^\u201d]*\u201d")
OPENER = re.compile(r"[\"\u201c\u201e]")
CLOSERS = {'"': '"', "\u201c": "\u201d", "\u201e": "\u201d"}
# The limits of a paragraph of the binding sentences of a decision, and of all of them (WAY-05).
SENTENCE_LIMIT = 3
WORD_LIMIT = 300
ENTRY_LIMIT = 600


def blocks(lines, level):
    """(line number, heading, [(line number, line)]) of each block a heading of a level opens."""
    found, current = [], None
    for number, line in enumerate(lines, start=1):
        if line.startswith("#"):
            current = [] if line.startswith(level) else None
            if current is not None:
                found.append((number, line, current))
        elif current is not None:
            current.append((number, line))
    return found


def fields(body):
    """{name: (value, [line number of each line of the value])} of the fields `- **Name:**
    value` of a block; a field's value goes on over the indented lines that follow it."""
    found, current = {}, None
    for number, line in body:
        match = FIELD.match(line)
        if match:
            current = match.group(1) if match.group(1) not in found else None
            if current:
                found[current] = [(match.group(2) or "").strip(), [number]]
        elif current and line.strip() and line[:1].isspace():
            found[current][0] += "\n" + line.strip()
            found[current][1].append(number)
        else:
            current = None
    return {name: tuple(value) for name, value in found.items()}


def located(found, name, pattern=None):
    """(word, line number) of each item of a field's list joined by ` · ` or `, `, or of each
    item inside what the first group of a pattern matches in the field's value."""
    value, lines = found.get(name, ("", [0]))
    spans = (
        [(match.start(1), match.group(1)) for match in pattern.finditer(value)]
        if pattern
        else [(0, value)]
    )
    for start, text in spans:
        for item in ITEM.finditer(text):
            word = item.group(0).strip().strip("`").strip()
            if word:
                yield word, lines[value.count("\n", 0, start + item.start())]


def binding(body):
    """The binding sentences of an entry, as paragraphs: the lines before its first field, or
    before its *Rationale* or *Rejected*, cut into paragraphs at blank lines, each with every run of
    spaces and line breaks made one space and its ends trimmed."""
    paragraphs, current = [], []
    for _, line in body:
        if FIELD.match(line) or line.startswith(("*Rationale:*", "*Rejected:*")):
            break
        if line.strip():
            current.append(line)
        elif current:
            paragraphs.append(" ".join(" ".join(current).split()))
            current = []
    if current:
        paragraphs.append(" ".join(" ".join(current).split()))
    return paragraphs


def quoted_spans(paragraph):
    """(start, end) of each passage of the paragraph between quotation marks, as `QUOTED` finds
    them one after another. Each opener looks for its closer once, at the next closing mark after
    it, and a kind of closer that is missing once is missing for every opener after it, so the
    time grows with the length of the paragraph in every case."""
    spans, position, missing = [], 0, set()
    while opener := OPENER.search(paragraph, position):
        start = opener.start()
        closer = CLOSERS[opener.group()]
        end = -1 if closer in missing else paragraph.find(closer, start + 1)
        if end < 0:
            missing.add(closer)
            position = start + 1
        else:
            spans.append((start, end + 1))
            position = end + 1
    return spans


def begins_sentence(paragraph, start, spans=None):
    """Whether a sentence of the paragraph begins at `start`: at the start of the paragraph, or after
    a full stop and a space, the full stop standing outside a passage between quotation marks.
    `spans` is `quoted_spans(paragraph)`, which a caller that asks of many places gives once."""
    if start == 0:
        return True
    stop = start - 2
    if paragraph[stop:start] != ". ":
        return False
    if spans is None:
        spans = quoted_spans(paragraph)
    # The passages do not overlap, so the last one that starts at or before the stop is the only
    # one the stop can stand in.
    before = bisect_right(spans, (stop, len(paragraph) + 1)) - 1
    return before < 0 or stop >= spans[before][1]


def excess(paragraph):
    """The measures of a paragraph of binding sentences that stand over their limits, each as
    `4 sentences (at most 3)` or `301 words (at most 300)`. A sentence begins as `begins_sentence`
    gives it; a word is a run of characters between spaces."""
    spans = quoted_spans(paragraph)
    stops = re.finditer(r"\. ", paragraph)
    sentences = 1 + sum(begins_sentence(paragraph, stop.end(), spans) for stop in stops)
    measures = (
        (sentences, "sentences", SENTENCE_LIMIT),
        (len(paragraph.split()), "words", WORD_LIMIT),
    )
    return ["%d %s (at most %d)" % (n, name, limit) for n, name, limit in measures if n > limit]


def measures(paragraphs):
    """The measures of the binding sentences of a decision, given as its paragraphs, that stand
    over their limits (WAY-05): each as `paragraph 2 of its binding sentences has 4 sentences (at
    most 3)`, and the words of all the paragraphs together over ENTRY_LIMIT."""
    found = [
        "paragraph %d of its binding sentences has %s" % (number, " and ".join(over))
        for number, paragraph in enumerate(paragraphs, start=1)
        if (over := excess(paragraph))
    ]
    words = sum(len(paragraph.split()) for paragraph in paragraphs)
    if words > ENTRY_LIMIT:
        found.append(
            "its binding sentences have %d words in all (at most %d)" % (words, ENTRY_LIMIT)
        )
    return found


def table(lines, title):
    """(line number, cells) of each row of the table under `## title`, header and separator
    row left out, the header's cells first as row 0."""
    rows, inside = [], False
    for number, line in enumerate(lines, start=1):
        if line.startswith("#"):
            inside = line.strip() == "## " + title
        elif inside and line.strip().startswith("|"):
            cells = [cell.strip().strip("`").strip() for cell in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                rows.append((number, cells))
    return rows


def items(value):
    """The items of a list joined by ` · ` or `, `, over its lines."""
    return [item.strip().strip("`").strip() for item in re.split(r"[·,\n]", value) if item.strip()]
