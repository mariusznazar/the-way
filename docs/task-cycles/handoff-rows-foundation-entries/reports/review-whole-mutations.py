import subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
w=Path(sys.argv[1]); s=w/"task-cycle/handoff_rows_check.py"; o=s.read_bytes().decode("utf-8")
M=[("dash strip gone",'after.strip(" —")','after'),
("table not compared",' or found["table"] != table',''),
("warn only first",'for table, marker in blocks_under(lines, end).items():','for table, marker in list(blocks_under(lines, end).items())[:1]:'),
("no ordinal (n)",r'\(\d+\))\s*',r'\(x\))\s*'),
("id tail guard gone",r'(?![\w-])',''),
("second block above first",'if table == ENTRIES_TABLE and TASK_TABLE in blocks:','if False:'),
("own_rows of From dropped",'settlements_named |= own_rows(entries[number - 1][1], table)','pass'),
("Entry col unchecked",'(ENTRY_COLUMN, SOURCE_COLUMN)','(SOURCE_COLUMN,)'),
("second-only order",'while at < len(lines) and (table := tables.get(lines[at].strip())) and table not in found:','while at < len(lines) and (table := tables.get(lines[at].strip())) and table not in found and not (table == TASK_TABLE and found):'),
("warning sets exit 1",'    if not lacking:\n        return 0','    if not lacking:\n        return int(bool(unidentified(handoff_path, lines, named)))')]
for n,a,b in M:
    assert o.count(a)==1,(n,o.count(a))
    s.write_bytes(o.replace(a,b).encode("utf-8"))
    r=subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","task-cycle","-p","test_handoff_rows_check.py"],cwd=w,capture_output=True,encoding="utf-8",errors="replace")
    print(n,"->",r.stderr.strip().splitlines()[-1])
s.write_bytes(o.encode("utf-8"))
