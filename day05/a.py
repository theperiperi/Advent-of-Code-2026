import os


def press(v, b):
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return v // 10
    if "->" in b:
        x, y = b.split("->")
        return int(str(v).replace(x, y))
    if b[0] == "*":
        return v * int(b[1:])
    if b[0] == "/":
        return v // int(b[1:])
    return int(b) if v == 0 else int(str(v) + b)


def a(buttons, presses=3):
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    return sum(seen)


def load():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")
    with open(path) as f:
        return [t.strip("[]") for t in f.read().split()]


if __name__ == "__main__":
    print(a(load()))
