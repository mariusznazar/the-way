"""The text of a cell of a Markdown table that a script of the task cycle writes from text it does not
control, such as a gate's output or a transcript.

Imported by `gate_times.py` and `cycle_measures.py`, never run.
"""

import unicodedata


def cell(text: str) -> str:
    """The text on one line, with each bar and control character replaced, so that it cannot break
    the table."""
    cleaned = "".join(" " if unicodedata.category(char).startswith("C") else char for char in text)
    return " ".join(cleaned.split()).replace("|", "/")
