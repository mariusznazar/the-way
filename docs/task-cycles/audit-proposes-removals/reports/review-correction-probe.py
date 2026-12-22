"""python -B probe5.py: rows `before` to compare, start versions of series, and gate totals that gain
a known fall inside a comparison the earlier count already held."""
import json, os, re
d = json.load(open(os.path.expanduser("~/.the-way/locations.json"), encoding="utf-8"))
r = d["the-way"]["audit_results"]
def rows(s): return [[c.strip() for c in l.strip().strip("|").split("|")] for l in s.split("\n") if l.startswith("| ")]
def read(day):
    t = open(os.path.join(r, "count-%s.md" % day), encoding="utf-8").read()
    keys, falls, starts, n = {}, {}, [], 0
    for m in re.finditer(r"^### (.*?), series (\d+)\n(.*?)(?=^### |^## |\Z)", t, re.S | re.M):
        kind, num, b = m.groups(); head, byv = b.split("By version:")
        v = rows(byv); start = v[1][v[0].index("Version (commit)")]; starts.append((kind, start))
        h = None
        for x in rows(head):
            if "Side" in x: h = x; continue
            if not h or len(x) != len(h): continue
            c = dict(zip(h, x)); k = (kind, start, c["Issue"], c["Fix"], c.get("Repository"))
            if c["Side"] == "before": n += 1; keys[k] = num
            elif kind == "Gate times" and c["Measure"].startswith("Total"): falls[k + (c["Measure"],)] = c["Falls"]
    return keys, falls, starts, n
p = None
for day in ("2026-12-05", "2026-12-12", "2026-12-19"):
    q = read(day)
    print(day, "rows before", q[3], "comparisons", len(q[0]), "series", len(q[2]), "distinct starts", len(set(q[2])))
    if p:
        print("  starts gone since the earlier count", len(set(p[2]) - set(q[2])))
        rep = {k[0]: k[4] is not None for k in q[0]}; prep = {k[0]: k[4] is not None for k in p[0]}
        norm = lambda k: k if rep.get(k[0]) and prep.get(k[0]) else k[:4]
        old = {norm(k) for k in p[0]}
        print("  new", len({k for k in q[0] if norm(k) not in old}))
        print("  gate totals inside an old comparison whose fall became known", [(k[2], k[5]) for k, f in q[1].items() if norm(k[:5]) in old and f in ("yes", "no") and p[1].get(k, "absent") not in ("yes", "no")])
    p = q

print("--- gate totals: state in the earlier count")
def pairs(day):
    t = open(os.path.join(r, "count-%s.md" % day), encoding="utf-8").read(); out = {}
    for m in re.finditer(r"^### Gate times, series (\d+)\n(.*?)(?=^### |^## |\Z)", t, re.S | re.M):
        head, byv = m.group(2).split("By version:"); v = rows(byv); start = v[1][v[0].index("Version (commit)")]; h = None
        for x in rows(head):
            if "Side" in x: h = x; continue
            if h and len(x) == len(h):
                c = dict(zip(h, x))
                if c["Measure"].startswith("Total"):
                    out.setdefault((start, c["Issue"], c["Measure"]), []).append((c["Side"], c["Runs compared"], c["Median (seconds)"], c["Falls"]))
    return out
for a, b in (("2026-11-28", "2026-12-12"), ("2026-12-05", "2026-12-12"), ("2026-12-12", "2026-12-19")):
    o, n = pairs(a), pairs(b)
    issues = {k[:2] for k in o}
    absent = [k for k in n if k[:2] in issues and k not in o]
    # a pair is a comparison of two groups only where both sides have a run compared
    real = lambda p: all(s[1] not in ("0", "—") for s in p)
    print(a, b, "old comparisons", len(issues), "| pair absent earlier", len(absent), [(k[1], k[2]) for k in absent][:8],
          "| pair one-sided earlier, two-sided now", [(k[1], k[2], o[k], n[k]) for k in n if k in o and real(n[k]) and not real(o[k])])
