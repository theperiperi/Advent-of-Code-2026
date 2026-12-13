import os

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


def solve(text):
    grid = [list(r) for r in text.split("\n") if r.strip()]
    h, w = len(grid), len(grid[0])
    cand = {}
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == ".":
                cand[r, c] = set(DIRS)
            elif ch in DIRS:
                cand[r, c] = {ch}

    def can_point(r, c, d):
        # may cell (r,c) connect toward direction d?
        return any(d in DIRS[s] for s in cand[r, c])

    def must_point(r, c, d):
        return all(d in DIRS[s] for s in cand[r, c])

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
                    if wants and not can_point(*n, OPP[d]):
                        ok = False
                        break
                    if not wants and must_point(*n, OPP[d]):
                        ok = False
                        break
                if ok:
                    keep.add(s)
            if keep != cs:
                cand[r, c] = keep
                changed = True

    total = 0
    for (r, c), cs in cand.items():
        if len(cs) == 1:
            (s,) = cs
            total += COST[s] * (1 + r + 1000 * c)
    return total


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(solve(load()))
