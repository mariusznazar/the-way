"""Tests of task-cycle/handoff_rows_check.py on a handoff and a frozen task written for the tests.

Each test runs the command as the orchestrator does, as a process started in a temporary directory
that holds a handoff and a task. The expected lines are written out here, from the description at
the head of the script, never taken from the script. The handoff's copied section runs under
`### Slice `; the task's table stands under `## Settlements to record`.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMAND = HERE / "handoff_rows_check.py"
MARKER = "Rows of the task's *Settlements to record* that the section above names:"
ROW_ONE = "- row 1 — First settlement with `code` words."
ROW_TWO = "- row 2 — Second settlement, plain."
ROW_THREE = "- row 3 — Third settlement — with an em dash."
HEAD = "# Handoff\n\n### Slice 4 — the check\n\n"
PASSAGE = "\n## Passages\n\nText of the passage.\n"
TASK = """\
# Task

## Settlements to record

Candidates: 3 shown, 3 accepted — 2026-11-29

| # | Settlement | Goes to | Source |
|---|---|---|---|
| 1 | First settlement with `code` words. | sentence of WAY-1 | Mariusz |
| 2 | Second settlement, plain. | decision (new) | Mariusz |
| 3 | Third settlement — with an em dash. | none | Mariusz |

## After the table

- row 9 is named here, outside the table.
"""


def handoff(section: str, block: str = "") -> str:
    """A handoff whose copied section is `section`, with `block` under it."""
    return HEAD + section + block + PASSAGE


class CommandTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.task = self.write("task.md", TASK)

    def write(self, name: str, text: str) -> Path:
        path = self.root / name
        path.write_bytes(text.encode("utf-8"))
        return path

    def run_command(self, *arguments: str) -> tuple[int, str, str]:
        run = subprocess.run(
            [sys.executable, "-B", str(COMMAND), *arguments],
            cwd=self.root,
            capture_output=True,
            encoding="utf-8",
        )
        return run.returncode, run.stdout, run.stderr

    def check(self, text: str, *extra: str) -> tuple[int, str, str]:
        handoff = self.write("handoff.md", text)
        return self.run_command(str(handoff), str(self.task), *extra)

    def test_a_section_naming_a_row_with_no_block_exits_one_and_prints_the_marker_and_line(
        self,
    ) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n"))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, MARKER + "\n" + ROW_TWO + "\n")

    def test_a_block_line_lacking_the_words_of_its_row_is_printed_again(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        block = "\n" + MARKER + "\n- row 2 — Other words.\n"
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_TWO + "\n")

    def test_a_block_line_with_the_words_passes_whatever_stands_after_them(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n"
            "- row 2 —  Second   settlement,\tplain. — D-419\n"
            "- row 3 — Third settlement — with an em dash. — no-such-id\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of rows 2 and 3.\n", block))
        self.assertEqual((code, out, err), (0, "", ""))

    def test_rows_two_to_four_written_as_a_range_name_each_number_the_table_holds(self) -> None:
        code, out, _ = self.check(handoff("- **Goal:** the check of rows 2–4.\n"))
        self.assertEqual(code, 1)
        self.assertEqual(out, MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n")

    def test_rows_joined_by_commas_and_and_are_each_named(self) -> None:
        code, out, _ = self.check(handoff("- **Goal:** the check of rows 1, 3 and 2.\n"))
        self.assertEqual(code, 1)
        self.assertEqual(out, MARKER + "\n" + ROW_ONE + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n")

    def test_rows_joined_by_or_and_a_middle_dot_are_each_named(self) -> None:
        code, out, _ = self.check(handoff("- **Goal:** the check of row 1 or 2 · 3.\n"))
        self.assertEqual(code, 1)
        self.assertEqual(out, MARKER + "\n" + ROW_ONE + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n")

    def test_a_number_that_is_no_row_of_the_table_is_not_named(self) -> None:
        code, out, err = self.check(handoff("- **Goal:** the check of row 9.\n"))
        self.assertEqual((code, out, err), (0, "", ""))

    def test_a_number_after_row_outside_the_copied_section_is_not_named(self) -> None:
        text = "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** the check.\n\n## Passages\n\n"
        text += "See row 2 of the table.\n"
        code, out, err = self.check(text)
        self.assertEqual((code, out, err), (0, "", ""))

    def test_fix_on_a_handoff_with_no_block_writes_the_marker_and_the_lines_at_the_end(
        self,
    ) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        text = handoff("- **Goal:** the check of row 2 and row 3.\n")
        expected = handoff(
            "- **Goal:** the check of row 2 and row 3.\n",
            "\n" + MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n",
        )
        code, _, err = self.check(text, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        again = self.run_command(str(self.root / "handoff.md"), str(self.task))
        self.assertEqual(again, (0, "", ""))

    def test_fix_appends_the_missing_line_to_a_block_that_holds_part_of_them(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        block = "\n" + MARKER + "\n- row 2 — Second settlement, plain. — D-419\n"
        text = handoff("- **Goal:** the check of row 2 and row 3.\n", block)
        expected = handoff(
            "- **Goal:** the check of row 2 and row 3.\n",
            "\n" + MARKER + "\n- row 2 — Second settlement, plain. — D-419\n" + ROW_THREE + "\n",
        )
        code, _, err = self.check(text, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_fix_writes_the_missing_line_right_after_the_last_list_line_of_the_block(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        # The description of the script: the missing lines go at the end of the block. Text that
        # follows the block's list, with a blank line before it or none, stays after the new line.
        goal = "- **Goal:** the check of row 2 and row 3.\n"
        text_after = "Current ranges: `a.py:1-9` stand now.\n"
        for separator in ("", "\n"):
            with self.subTest(separator=repr(separator)):
                block = "\n" + MARKER + "\n- row 2 — Second settlement, plain. — D-419\n"
                text = handoff(goal, block + separator + text_after)
                expected = handoff(goal, block + ROW_THREE + "\n" + separator + text_after)
                code, _, err = self.check(text, "--fix")
                self.assertEqual((code, err), (0, ""))
                self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_a_list_line_that_stands_after_text_under_the_block_is_no_line_of_the_block(
        self,
    ) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n- row 2 — Second settlement, plain.\n"
            "Current ranges: `a.py:1-9` stand now.\n" + ROW_THREE + "\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of rows 2 and 3.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_THREE + "\n")

    def test_a_block_whose_list_lines_are_indented_holds_those_lines(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        # The description of the script: the block ends at the first line that is neither a list
        # item nor blank, and `covers` reads a list line by its stripped text; an indented
        # `- row 2 — …` line is a list line of the block, so the row is not printed as missing.
        block = "\n" + MARKER + "\n  - row 2 — Second settlement, plain. — D-419\n"
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n", block))
        self.assertEqual((code, out, err), (0, "", ""))

    def test_fix_writes_no_row_twice_into_a_block_whose_list_lines_are_indented(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        goal = "- **Goal:** the check of row 2 and row 3.\n"
        block = "\n" + MARKER + "\n  - row 2 — Second settlement, plain. — D-419\n"
        expected = handoff(goal, block + ROW_THREE + "\n")
        code, _, err = self.check(handoff(goal, block), "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        again = self.run_command(str(self.root / "handoff.md"), str(self.task))
        self.assertEqual(again, (0, "", ""))

    def test_an_indented_list_line_after_text_under_the_block_is_no_line_of_the_block(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n- row 2 — Second settlement, plain.\n"
            "Current ranges: `a.py:1-9` stand now.\n  - row 3 — Third settlement — with an em dash.\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of rows 2 and 3.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_THREE + "\n")

    def test_the_rows_named_by_the_second_section_of_a_handoff_are_read_too(self) -> None:
        # decision: WAY-148 "Where the section of the plan that a slice's handoff carries"
        text = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n" + MARKER + "\n" + ROW_ONE + "\n"
            "\n### Slice 5 — the next\n\n- **Goal:** rows 2 and 3.\n" + PASSAGE
        )
        code, out, err = self.check(text)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            'Under "### Slice 5 — the next":\n' + MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n",
        )

    def test_each_section_of_a_handoff_has_its_rows_checked_against_its_own_block(self) -> None:
        # decision: WAY-148 "Where the section of the plan that a slice's handoff carries"
        text = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n### Slice 5 — the next\n\n- **Goal:** row 1 and row 2.\n"
            "\n" + MARKER + "\n" + ROW_ONE + "\n" + PASSAGE
        )
        code, out, err = self.check(text)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            'Under "### Slice 4 — the check":\n' + MARKER + "\n" + ROW_ONE + "\n"
            'Under "### Slice 5 — the next":\n' + ROW_TWO + "\n",
        )

    def test_fix_writes_the_lines_into_the_block_of_each_section_that_lacks_them(self) -> None:
        # decision: WAY-148 "Before the orchestrator sends such a handoff it runs on it"
        before = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n### Slice 5 — the next\n\n- **Goal:** rows 2 and 3.\n"
            "\n" + MARKER + "\n" + ROW_TWO + "\n" + PASSAGE
        )
        after = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n" + MARKER + "\n" + ROW_ONE + "\n"
            "\n### Slice 5 — the next\n\n- **Goal:** rows 2 and 3.\n"
            "\n" + MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n" + PASSAGE
        )
        code, _, err = self.check(before, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), after.encode("utf-8"))
        again = self.run_command(str(self.root / "handoff.md"), str(self.task))
        self.assertEqual(again, (0, "", ""))

    def test_fix_keeps_the_line_ends_of_a_handoff_written_with_windows_line_ends(self) -> None:
        text = handoff("- **Goal:** the check of row 2.\n").replace("\n", "\r\n")
        expected = handoff(
            "- **Goal:** the check of row 2.\n", "\n" + MARKER + "\n" + ROW_TWO + "\n"
        ).replace("\n", "\r\n")
        code, _, err = self.check(text, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_a_run_without_fix_writes_nothing(self) -> None:
        text = handoff("- **Goal:** the check of row 2.\n")
        code, _, _ = self.check(text)
        self.assertEqual(code, 1)
        self.assertEqual((self.root / "handoff.md").read_bytes(), text.encode("utf-8"))

    def test_a_handoff_with_no_copied_section_exits_two_and_names_the_field(self) -> None:
        code, out, err = self.check("# Handoff\n\nno slice here\n")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "handoff.md" in err, err)
        self.assertIn("### Slice", err)

    def test_a_task_without_the_heading_exits_two_and_names_the_heading(self) -> None:
        self.task.write_bytes("# Task\n\n| # | Settlement |\n|---|---|\n| 1 | x |\n".encode())
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "task.md" in err, err)
        self.assertIn("## Settlements to record", err)

    def test_a_task_heading_without_a_table_exits_two_and_names_the_table(self) -> None:
        self.task.write_bytes("# Task\n\n## Settlements to record\n\nnone yet\n".encode())
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "task.md" in err, err)
        self.assertIn("table", err)

    def test_a_task_table_without_the_number_column_exits_two_and_names_the_column(self) -> None:
        self.task.write_bytes(
            "## Settlements to record\n\n| No. | Settlement |\n|---|---|\n| 1 | x |\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "task.md" in err, err)
        self.assertIn("`#`", err)

    def test_a_task_table_without_the_text_column_exits_two_and_names_the_column(self) -> None:
        self.task.write_bytes(
            "## Settlements to record\n\n| # | Text |\n|---|---|\n| 1 | x |\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "task.md" in err, err)
        self.assertIn("`Settlement`", err)

    def test_a_file_that_is_not_utf8_exits_two_and_names_the_file(self) -> None:
        handoff_file = self.root / "handoff.md"
        handoff_file.write_bytes("# Handoff\n### Slice 4 — x\n- zażółć\n".encode("cp1250"))
        code, out, err = self.run_command(str(handoff_file), str(self.task))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "handoff.md" in err, err)

    def test_a_wrong_call_exits_two(self) -> None:
        handoff_file = str(self.write("handoff.md", handoff("- **Goal:** x.\n")))
        task_file = str(self.task)
        for arguments in (
            (),
            (handoff_file,),
            (handoff_file, task_file, "--help"),
            (handoff_file, task_file, "--fix", "--fix"),
        ):
            code, out, err = self.run_command(*arguments)
            self.assertEqual((code, out), (2, ""), arguments)
            self.assertTrue(err.startswith("Error: "), err)


if __name__ == "__main__":
    unittest.main()
