"""What scripts of the-way share for their command line: the parser that raises its complaints as the
script's own error, and text a script does not control held inside one line of its output.
"""

from __future__ import annotations

import argparse


class Parser(argparse.ArgumentParser):
    """Raises the parser's complaints as the given error, so that they get the script's own form."""

    def __init__(self, failure: type[Exception], **options) -> None:
        super().__init__(**options)
        self.failure = failure

    def error(self, message: str) -> None:  # type: ignore[override]
        raise self.failure(message)


def display(value: object) -> str:
    """The value's text with each character that does not print written as its escape, so that text
    from a file, a file name or git cannot break the report line."""
    return "".join(char if char.isprintable() else ascii(char)[1:-1] for char in str(value))
