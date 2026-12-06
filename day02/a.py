import os
COLORS = "roygbv"


def a(program):
    ans = 0
    curr = 0
    for color in program:
        target = COLORS.index(color)
        dist = (target - curr) % 6 or 6
        ans += dist
        curr = target
    return ans


def load_program():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return f.read().strip()


if __name__ == "__main__":
    program = load_program()
    print(a(program))
