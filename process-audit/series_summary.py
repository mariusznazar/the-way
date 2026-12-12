"""The figures of a group of cycles, and the image of a series of them.

The figures that depend on the cycles of a group alone, as `process-audit/version_analysis.py` and
the image of a series both need them (WAY-339, WAY-350, WAY-417): the median (`median_of`,
`median_text`, `money`), the values of a mechanism measure over a group (`measure_values`, each the
number `measure_number` gives), the times of the runs of the gate (`gate_groups`, `gate_values`),
Q1 as the numbers of the cycles that answer each way (`q1_text`) and Q2 as the sums of the slices
of the plans (`plan_sums`). The image of a series is
made of those figures over all the cycles of the series, as the cells of its table: `cost_image`,
`count_image`, `mechanism_image` and `gate_image`, each taking the list of cycles of one series of
its kind. An image sets no two groups against each other, so it carries no answer Q3 and no fall.
The image of a series of the cost has a row for each repository that has cycles in the series, and
that of the mechanism measures a row for each such repository and each measure, the repositories in
the order of their keys (`by_repository`), since no median joins the cycles of two products
(WAY-339); the image of a series of the gate times has the measure "Total time of the run" once for
each repository whose runs the series holds, named with its key (`total_measure`), before the
directories, for the same reason. The cycles it reads are those of `record_reading.py`; it reads no
file and runs no command. It is imported, never run, and runs nothing when imported. Standard
library only.

The comparison before and after a fix is made of the same figures for two groups of cycles, those on
the versions that lack a fix and those on the versions that hold it, both of one series (WAY-339,
WAY-417): `cost_comparison`, `count_comparison`, `mechanism_comparison` and `gate_comparison`, each
taking the issue, its fix and the two lists of cycles, and giving the rows of a pair for each issue
or each measure, with the answer Q3 or the fall where the kind has one, and the unknown answers with
their reasons; the comparisons of the cost and of the mechanism measures give the pairs for each
repository with cycles on both sides, set against that repository's own side before, and none for
one with cycles on one side only; the comparison of the gate times gives the total of each
repository that has a run on either side, its fall set against the same repository's total of the
side before. Which cycles stand on which side is no business of this module:
`version_analysis.py` decides it from the history of git.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from record_reading import MEASURE_LABELS, SHARE_LABEL, Cycle
from stage_pricing import UNKNOWN

MONEY = Decimal("0.000001")
# The measures of a gate time are the total of the run, once for each repository whose runs are
# held, and each directory the runs printed (WAY-339, WAY-350).
TOTAL_MEASURE = "Total time of the run"
DIRECTORY_MEASURE = "Directory: "


def total_measure(repository: str) -> str:
    """The label of the total time of the run of one repository: `Total time of the run (<key>)`."""
    return f"{TOTAL_MEASURE} ({repository})"


def median_of(costs: list[Decimal]) -> Decimal | None:
    """The median of the costs: the middle one, or the mean of the two middle ones; None where
    there is none."""
    if not costs:
        return None
    ordered = sorted(costs)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def median_text(median: Decimal | None, suffix: str = "") -> str:
    """A median as the exact value of its Decimal, a half with its decimal, never in exponent
    form."""
    return UNKNOWN if median is None else format(median, "f") + suffix


def money(value: Decimal | None) -> str:
    return UNKNOWN if value is None else format(value.quantize(MONEY), "f")


def measure_number(label: str, text: str) -> Decimal:
    """The value of a cycle-level line that `read_measures` kept: a whole number, or for the share
    a number of percent with one decimal."""
    return Decimal(text[:-1] if label == SHARE_LABEL else text)


def measure_values(cycles: list[Cycle], label: str) -> list[Decimal]:
    """The values of a mechanism measure over the cycles that give one."""
    return [
        measure_number(label, cycle.measures[label]) for cycle in cycles if label in cycle.measures
    ]


GateTimes = dict[str, tuple[list[Decimal], list[Decimal]]]


def gate_groups(cycles: list[Cycle]) -> tuple[GateTimes, GateTimes]:
    """The times of the runs of a group of cycles as (totals, directories): the totals by the key of
    each repository that has a run in the group, and the directories by their measure, each with
    the values of the runs that passed with no other gate and apart those of the runs not
    compared: with another gate, with an unknown count, that failed or whose exit code is unknown;
    a run that does not give the time adds to neither (WAY-350). A repository whose runs give no
    total still has its total, with no value."""
    totals: GateTimes = {}
    directories: GateTimes = {}
    for cycle in cycles:
        for run in cycle.gate_timed:
            side = 0 if run.others == 0 and run.code == 0 else 1
            lists = totals.setdefault(cycle.repository, ([], []))
            if run.total is not None:
                lists[side].append(run.total)
            for name, seconds in run.directories:
                lists = directories.setdefault(DIRECTORY_MEASURE + name, ([], []))
                if seconds is not None:
                    lists[side].append(seconds)
    return totals, directories


def gate_values(cycles: list[Cycle]) -> GateTimes:
    """The times of the runs of a group of cycles, by measure: the total of each repository that
    has a run in the group first, in the order of the keys, and then each directory that any run
    has, by name. The total of the run stands apart for each repository, since runs of two
    products check other directories and no median joins them (WAY-339); each measure holds the
    values `gate_groups` gives."""
    totals, directories = gate_groups(cycles)
    found = {total_measure(key): totals[key] for key in sorted(totals)}
    return found | {name: directories[name] for name in sorted(directories)}


def q1_text(cycles: list[Cycle]) -> str:
    """Q1 of a group of cycles: the number of its cycles whose own answer is `yes`, the number
    whose answer is `no` and the number whose answer is unknown, never one word taken from them
    (WAY-417)."""
    yes = sum(1 for cycle in cycles if cycle.contradiction == "yes")
    no = sum(1 for cycle in cycles if cycle.contradiction == "no")
    return f"yes {yes} · no {no} · unknown {len(cycles) - yes - no}"


@dataclass
class PlanSums:
    """Q2 of a group of cycles: the cell *Plans read*, the sum of the slices planned and the sum of
    those returned too large over the cycles whose plans are read, the answer those sums give and,
    where it is unknown, why."""

    plans_read: str
    planned: int
    too_large: int
    answer: str
    why: str | None


def plan_sums(cycles: list[Cycle]) -> PlanSums:
    """Q2 for a group of cycles: the sums of the slices of the plans that are read, too-large over
    planned, above one third is yes. Where a plan is not read, its slices could turn either answer,
    so the answer is unknown (WAY-417)."""
    planned_cycles = [cycle for cycle in cycles if not cycle.plan_left_out]
    read = [
        cycle
        for cycle in planned_cycles
        if cycle.planned is not None and cycle.too_large is not None
    ]
    plans_read = f"{len(read)} of {len(planned_cycles)}"
    planned = sum(cycle.planned for cycle in read if cycle.planned is not None)
    large = sum(cycle.too_large for cycle in read if cycle.too_large is not None)
    if not read:
        return PlanSums(plans_read, planned, large, "unknown", "no cycle's plan can be read")
    if len(read) < len(planned_cycles):
        why = (
            f"the plans of {len(planned_cycles) - len(read)} cycle(s) are not read, so the share "
            "of the version's slices is not known"
        )
        return PlanSums(plans_read, planned, large, "unknown", why)
    if planned == 0:
        return PlanSums(
            plans_read, planned, large, "unknown", "the plans that are read hold no slice"
        )
    return PlanSums(plans_read, planned, large, "yes" if 3 * large > planned else "no", None)


# The image of a series: one table for each kind of series, as its rows of cells


def by_repository(cycles: list[Cycle]) -> dict[str, list[Cycle]]:
    """The cycles grouped by the key of their repository, the keys in their order, as the section
    *Repositories* lists them. The cost and the mechanism measures stand apart for each repository
    (WAY-339)."""
    found: dict[str, list[Cycle]] = {}
    for cycle in cycles:
        found.setdefault(cycle.repository, []).append(cycle)
    return dict(sorted(found.items()))


def known_costs(cycles: list[Cycle]) -> list[Decimal]:
    """The costs of the cycles that have one."""
    return [cycle.cost for cycle in cycles if cycle.cost is not None]


def cost_image(cycles: list[Cycle]) -> list[list[str]]:
    """The image of a series of the cost: for each repository that has cycles in it, its key, its
    cycles, those with a known cost, and the median cost of those, the rows in the order of the
    keys. The cost of two repositories is never joined into one median (WAY-339)."""
    rows = []
    for key, mine in by_repository(cycles).items():
        costs = known_costs(mine)
        rows.append([key, str(len(mine)), str(len(costs)), money(median_of(costs))])
    return rows


def count_image(cycles: list[Cycle]) -> list[list[str]]:
    """The image of a series of the count of remarks: its cycles, Q1 as the numbers of the cycles
    that answer each way, *Plans read*, the sums of the slices planned and returned too large over
    the plans that are read, and the answer Q2 those sums give. One row."""
    sums = plan_sums(cycles)
    return [
        [
            str(len(cycles)),
            q1_text(cycles),
            sums.plans_read,
            str(sums.planned),
            str(sums.too_large),
            sums.answer,
        ]
    ]


def mechanism_image(cycles: list[Cycle]) -> list[list[str]]:
    """The image of a series of the mechanism measures: for each repository that has cycles in it,
    in the order of the keys, and each measure, the key, the number of the repository's cycles that
    give a value and the median of those values. The measures of two repositories are never joined
    into one median (WAY-339)."""
    rows = []
    for key, mine in by_repository(cycles).items():
        for label in MEASURE_LABELS:
            values = measure_values(mine, label)
            median = median_text(median_of(values), "%" if label == SHARE_LABEL else "")
            rows.append([key, label, str(len(values)), median])
    return rows


def gate_image(cycles: list[Cycle]) -> list[list[str]]:
    """The image of a series of the gate times: for the total of each repository that has a run and
    for each directory any run has, the runs compared (passed with no other gate beside them) with
    their number and median, and the runs not compared with their number and median, apart
    (WAY-339, WAY-350)."""
    return [
        [
            name,
            str(len(compared)),
            median_text(median_of(compared)),
            str(len(apart)),
            median_text(median_of(apart)),
        ]
        for name, (compared, apart) in gate_values(cycles).items()
    ]


# The comparison before and after a fix: the rows of a pair for each issue, or each measure of it,
# the side before first (WAY-339, WAY-417)

BEFORE = "before"
AFTER = "after"
NO_ANSWER = "—"  # the cell of the answer in the row of the side before, which answers nothing


@dataclass
class Comparison:
    """The rows of the comparison of a series for one issue, none where it stands in no
    comparison, and its answers that are unknown as (value, why)."""

    rows: list[list[str]] = field(default_factory=list)
    unknown: list[tuple[str, str]] = field(default_factory=list)


def falls_between(
    before: Decimal | None, after: Decimal | None, what: str
) -> tuple[str, str | None]:
    """`yes` where the median after the fix is lower than the median before it, `no` where it is
    not, and `unknown`, with the reason, where either median is not known (WAY-417)."""
    if before is None and after is None:
        return UNKNOWN, f"no median of {what} is known on either side of the fix"
    if before is None:
        return UNKNOWN, f"the median of {what} before the fix is not known"
    if after is None:
        return UNKNOWN, f"the median of {what} after the fix is not known"
    return ("yes" if after < before else "no"), None


def side_rows(
    name: str, fix: str, label: list[str], sides: list[list[str]], answer: str | None
) -> list[list[str]]:
    """The pair of rows of one issue, or of one measure of it: the side before and the side after,
    each as the issue, its fix, the side, the label of the measure where the kind has one, the cells
    of the side and, where the kind has an answer, `—` for the side before and the answer for the
    side after."""
    before, after = sides
    ending = ([], []) if answer is None else ([NO_ANSWER], [answer])
    return [
        [name, fix, BEFORE, *label, *before, *ending[0]],
        [name, fix, AFTER, *label, *after, *ending[1]],
    ]


def cost_comparison(name: str, fix: str, before: list[Cycle], after: list[Cycle]) -> Comparison:
    """The comparison of the cost for a fix: for each repository with cycles on both sides, in the
    order of the keys, the pair of rows of the issue that starts with the repository, each side as
    the image of a series of the cost gives it for that repository and Q3 beside the side after,
    `yes` where the median cost of the repository's cycles is lower than that of its cycles before
    the fix. A repository with cycles on one side only has no pair (WAY-339)."""
    sides = [by_repository(before), by_repository(after)]
    result = Comparison()
    for key in sorted(sides[0].keys() & sides[1].keys()):
        cycles = [side[key] for side in sides]
        medians = [median_of(known_costs(each)) for each in cycles]
        answer, why = falls_between(medians[0], medians[1], "the cost")
        if why:
            value = f"cost falls after the fix of issue `{name}`, repository {key}"
            result.unknown.append((value, why))
        cells = [cost_image(each)[0][1:] for each in cycles]
        result.rows += [[key, *row] for row in side_rows(name, fix, [], cells, answer)]
    return result


def count_comparison(name: str, fix: str, before: list[Cycle], after: list[Cycle]) -> Comparison:
    """The comparison of the count of remarks for a fix: the pair of rows of the issue, where
    cycles stand on both sides, each side as the image of a series of the count gives it, Q1 as the
    numbers of its cycles and the sums of Q2. It has no answer of its own, only the two sides."""
    if not before or not after:
        return Comparison()
    return Comparison(
        side_rows(name, fix, [], [count_image(before)[0], count_image(after)[0]], None)
    )


def mechanism_comparison(
    name: str, fix: str, before: list[Cycle], after: list[Cycle]
) -> Comparison:
    """The comparison of the mechanism measures for a fix: for each repository with cycles on both
    sides, in the order of the keys, and each measure, the pair of rows of the issue that starts
    with the repository, each side as the image of a series of those measures gives it for that
    repository and the fall beside the side after: `yes` where the median of the repository's cycles
    is lower than that of its cycles before the fix. A repository with cycles on one side only has
    no pair, and nor has one none of whose cycles of either side gives any value, which has no
    median to set against another (WAY-339)."""
    sides = [by_repository(before), by_repository(after)]
    result = Comparison()
    for key in sorted(sides[0].keys() & sides[1].keys()):
        cycles = [side[key] for side in sides]
        if not any(measure_values(cycles[0] + cycles[1], label) for label in MEASURE_LABELS):
            continue
        for label in MEASURE_LABELS:
            suffix = "%" if label == SHARE_LABEL else ""
            values = [measure_values(each, label) for each in cycles]
            medians = [median_of(each) for each in values]
            answer, why = falls_between(medians[0], medians[1], "this measure")
            if why:
                value = f"Measure falls after the fix of issue `{name}`, repository {key}: {label}"
                result.unknown.append((value, why))
            cells = [
                [str(len(each)), median_text(median, suffix)]
                for each, median in zip(values, medians)
            ]
            result.rows += [[key, *row] for row in side_rows(name, fix, [label], cells, answer)]
    return result


def gate_comparison(name: str, fix: str, before: list[Cycle], after: list[Cycle]) -> Comparison:
    """The comparison of the gate times for a fix: where runs compared stand on both sides of the
    total of at least one repository, for the total of each repository that has a run on either
    side, in the order of the keys, and then each directory that any run of either side has, the
    pair of rows of the issue with the runs compared and not compared of each side, as the image of
    a series of the gate times gives them, and the fall beside the side after: `yes` where the
    median of its runs compared is lower. The fall of a repository's total is set against the same
    repository's total of the side before, `unknown` where that side has no run compared
    (WAY-339, WAY-350)."""
    sides = [gate_groups(before), gate_groups(after)]
    totals, directories = [[side[kind] for side in sides] for kind in (0, 1)]
    both = totals[0].keys() & totals[1].keys()
    if not any(totals[0][key][0] and totals[1][key][0] for key in both):
        return Comparison()
    result = Comparison()
    shown = [
        (total_measure(key), [side.get(key, ([], [])) for side in totals])
        for key in sorted(totals[0].keys() | totals[1].keys())
    ]
    shown += [
        (measure, [side.get(measure, ([], [])) for side in directories])
        for measure in sorted(directories[0].keys() | directories[1].keys())
    ]
    for measure, runs in shown:
        medians = [median_of(compared) for compared, _ in runs]
        answer, why = falls_between(medians[0], medians[1], "the runs compared")
        if why:
            result.unknown.append(
                (f"Gate time falls after the fix of issue `{name}`: {measure}", why)
            )
        cells = [
            [
                str(len(compared)),
                median_text(median_of(compared)),
                str(len(apart)),
                median_text(median_of(apart)),
            ]
            for compared, apart in runs
        ]
        result.rows += side_rows(name, fix, [measure], cells, answer)
    return result
