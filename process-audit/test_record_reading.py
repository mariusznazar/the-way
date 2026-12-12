"""Tests of process-audit/record_reading.py: the item `Slices returned too large` of a cycle record,
read from the lines of a record written out here, with no file and no git. The reading of a record
and of its files in git history, as the count makes it, is tested in
process-audit/test_audit_count.py and process-audit/test_process_versions.py.

Run from the root of the-way: python -B gate/run_tests.py process-audit
"""

import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "task-cycle"))

import remarks_check  # noqa: E402
from record_reading import read_too_large  # noqa: E402

# The expected counts are those of the task's To do 3: the text beside the colon is one slice
# returned too large, the lines under it being its details; `none` is 0; sub-items with nothing
# beside the colon are a slice each.
NOT_READ = "the item `Slices returned too large` reads neither none nor a sub-item per slice"


def too_large(item: str) -> tuple[int | None, str | None]:
    """The reading of a record whose item `Slices returned too large` is `item`, the text after its
    colon, followed by another item."""
    text = f"- Slices returned too large:{item}\n- Agent waiting: the blocking tool\n"
    lines = remarks_check.split_lines(text)
    return read_too_large(lines, remarks_check.fenced_flags(lines))


class SlicesReturnedTooLarge(unittest.TestCase):
    def test_the_text_beside_the_colon_is_one_slice(self):
        item = " slice 4, reports/slice-4.md, last commit 1a2b3c4; split into 5 and 6"
        self.assertEqual((1, None), too_large(item))

    def test_the_lines_under_that_text_are_details_of_the_one_slice(self):
        for label, below in (
            ("plain lines", "\n  its report reports/slice-4.md,\n  reset to 1a2b3c4"),
            ("sub-items", "\n  - its report reports/slice-4.md\n  - split into 5 and 6"),
        ):
            with self.subTest(label):
                self.assertEqual((1, None), too_large(" slice 4" + below))

    def test_sub_items_with_nothing_beside_the_colon_are_a_slice_each(self):
        item = "\n  - slice 2, split into 7 and 8\n    - its report\n  - slice 4"
        self.assertEqual((2, None), too_large(item))

    def test_none_alone_is_no_slice(self):
        for item in (" none", " `none`", " none."):
            with self.subTest(item):
                self.assertEqual((0, None), too_large(item))

    def test_none_with_lines_under_it_is_not_a_slice_and_is_not_read(self):
        for label, below in (
            ("a plain line", "\n  slice 4 came back"),
            ("a sub-item", "\n  - slice 4"),
        ):
            with self.subTest(label):
                self.assertEqual((None, NOT_READ), too_large(" none" + below))

    def test_nothing_beside_the_colon_and_no_sub_item_is_not_read(self):
        for label, item in (("nothing", ""), ("plain lines", "\n  slice 4 came back")):
            with self.subTest(label):
                self.assertEqual((None, NOT_READ), too_large(item))


if __name__ == "__main__":
    unittest.main()
