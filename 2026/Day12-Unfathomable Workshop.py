def f(r,s,o,d):
 a={};t=[(o[d],d,0)]
 for p,e,c in t:
  if c<a.get((p,e),1e99):
   a[p,e]=c
   if p in r:t.extend((p+g,-g,c+v) for g,v in s[r[p]][e].items())
 return {e:a[p+e,-e] for e,p in o.items() if (p+e,-e) in a}
R={};M={}
P=lambda l:{c+r*1000:x for r,q in enumerate(l) for c,x in enumerate(q) if x!='#'}
for s in open('12.txt').read().split('Room "')[1:]:
 r,*l=s.split();n=len(l[0]);R[r[0]]=P(l[:n]);M[r[0]]=P(l[n:])
L,Q,U,D=-1,1,-1000,1000
V=L,Q,U,D
O={d:n//2*(d+Q+D) for d in V}
S={'.':{d:{e:1 for e in V if e!=d} for d in V}}
for m in [M]+[R]*9:S={r:{d:f(m[r],S,O,d) for d in V} for r in m}
print(S['T'][L][Q]-1)