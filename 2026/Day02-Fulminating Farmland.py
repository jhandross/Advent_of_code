l={'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
p=d=s=0
for c in open("02.txt").read():
    if (n:=l.get(c)) is not None:s+=1
    d+=n-p+6*(n<=p)
    p=n
print(d)
print(s*6-5)