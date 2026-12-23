import sys
sys.path.insert(0,"../../project-level")
import plan_state as p
from types import SimpleNamespace as N
out=open("probe.txt","w",encoding="utf-8",newline="\n")
PLAN="drive-C/notes/plan.md"
def rec(source,relation,cell="[a](accepted.md)"):
    return "# R\n\n- Task source: %s\n- Task relation: %s\n\n## Artifacts\n\n| Kind | Path |\n|---|---|\n| Frozen task | %s |\n\n"%(source,relation,cell)
def run(label,relation,member,source="the task document",doc="task.md",cell="[a](accepted.md)",frozen=None,extra=None):
    d="docs/task-cycles/reports/"
    files={d+"record.md":rec(source,relation,cell),d+"accepted.md":"# T\n\nProject relation: plan item: %s\n\n## Description\n"%member}
    files.update(extra or {})
    t=N(name="reports",document=doc,number=1,state="done")
    print(label,"=>",p.provenance(list(files),files.__getitem__,PLAN,t,frozen),file=out)
own="plan.md — reports"; oth="other.md — reports"; D="plan item: the plan in the author's backlog — reports"
run("relation description, copy this plan",D,own)
run("relation description, copy OTHER plan",D,oth)
run("relation description, copy OTHER plan, absolute other source",D,oth,source="drive-C/other/task.md")
run("expanded description, copy this plan","plan item — the plan of project 2 (handed over 2026-10-02), item 1 reports",own)
run("relation name without .md, copy this","plan item: plan — reports",own)
run("relation backticked file","plan item: `plan.md` — reports",own)
run("relation path","plan item: ../plan.md — reports",own)
run("plan with annotation","plan item: plan.md (handed over 2026-01-01) — reports",own)
run("other plan with annotation","plan item: other.md (handed over 2026-01-01) — reports",oth)
run("copy backticks","plan item","`plan.md` — reports")
run("independent, copy other","independent",oth)
run("independent, copy own","independent",own)
run("dotdot cell","plan item",own,cell=".runs/task-cycles/reports/../other/accepted.md",extra={"docs/task-cycles/other/accepted.md":"x"})
run("source this doc, copy other","plan item",oth,source="drive-C/notes/task.md")
run("same record + second other","plan item",own)
import time
for s in ("plan item: "+" — a"*20000+"!","plan item — "+" ("*5000+"!","plan item — "+" (x), item 1 a"*3000+"!","plan item: x — "+"a-"*20000):
    t=time.time(); p.relation_names(s); print("re %.2fs"%(time.time()-t),len(s),file=out)
