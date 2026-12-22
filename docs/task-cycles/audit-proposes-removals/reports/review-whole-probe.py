"""python -B probe3.py: comparisons (issue, series) that first appear after the audit that saw the issue newly fixed."""
import json, os, re
d = json.load(open(os.path.expanduser("~/.the-way/locations.json"), encoding="utf-8"))
r = d["the-way"]["audit_results"]
def sec(t, h):
    m = re.search(r"^## " + h + r"\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    return m.group(1) if m else ""
def read(day):
    t = open(os.path.join(r, "count-%s.md" % day), encoding="utf-8").read()
    fixed = {x.strip("|").split("|")[0].strip() for x in sec(t, "Fixed issues").split("\n") if x.startswith("| ")} - {"Issue"}
    pairs = set()
    for h in ("Process versions", "Measure versions"):
        for m in re.finditer(r"^### (.*?)\n(.*?)(?=^### |\Z)", sec(t, h), re.S | re.M):
            head = m.group(2).partition("By version:")[0].partition("Before and after a fix")[2]
            for line in head.split("\n"):
                for c in {c.strip() for c in line.strip("|").split("|")} & fixed:
                    pairs.add((c, m.group(1)))
    return fixed, pairs, t.count("Before and after a fix")
prev = None
for day in ("2026-11-21", "2026-11-23", "2026-11-28", "2026-12-05", "2026-12-12", "2026-12-19"):
    fixed, pairs, n = read(day)
    if prev:
        late = sorted(p for p in pairs - prev[1] if p[0] in prev[0])
        none = sorted((fixed - prev[0]) - {p[0] for p in pairs})
        print(day, "comparison sections", n, "newly fixed", len(fixed - prev[0]), "without comparison", none, "late", len(late), late[:12])
    prev = (fixed, pairs)
