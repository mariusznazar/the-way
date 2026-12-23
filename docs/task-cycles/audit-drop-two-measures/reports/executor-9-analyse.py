import json
from collections import Counter
from decimal import Decimal

base = {(r["repository"], r["record"]): r for r in json.load(open("base.json", encoding="utf-8"))}
new = {(r["repository"], r["record"]): r for r in json.load(open("new.json", encoding="utf-8"))}
print("cycles", len(base), len(new), "same keys", base.keys() == new.keys())
print("after 12-22", sorted((r["folder"], r["committed"]) for r in new.values() if r["committed"] > "2026-12-22"))


def D(x):
    return None if x is None else Decimal(x)


known = exact = 0
max_diff = Decimal(0)
bad, after_review, gain, lost, marked, cost_diff = [], [], [], [], [], []
kinds = Counter()
for key, b in base.items():
    n = new[key]
    tag = (b["repository"], b["folder"], b["committed"])
    if b["cost"] != n["cost"]:
        cost_diff.append(tag + (b["cost"], n["cost"]))
    old, review, remarks = D(b["share"]), D(n["share_after_review"]), D(n["share_after_remarks"])
    if n["incomplete"]:
        marked.append(tag + (b["share"],))
    if old is not None:
        known += 1
        if review is None:
            total = None
        elif remarks is None:
            total = review
            after_review.append(tag)
        else:
            total = review + remarks
        if total is None:
            why = sorted({w for f, w in n["unknown"] if f.startswith("Share")})
            lost.append(tag + (b["share"], why))
        else:
            diff = abs(total - old)
            max_diff = max(max_diff, diff)
            exact += diff == 0
            if diff > Decimal("1e-20"):
                bad.append(tag + (str(old), str(total)))
    elif review is not None or remarks is not None:
        gain.append(tag + (n["share_after_review"] is not None, n["share_after_remarks"] is not None,
                           [w for f, w in b["unknown"] if f == "Fix rounds share"]))
print("known at base", known, "exact", exact, "max diff", max_diff)
print("of them review share alone", len(after_review))
for name, rows in (("differences", bad), ("lost", lost), ("gain", gain), ("marked", marked), ("cost", cost_diff)):
    print(name, len(rows))
    for row in rows:
        print("  ", row)
