import subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
root=Path(sys.argv[1]); script=sys.argv[2]
S="Rows of the task's *Settlements to record* that the section above names:"
F="Rows of the plan's *Foundation entries* that the section above names:"
(root/"t.md").write_text("## Settlements to record\n\n| # | Settlement |\n|---|---|\n| 1 | One. |\n",encoding="utf-8",newline="\n")
(root/"p.md").write_text("## Foundation entries\n\n| Entry | From |\n|---|---|\n| (new) The slot | row 1 |\n| **D-5** bold | x |\n| `D-6` code | x |\n| D-7/D-8 pair | x |\n| | x |\n",encoding="utf-8",newline="\n")
def run(name,sec,block,*a):
    h=root/"h.md"; h.write_text("# H\n\n### Slice 1 - x\n\n"+sec+"\n"+block+"\n## P\n",encoding="utf-8",newline="\n")
    r=subprocess.run([sys.executable,"-B",script,str(h),str(root/"t.md"),str(root/"p.md"),*a],capture_output=True,encoding="utf-8")
    print("=====",name,a,"exit",r.returncode); print(r.stdout+r.stderr)
    if a: print(h.read_text(encoding="utf-8"))
E1="- Foundation entries, row 1 — (new) The slot"; S1="- Settlements to record, row 1 — One. — D-1"
sec="- **Read:** Foundation entries, row 1.\n"
run("text between blocks",sec,f"{S}\n{S1}\n\nCurrent ranges: a.py:1-9.\n\n{F}\n{E1} — D-9\n")
run("text between blocks",sec,f"{S}\n{S1}\n\nCurrent ranges: a.py:1-9.\n\n{F}\n{E1} — D-9\n","--fix")
for d in ("-","–","—","---"): run("trailing "+d,sec,f"{S}\n{S1}\n\n{F}\n{E1} {d}\n")
run("forms","- **Read:** Foundation entries, rows 2-5.\n","","--fix")
