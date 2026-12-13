import os
import re

INF = float("inf")
PAT = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(text):
    prog = []
    for line in text.strip().splitlines():
        add, sub, op, y = PAT.fullmatch(line.strip()).groups()
        prog.append((int(add) if add is not None else None,
                     int(sub) if sub is not None else None,
                     op, int(y) if y is not None else None))
    return prog


def a(text, acc=2026):
    for add, sub, op, y in parse(text):
        if op == "<" and not acc < y:
            continue
        if op == ">" and not acc > y:
            continue
        acc = acc + add if add is not None else sub - acc
    return acc


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(a(load()))
