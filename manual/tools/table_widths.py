import re,sys,glob
def clen(c):
    c=c.strip()
    if c.startswith('!['): return 14
    c=re.sub(r'!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?','xxxx',c)
    return len(c)
for f in sys.argv[1:]:
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if re.match(r'^\|(\s*:?-+:?\s*\|)+$',l):
            seps=l.strip('|').split('|')
            j=i+1; rows=[]
            while j<len(L) and L[j].startswith('|'):
                rows.append(L[j].strip().strip('|').split('|')); j+=1
            hdr=L[i-1].strip().strip('|').split('|')
            n=len(seps)
            w=[max([clen(hdr[k])]+[clen(r[k]) for r in rows if k<len(r)]) for k in range(n)]
            avg=[ (sum(clen(r[k]) for r in rows if k<len(r))/max(1,len(rows))) for k in range(n)]
            score=[max(4,min(60,(a*0.6+m*0.4))) for a,m in zip(avg,w)]
            tot=sum(score); d=[max(3,round(s/tot*72)) for s in score]
            new=[]
            for s,k in zip(seps,d):
                s=s.strip(); l_=s.startswith(':'); r_=s.endswith(':') and len(s)>1
                new.append((':' if l_ else '')+'-'*k+(':' if r_ else ''))
            L[i]='|'+'|'.join(new)+'|'
    open(f,'w').write('\n'.join(L))
