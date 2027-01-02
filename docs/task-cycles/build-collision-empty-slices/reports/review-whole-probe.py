import re,subprocess,sys
t=open('task-cycle/record_template.md',encoding='utf-8').read()
sec=re.search(r'(?ms)^## Slices\n\n(?:\|[^\n]*\n)+',t)[0]
ev="\n## Events\n\n| Time | S |\n|---|---|\n| 1 | unread material, reports/a-report.md: a file; bears on nothing, since x |\n"
for n,x in (("header only",sec),("no section","")):
    open('.runs/review-whole/probe/cycle.md','w',encoding='utf-8',newline='\n').write("# Cycle record\n\n"+x+ev)
    r=subprocess.run([sys.executable,'-B','task-cycle/unread_material_check.py','.runs/review-whole/probe'],capture_output=True,text=True,encoding='utf-8');print(n,r.returncode,r.stdout,r.stderr)
task=open('.runs/task-cycles/build-collision-empty-slices/task.md',encoding='utf-8').read()
f=lambda s:' '.join(s.split())
bl=re.findall(r'(?s)```\n(.*?)```',task)
for b,p in zip(bl,('task-cycle/skill/SKILL.md','task-cycle/record_template.md')): print(p, f(open(p,encoding='utf-8').read()).count(f(b)))
