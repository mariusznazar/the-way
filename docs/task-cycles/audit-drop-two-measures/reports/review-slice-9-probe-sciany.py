"""Share after a review of loop2 sciany-drabiny, with and without the turn of the first review."""

import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "process-audit")
import audit_count  # noqa: E402  (puts task-cycle on the path)
import record_reading as rr  # noqa: E402
from record_items import review_rounds  # noqa: E402

PREFIX = "9177bb6c:docs/task-cycles/sciany-drabiny/"


def show(name):
    return subprocess.run(
        ["git", "-C", "the loop2 checkout", "show", PREFIX + name],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8-sig")


def lines_of(name):
    lines = show(name).splitlines()
    return lines, audit_count.remarks_check.fenced_flags(lines)


prices = audit_count.read_prices("process-audit/price_list.md")
table = rr.stage_table(*lines_of("stages.md"))
costs, reason = rr.priced(table.rows, prices)
total = sum(costs)
rounds, reason = review_rounds(*lines_of("cycle.md"))


def names(path):
    return rr.files_in(show(path))


for label, skipped in (("as counted", None), ("without the first review's handoff", True)):

    def reader(path):
        if skipped and path == "reports/review-correction-1-handoff.md":
            return frozenset()
        return names(path)

    shares, why = rr.fix_rounds_shares(table.rows, costs, total, table.named, rounds, reader)
    print(label, shares, why)
print("total", total)
for row, cost in zip(table.rows, costs):
    if row.number in ("155", "157", "159"):
        print(row.number, round(cost, 2))


# The second rule limited to files that are a review's findings or the human's remarks.
def narrow(path):
    return frozenset(
        p for p in names(path) if rr.is_findings_file(p) or rr.is_remarks_file(p)
    )


print("narrowed", rr.fix_rounds_shares(table.rows, costs, total, table.named, rounds, narrow))
