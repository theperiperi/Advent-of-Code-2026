import os
import re
import sys
from collections import deque

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

INF = np.inf


def parse(txt):
    rooms = {}
    for part in txt.split('Room "')[1:]:
        name = part[0]
        lines = [l for l in part.split("\n")[1:] if l.strip()]
        n = len(lines) // 2
        rooms[name] = (lines[:n], lines[n:])
    return rooms


def room_matrix(g):
    """Door-to-door distances in a mundane room, order N,S,W,E."""
    n = len(g)
    doors = [
        (0, g[0].index(".")),
        (n - 1, g[-1].index(".")),
        ([i for i in range(n) if g[i][0] == "."][0], 0),
        ([i for i in range(n) if g[i][-1] == "."][0], n - 1),
    ]
    m = np.full((4, 4), INF)
    for i, s in enumerate(doors):
        d = {s: 0}
        q = deque([s])
        while q:
            r, c = q.popleft()
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = r + a, c + b
                if 0 <= x < n and 0 <= y < n and g[x][y] == "." and (x, y) not in d:
                    d[x, y] = d[r, c] + 1
                    q.append((x, y))
        for j, t in enumerate(doors):
            m[i, j] = d.get(t, INF)
    return m


# A block = (sides, M): sides[s] = sorted array of live positions along side s
# (s: 0=N,1=S,2=W,3=E); M = distance matrix over concatenated live doors.
def mundane_block(m):
    live = [s for s in range(4) if np.isfinite(np.delete(m[s], s)).any()]
    sides = [np.array([0]) if s in live else np.array([], dtype=int) for s in range(4)]
    idx = [s for s in live]
    return sides, m[np.ix_(idx, idx)]


def build(rec, block_of, size):
    """Compose size x size children into one block."""
    N = size
    # node numbering
    offs = {}
    total = 0
    for r in range(N):
        for c in range(N):
            offs[r, c] = total
            total += block_of[rec[r][c]][1].shape[0]

    def node(r, c, side, pos):
        sides = block_of[rec[r][c]][0]
        k = np.searchsorted(sides[side], pos)
        if k < len(sides[side]) and sides[side][k] == pos:
            return offs[r, c] + sum(len(sides[s]) for s in range(side)) + k
        return None

    rows, cols, w = [], [], []
    for r in range(N):
        for c in range(N):
            M = block_of[rec[r][c]][1]
            o = offs[r, c]
            ii, jj = np.where(np.isfinite(M) & (M > 0))
            rows.extend(ii + o)
            cols.extend(jj + o)
            w.extend(M[ii, jj])
    # adjacency links
    for r in range(N):
        for c in range(N):
            sd = block_of[rec[r][c]][0]
            if c + 1 < N:  # E of (r,c) <-> W of (r,c+1)
                for pos in sd[3]:
                    a = node(r, c, 3, pos)
                    b = node(r, c + 1, 2, pos)
                    if b is not None:
                        rows += [a, b]; cols += [b, a]; w += [1, 1]
            if r + 1 < N:  # S of (r,c) <-> N of (r+1,c)
                for pos in sd[1]:
                    a = node(r, c, 1, pos)
                    b = node(r + 1, c, 0, pos)
                    if b is not None:
                        rows += [a, b]; cols += [b, a]; w += [1, 1]
    G = coo_matrix((w, (rows, cols)), shape=(total, total)).tocsr()
    # boundary doors of the new block
    bnodes, bkeys = [], []  # side, pos
    bsides = [[], [], [], []]
    for side in range(4):
        for r in range(N):
            for c in range(N):
                if side == 0 and r != 0: continue
                if side == 1 and r != N - 1: continue
                if side == 2 and c != 0: continue
                if side == 3 and c != N - 1: continue
                sd = block_of[rec[r][c]][0]
                for pos in sd[side]:
                    base = (c if side < 2 else r) * sub_len(block_of) + pos
                    bsides[side].append((base, node(r, c, side, pos)))
    for s in range(4):
        bsides[s].sort()
    order = [n for s in range(4) for _, n in bsides[s]]
    D = dijkstra(G, directed=True, indices=order)[:, order] if order else np.zeros((0, 0))
    # prune doors that reach nothing else
    k = len(order)
    fin = np.isfinite(D) & ~np.eye(k, dtype=bool)
    keep = fin.any(axis=1)
    D = D[np.ix_(keep, keep)]
    sides = []
    p = 0
    for s in range(4):
        cnt = len(bsides[s])
        sides.append(np.array([bsides[s][i][0] for i in range(cnt) if keep[p + i]], dtype=np.int64))
        p += cnt
    return sides, D


_SUB = [1]
def sub_len(_):
    return _SUB[0]


def solve(rooms, root, levels):
    mundane = {k: mundane_block(room_matrix(v[1])) for k, v in rooms.items()}
    cur = mundane  # blocks of level 0 (single room)
    sublen = 1
    # B_1 .. B_levels
    for lv in range(1, levels + 1):
        _SUB[0] = sublen
        if lv == levels:
            names = [root]
        else:
            names = list(rooms)
        new = {}
        for k in names:
            new[k] = build(rooms[k][0], cur, len(rooms[k][0]))
        sublen *= len(rooms[root][0])
        cur = new
        print("level", lv, {k: [len(s) for s in v[0]] for k, v in list(new.items())[:1]}, file=sys.stderr)
    sides, D = cur[root]
    nW, nE = len(sides[2]), len(sides[3])
    oW = len(sides[0]) + len(sides[1])
    sub = D[oW:oW + nW, oW + nW:oW + nW + nE]
    return int(sub.min()) if sub.size and np.isfinite(sub).any() else None


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    levels = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    root = sys.argv[3] if len(sys.argv) > 3 else "T"
    print(solve(parse(open(path).read()), root, levels))
