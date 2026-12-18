"""Tests of the reading of the text of an entry that `foundation_check.py` and the readiness check
of a project definition share: the count of the binding sentences of a decision against the limits
of WAY-05.

Run from the root of the-way:
    python -B gate/run_tests.py elements/common
"""

import os
import sys
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foundation_text  # noqa: E402


class QuotedSpans(unittest.TestCase):
    def test_straight_and_curly_passages_are_found_in_order(self):
        # Offsets counted by hand: the straight passage covers 3-9, the curly one 14-20.
        text = 'He "A. B" and \u201cC. D\u201d.'
        self.assertEqual(foundation_text.quoted_spans(text), [(3, 9), (14, 20)])

    def test_an_opener_no_mark_closes_ends_no_passage(self):
        self.assertEqual(foundation_text.quoted_spans("a \u201c b \u201c c"), [])

    def test_an_opener_closed_by_the_first_closer_after_it_takes_the_inner_opener_in(self):
        text = "\u201ca \u201cb\u201d c"
        self.assertEqual(foundation_text.quoted_spans(text), [(0, 6)])

    def test_a_stray_closer_before_the_openers_ends_no_passage_and_costs_no_square(self):
        self.assertEqual(foundation_text.quoted_spans("\u201d a \u201c b \u201e c"), [])
        many = "\u201d" + " Word \u201c. " * 100000
        self.assertEqual(foundation_text.quoted_spans(many), [])

    def test_a_straight_passage_after_the_last_curly_closer_is_found(self):
        text = '\u201ca\u201d x "b. c" y'
        self.assertEqual(foundation_text.quoted_spans(text), [(0, 3), (6, 12)])


class Measures(unittest.TestCase):
    def test_a_decision_within_every_limit_has_no_measure(self):
        self.assertEqual(foundation_text.measures(["One. Two. Three."]), [])

    def test_the_second_paragraph_is_named_by_its_number(self):
        self.assertEqual(
            foundation_text.measures(["One.", "One. Two. Three. Four."]),
            ["paragraph 2 of its binding sentences has 4 sentences (at most 3)"],
        )

    def test_a_full_stop_inside_a_quotation_ends_no_sentence(self):
        self.assertEqual(foundation_text.measures(['A "x. y. z. w" b. C. D.']), [])

    def test_paragraphs_each_within_their_limits_but_over_600_words_together_are_counted_in_all(
        self,
    ):
        paragraphs = [" ".join(["w"] * 201) for _ in range(3)]
        self.assertEqual(
            foundation_text.measures(paragraphs),
            ["its binding sentences have 603 words in all (at most 600)"],
        )


if __name__ == "__main__":
    unittest.main()
