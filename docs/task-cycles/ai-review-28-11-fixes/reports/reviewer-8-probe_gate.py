"""Probe of the gate-time grouping of slice 8 with crafted input: odd repository keys, an empty
series, a series of one repository, runs left out of a median, a version whose previous version
lacks a repository's total. Run from the worktree root: python -B .runs/reviewer-8/probe_gate.py OUT"""

import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path("process-audit").resolve()))

from audit_report import table  # noqa: E402
from record_reading import Cycle, GateRun  # noqa: E402
from series_summary import gate_comparison, gate_image, gate_values  # noqa: E402


def of(repo, *runs):
    return Cycle(repo, "f", "r", "2026-11-01", gate_timed=list(runs))


def run(others, total, *dirs, code=0):
    return GateRun(
        others,
        None if total is None else Decimal(total),
        [(n, None if s is None else Decimal(s)) for n, s in dirs],
        code,
    )


def main() -> int:
    out = []
    odd = ["a|b", "x) (y", "", "`tick`", "line\nbreak", "z" * 300]
    cycles = [of(key, run(0, "1.0", ("gate/a", "2.0"))) for key in odd]
    out.append("odd keys values: " + repr(list(gate_values(cycles))))
    out.append("\n".join(table(["M", "a", "b", "c", "d"], gate_image(cycles))))
    out.append("empty series image: " + repr(gate_image([])))
    out.append("cycles no runs image: " + repr(gate_image([of("p"), of("q")])))
    # only runs not compared on both sides of one repository: no comparison
    c = gate_comparison(
        "i", "f" * 40, [of("p", run(1, "5.0"))], [of("p", run(0, "4.0", code=1))]
    )
    out.append("only runs not compared: rows=%d unknown=%d" % (len(c.rows), len(c.unknown)))
    # others unknown (None) -> not compared
    c = gate_comparison(
        "i", "f" * 40, [of("p", run(None, "5.0"))], [of("p", run(0, "4.0"))]
    )
    out.append("others None before: rows=%d" % len(c.rows))
    # one repo both sides, one with total None everywhere
    c = gate_comparison(
        "i",
        "f" * 40,
        [of("p", run(0, "5.0")), of("q", run(0, None))],
        [of("p", run(0, "4.0")), of("q", run(0, None))],
    )
    out.append("rows: " + repr(c.rows))
    out.append("unknown: " + repr(c.unknown))
    Path(sys.argv[1]).write_text("\n\n".join(out), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
