from a import bfs, load, parse

TARGETS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TRANSFORMS = [
    (a, b, c, d)
    for a, b, c, d in [
        (1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
        (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0),
    ]
]


def local_coords(g):
    n = round(len(g) ** 0.5)
    corners = [c for c in g if len(g[c]) == 2]
    a = corners[0]
    da = bfs(g, a)
    b = next(c for c in corners if da[c] == n - 1)
    db = bfs(g, b)
    coords = {}
    for node in g:
        x = (da[node] - db[node] + n - 1) // 2
        coords[node] = (x, da[node] - x)
    return coords


def b(lines, targets=TARGETS, query="2026"):
    coords = local_coords(parse(lines))
    for t in TRANSFORMS:
        def apply(p, off=(0, 0)):
            return (t[0] * p[0] + t[1] * p[1] + off[0], t[2] * p[0] + t[3] * p[1] + off[1])
        k = next(iter(targets))
        q = apply(coords[k])
        off = (targets[k][0] - q[0], targets[k][1] - q[1])
        if all(apply(coords[i], off) == v for i, v in targets.items()):
            return apply(coords[query], off)


if __name__ == "__main__":
    print(b(load()))
