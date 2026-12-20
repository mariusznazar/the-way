"""Tests of task-cycle/slice_size.py on small plans and the files they name."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import slice_size  # noqa: E402


class SliceSizeTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory(prefix="the-way-slice-size-test-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "product"
        self.root.mkdir()

    def file(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="")

    def run_plan(self, plan: str) -> tuple[int, str, str]:
        path = self.root.parent / "plan.md"
        path.write_text(plan, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = slice_size.main([str(path), "--root", str(self.root)])
        return code, out.getvalue(), err.getvalue()

    def row(self, output: str, ident: str) -> list[str]:
        for line in output.splitlines():
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if cells[0] == ident:
                return cells
        self.fail(f"no row for slice {ident} in:\n{output}")

    def test_slice_within_limits_fits(self) -> None:
        self.file("src/app.py", "a" * 100)
        self.file("docs/guide.md", "b" * 50)
        code, output, _ = self.run_plan(
            "# Plan\n\n## Slices\n\n### Slice 1 — Add the flag\n\n- **Goal:** the flag works\n"
            "- **Change:** `src/app.py` · `src/new.py`\n- **Read:** `docs/guide.md`\n"
            "- **Checks:** `python -B -m unittest`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1"), ["1", "2", "150", "60", "fits", "—"])

    def test_changed_file_named_again_in_read_counts_once(self) -> None:
        self.file("a.md", "x" * 10)
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `a.md`\n- **Read:** `a.md` · `a.md:1-1`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:4], ["1", "10", "4"])

    def test_changed_file_that_read_names_by_ranges_counts_only_those_lines(self) -> None:
        # A decision log of 400 009 characters, 400 000 of them in its first line, is over the limit
        # if counted whole (160 004 tokens); the slice reads lines 2-3 of it, "one\n" and "two\n",
        # 8 characters.
        self.file("foundations/decisions.md", "x" * 400_000 + "\none\ntwo\n")
        code, output, _ = self.run_plan(
            "### Slice 1 — Add a decision\n"
            "- **Change:** `foundations/decisions.md`\n"
            "- **Read:** `foundations/decisions.md:2-3`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:6], ["1", "8", "4", "fits", "—"])

    def test_changed_code_file_that_read_names_by_ranges_counts_whole(self) -> None:
        # "line one\n" is 9 characters, "line two\n" 9 and "line three\n" 11: 29 characters,
        # 12 tokens (29 / 2.5 = 11.6, rounded up). The agent reads the whole code file it changes,
        # so the range 1-1 (9 characters, 4 tokens) does not narrow it.
        self.file("task-cycle/tool.py", "line one\nline two\nline three\n")
        code, output, _ = self.run_plan(
            "### Slice 1 — Change a code file\n"
            "- **Change:** `task-cycle/tool.py`\n"
            "- **Read:** `task-cycle/tool.py:1-1`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:6], ["1", "29", "12", "fits", "—"])

    def test_a_slice_too_large_only_for_one_changed_file_fits_by_its_ranges(self) -> None:
        # The changed code file is "one\n" (4 characters) and a line of 400 000: counted whole it
        # is 160 002 tokens (400 005 / 2.5 = 160 002), over the limit; its range 1-1 is 4
        # characters. The guide is 50 characters, so the slice reads 54 characters by ranges,
        # 22 tokens (54 / 2.5 = 21.6, rounded up).
        self.file("task-cycle/big.py", "one\n" + "x" * 400_000 + "\n")
        self.file("docs/guide.md", "g" * 50)
        code, output, _ = self.run_plan(
            "### Slice 1 — Change a line of a big file\n"
            "- **Change:** `task-cycle/big.py`\n"
            "- **Read:** `task-cycle/big.py:1-1` · `docs/guide.md`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(
            self.row(output, "1")[1:6],
            [
                "1",
                "54",
                "22",
                "fits by ranges of task-cycle/big.py",
                "counted whole it reads about 160022 tokens, more than 150000",
            ],
        )

    def test_a_slice_still_too_large_by_the_ranges_of_the_changed_file_is_too_large(self) -> None:
        # The range 2-2 is the line of 400 000 characters: 160 000 tokens even by ranges.
        self.file("task-cycle/big.py", "one\n" + "x" * 400_000 + "\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `task-cycle/big.py`\n- **Read:** `task-cycle/big.py:2-2`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[4], "too large")

    def test_a_slice_too_large_for_two_changed_files_is_too_large(self) -> None:
        # Each file is 160 002 tokens whole, so ranging either alone leaves the slice over the limit.
        for name in ("a.py", "b.py"):
            self.file(name, "one\n" + "x" * 400_000 + "\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `a.py` · `b.py`\n- **Read:** `a.py:1-1` · `b.py:1-1`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[4], "too large")

    def test_a_changed_file_that_read_names_whole_is_not_counted_by_ranges(self) -> None:
        self.file("big.py", "one\n" + "x" * 400_000 + "\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `big.py`\n- **Read:** `big.py` · `big.py:1-1`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[4], "too large")

    def test_a_slice_over_the_limit_of_files_stays_too_large_where_ranges_fit_the_reading(
        self,
    ) -> None:
        self.file("big.py", "one\n" + "x" * 400_000 + "\n")
        others = " · ".join(f"`f{number}.py`" for number in range(10))
        code, output, _ = self.run_plan(
            f"### Slice 1\n- **Change:** `big.py` · {others}\n- **Read:** `big.py:1-1`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[4], "too large")

    def test_changed_file_that_read_names_whole_and_by_ranges_counts_whole(self) -> None:
        # "one\ntwo\nthree\n" is 14 characters; the range 2-2 would count 4.
        self.file("foundations/decisions.md", "one\ntwo\nthree\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `foundations/decisions.md`\n"
            "- **Read:** `foundations/decisions.md` · `foundations/decisions.md:2-2`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:4], ["1", "14", "6"])

    def test_changed_file_that_read_does_not_name_counts_whole(self) -> None:
        # "one\ntwo\n" is 8 characters; another file's ranges do not narrow it.
        self.file("log.md", "one\ntwo\n")
        self.file("other.md", "a\nb\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `log.md`\n- **Read:** `other.md:1-1`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:4], ["1", "10", "4"])

    def test_range_counts_only_its_lines(self) -> None:
        self.file("log.md", "one\ntwo\nthree\nfour\n")
        code, output, _ = self.run_plan(
            "### Slice 2a — Read part of a log\n- **Change:** none\n"
            "- **Read:** `log.md:2-3` · `log.md:3-3`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "2a")[1:5], ["0", "10", "4", "fits"])

    def test_paths_on_continued_lines_count(self) -> None:
        self.file("a.txt", "1234")
        self.file("b.txt", "56")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Read:** `a.txt` ·\n  `b.txt`\n- **Checks:** `c.txt`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[2], "6")

    def test_read_at_the_limit_fits_and_one_character_more_is_too_large(self) -> None:
        self.file("at.txt", "a" * 375_000)
        self.file("over.txt", "a" * 375_001)
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Read:** `at.txt`\n\n### Slice 2\n- **Read:** `over.txt`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[3:5], ["150000", "fits"])
        self.assertEqual(
            self.row(output, "2")[3:6],
            ["150001", "too large", "reads about 150001 tokens, more than 150000"],
        )

    def test_more_than_ten_files_to_change_is_too_large(self) -> None:
        ten = " · ".join(f"`f{number}.py`" for number in range(10))
        code, output, _ = self.run_plan(
            f"### Slice 1\n- **Change:** {ten}\n\n### Slice 2\n- **Change:** {ten} · `g.py`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[1:5], ["10", "0", "0", "fits"])
        self.assertEqual(
            self.row(output, "2")[4:6], ["too large", "changes 11 files, more than 10"]
        )

    def test_change_patterns_each_count_as_one_file(self) -> None:
        self.file("agent-instructions/skill_entry_points.py", "x")
        for number in range(6):
            self.file(f".claude/skills/the-way-skill-{number}/SKILL.md", "a")
            self.file(f".agents/skills/the-way-skill-{number}/SKILL.md", "b")
        code, output, _ = self.run_plan(
            "### Slice 1 — Update generated skill entries\n"
            "- **Change:** `agent-instructions/skill_entry_points.py` · "
            "`.claude/skills/the-way-*/SKILL.md` · "
            "`.agents/skills/the-way-*/SKILL.md`\n"
        )
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1], "3")
        self.assertEqual(self.row(output, "1")[4], "fits")

    def test_missing_read_file_leaves_the_slice_unchecked(self) -> None:
        code, output, _ = self.run_plan("### Slice 1\n- **Read:** `absent.md`\n")
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[2:6],
            ["unknown", "unknown", "unchecked", "`absent.md` names no file under the root"],
        )

    def test_path_outside_the_root_leaves_the_slice_unchecked(self) -> None:
        (self.root.parent / "secret.txt").write_text("x", encoding="utf-8")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Read:** `../secret.txt`\n- **Change:** `../elsewhere.py`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(self.row(output, "1")[4], "unchecked")
        self.assertIn("`../secret.txt` names no file under the root", output)
        self.assertIn("`../elsewhere.py` names no file under the root", output)

    def test_range_beyond_the_file_leaves_the_slice_unchecked(self) -> None:
        self.file("short.md", "one\ntwo\n")
        code, output, _ = self.run_plan("### Slice 1\n- **Read:** `short.md:2-5`\n")
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            ["unchecked", "`short.md:2-5` goes beyond the file's 2 lines"],
        )

    def test_range_beyond_a_changed_file_too_large_by_reading_is_unchecked(self) -> None:
        # The file has 2 lines and 400 005 characters, 160 002 tokens counted whole
        # (400 005 / 2.5 = 160 002), over the limit. Its line 3 is beyond it.
        self.file("task-cycle/big.py", "one\n" + "x" * 400_000 + "\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `task-cycle/big.py`\n"
            "- **Read:** `task-cycle/big.py:3-3`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            ["unchecked", "`task-cycle/big.py:3-3` goes beyond the file's 2 lines"],
        )

    def test_range_beyond_a_changed_file_that_fits_is_unchecked(self) -> None:
        # "line one\nline two\nline three\n" is 29 characters in 3 lines, so the slice fits;
        # its range 4-4 is beyond the file, so its size is not known.
        self.file("task-cycle/tool.py", "line one\nline two\nline three\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `task-cycle/tool.py`\n"
            "- **Read:** `task-cycle/tool.py:4-4`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            ["unchecked", "`task-cycle/tool.py:4-4` goes beyond the file's 3 lines"],
        )

    def test_changed_file_read_whole_and_beyond_is_unchecked(self) -> None:
        # The file has 3 lines; the slice reads it whole and also its line 4, beyond it.
        self.file("foundations/decisions.md", "one\ntwo\nthree\n")
        code, output, _ = self.run_plan(
            "### Slice 1\n- **Change:** `foundations/decisions.md`\n"
            "- **Read:** `foundations/decisions.md` · `foundations/decisions.md:4-4`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            ["unchecked", "`foundations/decisions.md:4-4` goes beyond the file's 3 lines"],
        )

    def test_range_beyond_a_file_over_the_limit_of_files_is_too_large(self) -> None:
        self.file("big.py", "one\n" + "x" * 400_000 + "\n")
        others = " · ".join(f"`f{number}.py`" for number in range(10))
        code, output, _ = self.run_plan(
            f"### Slice 1\n- **Change:** `big.py` · {others}\n- **Read:** `big.py:3-3`\n"
        )
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            [
                "too large",
                "changes 11 files, more than 10; `big.py:3-3` goes beyond the file's 2 lines",
            ],
        )

    def test_a_trial_by_ranges_with_problems_is_skipped_not_compared(self) -> None:
        # The size is set by hand as the first measure counts the file whole: 400 005 characters.
        # The trial by ranges reads line 3, beyond the file, so it has no size to compare.
        self.file("task-cycle/big.py", "one\n" + "x" * 400_000 + "\n")
        item = slice_size.Slice(
            "1",
            change=["task-cycle/big.py"],
            read=["task-cycle/big.py:3-3"],
            fields={"Change", "Read"},
        )
        size = slice_size.Size("1", 1, 400_005, [])
        self.assertIs(slice_size.fitted_by_ranges(item, self.root.resolve(), size), size)

    def test_slice_with_neither_field_is_unchecked(self) -> None:
        code, output, _ = self.run_plan("### Slice 1 — Think\n- **Goal:** none\n")
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6], ["unchecked", "the slice has neither *Change* nor *Read*"]
        )

    def test_none_in_backticks_names_no_file(self) -> None:
        code, output, _ = self.run_plan("### Slice 1\n- **Change:** `none`\n- **Read:** `none`\n")
        self.assertEqual(code, 0)
        self.assertEqual(self.row(output, "1")[1:5], ["0", "0", "0", "fits"])

    def test_range_in_change_leaves_the_slice_unchecked(self) -> None:
        self.file("a.py", "x\n")
        code, output, _ = self.run_plan("### Slice 1\n- **Change:** `a.py:1-1`\n")
        self.assertEqual(code, 1)
        self.assertEqual(
            self.row(output, "1")[4:6],
            ["unchecked", "`a.py:1-1` in *Change* names a range, not a file"],
        )

    def test_slice_heading_in_another_form_is_an_error(self) -> None:
        code, output, error = self.run_plan(
            "### Slice 1 — fine\n- **Read:** none\n\n### Slice 2 - hyphen\n- **Read:** none\n"
        )
        self.assertEqual(code, 2)
        self.assertEqual(output, "")
        self.assertEqual(
            error, "Error: a slice heading is not `### Slice <id> — <goal>`: ### Slice 2 - hyphen\n"
        )

    def test_plan_without_a_slice_is_an_error(self) -> None:
        code, output, error = self.run_plan("# Plan\n\n- **Change:** `a.py`\n")
        self.assertEqual(code, 2)
        self.assertEqual(output, "")
        self.assertEqual(error, "Error: the plan holds no heading `### Slice <id>`\n")

    def test_two_slices_of_one_name_are_an_error(self) -> None:
        code, _, error = self.run_plan("### Slice 1\n### Slice 1 — again\n")
        self.assertEqual(code, 2)
        self.assertEqual(error, "Error: two slices are named 1\n")


if __name__ == "__main__":
    unittest.main()
