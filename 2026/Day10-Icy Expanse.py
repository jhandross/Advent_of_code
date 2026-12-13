from collections import defaultdict


def bfs(starts, moves):
    dist = {s: 0 for s in starts}
    todo = list(dist)
    for u in todo:
        for mv in moves:
            if (v := mv[u]) not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return dist


def astar(start, moves, dist):
    f = max(dist[p] for p in start)
    best = defaultdict(lambda: 10**9, {start: 0})
    buckets = defaultdict(list, {f: [(0, start)]})
    while True:
        while not buckets[f]:
            f += 1
        g, s = buckets[f].pop()
        if g == best[s]:
            if f == g:
                return g
            ng = g + 1
            for mv in moves:
                ns = tuple(mv[p] for p in s)
                if ng < best[ns]:
                    best[ns] = ng
                    h = max(dist[p] for p in ns)
                    buckets[ng + h].append((ng, ns))


part1 = part2 = 1
for region in open('10.txt').read().strip().split('\n\n'):
    maze = {r+c*1j: x for r,l in enumerate(region.split('\n'))
                      for c,x in enumerate(l) if x != "#"}

    moves = [{p: p+d if p+d in maze else p for p in maze}
                     for d in (-1, 1, -1j, 1j)]

    dist = bfs([p for p, ch in maze.items() if ch == 'S'], moves)
    bots = tuple(p for p, ch in maze.items() if ch == '@')

    part1 *= sum(dist[p] for p in bots)
    part2 *= astar(bots, moves, dist)

print(part1, part2)
