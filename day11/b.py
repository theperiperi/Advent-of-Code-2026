import os
import re

PAT = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(text):
    prog = []
    for line in text.strip().splitlines():
        add, sub, op, y = PAT.fullmatch(line.strip()).groups()
        prog.append((int(add) if add is not None else None,
                     int(sub) if sub is not None else None,
                     op, int(y) if y is not None else None))
    return prog


def merge(iv):
    iv = sorted(iv)
    out = []
    for lo, hi in iv:
        if out and lo <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return [tuple(x) for x in out]


def clip(iv, lo, hi):
    return [(max(a, lo), min(b, hi)) for a, b in iv if max(a, lo) <= min(b, hi)]


def preimage(S, ins):
    add, sub, op, y = ins
    if add is not None:
        moved = [(lo - add, hi - add) for lo, hi in S]
    else:
        moved = [(sub - hi, sub - lo) for lo, hi in S]
    if op is None:
        return merge(moved)
    big = 10 ** 30
    if op == "<":
        run, skip = (-big, y - 1), (y, big)
    else:
        run, skip = (y + 1, big), (-big, y)
    return merge(clip(moved, *run) + clip(S, *skip))


def b(text, target=2026):
    S = [(target, target)]
    for ins in reversed(parse(text)):
        S = preimage(S, ins)
    return sum(hi - lo + 1 for lo, hi in S)


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(b(load()))
