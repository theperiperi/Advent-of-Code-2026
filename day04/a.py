import os
def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        seen = {}
        ok = True
        for i, ch in enumerate(s):
            if ch == "?":
                continue
            if seen.setdefault(i % p, ch) != ch:
                ok = False
                break
        if ok:
            return p
    return max(n, 1)


def a(lines):
    return sum(min_period(s) for s in lines)


def load():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(a(load()))
