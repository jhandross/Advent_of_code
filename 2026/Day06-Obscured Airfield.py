from collections import defaultdict
cross = lambda u, v: u.real*v.imag - u.imag*v.real

adj = defaultdict(set)
for line in open("06.txt"):
    u, *vs = map(int, line.replace("-", ",").split(","))
    for v in vs: adj[u].add(v); adj[v].add(u)

m = int(len(adj)**0.5) - 1

def find(s):
    todo, dist = {s}, {}
    for step in range(2*m+1):
        dist |= {u: step for u in todo}
        todo = {v for u in todo for v in adj[u]} - {*dist}
    return dist

d = find(next(u for u in adj if len(adj[u])==2))
e = find(next(u for u in adj if len(adj[u])==2 and d[u]==m))

print(*[u for u in adj if d[u] == e[u] == m])

c1, c2, c3 = 47+30j, 29+59j, 56+35j
s1, s2, s3 = ((d[k]-d[2026])+(e[k]-e[2026])*1j for k in (1,2,3))
w1, w2, w3 = cross(s2, s3), cross(s3, s1), cross(s1, s2)
z = (w1*c1 + w2*c2 + w3*c3) / (w1 + w2 + w3)
print(f"{z.real:g},{z.imag:g}")