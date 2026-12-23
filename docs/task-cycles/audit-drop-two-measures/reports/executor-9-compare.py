"""One run of the counting command of the checkout named by argv[1], with the values of each cycle
written unrounded to argv[4]."""

import json
import sys

source, locations, prices, out = sys.argv[1:5]
sys.dont_write_bytecode = True
sys.path.insert(0, source + "/process-audit")
import audit_count  # noqa: E402

original = audit_count.render


def render(reads, *rest):
    rows = []
    for read in reads:
        for cycle in read.cycles:
            row = {"repository": read.key, "record": cycle.record, "committed": cycle.committed}
            row["folder"] = str(cycle.folder)
            row["cost"] = None if cycle.cost is None else str(cycle.cost)
            row["incomplete"] = getattr(cycle, "incomplete", False)
            for name in ("share", "share_after_review", "share_after_remarks"):
                if hasattr(cycle, name):
                    value = getattr(cycle, name)
                    row[name] = None if value is None else str(value)
            row["unknown"] = [list(pair) for pair in cycle.unknown]
            rows.append(row)
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(rows, handle)
    return original(reads, *rest)


audit_count.render = render
code = audit_count.main(["--locations", locations, "--prices", prices])
print("exit", code)
sys.exit(code)
