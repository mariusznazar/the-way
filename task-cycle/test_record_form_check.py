"""Tests of task-cycle/record_form_check.py on cycle records written for the tests.

The fixtures follow the item *Review rounds* of `task-cycle/record_template.md`: nothing after the
colon and one sub-item for each round, in the form `findings`, `review` or `spec`, or `none` with no
sub-item. Each expected exit code is the one the description at the head of the script gives; each
expected reason is the reason the count of the audit gives for the same item (the requirement of the
task's *To do* 5, WAY-404), written out here as the words that tell it from the others.
"""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import record_form_check  # noqa: E402

SCRIPT = HERE / "record_form_check.py"

FINDINGS_NO = "  - findings `reports/fix-1-findings.md`, contradiction no: the fix of the review.\n"
FINDINGS_YES = (
    "  - findings `reports/fix-2-findings.md`, contradiction yes: the fix of the review.\n"
)
REVIEW_PASS = "  - review `reports/review-3.md`, PASS: the review of the change.\n"
SPEC_ROUND = "  - spec `reports/spec-findings.md`: the review of the spec that failed.\n"


def cycle(item: str) -> str:
    return f"# Cycle record\n\n- Whole-change review: done\n{item}- Weakest-point checks: done\n"


def run_main(arguments: list[str]) -> tuple[int, str, str]:
    stdout, stderr = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        code = record_form_check.main(arguments)
    return code, stdout.getvalue(), stderr.getvalue()


class CommandTest(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def record(self, text: str | bytes | None) -> str:
        self.made = getattr(self, "made", 0) + 1
        record = self.root / f"record{self.made}"
        record.mkdir()
        if isinstance(text, str):
            (record / "cycle.md").write_text(text, encoding="utf-8")
        elif text is not None:
            (record / "cycle.md").write_bytes(text)
        return str(record)

    def listing(self, out: str) -> list[str]:
        return [line for line in out.splitlines() if not line.startswith("checked: ")]

    def assert_listed(self, rounds_item: str, reason: str) -> None:
        code, out, err = run_main([self.record(cycle(rounds_item))])
        self.assertEqual((code, err), (1, ""), out)
        listed = self.listing(out)
        self.assertEqual(len(listed), 1, out)
        self.assertIn(reason, listed[0])
        self.assertIn("cycle.md: ", listed[0])
        self.assertTrue(out.splitlines()[-1].startswith("checked: "), out)

    def test_an_item_in_its_form_gives_exit_zero(self) -> None:
        item = "- Review rounds:\n" + FINDINGS_NO + FINDINGS_YES + REVIEW_PASS + SPEC_ROUND
        code, out, err = run_main([self.record(cycle(item))])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(self.listing(out), [])
        self.assertTrue(out.splitlines()[-1].startswith("checked: "), out)

    def test_an_item_reading_none_gives_exit_zero(self) -> None:
        code, out, err = run_main([self.record(cycle("- Review rounds: none\n"))])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(self.listing(out), [])

    def test_a_spec_round_with_no_mark_of_contradiction_gives_exit_zero(self) -> None:
        item = "- Review rounds:\n" + SPEC_ROUND
        self.assertEqual(run_main([self.record(cycle(item))])[0], 0)

    def test_an_item_that_says_see_the_sub_items_names_no_findings_file(self) -> None:
        self.assert_listed("- Review rounds: see the sub-items\n", "names no findings file")

    def test_none_with_sub_items_holds_text_beside_them(self) -> None:
        item = "- Review rounds: none\n" + FINDINGS_NO
        self.assert_listed(item, "holds text beside its sub-items")

    def test_text_after_the_colon_beside_sub_items_is_listed(self) -> None:
        item = "- Review rounds: the rounds follow\n" + FINDINGS_NO
        self.assert_listed(item, "holds text beside its sub-items")

    def test_a_sub_item_in_none_of_the_forms_is_listed(self) -> None:
        item = "- Review rounds:\n  - fix `reports/fix-1.md`: the fix.\n"
        self.assert_listed(item, "is in none of its forms")

    def test_a_spec_round_that_carries_a_mark_is_in_no_form(self) -> None:
        item = "- Review rounds:\n  - spec `reports/spec-findings.md`, contradiction no: x.\n"
        self.assert_listed(item, "is in none of its forms")

    def test_a_findings_file_named_twice_is_listed(self) -> None:
        item = "- Review rounds:\n" + FINDINGS_NO + FINDINGS_NO
        self.assert_listed(item, "names a findings file twice")

    def test_a_spec_round_and_a_findings_sub_item_naming_one_file_are_listed(self) -> None:
        item = (
            "- Review rounds:\n"
            "  - findings `reports/spec-findings.md`, contradiction no: x.\n" + SPEC_ROUND
        )
        self.assert_listed(item, "names a findings file twice")

    def test_a_findings_sub_item_with_no_mark_is_listed_with_its_file(self) -> None:
        item = "- Review rounds:\n  - findings `reports/fix-1-findings.md`: the fix.\n"
        self.assert_listed(item, "does not say whether there was a contradiction")
        listed = self.listing(run_main([self.record(cycle(item))])[1])
        self.assertIn("reports/fix-1-findings.md", listed[0])

    def test_a_findings_sub_item_with_no_mark_is_listed_beside_a_round_marked_yes(self) -> None:
        item = (
            "- Review rounds:\n" + FINDINGS_YES + "  - findings `reports/fix-3-findings.md`: x.\n"
        )
        self.assert_listed(item, "does not say whether there was a contradiction")

    def test_each_findings_sub_item_with_no_mark_is_listed_once(self) -> None:
        item = (
            "- Review rounds:\n"
            "  - findings `reports/fix-1-findings.md`: x.\n"
            "  - findings `reports/fix-2-findings.md`: y.\n"
        )
        code, out, _ = run_main([self.record(cycle(item))])
        self.assertEqual(code, 1)
        self.assertEqual(len(self.listing(out)), 2, out)

    def test_a_record_with_no_item_review_rounds_is_listed_not_an_error(self) -> None:
        text = "# Cycle record\n\n- Whole-change review: done\n"
        self.assert_listed_text(text, "holds no item `Review rounds`")

    def test_an_item_inside_a_code_fence_is_not_read(self) -> None:
        text = "# Cycle record\n\n```\n- Review rounds: none\n```\n"
        self.assert_listed_text(text, "holds no item `Review rounds`")

    def test_the_item_held_twice_is_listed(self) -> None:
        item = "- Review rounds: none\n- Review rounds: none\n"
        self.assert_listed(item, "more than once")

    def test_no_other_item_is_checked(self) -> None:
        # The record holds no item `Discarded attempt`, which the count of the audit reads.
        item = "- Review rounds:\n" + FINDINGS_NO + SPEC_ROUND
        code, out, _ = run_main([self.record(cycle(item))])
        self.assertEqual(code, 0, out)

    def assert_listed_text(self, text: str, reason: str) -> None:
        code, out, err = run_main([self.record(text)])
        self.assertEqual((code, err), (1, ""), out)
        self.assertIn(reason, self.listing(out)[0])

    def test_a_record_with_no_cycle_md_ends_with_exit_two_naming_it(self) -> None:
        code, out, err = run_main([self.record(None)])
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("Error: "), err)
        self.assertIn("cycle.md", err)

    def test_a_missing_directory_ends_with_exit_two(self) -> None:
        code, _, err = run_main([str(self.root / "absent")])
        self.assertEqual(code, 2)
        self.assertIn("cycle.md", err)

    def test_a_wrong_call_ends_with_exit_two(self) -> None:
        for arguments in ([], ["one", "two"]):
            code, out, err = run_main(arguments)
            self.assertEqual((code, out), (2, ""), arguments)
            self.assertTrue(err.startswith("Error: "), err)

    def test_a_cycle_md_that_is_not_utf_8_ends_with_exit_two(self) -> None:
        code, _, err = run_main([self.record(b"- Review rounds: \xff\xfe\n")])
        self.assertEqual(code, 2)
        self.assertTrue(err.startswith("Error: "), err)

    def test_a_crafted_line_is_read_in_bounded_time(self) -> None:
        item = "- Review rounds:\n  - findings `" + "a" * 100000 + "`, contradiction no: x\n"
        code, out, _ = run_main([self.record(cycle(item))])
        self.assertEqual(code, 1)
        self.assertIn("is in none of its forms", out)

    def test_the_script_run_as_a_process_gives_its_exit_code(self) -> None:
        good = self.record(cycle("- Review rounds: none\n"))
        bad = self.record(cycle("- Review rounds: see the sub-items\n"))
        for record, expected in ((good, 0), (bad, 1)):
            run = subprocess.run(
                [sys.executable, "-B", str(SCRIPT), record],
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=self.root,
            )
            self.assertEqual(run.returncode, expected, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
