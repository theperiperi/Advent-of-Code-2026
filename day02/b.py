import os
from collections import Counter

COLORS = "roygbv"


def b(program):
    counts = Counter(program)
    ans = 0
    curr = 0
    for _ in program:
        for step in range(6):
            target = (curr - step) % 6
            if counts[COLORS[target]]:
                counts[COLORS[target]] -= 1
                ans += 6 - step
                curr = target
                break
    return ans


def load_program():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return f.read().strip()


if __name__ == "__main__":
    program = load_program()
    print(b(program))
