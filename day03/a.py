import os
def a(grid):
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    by_row = {}
    for r, c in trees:
        by_row.setdefault(r, []).append(c)

    ans = 0
    for r, cols in by_row.items():
        cols.sort()
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1 :]:
                side = c2 - c1
                if (r + side, c1) in trees and (r + side, c2) in trees:
                    ans += 1
    return ans


def load_grid():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(a(load_grid()))
