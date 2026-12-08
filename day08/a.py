import os
import re


def a(seed, start, length):
    s = list(seed)
    need = start - 1 + length
    n = 1
    while len(s) < need:
        seg = s[n - 1 : n - 1 + n]
        s.extend(reversed(seg))
        n += 1
    return "".join(s[start - 1 : start - 1 + length])


def parse(text):
    seed = re.search(r"Seed:\s*(\S+)", text)[1]
    start = int(re.search(r"Password start:\s*(\d+)", text)[1])
    length = int(re.search(r"Password length:\s*(\d+)", text)[1])
    return seed, start, length


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    print(a(*parse(load())))
