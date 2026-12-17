"""Tests of `command_line.py`, which the scripts of several parts import.

Run from the root of the-way: python -B gate/run_tests.py elements/common
"""

import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from command_line import Parser, display  # noqa: E402


class ScriptError(Exception):
    pass


class DisplayTest(unittest.TestCase):
    def test_a_character_that_does_not_print_is_written_as_its_escape(self) -> None:
        # Break caught: a file name or a text of a file that splits a report line or drives the
        # terminal that shows it (WAY-48). The escapes are those of Python's `ascii`.
        cases = (
            ("a\nb", r"a\nb"),
            ("a\r\tb", r"a\r\tb"),
            ("\x1b[31m", r"\x1b[31m"),
            ("a\u2028b", r"a\u2028b"),
            ("a\udcffb", r"a\udcffb"),
            ("zażółć | x", "zażółć | x"),
        )
        for given, shown in cases:
            with self.subTest(given=ascii(given)):
                self.assertEqual(shown, display(given))

    def test_a_value_that_is_no_text_is_shown_as_its_text(self) -> None:
        self.assertEqual(r"two\nlines", display(ScriptError("two\nlines")))


class ParserTest(unittest.TestCase):
    def test_a_wrong_argument_raises_the_scripts_own_error_and_ends_no_process(self) -> None:
        # Break caught: the parser's own exit, with its usage text, in place of the one form in
        # which the script reports its errors.
        parser = Parser(ScriptError, prog="tool.py")
        parser.add_argument("path")
        with self.assertRaisesRegex(ScriptError, "path"):
            parser.parse_args([])


if __name__ == "__main__":
    unittest.main()
