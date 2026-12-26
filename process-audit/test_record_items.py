"""Tests of process-audit/record_items.py: the reading of the item `Review rounds` of a cycle
record and the cutting of an item out of its lines, as lines of text with no git and no file."""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import record_items  # noqa: E402

remarks_check = record_items.remarks_check

NL = chr(10)
SUB_ITEMS_IN_NEITHER_FORM = (
    "the return step: fix `reports/return_fix.md`",
    "review `reports/r.md`, FAIL: x",
    "review `reports/r.md`: PASS",
    "review `reports/r.md`, PASSED",
    "review `reports/../r.md`, PASS: x",
    "review `reports/" + "r" * 200 + ".md`, PASS: x",
    "Review `reports/r.md`, PASS",
    "reviews `reports/r.md`, PASS",
    "a review: review `reports/r.md`, PASS",
)


def findings(name: str, mark: str = "", details: str = "the whole change") -> str:
    return f"\n  - findings `reports/{name}_findings.md`{mark}: {details}"


def lines_of(record: str):
    lines = remarks_check.split_lines(record)
    return lines, remarks_check.fenced_flags(lines)


def round_paths(lines: list[str], fenced: list[bool]):
    """The files the fix rounds open with, and the reason where there are none to give."""
    rounds, why = record_items.review_rounds(lines, fenced)
    return (None if rounds is None else [entry.path for entry in rounds]), why


class RoundSubItems(unittest.TestCase):
    """The sub-items of *Review rounds* that give the findings files of the fix rounds."""

    def test_a_findings_sub_item_is_a_fix_round_with_or_without_its_old_mark(self):
        # The same record with the old mark `, contradiction yes` or `, contradiction no` before the
        # colon, and without it, names the same findings file, so the share and the rounds are the same.
        for mark in ("", ", contradiction yes", ", contradiction no"):
            with self.subTest(mark):
                names, why = round_paths(*lines_of(f"- Review rounds:{findings('a', mark)}\n"))
                self.assertEqual(["reports/a_findings.md"], names)
                self.assertIsNone(why)
        marked = findings("a", ", contradiction yes") + findings("b", ", contradiction no")
        plain = findings("a") + findings("b")
        self.assertEqual(
            round_paths(*lines_of(f"- Review rounds:{plain}\n")),
            round_paths(*lines_of(f"- Review rounds:{marked}\n")),
        )

    def test_a_sub_item_in_neither_form_gives_no_rounds_and_names_no_findings_file(self):
        for sub_item in SUB_ITEMS_IN_NEITHER_FORM:
            with self.subTest(sub_item[:50]):
                rounds, why = record_items.read_rounds(
                    *lines_of(f"- Review rounds:\n  - {sub_item}\n")
                )
                self.assertIsNone(rounds)
                self.assertIn("names no findings file", why)

    def test_the_item_out_of_its_form_gives_no_rounds_with_its_reason(self):
        for record, words in (
            ("- Discarded attempt: none\n", "no item `Review rounds`"),
            (
                "- Review rounds: none\n- Review rounds: none\n",
                "more than once",
            ),
            (
                "- Review rounds: none\n  - findings `reports/a_findings.md`: x\n",
                "beside its sub-items",
            ),
            (
                "- Review rounds:" + findings("a") + findings("a", ", contradiction no") + "\n",
                "twice",
            ),
        ):
            with self.subTest(record[-40:]):
                names, why = round_paths(*lines_of(record))
                self.assertIsNone(names)
                self.assertIn(words, why)

    def test_only_the_sub_items_at_the_first_indent_and_outside_a_fence_are_read(self):
        # A line that quotes a sub-item deeper in the item, in a code fence or in another item is no
        # sub-item of the item.
        deeper = findings("a", ", contradiction no") + (
            "\n    - findings `reports/b_findings.md`, contradiction yes: quoted"
        )
        fenced = findings("a", ", contradiction no") + (
            "\n  ```\n  - findings `reports/b_findings.md`, contradiction yes: quoted\n  ```"
        )
        for rounds in (deeper, fenced):
            with self.subTest(rounds[-30:]):
                names, why = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))
                self.assertEqual((["reports/a_findings.md"], None), (names, why))
        other = (
            "- Review rounds: none\n- Process remarks on the-way:\n"
            "  - findings `reports/b_findings.md`, contradiction yes: quoted\n"
        )
        self.assertEqual(([], None), round_paths(*lines_of(other)))

    def test_a_hundred_thousand_sub_items_are_read_at_once(self):
        # The names stand once each: a reading that compared each sub-item with the ones before it
        # would not finish.
        rounds = "".join(
            findings(f"f{number}", ", contradiction no", "x") for number in range(100_000)
        )
        names = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))[0]
        self.assertEqual(100_000, len(names))


SPEC_FILE = "reports/spec-findings.md"


def spec_round(details: str = "the fix of the spec and its review, range a..b") -> str:
    return f"\n  - spec `{SPEC_FILE}`: {details}"


class SpecRound(unittest.TestCase):
    """The round of the review of a spec: a sub-item that opens with the word `spec` and names its
    findings file, with no mark of a contradiction, which stands among the fix rounds."""

    def test_the_findings_file_of_a_spec_round_stands_among_the_fix_rounds(self):
        # decision: WAY-337 "The round of the review of a spec, which is the fix of a spec whose review failed and the review of that fix, stands in the item *Review rounds* as a sub-item that opens with the word `spec`"
        rounds = spec_round() + findings("b", ", contradiction no")
        names, why = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))
        self.assertEqual([SPEC_FILE, "reports/b_findings.md"], names)
        self.assertIsNone(why)

    def test_a_spec_sub_item_that_ends_after_its_path_is_in_its_form(self):
        # The path of a spec's round is followed by the end of the text or a colon.
        rounds = f"\n  - spec `{SPEC_FILE}`"
        names, why = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))
        self.assertEqual(([SPEC_FILE], None), (names, why))

    def test_a_spec_sub_item_with_a_field_of_contradiction_or_another_path_is_in_no_form(self):
        for sub_item in (
            f"spec `{SPEC_FILE}`, contradiction no: the fix",
            f"spec `{SPEC_FILE}`, contradiction yes: the fix",
            f"spec `{SPEC_FILE}` the fix",
            "spec `reports/../spec.md`: the fix",
            "spec reports/spec-findings.md: the fix",
            "specs `reports/spec-findings.md`: the fix",
        ):
            with self.subTest(sub_item):
                rounds, why = record_items.read_rounds(
                    *lines_of(f"- Review rounds:\n  - {sub_item}\n")
                )
                self.assertIsNone(rounds)
                self.assertIn("names no findings file", why)

    def test_a_spec_findings_file_named_again_leaves_the_item_unread(self):
        again = f"\n  - findings `{SPEC_FILE}`, contradiction no: the fix of the spec"
        for rounds in (spec_round() + again, again + spec_round(), spec_round() + spec_round()):
            with self.subTest(rounds[:60]):
                names, why = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))
                self.assertIsNone(names)
                self.assertIn("names a findings file twice", why)


class PathOfARound(unittest.TestCase):
    """A fix round's sub-item names its findings file in `reports/`."""

    def test_a_findings_sub_item_with_a_path_outside_reports_leaves_the_item_unread(self):
        # The form of a sub-item of *Review rounds*, `task-cycle/record_template.md`: the word
        # `findings` and `reports/<file>.md`.
        for path in ("a_findings.md", "docs/a_findings.md", ".runs/t/reports/a_findings.md"):
            with self.subTest(path):
                rounds, why = record_items.review_rounds(
                    *lines_of(f"- Review rounds:\n  - findings `{path}`: the change\n")
                )
                self.assertIsNone(rounds)
                self.assertIn("names no findings file", why)


class FixRounds(unittest.TestCase):
    """`review_rounds` gives the findings files of the fix rounds, and a review that passed with no
    fix is none."""

    def test_a_review_that_passed_is_no_fix_round_and_a_findings_file_is_one(self):
        # decision: WAY-337 "The record's item *Review rounds* also takes a sub-item for a review"
        rounds = (
            findings("a", ", contradiction no")
            + "\n  - review `reports/review_return_step.md`, PASS: the return step"
            + findings("b")
            + "\n  - review `reports/review_fix.md`, PASS: the fix"
        )
        names, why = round_paths(*lines_of(f"- Review rounds:{rounds}\n"))
        self.assertEqual(["reports/a_findings.md", "reports/b_findings.md"], names)
        self.assertIsNone(why)

    def test_the_item_reading_none_has_no_round_and_an_item_of_reviews_alone_has_none(self):
        self.assertEqual(([], None), round_paths(*lines_of("- Review rounds: none\n")))
        only = "\n  - review `reports/r.md`, PASS: the return step"
        self.assertEqual(([], None), round_paths(*lines_of(f"- Review rounds:{only}\n")))

    def test_a_findings_file_named_twice_or_a_sub_item_in_neither_form_gives_none(self):
        twice = findings("a") + findings("a", ", contradiction no")
        names, why = round_paths(*lines_of(f"- Review rounds:{twice}\n"))
        self.assertIsNone(names)
        self.assertIn("names a findings file twice", why)
        names, why = round_paths(*lines_of("- Review rounds:\n  - prose about it\n"))
        self.assertIsNone(names)
        self.assertIn("names no findings file", why)

    def test_a_record_without_the_item_gives_none_with_its_reason(self):
        # decision: WAY-344 "Each reading of a file that the rule covers has one test"
        names, why = round_paths(*lines_of("- Discarded attempt: none\n"))
        self.assertIsNone(names)
        self.assertIn("no item `Review rounds`", why)


class ItemTexts(unittest.TestCase):
    """How `item_texts` cuts an item out of a record: a line in a code fence starts no item, and a
    line at the left margin ends the item, a bare CR ending a line too."""

    def items(self, record: str, label: str):
        lines = remarks_check.split_lines(record)
        return record_items.item_texts(lines, remarks_check.fenced_flags(lines), label)

    def test_an_item_in_a_code_fence_is_not_read(self):
        found = self.items("```\n- Plan: 3 slices\n```\n- Plan: none\n", "Plan")
        self.assertEqual(["none"], [text for text, _ in found])

    def test_a_line_at_the_margin_ends_the_item_after_a_bare_cr_too(self):
        for separator in ("\n", "\r"):
            with self.subTest(separator=repr(separator)):
                record = separator.join(["- Plan:", "  - one", "at the margin", "  - two"]) + "\n"
                found = self.items(record, "Plan")
                self.assertEqual(["  - one"], [text for text, _ in found[0][1]])


class WhatARoundNames(unittest.TestCase):
    """The findings files and the reports that the whole text of a fix round's sub-item gives."""

    def rounds(self, item: str):
        rounds, why = record_items.review_rounds(*lines_of(f"- Review rounds:{item}\n"))
        self.assertIsNone(why)
        return [(set(entry.findings), set(entry.reports)) for entry in rounds]

    def test_the_text_of_a_round_gives_its_findings_files_and_reports(self):
        # decision: WAY-438 "A review's findings file is a file with `findings` in its name, and such a file that stands only in the text of a round's sub-item belongs to that round"
        # The first round opens with a file, the second is named in its text and stays the second's
        # alone; a handoff, the human's remarks and a fenced line give neither.
        item = (
            findings("a", details="report `reports/review.md`, then `reports/b_findings.md`")
            + "\n    fix `.runs/task-cycles/t/reports/fix.md`; `reports/again_findings.md`."
            + "\n    - handoff `reports/fix_handoff.md`, `reports/correction-2-remarks.md`"
            + "\n  ```\n  reports/fenced.md reports/fenced_findings.md\n  ```"
            + findings("b", details="its fix `reports/b_fix.md`")
            + "\n  - review `reports/passed.md`, PASS: `reports/passed_findings.md`"
        )
        self.assertEqual(
            [
                (
                    {"reports/a_findings.md", "reports/again_findings.md"},
                    {"reports/review.md", "reports/fix.md"},
                ),
                ({"reports/b_findings.md"}, {"reports/b_fix.md"}),
            ],
            self.rounds(item),
        )

    def test_the_file_a_round_opens_with_is_no_report_whatever_its_name(self):
        item = "\n  - findings `reports/gate.md`: fix `reports/fix.md` of `reports/gate.md`"
        self.assertEqual([({"reports/gate.md"}, {"reports/fix.md"})], self.rounds(item))

    def test_a_long_run_of_separators_and_dots_is_read_at_once(self):
        text = (
            "reports"
            + "/" * 500_000
            + " reports/"
            + "." * 500_000
            + " reports/a.md"
            + "." * 500_000
        )
        self.assertEqual({"reports/a.md"}, record_items.files_in(text))


class RefreshOnlyRemarks(unittest.TestCase):
    """The files of remarks of the corrections given as `target-branch · none` alone."""

    def remarks(self, *items) -> set[str]:
        text = "".join(f"- Corrections after the request opened:{item}\n" for item in items)
        return set(record_items.refresh_only_remarks(*lines_of(text)))

    def test_only_a_correction_given_by_that_pair_alone_is_one(self):
        # decision: WAY-337 "A correction that the item *Corrections after the request opened* gives as `target-branch · none` alone does not make that share unknown."
        line = "\n  - correction {0}, remarks `reports/correction-{0}-remarks.md`: {1}"
        alone = {"reports/correction-1-remarks.md"}
        cases = (
            ("plain", line.format(1, "target-branch · none"), alone),
            ("in backticks", line.format(1, "`target-branch · none`"), alone),
            (
                "wrapped",
                line.format(1, "target-branch\n    · none"),
                alone,
            ),
            ("beside another pair", line.format(1, "target-branch · none, remark · defect"), set()),
            ("another pair", line.format(1, "item 8 · defect"), set()),
            (
                "given twice, once with another pair",
                line.format(1, "target-branch · none") + line.format(1, "remark · defect"),
                set(),
            ),
            (
                "one of two",
                line.format(1, "target-branch · none") + line.format(2, "remark · defect"),
                alone,
            ),
            (
                "in a code fence",
                "\n  ```" + line.format(1, "target-branch · none") + "\n  ```",
                set(),
            ),
            ("none", " none", set()),
        )
        for label, item, expected in cases:
            with self.subTest(label):
                self.assertEqual(expected, self.remarks(item))

    def test_a_doubled_item_names_no_correction(self):
        item = "\n  - correction 1, remarks `reports/correction-1-remarks.md`: target-branch · none"
        self.assertEqual(set(), self.remarks(item, item))


if __name__ == "__main__":
    unittest.main()
