"""Tests of task-cycle/unread_material_check.py on cycle records and stage reports written for the
tests.

The forms of the section are those real stage reports take: a heading, a heading that joins it with
other parts, a bold label and a plain label. Expected lines are written out here, never taken from
the script.
"""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import unread_material_check  # noqa: E402

TEMPLATE = HERE / "record_template.md"

UNREAD = "## Unread material\n\n- `guidelines/testing.md`\n"
NOTHING = "## Unread material\n\nnone\n"

SLICES = "| Slice | Head |\n|---|---|\n"
EVENTS = "| Time | Short result and next step |\n|---|---|\n"


def cycle(slices: str = SLICES, events: str = EVENTS) -> str:
    return f"# Cycle record\n\n## Slices\n\n{slices}\n## Events\n\n{events}\n## Questions\n"


def row(text: str) -> str:
    return f"| 1 | {text} |\n"


def entry(name: str, outcome: str = "resumed", what: str = "`guidelines/testing.md`") -> str:
    return f"unread material, reports/{name}: {what}; {outcome}"


class RecordTest(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.made = 0

    def record(self, cycle_text: str | None, reports: dict[str, str]) -> Path:
        self.made += 1
        record = self.root / f"record{self.made}"
        (record / "reports").mkdir(parents=True)
        if cycle_text is not None:
            (record / "cycle.md").write_text(cycle_text, encoding="utf-8")
        for name, text in reports.items():
            (record / "reports" / name).write_text(text, encoding="utf-8")
        return record

    def run_on(self, record: Path) -> tuple[int, list[str], str]:
        """The exit code, the lines listed above the last one and stderr."""
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = unread_material_check.main([str(record)])
        lines = stdout.getvalue().replace(f"{record.as_posix()}/", "").splitlines()
        if lines:
            self.assertTrue(lines[-1].startswith("checked: "), lines)
        return code, lines[:-1], stderr.getvalue()

    def outcome(self, report: str, cycle_text: str | None = None) -> tuple[int, list[str]]:
        record = self.record(cycle_text or cycle(), {"a-report.md": report})
        code, lines, err = self.run_on(record)
        self.assertEqual(err, "")
        return code, lines


LISTED = (1, ["reports/a-report.md: no entry in Slices or Events"])
PASSED = (0, [])
NO_SECTION = (0, ["reports/a-report.md: no **Unread material** section"])


class SectionTest(RecordTest):
    def test_every_form_of_a_section_that_holds_something_needs_an_entry(self) -> None:
        for report in (
            UNREAD,
            "### Unread material:\n\nthe guidelines file, read in part\n",
            "## 10. Unread material and searches\n\n**Unread material:** the file\n",
            "## Reaches, working copies, unread material, searches\n\n- Reaches: none.\n"
            "- **Unread material:** the file\n",
            "## Defects / Unread material / Searches not found or unclear\n\n"
            "- Unread material: the file\n",
            "## Unread material and searches\n\nthe file was not read\n",
            "**Unread material:** the file\n",
            "**Unread material**: the file\n",
            "**Unread material**\n\n- the file\n",
            "**Unread material (named by the handoff):** the file\n",
            "- **Unread material:**\n  - the file\n- **Searches not found or unclear:** none\n",
            "- Unread material: the file\n",
            "Unread material: the file\n",
        ):
            with self.subTest(report=report):
                self.assertEqual(self.outcome(report), LISTED)

    def test_a_section_whose_first_entry_starts_with_none_needs_no_entry(self) -> None:
        # decision: WAY-442 "The section counts as empty where its first entry begins with `none`"
        for report in (
            NOTHING,
            "## Unread material\n\n- none\n- `task.md` was read whole\n",
            "**Unread material:** none. Every file the dispatch names was read.\n",
            "- **Unread material:** `none` beyond the earlier lists.\n",
            "## Unread material and searches\n\n**Unread material:** **None**.\n",
            "## Reaches, unread material\n\n- Reaches: a file\n- Unread material: none\n",
        ):
            with self.subTest(report=report):
                self.assertEqual(self.outcome(report), PASSED)

    def test_the_count_of_decisions_read_that_opens_the_section_needs_an_entry(self) -> None:
        # decision: WAY-442 "The section counts as empty where its first entry begins with `none`"
        report = "**Unread material:** I read 12 decisions of the index whole; none unread.\n"
        self.assertEqual(self.outcome(report), LISTED)

    def test_a_second_section_that_holds_something_needs_an_entry(self) -> None:
        report = NOTHING + "\n## Unread material (revision)\n\n- the spec\n"
        self.assertEqual(self.outcome(report), LISTED)

    def test_lines_above_the_first_label_under_a_heading_of_unread_material_alone_count(
        self,
    ) -> None:
        # The description of the script: under a heading that joins no parts, "the lines above the
        # first label count as well".
        report = "## Unread material\n\n- the spec\n\n**Unread material:** none\n"
        self.assertEqual(self.outcome(report), LISTED)

    def test_a_bare_bold_label_inside_a_paragraph_opens_no_section(self) -> None:
        # The description of the script: a bold label with neither colon nor full stop "stands at
        # the start of a paragraph or of a list item".
        report = "The handoff asks for a part named\n**Unread material** in every report.\n"
        self.assertEqual(self.outcome(report), NO_SECTION)

    def test_a_report_without_the_section_is_listed_with_exit_zero(self) -> None:
        # decision: WAY-442 "A report in which the script finds no such section is listed on a line"
        for report in (
            "# Report\n\n## Checks\n\n- exit 0\n",
            "## Unread material\n\n## Problems\n\nnone\n",
            "```\n## Unread material\n\n- an example\n```\n",
            "# Review of the fix, and closing the gap of my unread material\n\nPASS\n",
            "The unread material of the first report: see above.\n",
            "4. **Unread material of the author.** I read the changed passages.\n",
        ):
            with self.subTest(report=report):
                self.assertEqual(self.outcome(report), NO_SECTION)

    def test_handoffs_and_findings_are_no_reports(self) -> None:
        record = self.record(
            cycle(), {"a-handoff.md": UNREAD, "a-findings.md": UNREAD, "a.log": UNREAD}
        )
        self.assertEqual(self.run_on(record), (0, [], ""))


class EntryTest(RecordTest):
    def test_an_entry_in_either_table_counts_with_each_outcome(self) -> None:
        for outcome in (
            "resumed",
            "carried to reports/review-whole-handoff.md",
            "bears on nothing, since the agent changed no test",
        ):
            text = row(entry("a-report.md", outcome))
            for record_text in (cycle(slices=SLICES + text), cycle(events=EVENTS + text)):
                with self.subTest(record=record_text):
                    self.assertEqual(self.outcome(UNREAD, record_text), PASSED)

    def test_an_entry_beside_other_words_in_a_cell_counts(self) -> None:
        text = row(f"done; Unread material, `reports/a-report.md`: two files; resumed. Next: {1}")
        self.assertEqual(self.outcome(UNREAD, cycle(events=EVENTS + text)), PASSED)

    def test_a_row_that_does_not_give_the_form_is_no_entry(self) -> None:
        for text in (
            "unread files of reports/a-report.md, resumed",
            entry("other-report.md"),
            entry("the-a-report.md"),
            "unread material, reports/a-report.md: the file",
            "unread material, reports/a-report.md: the file; bears on nothing, since",
            "unread material, reports/a-report.md: the file; carried to",
            "unread material, reports/a-report.md: ; resumed",
            "unread material, reports/a-report.md: the file | resumed",
            "unread material, reports/a-report.md: the file, unread material, "
            "reports/b-report.md: the file; resumed",
        ):
            with self.subTest(text=text):
                self.assertEqual(self.outcome(UNREAD, cycle(events=EVENTS + row(text))), LISTED)

    def test_an_entry_outside_the_two_tables_does_not_count(self) -> None:
        text = cycle() + "\n## Verification\n\n" + row(entry("a-report.md"))
        self.assertEqual(self.outcome(UNREAD, text), LISTED)

    def test_one_entry_serves_a_report_and_each_report_needs_its_own(self) -> None:
        # decision: WAY-442 "For each report of a cycle whose **Unread material** is not empty"
        record = self.record(
            cycle(events=EVENTS + row(entry("a-report.md"))),
            {"a-report.md": UNREAD, "b-report.md": UNREAD},
        )
        self.assertEqual(
            self.run_on(record), (1, ["reports/b-report.md: no entry in Slices or Events"], "")
        )

    def test_the_script_writes_nothing(self) -> None:
        # decision: WAY-442 "A script of the-way lists each report that lacks its entry"
        record = self.record(cycle(), {"a-report.md": UNREAD})
        before = {path: path.read_bytes() for path in record.rglob("*") if path.is_file()}
        self.run_on(record)
        after = {path: path.read_bytes() for path in record.rglob("*") if path.is_file()}
        self.assertEqual(after, before)

    def test_the_entry_the_record_template_gives_counts(self) -> None:
        template = TEMPLATE.read_text(encoding="utf-8")
        given = (
            "`unread material, reports/<file>.md: <what stayed unread>; "
            "<resumed | carried to <handoff> | bears on nothing, since <reason>>`"
        )
        self.assertIn(given, " ".join(template.split()))
        text = row("unread material, reports/a-report.md: the spec; carried to the-handoff.md")
        self.assertEqual(self.outcome(UNREAD, cycle(events=EVENTS + text)), PASSED)


class ErrorTest(RecordTest):
    def assert_refused(self, record: Path, named: str) -> None:
        code, lines, err = self.run_on(record)
        self.assertEqual((code, lines), (2, []))
        self.assertTrue(err.startswith("Error: "), err)
        self.assertIn(named, err)

    def test_a_missing_table_exits_two_where_a_report_needs_an_entry(self) -> None:
        # WAY-344: a field the script needs and does not find is named, never read as empty.
        for text, named in (
            (f"# Cycle record\n\n## Events\n\n{EVENTS}", "Slices"),
            (cycle(slices=""), "Slices"),
            (f"# Cycle record\n\n## Slices\n\n{SLICES}", "Events"),
            (cycle(events="none\n"), "Events"),
        ):
            with self.subTest(text=text):
                self.assert_refused(self.record(text, {"a-report.md": UNREAD}), named)

    def test_a_missing_table_is_no_error_where_no_report_needs_an_entry(self) -> None:
        self.assertEqual(self.outcome(NOTHING, "# Cycle record\n"), PASSED)

    def test_a_sentence_in_place_of_the_slices_table_stands_for_no_slices(self) -> None:
        text = cycle(slices="Not applicable: one author.\n", events=EVENTS)
        self.assertEqual(self.outcome(UNREAD, text), LISTED)

    def test_a_missing_cycle_file_or_an_unreadable_report_exits_two(self) -> None:
        self.assert_refused(self.record(None, {"a-report.md": UNREAD}), "cycle.md")
        record = self.record(cycle(), {})
        (record / "reports" / "a-report.md").write_bytes("zażółć".encode("cp1250"))
        self.assert_refused(record, "a-report.md")


if __name__ == "__main__":
    unittest.main()
