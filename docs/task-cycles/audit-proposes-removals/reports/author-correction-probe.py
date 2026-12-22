import json,os,re,sys
d=json.load(open(os.path.expanduser('~/.the-way/locations.json'),encoding='utf-8'))
r=d['the-way']['audit_results']
def rows(s): return [[c.strip() for c in l.strip('|').split('|')] for l in s.split('\n') if l.startswith('| ')]
def comps(n):
    t=open(os.path.join(r,n),encoding='utf-8').read(); out={}
    for m in re.finditer(r'^### (.*?), series (\d+)\n(.*?)(?=^### |^## |\Z)',t,re.S|re.M):
        kind,num,b=m.groups(); head,byv=b.split('By version:')
        v=rows(byv); vi=v[0].index('Version (commit)'); first=v[1][vi]
        hdr=None
        for x in rows(head):
            if 'Side' in x: hdr=x
            elif hdr and len(x)==len(hdr) and x[hdr.index('Side')]=='before':
                rep=x[hdr.index('Repository')] if 'Repository' in hdr else ''
                out[(kind,first,rep,x[hdr.index('Issue')],x[hdr.index('Fix')])]=num
    fixed={x[0] for x in rows(re.search(r'^## Fixed issues\n(.*?)(?=^## )',t,re.S|re.M).group(1))}
    return out,fixed
for a,b in (('12-05','12-12'),('12-12','12-19')):
    (o,fo),(n,fn)=comps(f'count-2026-{a}.md'),comps(f'count-2026-{b}.md')
    new={k:s for k,s in n.items() if k not in o and (k[0],k[1],'',k[3],k[4]) not in o}
    late=[k for k in new if k[3] in fo]
    print(a,'->',b,'comparisons',len(o),len(n),'new',len(new),'of them for issues already fixed in the earlier count',len(late),sorted({(k[0],new[k]) for k in late}))
    from collections import Counter
    print('  late by kind, repository:',dict(Counter((k[0],k[2]) for k in late)))
    print('  new by kind, series:',dict(Counter((k[0],s) for k,s in new.items())))
