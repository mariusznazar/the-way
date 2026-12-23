#!/bin/sh
# usage: measure.sh PLAN_STATE_PY  (run from .runs/author)
for n in 2 3 4; do
  python -B "$1" "m/the plan of project ${n} of loop2" loop2 > "out_${n}.txt" 2>&1
  echo "plan $n exit $?"
  grep -cE '^task [0-9]+ [a-z0-9-]+: done$' "out_${n}.txt"
done
python -B - <<'PY'
import re
total = 0
for n in (2, 3, 4):
    text = open("out_%d.txt" % n, encoding="utf-8").read()
    done = [m for m in re.finditer(r"^task (\d+ [a-z0-9-]+): done$", text, re.M)]
    ok = [m[1] for m in done if re.search(r"^evidence %s: cycle record .* reachable from " % m[1], text, re.M)]
    bad = [m[1] for m in done if m[1] not in ok or re.search(r"^(conflict|unchecked) %s:" % m[1], text, re.M)]
    total += len(ok)
    print("plan", n, "done", len(done), "confirmed", len(ok), "not clean:", bad)
print("total confirmed", total)
PY
