import math
s,a,n=[x.split(': ')[1] for x in open('08.txt').read().strip().splitlines()]
f=lambda i:s[i] if i<len(s) else f(2*j-2-(k-j*(j-1)//2)) if (k:=i-len(s))>=0 and (j:=(math.isqrt(8*k+1)+1)//2)>=0 else None
for i,x in enumerate((int(a),int(a)+10**14),1):print(''.join(f(j) for j in range(x-1,x-1+int(n))))