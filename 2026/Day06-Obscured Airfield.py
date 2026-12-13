from collections import defaultdict as D
a=D(set);c=lambda u,v:u.real*v.imag-u.imag*v.real
for l in open("06.txt"):
 u,*vs=map(int,l.replace("-",",").split(","))
 for v in vs:a[u].add(v);a[v].add(u)
m=int(len(a)**.5)-1
def f(s):
 t={s};d={}
 for i in range(2*m+1):d|=dict.fromkeys(t,i);t={v for u in t for v in a[u]}-d.keys()
 return d
d=f(next(u for u in a if len(a[u])==2))
e=f(next(u for u in a if len(a[u])==2 and d[u]==m))
print(*[u for u in a if d[u]==e[u]==m])
p,q,r=47+30j,29+59j,56+35j
s=[d[k]-d[2026]+(e[k]-e[2026])*1j for k in (1,2,3)]
w=[c(s[1],s[2]),c(s[2],s[0]),c(s[0],s[1])]
z=sum(x*y for x,y in zip(w,(p,q,r)))/sum(w)
print(f"{z.real:g},{z.imag:g}")