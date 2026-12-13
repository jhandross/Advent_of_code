a=open('11.txt').read().splitlines()
def f(x,s):
 t,c=(s.split('=')[1].split(' if ')+[''])[:2]
 if not c or (x<int(c.split(' < ')[1]) if ' < ' in c else x>int(c.split(' > ')[1])):
  x=x+int(t.split(' + ')[1]) if ' + ' in t else int(t.split(' - ')[0])-x
 return x
x=2026
for s in a:x=f(x,s)
print(x)
def b(r,s):
 t,c=(s.split('=')[1].split(' if ')+[''])[:2]
 if ' + ' in t:v=int(t.split(' + ')[1]);u,d=r[0]-v,r[1]-v
 else:v=int(t.split(' - ')[0]);u,d=v-r[1],v-r[0]
 if not c:return {(u,d)}
 if ' < ' in c:
  v=int(c.split(' < ')[1]);p,q=max(v,r[0]),r[1];u,d=u,min(v-1,d)
 else:
  v=int(c.split(' > ')[1]);p,q=r[0],min(v,r[1]);u,d=max(v+1,u),d
 return ({(p,q)} if p<=q else set())|({(u,d)} if u<=d else set())
def m(rs,s):
 rs=sorted(set.union(*(b(r,s) for r in rs)));o=[]
 for x,y in rs:
  if o and x<=o[-1][1]+1:o[-1][1]=max(o[-1][1],y)
  else:o.append([x,y])
 return o
r=[(2026,2026)]
for s in a[::-1]:r=m(r,s)
print(sum(y-x+1 for x,y in r))