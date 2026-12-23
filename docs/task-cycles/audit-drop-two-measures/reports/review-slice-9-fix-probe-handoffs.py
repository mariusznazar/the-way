"""Every turn the handoff rule adds on the real records, with its stage and the files looked for."""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "process-audit")
import audit_count  # noqa: E402
import record_reading as rr  # noqa: E402

current = [None]
add_cost, shares, tie = audit_count.add_cost, rr.fix_rounds_shares, rr.tie_by_handoff
out = open(".runs/review-slice-9/handoff_ties.txt", "w", encoding="utf-8")


def add(cycle, *args):
    current[0] = cycle
    return add_cost(cycle, *args)


def logged(rows, costs, total, named, rounds, handoff_names):
    names = {}
    for row in rows:
        if not rr.is_orchestrator_row(row.name):
            names.setdefault(row.number, row.name)

    def traced(turns, rounds_, pointing, remarks, reader):
        before = [set(found) for found in pointing]
        tied, after = tie(turns, rounds_, pointing, remarks, reader)
        listed = list(names.values())
        for entry, old in zip(rounds_, before):
            if len(old) >= 2:
                continue
            wanted = {
                p for p in entry.findings if rr.is_findings_file(p) or rr.is_remarks_file(p)
            }
            for index in sorted(tied - old):
                for handoff in filter(rr.is_handoff_file, turns[index]):
                    hit = (reader(handoff) or frozenset()) & wanted
                    if hit:
                        out.write(
                            f"{current[0].folder} | {entry.path} | had {[listed[i] for i in old]}"
                            f" | adds {listed[index]} | {handoff} names {sorted(hit)}\n"
                        )
        return tied, after

    rr.tie_by_handoff = traced
    try:
        return shares(rows, costs, total, named, rounds, handoff_names)
    finally:
        rr.tie_by_handoff = tie


audit_count.add_cost = add
rr.fix_rounds_shares = logged
code = audit_count.main(
    ["--locations", ".runs/review-slice-9/locations.json", "--prices", "process-audit/price_list.md"]
)
out.close()
print("exit", code)
