z,p,q,f={0},{0},set(),[]
for r in map(lambda t:t.strip("[]"),open("05.txt").read().split()):
 f.append((lambda x,r=r:x*int(r[1:])) if r[0]=="*" else (lambda x,r=r:x//int(r[1:])) if r[0]=="/" 
          else (lambda x,r=r:int(str(x).replace(*r.split("->")))) if "->" in r else (lambda x: int(oct(x)[2:]))
          if r=="oct" else (lambda x:x//10) if r=="bksp" else (lambda x,r=r:10*x+int(r)))
for k in range(3):z|={i(j) for i in f for j in z}
while p:q|=(p:={i(j) for i in f for j in p if i(j)<=9999 and i(j) not in q})
print(sum(z),sum(q))