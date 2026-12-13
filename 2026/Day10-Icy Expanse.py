from collections import defaultdict as D
def bfs(a,m):
 d={s:0 for s in a};q=list(d)
 for u in q:
  for x in m:
   if (v:=x[u]) not in d:d[v]=d[u]+1;q.append(v)
 return d
def astar(s,m,d):
 f=max(d[p] for p in s);b=D(lambda:10**9,{s:0});q=D(list,{f:[(0,s)]})
 while 1:
  while not q[f]:f+=1
  g,s=q[f].pop()
  if g==b[s]:
   if f==g:return g
   for x in m:
    t=tuple(x[p] for p in s);h=g+1
    if h<b[t]:b[t]=h;q[h+max(d[p] for p in t)].append((h,t))
a=c=1
for r in open('10.txt').read().strip().split('\n\n'):
 z={i+j*1j:v for i,l in enumerate(r.splitlines()) for j,v in enumerate(l) if v!='#'}
 m=[{p:p+d if p+d in z else p for p in z} for d in (-1,1,-1j,1j)]
 d=bfs((p for p,v in z.items() if v=='S'),m);s=tuple(p for p,v in z.items() if v=='@')
 a*=sum(d[p] for p in s);c*=astar(s,m,d)
print(a,c)
