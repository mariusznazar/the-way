import subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
w=Path(sys.argv[1]); s=w/"task-cycle/handoff_rows_check.py"; o=s.read_bytes().decode("utf-8")
M=[("dash kinds",'after.strip(" -\u2013\u2014")','after.strip(" \u2014")'),
("table not compared",' or found["table"] != table',''),
("id tail guard gone",r'(?![\w-])',''),
("first under second unread",'            found.setdefault(table, at)','            if table == TASK_TABLE and found:\n                break\n            found.setdefault(table, at)'),
("heading does not stop",'        if HEADING.match(lines[at]):\n            break\n        if table','        if table')]
for n,a,b in M:
    assert o.count(a)==1,(n,o.count(a))
    s.write_bytes(o.replace(a,b).encode("utf-8"))
    r=subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","task-cycle","-p","test_handoff_rows_check.py"],cwd=w,capture_output=True,encoding="utf-8",errors="replace")
    print(n,"->",r.stderr.strip().splitlines()[-1])
s.write_bytes(o.encode("utf-8"))
