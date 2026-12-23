"""Tests of process-audit/series_summary.py: the cells of the image of a series of cycles, from a
list of cycles built here by hand, with each input and each expected value written out (WAY-339,
WAY-417). The same images in the result of the count, and the rows of the versions, are tested in
process-audit/test_process_versions.py.

Run from the root of the-way: python -B gate/run_tests.py process-audit
"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from record_reading import Cycle  # noqa: E402
from series_summary import (  # noqa: E402
    cost_comparison,
    cost_image,
    count_comparison,
    count_image,
    mechanism_comparison,
    mechanism_image,
    median_of,
    plan_sums,
)

CALLS = "Calls in all"
SHARE = "Share of the context in calls above 200000 tokens"


def cycle(**fields) -> Cycle:
    """A cycle with the fields a test gives and the rest as an empty record leaves them."""
    return Cycle("product", "a-task", "0" * 40, "2026-11-11", **fields)


def of(repository, **fields) -> Cycle:
    """A cycle of the repository with the key `repository`, with the fields a test gives."""
    return Cycle(repository, "a-task", "0" * 40, "2026-11-11", **fields)


def planned(slices, large) -> Cycle:
    """A cycle whose plan is read: `slices` planned, `large` returned too large."""
    return cycle(planned=slices, too_large=large)


class Median(unittest.TestCase):
    def test_the_median_of_an_odd_number_is_the_middle_one(self):
        self.assertEqual(Decimal(4), median_of([Decimal(9), Decimal(1), Decimal(4)]))

    def test_the_median_of_an_even_number_is_the_mean_of_the_two_middle_ones(self):
        self.assertEqual(
            Decimal("2.5"), median_of([Decimal(4), Decimal(1), Decimal(2)] + [Decimal(3)])
        )

    def test_there_is_no_median_of_nothing(self):
        self.assertIsNone(median_of([]))


class CostImage(unittest.TestCase):
    # The last cell of each row is the number of cycles left out as incomplete, `0` here, which
    # stands beside each median cost (WAY-337).
    # The expected rows of this class gained the first cell, the repository, with the requirement
    # that the cost of a series stands apart for each repository (the task's To do 6, WAY-339).
    def test_the_image_gives_the_cycles_those_with_a_known_cost_and_their_median(self):
        # Four cycles of two versions, two each; the cost of one is unknown. The known costs 4, 1
        # and 2 sort to 1, 2, 4: the median is 2.
        cycles = [
            cycle(cost=Decimal(4)),
            cycle(cost=Decimal(1)),
            cycle(cost=None),
            cycle(cost=Decimal(2)),
        ]
        self.assertEqual([["product", "4", "3", "2.000000", "0"]], cost_image(cycles))

    def test_the_median_of_an_even_number_of_known_costs_is_the_mean_of_the_middle_two(self):
        # 1 and 2 dollars: the mean of the two is 1.5.
        cycles = [cycle(cost=Decimal(2)), cycle(cost=Decimal(1))]
        self.assertEqual([["product", "2", "2", "1.500000", "0"]], cost_image(cycles))

    def test_a_series_with_no_known_cost_has_no_median(self):
        self.assertEqual([["product", "2", "0", "unknown", "0"]], cost_image([cycle(), cycle()]))

    def test_a_series_of_one_cycle_gives_its_cost(self):
        self.assertEqual(
            [["product", "1", "1", "0.250000", "0"]], cost_image([cycle(cost=Decimal("0.25"))])
        )

    def test_the_image_holds_no_question_q3_and_no_fall(self):
        [row] = cost_image([cycle(cost=Decimal(2)), cycle(cost=Decimal(1))])
        self.assertEqual(5, len(row))

    def test_each_repository_has_its_own_row_and_its_own_median(self):
        # decision: WAY-339 "Only the cost and the context and cache measures stand apart for each repository"
        # loop2: 100, 60 and 80 dollars, median 80. the-way: 10, 20 and one unknown, median 15.
        # The two groups together, 60, 10, 20, 80 and 100, would give 60, which neither group has.
        cycles = [
            of("the-way", cost=Decimal(10)),
            of("loop2", cost=Decimal(100)),
            of("the-way", cost=Decimal(20)),
            of("loop2", cost=Decimal(60)),
            of("the-way", cost=None),
            of("loop2", cost=Decimal(80)),
        ]
        self.assertEqual(
            [["loop2", "3", "3", "80.000000", "0"], ["the-way", "3", "2", "15.000000", "0"]],
            cost_image(cycles),
        )

    def test_the_repositories_stand_in_the_order_of_their_keys_not_of_their_cycles(self):
        cycles = [of("b", cost=Decimal(1)), of("c", cost=Decimal(2)), of("a", cost=Decimal(3))]
        self.assertEqual(["a", "b", "c"], [row[0] for row in cost_image(cycles)])

    def test_a_repository_with_no_known_cost_has_a_row_with_no_median(self):
        cycles = [of("a", cost=None), of("b", cost=Decimal(2))]
        self.assertEqual(
            [["a", "1", "0", "unknown", "0"], ["b", "1", "1", "2.000000", "0"]], cost_image(cycles)
        )


class IncompleteCost(unittest.TestCase):
    """A cost marked incomplete lacks a part of what was paid. The cells of the image of the cost
    stand as the known costs, their median and then the cycles left out."""

    def test_the_median_leaves_out_an_incomplete_cost_and_counts_its_cycle(self):
        # decision: WAY-417 "A median of the cost leaves out each cost that is incomplete"
        # The whole costs 4 and 2: median 3. With the incomplete 1 dollar it would be 2. The cycle
        # with no cost is not one left out as incomplete.
        cycles = [
            cycle(cost=Decimal(4)),
            cycle(cost=Decimal(1), incomplete=True),
            cycle(cost=Decimal(2)),
            cycle(cost=None),
        ]
        self.assertEqual([["product", "4", "2", "3.000000", "1"]], cost_image(cycles))

    def test_a_repository_whose_only_cost_is_incomplete_has_no_median(self):
        # decision: WAY-417 "A median of the cost leaves out each cost that is incomplete"
        cycles = [cycle(cost=Decimal(1), incomplete=True)]
        self.assertEqual([["product", "1", "0", "unknown", "1"]], cost_image(cycles))

    def test_the_comparison_and_its_q3_take_no_incomplete_cost(self):
        # decision: WAY-337 "It leaves that amount out of every median of the cost, of the answer Q3"
        # Before the fix 2 and 4 dollars, median 3. After it 3 whole and 1 incomplete: median 3, no
        # fall. With the incomplete amount the median would be 2 and Q3 `yes`.
        before = [cycle(cost=Decimal(2)), cycle(cost=Decimal(4))]
        after = [cycle(cost=Decimal(3)), cycle(cost=Decimal(1), incomplete=True)]
        result = cost_comparison("slow", FIX, before, after)
        self.assertEqual(
            [
                ["product", "slow", FIX, "before", "2", "2", "3.000000", "0", "—"],
                ["product", "slow", FIX, "after", "2", "1", "3.000000", "1", "no"],
            ],
            result.rows,
        )


class Q2Sums(unittest.TestCase):
    def test_the_sums_of_all_the_plans_give_the_answer(self):
        # 4 + 2 planned, 3 + 0 too large: 3 times 3 is 9, above 6, so yes.
        sums = plan_sums([planned(4, 3), planned(2, 0)])
        self.assertEqual(("2 of 2", 6, 3, "yes", None), tuple_of(sums))

    def test_a_third_is_not_above_a_third(self):
        # 2 of 6: 3 times 2 is 6, not above 6, so no.
        sums = plan_sums([planned(4, 1), planned(2, 1)])
        self.assertEqual(("2 of 2", 6, 2, "no", None), tuple_of(sums))

    def test_a_plan_that_is_not_read_makes_the_answer_unknown_and_the_sums_those_of_the_read(self):
        # The second plan is not read: its slices could turn either answer. The sums are over the
        # plan that is read, 4 planned and 3 too large.
        sums = plan_sums([planned(4, 3), cycle(planned=None, too_large=None)])
        self.assertEqual(("1 of 2", 4, 3, "unknown"), tuple_of(sums)[:4])
        self.assertIn("1 cycle(s)", sums.why)

    def test_a_cycle_on_the_one_author_route_has_no_plan_to_read(self):
        sums = plan_sums([planned(3, 0), cycle(plan_left_out=True)])
        self.assertEqual(("1 of 1", 3, 0, "no", None), tuple_of(sums))

    def test_no_plan_read_gives_no_sums_and_unknown(self):
        sums = plan_sums([cycle(), cycle()])
        self.assertEqual(("0 of 2", 0, 0, "unknown"), tuple_of(sums)[:4])

    def test_plans_that_hold_no_slice_give_unknown(self):
        sums = plan_sums([planned(0, 0)])
        self.assertEqual(("1 of 1", 0, 0, "unknown"), tuple_of(sums)[:4])


def tuple_of(sums):
    """The plans read, the sum planned, the sum too large, the answer and its reason."""
    return (sums.plans_read, sums.planned, sums.too_large, sums.answer, sums.why)


class CountImage(unittest.TestCase):
    def test_the_image_gives_the_plans_read_and_the_sums_of_q2(self):
        # Four cycles: the plans 4 (3 too large), 2 (0), none (the one-author route) and 3 (0)
        # read: 9 planned, 3 too large, 9 is not above 9, so no.
        cycles = [
            planned(4, 3),
            planned(2, 0),
            cycle(plan_left_out=True),
            planned(3, 0),
        ]
        self.assertEqual([["4", "3 of 3", "9", "3", "no"]], count_image(cycles))

    def test_a_plan_not_read_makes_q2_unknown_in_the_image(self):
        cycles = [planned(4, 4), cycle()]
        self.assertEqual([["2", "1 of 2", "4", "4", "unknown"]], count_image(cycles))

    def test_a_series_of_one_cycle(self):
        cycles = [planned(3, 2)]
        self.assertEqual([["1", "1 of 1", "3", "2", "yes"]], count_image(cycles))


class MechanismImage(unittest.TestCase):
    # The expected rows of this class gained the first cell, the repository, with the requirement
    # that the mechanism measures stand apart for each repository (the task's To do 6, WAY-339).
    def rows(self, cycles) -> dict[str, list[str]]:
        """The image of cycles of one repository as its rows by the measure each is of."""
        return {row[1]: row for row in mechanism_image(cycles)}

    def test_each_measure_gives_the_cycles_with_a_value_and_their_median(self):
        # Calls in all: 10, 4 and 7 in three of four cycles, whose median is 7; the fourth gives
        # none. The share: 12.5% and 13.0% in two cycles, whose median is 12.75%.
        cycles = [
            cycle(measures={CALLS: "10", SHARE: "12.5%"}),
            cycle(measures={CALLS: "4", SHARE: "13.0%"}),
            cycle(measures={CALLS: "7"}),
            cycle(measures={}),
        ]
        rows = self.rows(cycles)
        self.assertEqual(["product", CALLS, "3", "7"], rows[CALLS])
        self.assertEqual(["product", SHARE, "2", "12.75%"], rows[SHARE])

    def test_a_measure_no_cycle_gives_has_a_row_with_no_median(self):
        rows = self.rows([cycle(measures={CALLS: "10"})])
        self.assertEqual(
            ["product", "Calls of subagents", "0", "unknown"], rows["Calls of subagents"]
        )

    def test_every_measure_of_a_repository_has_one_row_and_none_a_fall(self):
        rows = mechanism_image([cycle(measures={CALLS: "10"})])
        self.assertEqual(15, len(rows))
        self.assertEqual({4}, {len(row) for row in rows})

    def test_a_series_of_one_cycle_gives_its_values(self):
        self.assertEqual(
            ["product", CALLS, "1", "10"], self.rows([cycle(measures={CALLS: "10"})])[CALLS]
        )

    def test_each_repository_has_its_own_rows_and_its_own_medians(self):
        # decision: WAY-339 "Only the cost and the context and cache measures stand apart for each repository"
        # loop2: 100 and 60 calls, median 80. the-way: 10 and 20, median 15. The four together
        # would give 40, which neither repository has. A repository whose cycles give no value has
        # its rows all the same, each with no median.
        cycles = [
            of("the-way", measures={CALLS: "10"}),
            of("loop2", measures={CALLS: "100"}),
            of("the-way", measures={CALLS: "20"}),
            of("loop2", measures={CALLS: "60"}),
            of("bare"),
        ]
        rows = mechanism_image(cycles)
        self.assertEqual(
            ["bare"] * 15 + ["loop2"] * 15 + ["the-way"] * 15, [row[0] for row in rows]
        )
        self.assertEqual(
            [
                ["bare", CALLS, "0", "unknown"],
                ["loop2", CALLS, "2", "80"],
                ["the-way", CALLS, "2", "15"],
            ],
            [row for row in rows if row[1] == CALLS],
        )


FIX = "a" * 40


class CostComparison(unittest.TestCase):
    # The cell after the median is the number of cycles left out as incomplete, `0` here
    # (WAY-337).
    # The expected rows of this class gained the repository as the first cell, and the value of an
    # unknown answer names the repository, with the requirement that the cost of a series stands
    # apart for each repository (the task's To do 6, WAY-339).
    def test_each_side_is_an_image_of_its_cycles_and_q3_stands_beside_the_side_after(self):
        # Before the fix, costs 4 and 2: 2 cycles, 2 known, median 3. After it, costs 1 and
        # unknown: 2 cycles, 1 known, median 1. The median after, 1, is lower than 3: Q3 is yes.
        before = [cycle(cost=Decimal(4)), cycle(cost=Decimal(2))]
        after = [cycle(cost=Decimal(1)), cycle(cost=None)]
        result = cost_comparison("slow", FIX, before, after)
        self.assertEqual(
            [
                ["product", "slow", FIX, "before", "2", "2", "3.000000", "0", "—"],
                ["product", "slow", FIX, "after", "2", "1", "1.000000", "0", "yes"],
            ],
            result.rows,
        )
        self.assertEqual([], result.unknown)

    def test_a_median_after_that_is_not_lower_is_no_whether_equal_or_higher(self):
        # Break caught: `<=` where the median must be lower than the one before.
        for after, median in ((Decimal(2), "2.000000"), (Decimal(3), "3.000000")):
            with self.subTest(after=after):
                result = cost_comparison("slow", FIX, [cycle(cost=Decimal(2))], [cycle(cost=after)])
                self.assertEqual(
                    ["product", "slow", FIX, "after", "1", "1", median, "0", "no"], result.rows[1]
                )

    def test_a_side_with_no_known_cost_gives_unknown_with_its_reason(self):
        result = cost_comparison("slow", FIX, [cycle(cost=Decimal(2))], [cycle(), cycle()])
        self.assertEqual(
            ["product", "slow", FIX, "after", "2", "0", "unknown", "0", "unknown"], result.rows[1]
        )
        self.assertEqual(
            [
                (
                    "cost falls after the fix of issue `slow`, repository product",
                    "the median of the cost after the fix is not known",
                )
            ],
            result.unknown,
        )

    def test_no_known_cost_on_either_side_gives_unknown(self):
        result = cost_comparison("slow", FIX, [cycle()], [cycle()])
        self.assertEqual("unknown", result.rows[1][-1])
        self.assertEqual(
            "no median of the cost is known on either side of the fix", result.unknown[0][1]
        )

    def test_cycles_on_one_side_only_give_no_comparison(self):
        self.assertEqual([], cost_comparison("slow", FIX, [cycle(cost=Decimal(1))], []).rows)
        self.assertEqual([], cost_comparison("slow", FIX, [], [cycle(cost=Decimal(1))]).rows)
        self.assertEqual([], cost_comparison("slow", FIX, [], []).unknown)

    def test_each_repository_with_cycles_on_both_sides_has_a_pair_set_against_its_own_side(self):
        # decision: WAY-339 "Only the cost and the context and cache measures stand apart for each repository"
        # loop2: before 100 and 60 (median 80), after 90 and 50 (median 70): yes. the-way: before
        # 10 and 20 (median 15), after 30 and 40 (median 35): no. Together, before 100, 60, 10 and
        # 20 (median 40) and after 90, 50, 30 and 40 (median 45) would give one `no` for both.
        before = [
            of("the-way", cost=Decimal(10)),
            of("loop2", cost=Decimal(100)),
            of("the-way", cost=Decimal(20)),
            of("loop2", cost=Decimal(60)),
        ]
        after = [
            of("the-way", cost=Decimal(30)),
            of("loop2", cost=Decimal(90)),
            of("the-way", cost=Decimal(40)),
            of("loop2", cost=Decimal(50)),
        ]
        result = cost_comparison("slow", FIX, before, after)
        self.assertEqual(
            [
                ["loop2", "slow", FIX, "before", "2", "2", "80.000000", "0", "—"],
                ["loop2", "slow", FIX, "after", "2", "2", "70.000000", "0", "yes"],
                ["the-way", "slow", FIX, "before", "2", "2", "15.000000", "0", "—"],
                ["the-way", "slow", FIX, "after", "2", "2", "35.000000", "0", "no"],
            ],
            result.rows,
        )
        self.assertEqual([], result.unknown)

    def test_a_repository_with_cycles_on_one_side_only_has_no_pair(self):
        # decision: WAY-339 "Only the cost and the context and cache measures stand apart for each repository"
        # loop2 has cycles on both sides; the-way only before the fix, and new-product only after.
        before = [of("loop2", cost=Decimal(4)), of("the-way", cost=Decimal(9))]
        after = [of("loop2", cost=Decimal(2)), of("new-product", cost=Decimal(1))]
        result = cost_comparison("slow", FIX, before, after)
        self.assertEqual(["loop2", "loop2"], [row[0] for row in result.rows])
        self.assertEqual([], result.unknown)

    def test_the_unknown_answer_of_a_repository_names_it(self):
        # alpha is known on both sides; beta has no known cost after the fix.
        before = [of("alpha", cost=Decimal(4)), of("beta", cost=Decimal(3))]
        after = [of("alpha", cost=Decimal(2)), of("beta", cost=None)]
        result = cost_comparison("slow", FIX, before, after)
        self.assertEqual(
            [
                (
                    "cost falls after the fix of issue `slow`, repository beta",
                    "the median of the cost after the fix is not known",
                )
            ],
            result.unknown,
        )


class CountComparison(unittest.TestCase):
    def test_each_side_gives_the_plans_read_and_the_sums_of_q2_and_no_answer(self):
        # Before: yes with 4 slices of which 3 too large, and no with 2 and 0: 6 planned, 3 too
        # large, 9 is above 6: Q2 yes. After: unknown on the one-author route (no plan), and no
        # with 3 slices and none too large: 1 plan of 1 read, 3 planned, 0 too large: Q2 no.
        before = [planned(4, 3), planned(2, 0)]
        after = [cycle(plan_left_out=True), planned(3, 0)]
        result = count_comparison("slow", FIX, before, after)
        self.assertEqual(
            [
                ["slow", FIX, "before", "2", "2 of 2", "6", "3", "yes"],
                ["slow", FIX, "after", "2", "1 of 1", "3", "0", "no"],
            ],
            result.rows,
        )
        self.assertEqual([], result.unknown)

    def test_cycles_on_one_side_only_give_no_comparison(self):
        self.assertEqual([], count_comparison("slow", FIX, [cycle()], []).rows)
        self.assertEqual([], count_comparison("slow", FIX, [], [cycle()]).rows)


class MechanismComparison(unittest.TestCase):
    # The expected rows of this class gained the repository as the first cell, and the value of an
    # unknown answer names the repository, with the requirement that the mechanism measures stand
    # apart for each repository (the task's To do 6, WAY-339).
    def rows(self, result) -> dict[tuple[str, str], list[str]]:
        """The rows of the cycles of one repository by (measure, side)."""
        return {(row[4], row[3]): row for row in result.rows}

    def comparison(self):
        """Before the fix, two cycles: the calls 10 and 4 (median 7) and the share 12.5% and
        13.0% (median 12.75%). After it, one cycle that gives 3 calls and no share, and one that
        gives nothing. No cycle gives the calls of subagents on either side."""
        before = [
            cycle(measures={CALLS: "10", SHARE: "12.5%"}),
            cycle(measures={CALLS: "4", SHARE: "13.0%"}),
        ]
        after = [cycle(measures={CALLS: "3"}), cycle(measures={})]
        return mechanism_comparison("slow", FIX, before, after)

    def test_each_measure_of_a_repository_has_a_pair_and_a_fall_beside_the_side_after(self):
        rows = self.rows(self.comparison())
        self.assertEqual(
            ["product", "slow", FIX, "before", CALLS, "2", "7", "—"], rows[(CALLS, "before")]
        )
        self.assertEqual(
            ["product", "slow", FIX, "after", CALLS, "1", "3", "yes"], rows[(CALLS, "after")]
        )
        self.assertEqual(30, len(rows))

    def test_the_share_is_given_as_a_percent_and_unknown_where_a_side_gives_none(self):
        rows = self.rows(self.comparison())
        self.assertEqual(
            ["product", "slow", FIX, "before", SHARE, "2", "12.75%", "—"], rows[(SHARE, "before")]
        )
        self.assertEqual(
            ["product", "slow", FIX, "after", SHARE, "0", "unknown", "unknown"],
            rows[(SHARE, "after")],
        )

    def test_the_unknown_falls_have_their_reasons(self):
        unknown = dict(self.comparison().unknown)
        self.assertEqual(
            "the median of this measure after the fix is not known",
            unknown[f"Measure falls after the fix of issue `slow`, repository product: {SHARE}"],
        )
        self.assertEqual(
            "no median of this measure is known on either side of the fix",
            unknown[
                "Measure falls after the fix of issue `slow`, repository product: Calls of subagents"
            ],
        )
        self.assertNotIn(
            f"Measure falls after the fix of issue `slow`, repository product: {CALLS}", unknown
        )

    def test_an_equal_median_does_not_fall(self):
        # Before 10 and 4, median 7; after 7: not lower.
        before = [cycle(measures={CALLS: "10"}), cycle(measures={CALLS: "4"})]
        result = mechanism_comparison("slow", FIX, before, [cycle(measures={CALLS: "7"})])
        self.assertEqual("no", self.rows(result)[(CALLS, "after")][-1])

    def test_cycles_on_one_side_only_give_no_comparison(self):
        self.assertEqual([], mechanism_comparison("slow", FIX, [cycle()], []).rows)

    def test_cycles_on_both_sides_that_give_no_value_of_any_measure_give_no_comparison(self):
        # Neither side has a median to set against the other, so each of the 15 pairs would read
        # `0` and `unknown`: no row and no unknown value stand for the issue.
        result = mechanism_comparison("slow", FIX, [cycle(), cycle()], [cycle(measures={})])
        self.assertEqual([], result.rows)
        self.assertEqual([], result.unknown)

    def test_a_value_on_one_side_alone_still_gives_the_comparison_with_its_unknown_falls(self):
        # Before: 4 calls. After: no value. The calls have a median on one side only, so their fall
        # is unknown, and the comparison stands with the pairs of all the measures.
        result = mechanism_comparison("slow", FIX, [cycle(measures={CALLS: "4"})], [cycle()])
        rows = self.rows(result)
        self.assertEqual(30, len(rows))
        self.assertEqual(
            ["product", "slow", FIX, "after", CALLS, "0", "unknown", "unknown"],
            rows[(CALLS, "after")],
        )

    def test_each_repository_has_its_own_pairs_set_against_its_own_side(self):
        # decision: WAY-339 "Only the cost and the context and cache measures stand apart for each repository"
        # loop2: 100 calls before and 90 after: yes. the-way: 10 before and 30 after: no. Together
        # the medians are 55 before and 60 after, one `no` for both. new has cycles after the fix
        # only, and silent cycles on both sides with no value: neither has a row.
        before = [
            of("the-way", measures={CALLS: "10"}),
            of("loop2", measures={CALLS: "100"}),
            of("silent"),
        ]
        after = [
            of("the-way", measures={CALLS: "30"}),
            of("loop2", measures={CALLS: "90"}),
            of("new", measures={CALLS: "1"}),
            of("silent"),
        ]
        result = mechanism_comparison("slow", FIX, before, after)
        self.assertEqual(["loop2"] * 30 + ["the-way"] * 30, [row[0] for row in result.rows])
        self.assertEqual(
            [
                ["loop2", "slow", FIX, "before", CALLS, "1", "100", "—"],
                ["loop2", "slow", FIX, "after", CALLS, "1", "90", "yes"],
                ["the-way", "slow", FIX, "before", CALLS, "1", "10", "—"],
                ["the-way", "slow", FIX, "after", CALLS, "1", "30", "no"],
            ],
            [row for row in result.rows if row[4] == CALLS],
        )


if __name__ == "__main__":
    unittest.main()
