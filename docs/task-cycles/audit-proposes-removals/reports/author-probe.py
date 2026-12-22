import json,os,re,subprocess
d=json.load(open(os.path.expanduser('~/.the-way/locations.json'),encoding='utf-8'))
r=d['the-way']['audit_results']
def rd(n): return open(os.path.join(r,n),encoding='utf-8').read()
def sec(t,h):
    m=re.search(r'^## '+h+r'\n(.*?)(?=^## |\Z)',t,re.S|re.M); return m.group(1)
def rows(s): return [[c.strip() for c in l.strip('|').split('|')] for l in s.split('\n') if l.startswith('| ')]
old,new=rd('count-2026-12-12.md'),rd('count-latest.md')
o={x[1] for x in rows(sec(old,'Cycles'))}
nw=[x for x in rows(sec(new,'Cycles')) if x[1] not in o]
print('new cycles',len(nw),[x[0] for x in nw])
pins={x[5] for x in nw}
oi={x[0] for x in rows(sec(old,'Fixed issues'))}
print('newly fixed',len([x for x in rows(sec(new,'Fixed issues')) if x[0] not in oi]))
tot=0
for h in ('Process versions','Measure versions'):
    for m in re.finditer(r'^### (.*?)\n(.*?)(?=^### |\Z)',sec(new,h),re.S|re.M):
        b=m.group(2)
        byv=b.split('By version:')[-1]
        if any(p and p!='unknown' and p in byv for p in pins): tot+=len(b); print(m.group(1),len(b))
print('bytes of shown series',tot,'of',len(new))
n=0
for x in nw:
    last=x[4].split(' · ')[-1] if x[4]!='none' else x[1]
    repo=d[x[0]]['repository']
    q=subprocess.run(['git','-C',repo,'show',last+':docs/task-cycles/'+x[3]+'/cycle.md'],capture_output=True)
    n+= q.returncode==0 and b'Strongest class' in q.stdout
print('records read with Strongest class',n)
fi=[x[0] for x in rows(sec(new,'Fixed issues')) if x[0] not in oi]
tot=0
for h in ('Process versions','Measure versions'):
    for m in re.finditer(r'^### (.*?)\n(.*?)(?=^### |\Z)',sec(new,h),re.S|re.M):
        b=m.group(2); head,byv=b.split('By version:') if 'By version:' in b else (b,'')
        keep=[l for l in byv.split('\n') if any(p and p!='unknown' and p in l for p in pins)]
        if not keep: continue
        img,_,cmp=head.partition('Before and after a fix')
        cm=[l for l in cmp.split('\n') if any('| '+f+' |' in l for f in fi)]
        tot+=len(img)+sum(map(len,cm+keep))
print('chars of the three parts',tot)
