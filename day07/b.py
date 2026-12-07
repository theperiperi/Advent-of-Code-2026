import os
import re


def parse(lines):
    cons = []
    for line in lines:
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            cons.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            cons.append(("off", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            cons.append(("mid", m[1], m[2], m[3]))
    return cons


def b(lines, target="X"):
    from fractions import Fraction as F

    cons = parse(lines)
    names = sorted({n for c in cons for n in c[1:] if isinstance(n, str) and n != c[0]})
    idx = {n: i for i, n in enumerate(names)}
    N = len(names)
    sols = []
    for axis in (0, 1):
        rows = []
        for c in cons:
            row = [F(0)] * (N + 1)
            if c[0] == "at":
                row[idx[c[1]]] = F(1)
                row[N] = F(c[2 + axis])
            elif c[0] == "off":
                row[idx[c[1]]] += 1
                row[idx[c[4]]] -= 1
                row[N] = F(c[2 + axis])
            else:
                row[idx[c[1]]] += 2
                row[idx[c[2]]] -= 1
                row[idx[c[3]]] -= 1
            rows.append(row)
        # Gauss-Jordan elimination
        piv = {}
        r = 0
        for col in range(N):
            p = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
            if p is None:
                continue
            rows[r], rows[p] = rows[p], rows[r]
            pv = rows[r][col]
            rows[r] = [v / pv for v in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col] != 0:
                    f = rows[i][col]
                    rows[i] = [a - f * b_ for a, b_ in zip(rows[i], rows[r])]
            piv[col] = r
            r += 1
        col = idx[target]
        if col not in piv:
            return None
        row = rows[piv[col]]
        if any(row[j] != 0 for j in range(N) if j != col):
            return None  # not uniquely determined
        sols.append(row[N])
    f = lambda v: int(v) if v.denominator == 1 else float(v)
    return f"{f(sols[0])},{f(sols[1])}"


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(b(load()))
