f=lambda s:next(p for p in range(1,len(s)+1)if all(len({*s[i::p],'?'})<=2 for i in range(p)))
c=open('04.txt').read().split()
print(sum(map(f,c)),f(''.join(c)))