"""Tests of task-cycle/handoff_rows_check.py on a handoff, a frozen task and a plan written for the
tests.

Each test runs the command as the orchestrator does, as a process started in a temporary directory
that holds a handoff, a task and a plan. The expected lines are written out here, from the
description at the head of the script, never taken from the script. The handoff's copied section
runs under `### Slice `; the task's table stands under `## Settlements to record` and the plan's
table under `## Foundation entries`, in the form `task-cycle/plan/SKILL.md` gives.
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
# The second marker line and the form of a line of its block: the head of the script.
ENTRIES_MARKER = "Rows of the plan's *Foundation entries* that the section above names:"
ENTRY_ONE = "- Foundation entries, row 1 — 1. A new decision"
ENTRY_NINE = "- Foundation entries, row 9 — 9. D-310 — D-310"
ROW_ONE = "- Settlements to record, row 1 — First settlement with `code` words."
ROW_TWO = "- Settlements to record, row 2 — Second settlement, plain."
ROW_THREE = "- Settlements to record, row 3 — Third settlement — with an em dash."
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
# A task whose settlement holds pipes, each written in its cell with a backslash before it, as a
# table of Markdown takes a pipe that is text of a cell.
PIPE_TASK = """\
## Settlements to record

| # | Settlement | Goes to |
|---|---|---|
| 1 | Keep `a \\| b` apart, \\| too. | decision (new) |
"""
PIPE_LINE = "- Settlements to record, row 1 — Keep `a | b` apart, | too."
PLAN = """\
# Plan

## Foundation entries

| Entry | Kind | From | What depends on it |
|---|---|---|---|
| 1. A new decision | decision | Settlements row 3 | Slice 4 |

## Slices

- **Goal:** none.
"""
# A task of eighteen rows and a plan of nine entries, for the references to the tables of a plan. The
# forms of the cells `From` of entries 1, 3 and 4 are those of three plans of cycles of a product,
# which the task of this change quotes.
LONG_TASK = """\
# Task

## Settlements to record

| # | Settlement |
|---|---|
| 1 | Settlement one. |
| 2 | Settlement two. |
| 3 | Settlement three. |
| 4 | Settlement four. |
| 5 | Settlement five. |
| 6 | Settlement six. |
| 7 | Settlement seven. |
| 8 | Settlement eight. |
| 9 | Settlement nine. |
| 10 | Settlement ten. |
| 11 | Settlement eleven. |
| 12 | Settlement twelve. |
| 13 | Settlement thirteen. |
| 14 | Settlement fourteen. |
| 15 | Settlement fifteen. |
| 16 | Settlement sixteen. |
| 17 | Settlement seventeen. |
| 18 | Settlement eighteen. |
"""
LONG_PLAN = """\
# Plan

## Foundation entries

Every entry below is written before the first slice:
- by the agent of the entries.

| Entry | Kind | From | What depends on it |
|---|---|---|---|
| 1. D-58 | decision (changed) | Settlements row 2; Choice C11 | Slice 22 |
| 2. A new decision | decision | projected entry of the definition; To do 9 | Slice 1 |
| D-380 (change) | decision | *Settlements to record*, rows 17 and 18 | Slice 7 |
| 4. D-337 | decision | To do 6 (what row 5 makes of D-337's sentence on the health cell) | Slice 1 |
| 5. D-44 | decision | Choices, row 3; Settlements row 4 | Slice 5 |
| 6. D-401, the kinds `food \\| fuel` | decision | Settlements row 8 | Slice 2 |
| 7. D-280 | decision | Settlements row 10 | Slice 13 |
| 8. D-285 | decision | Settlements row 11 | Slice 13 |
| 9. D-310 | decision | Settlements row 6 | Slice 15 |

## Slices

| Entry | Kind | From |
|---|---|---|
| A table of another section | none | Settlements row 12 |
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
        self.plan = self.write("plan.md", PLAN)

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
        return self.run_command(str(handoff), str(self.task), str(self.plan), *extra)

    def assert_a_second_run_writes_nothing(self) -> None:
        handoff = self.root / "handoff.md"
        before = handoff.read_bytes()
        code, _, err = self.run_command(str(handoff), str(self.task), str(self.plan), "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(handoff.read_bytes(), before)

    def check_long(self, section: str) -> tuple[int, str, str]:
        """The run on a handoff of that section with the task and the plan of many rows."""
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        return self.check(handoff(section))

    def test_a_section_naming_a_row_with_no_block_exits_one_and_prints_the_marker_and_line(
        self,
    ) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n"))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, MARKER + "\n" + ROW_TWO + "\n")

    def test_a_block_line_lacking_the_words_of_its_row_is_printed_again(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        block = "\n" + MARKER + "\n- Settlements to record, row 2 — Other words.\n"
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_TWO + "\n")

    def test_a_block_line_with_the_words_passes_whatever_stands_after_them(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n"
            "- Settlements to record, row 2 —  Second   settlement,\tplain. — D-419\n"
            "- Settlements to record, row 3 — Third settlement — with an em dash. — no-such-id\n"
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
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        text = handoff("- **Goal:** the check of row 2 and row 3.\n")
        expected = handoff(
            "- **Goal:** the check of row 2 and row 3.\n",
            "\n" + MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n",
        )
        code, _, err = self.check(text, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        self.assert_a_second_run_writes_nothing()

    def test_fix_appends_the_missing_line_to_a_block_that_holds_part_of_them(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n- Settlements to record, row 2 — Second settlement, plain. — D-419\n"
        )
        text = handoff("- **Goal:** the check of row 2 and row 3.\n", block)
        expected = handoff(
            "- **Goal:** the check of row 2 and row 3.\n",
            "\n"
            + MARKER
            + "\n- Settlements to record, row 2 — Second settlement, plain. — D-419\n"
            + ROW_THREE
            + "\n",
        )
        code, _, err = self.check(text, "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_fix_writes_the_missing_line_right_after_the_last_list_line_of_the_block(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        # The description of the script: the missing lines go at the end of the block. Text that
        # follows the block's list, with a blank line before it or none, stays after the new line.
        goal = "- **Goal:** the check of row 2 and row 3.\n"
        text_after = "Current ranges: `a.py:1-9` stand now.\n"
        for separator in ("", "\n"):
            with self.subTest(separator=repr(separator)):
                block = (
                    "\n"
                    + MARKER
                    + "\n- Settlements to record, row 2 — Second settlement, plain. — D-419\n"
                )
                text = handoff(goal, block + separator + text_after)
                expected = handoff(goal, block + ROW_THREE + "\n" + separator + text_after)
                code, _, err = self.check(text, "--fix")
                self.assertEqual((code, err), (0, ""))
                self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_a_list_line_that_stands_after_text_under_the_block_is_no_line_of_the_block(
        self,
    ) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n- Settlements to record, row 2 — Second settlement, plain. — D-419\n"
            "Current ranges: `a.py:1-9` stand now.\n" + ROW_THREE + "\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of rows 2 and 3.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_THREE + "\n")

    def test_a_block_whose_list_lines_are_indented_holds_those_lines(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        # The description of the script: the block ends at the first line that is neither a list
        # item nor blank, so an indented list line is a line of the block and its row is not
        # printed as missing.
        block = (
            "\n"
            + MARKER
            + "\n  - Settlements to record, row 2 — Second settlement, plain. — D-419\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of row 2.\n", block))
        self.assertEqual((code, out, err), (0, "", ""))

    def test_fix_writes_no_row_twice_into_a_block_whose_list_lines_are_indented(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        goal = "- **Goal:** the check of row 2 and row 3.\n"
        block = (
            "\n"
            + MARKER
            + "\n  - Settlements to record, row 2 — Second settlement, plain. — D-419\n"
        )
        expected = handoff(goal, block + ROW_THREE + "\n")
        code, _, err = self.check(handoff(goal, block), "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        self.assert_a_second_run_writes_nothing()

    def test_an_indented_list_line_after_text_under_the_block_is_no_line_of_the_block(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        block = (
            "\n" + MARKER + "\n- Settlements to record, row 2 — Second settlement, plain. — D-419\n"
            "Current ranges: `a.py:1-9` stand now.\n  - Settlements to record, row 3 — Third settlement — with an em dash.\n"
        )
        code, out, err = self.check(handoff("- **Goal:** the check of rows 2 and 3.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ROW_THREE + "\n")

    def test_the_rows_named_by_the_second_section_of_a_handoff_are_read_too(self) -> None:
        # decision: WAY-429 "Where the section of the plan that a slice's handoff carries"
        text = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n" + MARKER + "\n" + ROW_ONE + " — D-419\n"
            "\n### Slice 5 — the next\n\n- **Goal:** rows 2 and 3.\n" + PASSAGE
        )
        code, out, err = self.check(text)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            'Under "### Slice 5 — the next":\n' + MARKER + "\n" + ROW_TWO + "\n" + ROW_THREE + "\n",
        )

    def test_each_section_of_a_handoff_has_its_rows_checked_against_its_own_block(self) -> None:
        # decision: WAY-429 "Where the section of the plan that a slice's handoff carries"
        text = (
            "# Handoff\n\n### Slice 4 — the check\n\n- **Goal:** row 1.\n"
            "\n### Slice 5 — the next\n\n- **Goal:** row 1 and row 2.\n"
            "\n" + MARKER + "\n" + ROW_ONE + " — D-419\n" + PASSAGE
        )
        code, out, err = self.check(text)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            'Under "### Slice 4 — the check":\n' + MARKER + "\n" + ROW_ONE + "\n"
            'Under "### Slice 5 — the next":\n' + ROW_TWO + "\n",
        )

    def test_fix_writes_the_lines_into_the_block_of_each_section_that_lacks_them(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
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
        self.assert_a_second_run_writes_nothing()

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
        code, out, err = self.run_command(str(handoff_file), str(self.task), str(self.plan))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "handoff.md" in err, err)

    def test_a_number_after_the_name_of_the_table_of_choices_names_no_row(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Goal:** the check (Choices, row 7).\n")
        self.assertEqual((code, out, err), (0, "", ""))

    def test_a_number_after_the_name_of_the_coverage_table_names_no_row(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Goal:** the check, Coverage row 7.\n")
        self.assertEqual((code, out, err), (0, "", ""))

    def test_a_table_name_in_italics_and_broken_over_lines_is_still_read(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        section = "- **Goal:** as the plan's *Choices*,\n  rows 5 and 7 give it.\n"
        code, out, err = self.check_long(section)
        self.assertEqual((code, out, err), (0, "", ""))

    def test_rows_that_follow_no_table_name_are_still_named_beside_one(self) -> None:
        code, out, err = self.check_long("- **Goal:** the check (Choices, row 9; rows 1, 2).\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 1 — Settlement one.\n- Settlements to record, row 2 — Settlement two.\n",
        )

    def test_an_entry_of_the_plan_names_the_row_of_its_cell_from_and_not_its_own(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 9.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 6 — Settlement six.\n"
            + ENTRIES_MARKER
            + f"\n{ENTRY_NINE}\n",
        )

    def test_an_entry_whose_cell_from_names_no_row_gets_its_own_line_and_no_settlement(
        self,
    ) -> None:
        # decision: WAY-429 "Where that section names a row of the plan's"
        code, out, err = self.check_long("- **Read:** Foundation entries row 2.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out, ENTRIES_MARKER + "\n- Foundation entries, row 2 — 2. A new decision\n"
        )

    def test_a_cell_from_naming_a_row_before_a_choice_gives_that_row(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 1.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 2 — Settlement two.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 1 — 1. D-58 — D-58\n",
        )

    def test_a_cell_from_naming_the_table_of_the_task_and_two_rows_gives_both(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 3.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 17 — Settlement seventeen.\n- Settlements to record, row 18 — Settlement eighteen.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 3 — D-380 (change) — D-380\n",
        )

    def test_a_cell_from_naming_a_row_inside_a_remark_gives_that_row(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 4.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 5 — Settlement five.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 4 — 4. D-337 — D-337\n",
        )

    def test_a_number_after_a_table_name_in_a_cell_from_names_no_row(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 5.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 4 — Settlement four.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 5 — 5. D-44 — D-44\n",
        )

    def test_a_range_of_entries_under_a_broken_name_gives_the_rows_of_each(self) -> None:
        # decision: WAY-429 "Such a number is also each one that the cell"
        section = "- **Depends on:** the plan's *Foundation\n  entries* rows 3–4.\n"
        code, out, err = self.check_long(section)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 5 — Settlement five.\n- Settlements to record, row 17 — Settlement seventeen.\n"
            "- Settlements to record, row 18 — Settlement eighteen.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 3 — D-380 (change) — D-380\n- Foundation entries, row 4 — 4. D-337 — D-337\n",
        )

    def test_a_cell_that_holds_an_escaped_pipe_does_not_move_the_cell_from(self) -> None:
        code, out, err = self.check_long("- **Read:** Foundation entries, row 6.\n")
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(
            out,
            MARKER
            + "\n- Settlements to record, row 8 — Settlement eight.\n"
            + ENTRIES_MARKER
            + "\n- Foundation entries, row 6 — 6. D-401, the kinds `food | fuel` — D-401\n",
        )

    def test_an_entry_the_plan_lacks_gives_no_row_and_a_warning_with_the_plan_and_number(
        self,
    ) -> None:
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        self.write("handoff.md", handoff("- **Read:** Foundation entries, row 40.\n"))
        code, out, err = self.run_command("handoff.md", "task.md", "plan.md")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(len(out.splitlines()), 1, out)
        self.assertTrue(out.startswith("Warning: "), out)
        self.assertIn("plan.md", out)
        self.assertIn("40", out)

    def test_row_zero_of_the_plan_is_a_row_the_plan_lacks(self) -> None:
        code, out, err = self.check_long("- **Read:** Foundation entries, row 0.\n")
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.startswith("Warning: ") and "row 0" in out, out)

    def test_a_warning_stands_above_the_missing_lines_and_leaves_the_exit_code(self) -> None:
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        self.write("handoff.md", handoff("- **Read:** Foundation entries, rows 9 and 40.\n"))
        code, out, err = self.run_command("handoff.md", "task.md", "plan.md")
        self.assertEqual((code, err), (1, ""))
        warning, rest = out.split("\n", 1)
        self.assertTrue(warning.startswith("Warning: ") and "40" in warning, out)
        self.assertEqual(
            rest,
            MARKER
            + "\n- Settlements to record, row 6 — Settlement six.\n"
            + ENTRIES_MARKER
            + f"\n{ENTRY_NINE}\n",
        )

    def test_fix_writes_the_missing_lines_and_still_gives_the_warning(self) -> None:
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        section = "- **Read:** Foundation entries, rows 9 and 40.\n"
        self.write("handoff.md", handoff(section))
        code, out, err = self.run_command("handoff.md", "task.md", "plan.md", "--fix")
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.startswith("Warning: ") and "40" in out.split("\n")[0], out)
        expected = handoff(
            section,
            "\n"
            + MARKER
            + "\n- Settlements to record, row 6 — Settlement six.\n"
            + f"\n{ENTRIES_MARKER}\n{ENTRY_NINE}\n",
        )
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_a_plan_without_the_heading_exits_two_and_names_the_heading(self) -> None:
        self.plan.write_bytes("# Plan\n\n| Entry | From |\n|---|---|\n| x | y |\n".encode())
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "plan.md" in err, err)
        self.assertIn("## Foundation entries", err)

    def test_a_plan_heading_without_a_table_exits_two_and_names_the_table(self) -> None:
        self.plan.write_bytes(
            "## Foundation entries\n\nnone\n\n## Slices\n\n| From |\n|---|\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "plan.md" in err, err)
        self.assertIn("table", err)

    def test_a_plan_table_without_the_column_from_exits_two_and_names_the_column(self) -> None:
        self.plan.write_bytes(
            "## Foundation entries\n\n| Entry | Source |\n|---|---|\n| x | y |\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "plan.md" in err, err)
        self.assertIn("`From`", err)

    def test_a_block_line_cut_at_a_pipe_of_the_cell_does_not_count_for_its_row(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        self.task.write_bytes(PIPE_TASK.encode("utf-8"))
        block = "\n" + MARKER + "\n- Settlements to record, row 1 — Keep `a \\\n"
        code, out, err = self.check(handoff("- **Goal:** the check of row 1.\n", block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, PIPE_LINE + "\n")

    def test_fix_writes_the_whole_words_of_a_cell_that_holds_pipes(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        self.task.write_bytes(PIPE_TASK.encode("utf-8"))
        goal = "- **Goal:** the check of row 1.\n"
        code, _, err = self.check(handoff(goal), "--fix")
        self.assertEqual((code, err), (0, ""))
        expected = handoff(goal, "\n" + MARKER + "\n" + PIPE_LINE + "\n")
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        self.assert_a_second_run_writes_nothing()

    def test_a_pipe_that_ends_a_line_with_no_closing_bar_stays_in_the_words(self) -> None:
        # decision: WAY-429 "Before the orchestrator sends such a handoff it runs on it"
        self.task.write_bytes(
            "## Settlements to record\n\n| # | Settlement\n|---|---\n| 1 | Ends in \\|\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check of row 1.\n"))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, MARKER + "\n- Settlements to record, row 1 — Ends in |\n")

    def test_fix_writes_both_blocks_and_each_line_names_its_table(self) -> None:
        # decision: WAY-429 "Where that section names a row of the plan's"
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        section = "- **Read:** Foundation entries, row 9.\n"
        self.write("handoff.md", handoff(section))
        code, _, err = self.run_command("handoff.md", "task.md", "plan.md", "--fix")
        self.assertEqual((code, err), (0, ""))
        first = f"\n{MARKER}\n- Settlements to record, row 6 — Settlement six.\n"
        expected = handoff(section, first + f"\n{ENTRIES_MARKER}\n{ENTRY_NINE}\n")
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))
        self.assert_a_second_run_writes_nothing()

    def test_the_second_block_goes_under_a_first_block_the_handoff_already_holds(self) -> None:
        goal = "- **Goal:** Foundation entries, row 1.\n"
        block = (
            f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash.\n"
        )
        code, _, err = self.check(handoff(goal, block), "--fix")
        self.assertEqual((code, err), (0, ""))
        expected = handoff(goal, block + f"\n{ENTRIES_MARKER}\n{ENTRY_ONE}\n")
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_the_first_block_goes_above_a_second_block_the_handoff_already_holds(self) -> None:
        goal = "- **Goal:** Foundation entries, row 1.\n"
        block = f"\n{ENTRIES_MARKER}\n{ENTRY_ONE}\n"
        code, _, err = self.check(handoff(goal, block), "--fix")
        self.assertEqual((code, err), (0, ""))
        first = (
            f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash.\n"
        )
        expected = handoff(goal, first + block)
        self.assertEqual((self.root / "handoff.md").read_bytes(), expected.encode("utf-8"))

    def test_a_line_takes_the_identifier_that_opens_its_cell_entry(self) -> None:
        # The head of the script: capitals and digits, a hyphen and digits, also after `1.` or
        # `(1)`, opening the cell; the cells are those of plans that the task quotes.
        cells = {
            "D-416 — the save": " — D-416",
            "1. D-213 changed: the slot": " — D-213",
            "(1) D-130, whole": " — D-130",
            "WAY-148": " — WAY-148",
            "(new) the slot": "",
            "A new decision on D-204": "",
            "5. Invariant `previous-save-slot` changed": "",
            "Settlements to record, row 3 — the slot": "",
        }
        for cell, suffix in cells.items():
            with self.subTest(cell=cell):
                self.write(
                    "plan.md", f"## Foundation entries\n\n| Entry | From |\n|-|-|\n| {cell} | |\n"
                )
                code, out, err = self.check(handoff("- **Read:** Foundation entries, row 1.\n"))
                self.assertEqual((code, err), (1, ""))
                line = f"- Foundation entries, row 1 — {cell}{suffix}"
                self.assertEqual(out, f"{ENTRIES_MARKER}\n{line}\n")

    def test_a_line_with_nothing_after_its_words_is_warned_of_and_the_exit_code_stays(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns of each line of either block"
        goal = "- **Goal:** Foundation entries, row 1.\n"
        block = (
            f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash.\n"
            f"\n{ENTRIES_MARKER}\n{ENTRY_ONE} — \n"
        )
        code, out, err = self.check(handoff(goal, block))
        self.assertEqual((code, err), (0, ""))
        first, second = out.splitlines()
        for warning, row in (
            (first, "Settlements to record, row 3"),
            (second, "Foundation entries, row 1"),
        ):
            self.assertTrue(warning.startswith("Warning: "), warning)
            self.assertIn(row, warning)
            self.assertIn("identifier", warning)
            self.assertIn("no entry", warning)

    def test_a_line_that_has_an_identifier_or_no_entry_after_its_words_is_not_warned_of(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns of each line of either block"
        goal = "- **Goal:** Foundation entries, row 1.\n"
        block = (
            f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash."
            f" — D-7\n{ROW_ONE}\n\n{ENTRIES_MARKER}\n{ENTRY_ONE} — no entry\n"
        )
        # The line of row 1, which the section does not name, is no line of a named row.
        code, out, err = self.check(handoff(goal, block))
        self.assertEqual((code, out, err), (0, "", ""))

    def test_fix_warns_of_the_lines_it_writes_without_an_identifier(self) -> None:
        # decision: WAY-429 "The script warns of each line of either block"
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        self.write("handoff.md", handoff("- **Read:** Foundation entries, rows 2 and 9.\n"))
        code, out, err = self.run_command("handoff.md", "task.md", "plan.md", "--fix")
        self.assertEqual((code, err), (0, ""))
        warnings = [line for line in out.splitlines() if line.startswith("Warning: ")]
        # Row 9 of the plan holds an identifier that the script writes; row 2 and the row of the
        # task that row 9 names hold none.
        self.assertEqual(len(warnings), 2, out)
        self.assertIn("Settlements to record, row 6", warnings[0])
        self.assertIn("Foundation entries, row 2", warnings[1])

    def test_a_plan_table_without_the_column_entry_exits_two_and_names_the_column(self) -> None:
        self.plan.write_bytes(
            "## Foundation entries\n\n| Row | From |\n|---|---|\n| x | y |\n".encode()
        )
        code, out, err = self.check(handoff("- **Goal:** the check.\n"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: ") and "plan.md" in err, err)
        self.assertIn("`Entry`", err)

    def test_a_line_that_ends_in_a_dash_of_any_kind_after_its_words_is_warned_of(self) -> None:
        # The head of the script: nothing after the words but spaces and dashes.
        goal = "- **Goal:** Foundation entries, row 1.\n"
        first = f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash."
        for tail in (" -", " –", " —", " ---"):
            with self.subTest(tail=tail):
                block = f"{first} — D-7\n\n{ENTRIES_MARKER}\n{ENTRY_ONE}{tail}\n"
                code, out, err = self.check(handoff(goal, block))
                self.assertEqual((code, err), (0, ""))
                self.assertEqual(len(out.splitlines()), 1, out)
                self.assertIn("Foundation entries, row 1", out)

    def test_a_block_that_stands_after_text_under_the_other_block_is_still_read(self) -> None:
        # The head of the script: a marker line is read wherever it stands before the next heading.
        goal = "- **Goal:** Foundation entries, row 1.\n"
        first = (
            f"\n{MARKER}\n"
            "- Settlements to record, row 3 — Third settlement — with an em dash. — D-7\n"
        )
        second = f"\n{ENTRIES_MARKER}\n{ENTRY_ONE} — no entry\n"
        for blocks in (first + "Current ranges.\n" + second, second + "Current ranges.\n" + first):
            with self.subTest(blocks=blocks):
                text = handoff(goal, blocks)
                self.assertEqual(self.check(text, "--fix"), (0, "", ""))
                self.assertEqual((self.root / "handoff.md").read_bytes(), text.encode("utf-8"))

    def test_a_line_that_names_the_other_table_under_a_marker_counts_for_no_row(self) -> None:
        # decision: WAY-429 "Where that section names a row of the plan's"
        goal = "- **Goal:** Foundation entries, row 1.\n"
        first = f"\n{MARKER}\n- Settlements to record, row 3 — Third settlement — with an em dash."
        block = f"{first} — D-7\n\n{ENTRIES_MARKER}\n- Settlements to record, row 1 — 1. A new decision\n"
        code, out, err = self.check(handoff(goal, block))
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, ENTRY_ONE + "\n")

    def test_a_cell_entry_that_opens_with_a_longer_name_gives_no_identifier(self) -> None:
        # The head of the script: capitals and digits, a hyphen and digits, and no more of a name.
        for cell in ("D-416-x the slot", "D-416a the slot"):
            with self.subTest(cell=cell):
                self.write(
                    "plan.md", f"## Foundation entries\n\n| Entry | From |\n|-|-|\n| {cell} | |\n"
                )
                code, out, err = self.check(handoff("- **Read:** Foundation entries, row 1.\n"))
                self.assertEqual((code, err), (1, ""))
                self.assertEqual(out, f"{ENTRIES_MARKER}\n- Foundation entries, row 1 — {cell}\n")

    def assert_rows_named(self, section: str, numbers: list[int]) -> None:
        """A run on that section, with the task of many rows, prints exactly those rows."""
        words = ["one", "two", "three", "four", "five", "six", "seven", "eight"]
        lines = [f"- Settlements to record, row {n} — Settlement {words[n - 1]}." for n in numbers]
        code, out, err = self.check_long(section)
        self.assertEqual((code, err), (1, ""))
        self.assertEqual(out, "\n".join([MARKER, *lines]) + "\n")

    def test_a_range_written_with_to_through_or_a_spaced_dash_names_each_row(self) -> None:
        # decision: WAY-429 "The script reads a range and a list of row numbers written in words"
        for joined in (" to ", " through ", " – ", " - ", " to\n  "):
            with self.subTest(joined=joined):
                self.assert_rows_named(f"- **Goal:** rows 3{joined}8.\n", [3, 4, 5, 6, 7, 8])

    def test_a_list_with_a_comma_before_and_names_each_row(self) -> None:
        # decision: WAY-429 "The script reads a range and a list of row numbers written in words"
        self.assert_rows_named("- **Goal:** rows 1, 2, and 3.\n", [1, 2, 3])

    def test_a_number_that_follows_the_numbers_read_by_one_word_or_sign_is_warned_of(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        for passage in ("rows 1 and 2 till 8", "rows 1 and 2; 8", "rows 1 and 2 + 8"):
            with self.subTest(passage=passage):
                code, out, err = self.check_long(f"- **Goal:** {passage}.\n")
                self.assertEqual((code, err), (1, ""))
                warning, rest = out.split("\n", 1)
                self.assertTrue(warning.startswith("Warning: "), out)
                self.assertIn(passage, warning)
                self.assertIn("by hand", warning)
                self.assertIn("--fix", warning)
                self.assertNotIn("row 8", rest)

    def test_a_passed_over_number_is_warned_of_with_every_line_present_and_exit_code_zero(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        block = "\n" + MARKER + "\n- Settlements to record, row 1 — Settlement one. — D-1\n"
        self.write("task.md", LONG_TASK)
        self.write("plan.md", LONG_PLAN)
        for extra in ((), ("--fix",)):
            with self.subTest(extra=extra):
                code, out, err = self.check(handoff("- **Goal:** row 1 till 8.\n", block), *extra)
                self.assertEqual((code, err), (0, ""))
                self.assertEqual(len(out.splitlines()), 1, out)
                self.assertIn("row 1 till 8", out)

    def test_a_number_passed_over_in_a_cell_from_is_warned_of_with_the_plan_and_its_row(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        self.write(
            "plan.md",
            "## Foundation entries\n\n| Entry | From |\n|-|-|\n| x | Settlements row 1 till 3 |\n",
        )
        code, out, err = self.check(handoff("- **Read:** Foundation entries, row 1.\n"))
        self.assertEqual((code, err), (1, ""))
        warning = out.split("\n")[0]
        self.assertTrue(warning.startswith("Warning: "), out)
        self.assertIn("plan.md", warning)
        self.assertIn("row 1 till 3", warning)

    def test_text_after_the_numbers_that_passes_over_no_number_is_not_warned_of(self) -> None:
        # The head of the script: one more word or sign and a further number; a row of Choices or
        # Coverage is not read.
        for section in (
            "- **Goal:** row 9, as D-310 gives.\n",
            "- **Goal:** Choices, row 9 till 12.\n",
            "- **Goal:** row 9 and the 3 files.\n",
        ):
            with self.subTest(section=section):
                code, out, err = self.check(handoff(section))
                self.assertEqual((code, out, err), (0, "", ""))

    def assert_one_row_and_a_warning(self, section: str, line: str, passage: str) -> None:
        """A run on that section prints a warning that quotes the passage and then `line` alone."""
        code, out, err = self.check_long(section)
        self.assertEqual((code, err), (1, ""))
        warning, rest = out.split("\n", 1)
        self.assertTrue(warning.startswith("Warning: "), out)
        self.assertIn(passage, warning)
        self.assertEqual(rest, line)

    def test_a_smaller_number_after_a_range_sign_keeps_the_first_row_and_is_warned_of(
        self,
    ) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        # The head of the script: such a range gives its first number alone.
        line = MARKER + "\n- Settlements to record, row 5 — Settlement five.\n"
        for passage in ("row 5 to 2", "row 5 through 2", "row 5 - 2", "row 5 – 2", "row 5-2"):
            with self.subTest(passage=passage):
                section = f"- **Goal:** carry {passage} files.\n"
                self.assert_one_row_and_a_warning(section, line, passage)

    def test_a_smaller_number_after_a_range_sign_keeps_the_row_of_the_entry(self) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        line = ENTRIES_MARKER + "\n- Foundation entries, row 2 — 2. A new decision\n"
        passage = "Foundation entries, row 2 to 1"
        self.assert_one_row_and_a_warning(f"- **Read:** {passage} files.\n", line, passage)

    def test_a_dash_that_opens_a_line_joins_no_numbers(self) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        # The head of the script: such a dash is an item of a list and no sign of a range.
        line = MARKER + "\n- Settlements to record, row 5 — Settlement five.\n"
        for dash, number in (("-", 2), ("–", 2), ("-", 7)):
            with self.subTest(dash=dash, number=number):
                section = f"- **Goal:** row 5\n  {dash} {number} tests hold it.\n"
                self.assert_one_row_and_a_warning(section, line, f"row 5 {dash} {number}")

    def test_a_range_word_written_in_capitals_names_each_row(self) -> None:
        # decision: WAY-429 "The script reads a range and a list of row numbers written in words"
        for written in ("rows 3 To 8", "Rows 3 TO 8", "rows 3 Through 8"):
            with self.subTest(written=written):
                self.assert_rows_named(f"- **Goal:** {written}.\n", [3, 4, 5, 6, 7, 8])

    def test_a_list_with_a_comma_before_or_names_each_row(self) -> None:
        # decision: WAY-429 "The script reads a range and a list of row numbers written in words"
        self.assert_rows_named("- **Goal:** rows 1, 2, or 3.\n", [1, 2, 3])

    def test_a_number_passed_over_right_after_the_entries_table_is_warned_of(self) -> None:
        # decision: WAY-429 "The script warns, naming the passage, where one more word or sign"
        code, out, err = self.check_long("- **Read:** Foundation entries, row 2 till 4.\n")
        self.assertEqual((code, err), (1, ""))
        warning = out.split("\n")[0]
        self.assertTrue(warning.startswith("Warning: "), out)
        self.assertIn("Foundation entries, row 2 till 4", warning)

    def test_a_wrong_call_exits_two(self) -> None:
        handoff_file = str(self.write("handoff.md", handoff("- **Goal:** x.\n")))
        task_file, plan_file = str(self.task), str(self.plan)
        for arguments in (
            (),
            (handoff_file,),
            (handoff_file, task_file),
            (handoff_file, task_file, plan_file, "--help"),
            (handoff_file, task_file, plan_file, "--fix", "--fix"),
        ):
            code, out, err = self.run_command(*arguments)
            self.assertEqual((code, out), (2, ""), arguments)
            self.assertTrue(err.startswith("Error: "), err)


if __name__ == "__main__":
    unittest.main()
