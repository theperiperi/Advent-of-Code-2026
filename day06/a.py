import os
from collections import defaultdict, deque


def parse(lines):
    g = defaultdict(set)
    for line in lines:
        k, rest = line.split("-", 1)
        for n in rest.split(","):
            g[k].add(n)
            g[n].add(k)
    return g


def bfs(g, s):
    dist = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def a(lines):
    g = parse(lines)
    corners = [n for n in g if len(g[n]) == 2]
    dists = [bfs(g, c) for c in corners]
    # middle: minimizes the farthest distance to any corner
    return min(g, key=lambda n: max(d[n] for d in dists))


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(a(load()))
