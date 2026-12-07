C=lambda s:eval(f'complex({s})')
P=lambda l:(lambda a:({0:C(a[3]),a[0]:1} if len(a)==4 else {0:C(a[2]),a[0]:1,a[4]:-1} if len(a)==5 else {0:0,a[0]:2,a[3]:-1,a[5]:-1}))(l.split())
E=[P(l) for l in open('07.txt')]
for e in E:
 p=next(r for r in e if r and e[r]);c=e[p]
 for x in e:e[x]/=c
 for f in E:
  if f!=e and p in f:
   c=f[p]
   for x in e:f[x]=f.get(x,0)-e[x]*c
for x in'SHOVEL','X':
        z=next(e[0]for e in E if e.get(x))
        print(f'{z.real:g},{z.imag:g}')