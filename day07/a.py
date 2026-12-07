import os
import re
import sys
from fractions import Fraction

sys.setrecursionlimit(10000)


def parse(lines):
    rules = {}
    for line in lines:
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            rules[m[1]] = ("at", int(m[2]), int(m[3]))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            rules[m[1]] = ("off", int(m[2]), int(m[3]), m[4])
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            rules[m[1]] = ("mid", m[2], m[3])
    return rules


def a(lines, target="SHOVEL"):
    rules = parse(lines)
    memo = {}

    def pos(n):
        if n in memo:
            return memo[n]
        r = rules[n]
        if r[0] == "at":
            p = (Fraction(r[1]), Fraction(r[2]))
        elif r[0] == "off":
            x, y = pos(r[3])
            p = (x + r[1], y + r[2])
        else:
            x1, y1 = pos(r[1])
            x2, y2 = pos(r[2])
            p = ((x1 + x2) / 2, (y1 + y2) / 2)
        memo[n] = p
        return p

    x, y = pos(target)
    f = lambda v: int(v) if v.denominator == 1 else float(v)
    return f"{f(x)},{f(y)}"


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    print(a(load()))
