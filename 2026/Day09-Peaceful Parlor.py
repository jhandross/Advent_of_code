C={'|':2,'-':3,'F':5,'7':7,'L':11,'J':13,'.':0}
D={'|':{-1,1},'-':{-1j,1j},'F':{1,1j},'7':{1,-1j},'L':{-1,1j},'J':{-1,-1j},'.':{-1,1,-1j,1j}}
g={p:{p+d for d in D[x]} for r,l in enumerate(open('09.txt'),1) for c,x in enumerate(l) if x not in '#\n' for p in [r+c*1j]}
v=[]
for t in (1,2):
    o={}
    while o!=g:
        o=g.copy()
        for p in g:
            g[p]={q for q in g[p] if q in g and p in g[q]}
            s={q for q in g[p] if len(g[q])==2}
            if len(s)==2:g[p]=s
            if t==2 and len(s)==1:
                a,b,n=p,min(s),2
                while len(g[b])==2:
                    a,(b,)=b,g[b]-{a}
                    n+=1
                if n<len(g):g[p].discard(b)
    v.append(int(sum(C[x]*(p.real+p.imag*1000) for p in g for x in D if D[x]=={q-p for q in g[p]})))
print(v[0])
print(v[1])