import heapq
import os
from collections import deque
from math import prod

MOVES = ((1, 0), (-1, 0), (0, 1), (0, -1))


def resolve(pos, nxt):
    n = len(pos)
    tgt = [nxt[p] for p in pos]
    stay = [tgt[i] == pos[i] for i in range(n)]
    changed = True
    while changed:
        changed = False
        stayed = {pos[i] for i in range(n) if stay[i]}
        for i in range(n):
            if stay[i]:
                continue
            if tgt[i] in stayed or any(
                j != i and not stay[j] and tgt[j] == tgt[i] for j in range(n)
            ):
                stay[i] = True
                changed = True
                break
    return tuple(sorted(pos[i] if stay[i] else tgt[i] for i in range(n)))


def region(text):
    grid = text.split("\n")
    w = max(map(len, grid))
    tables = []
    for dr, dc in MOVES:
        nxt = {}
        for r, row in enumerate(grid):
            for c, ch in enumerate(row):
                if ch == "#":
                    continue
                nr, nc = r + dr, c + dc
                ok = 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#"
                nxt[r * w + c] = nr * w + nc if ok else r * w + c
        tables.append(nxt)
    cells = [(r * w + c, ch) for r, row in enumerate(grid) for c, ch in enumerate(row)]
    robots = tuple(sorted(i for i, ch in cells if ch == "@"))
    shelters = {i for i, ch in cells if ch == "S"}
    # A*: admissible heuristic = farthest any robot is from its nearest shelter
    dist = {p: 0 for p in shelters}
    q = deque(shelters)
    while q:
        p = q.popleft()
        for t in tables:
            n = t[p]
            if n not in dist:
                dist[n] = dist[p] + 1
                q.append(n)

    def h(s):
        return max(dist[p] for p in s)

    best = {robots: 0}
    pq = [(h(robots), 0, robots)]
    while pq:
        _, g, s = heapq.heappop(pq)
        if best[s] != g:
            continue
        if all(p in shelters for p in s):
            return g
        for nxt in tables:
            t = [nxt[p] for p in s]
            t = tuple(sorted(t)) if len(set(t)) == len(t) else resolve(s, nxt)
            if best.get(t, g + 2) > g + 1:
                best[t] = g + 1
                heapq.heappush(pq, (g + 1 + h(t), g + 1, t))
    raise ValueError("unsolvable region")


def b(text):
    return prod(region(r) for r in text.strip().split("\n\n") if r.strip())


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(b(load()))
