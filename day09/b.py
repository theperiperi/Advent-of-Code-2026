import os
import sys

sys.setrecursionlimit(100000)

DIRS = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}
DELTA = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def propagate(cand):
    """Arc-consistency; returns False on contradiction."""
    changed = True
    while changed:
        changed = False
        for (r, c), cs in cand.items():
            keep = set()
            for s in cs:
                ok = True
                for d in "UDLR":
                    dr, dc = DELTA[d]
                    n = (r + dr, c + dc)
                    wants = d in DIRS[s]
                    if n not in cand:
                        if wants:
                            ok = False
                            break
                        continue
                    ns = cand[n]
                    if wants and not any(OPP[d] in DIRS[t] for t in ns):
                        ok = False
                        break
                    if not wants and all(OPP[d] in DIRS[t] for t in ns):
                        ok = False
                        break
                if ok:
                    keep.add(s)
            if not keep:
                return False
            if keep != cs:
                cand[r, c] = keep
                changed = True
    return True


def premature_cycle(cand):
    total = len(cand)
    seen = set()
    for start, cs in cand.items():
        if len(cs) != 1 or start in seen:
            continue
        # walk the loop through determined cells
        (s,) = cs
        d = next(iter(DIRS[s]))
        cur, length = start, 0
        while True:
            seen.add(cur)
            length += 1
            dr, dc = DELTA[d]
            nxt = (cur[0] + dr, cur[1] + dc)
            ns = cand[nxt]
            if len(ns) != 1:
                break
            (t,) = ns
            d = next(x for x in DIRS[t] if x != OPP[d])
            cur = nxt
            if cur == start:
                if length < total:
                    return True
                break
    return False


def search(cand):
    if not propagate(cand) or premature_cycle(cand):
        return None
    undecided = [k for k, v in cand.items() if len(v) > 1]
    if not undecided:
        return cand
    k = min(undecided, key=lambda k: len(cand[k]))
    for s in sorted(cand[k]):
        new = dict(cand)
        new[k] = {s}
        res = search(new)
        if res:
            return res
    return None


def b(text):
    grid = [r for r in text.split("\n") if r.strip()]
    cand = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == ".":
                cand[r, c] = set(DIRS)
            elif ch in DIRS:
                cand[r, c] = {ch}
    res = search(cand)
    return sum(COST[next(iter(v))] * (1 + r + 1000 * c) for (r, c), v in res.items())


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(b(load()))
