import os
def b(grid):
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    pts = list(trees)
    ans = 0
    for i, (r1, c1) in enumerate(pts):
        for r2, c2 in pts[i + 1 :]:
            dr, dc = r2 - r1, c2 - c1
            for pr, pc in ((-dc, dr), (dc, -dr)):
                if (r1 + pr, c1 + pc) in trees and (r2 + pr, c2 + pc) in trees:
                    ans += 1
    return ans // 4


def load_grid():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(b(load_grid()))
