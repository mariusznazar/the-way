"""Probe of slice 4's reading of a spec round, run from the root of a worktree of f87397d4:
python -B <this file> <worktree root>. Writes ASCII lines to stdout."""

import sys
import time
from pathlib import Path

root = Path(sys.argv[1])
sys.path.insert(0, str(root / "process-audit"))
sys.path.insert(0, str(root / "task-cycle"))
import record_items  # noqa: E402
import remarks_check  # noqa: E402


def lines_of(record):
    lines = remarks_check.split_lines(record)
    return lines, remarks_check.fenced_flags(lines)


def q1(rounds, discarded="none"):
    return record_items.read_contradiction(
        *lines_of(f"- Discarded attempt: {discarded}\n- Review rounds:{rounds}\n")
    )


cases = {
    "end of text": "\n  - spec `reports/spec-findings.md`",
    "colon then mark words": "\n  - spec `reports/spec-findings.md`: contradiction yes",
    "trailing blank": "\n  - spec `reports/spec-findings.md` ",
    "review then spec same file": "\n  - review `reports/spec-findings.md`, PASS"
    "\n  - spec `reports/spec-findings.md`",
    "spec only, then findings no mark": "\n  - spec `reports/s.md`\n  - findings `reports/a.md`: x",
}
for name, rounds in cases.items():
    names = record_items.review_rounds(*lines_of(f"- Review rounds:{rounds}\n"))
    print(f"{name}: q1={q1(rounds)} rounds={names}")

for size in (10**5, 10**6):
    for body in (
        "spec `" + "a" * size,
        "spec `" + "reports/" + "a" * size + ".md`",
        "spec `reports/x.md`" + ":" * size,
        "spec " + "`" * size,
    ):
        record = f"- Discarded attempt: none\n- Review rounds:\n  - {body}\n"
        start = time.perf_counter()
        answer = q1(f"\n  - {body}")
        elapsed = time.perf_counter() - start
        print(f"size {size} body[:12]={body[:12]!r}: {elapsed:.3f}s answer={answer[0]}")
